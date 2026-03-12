import datetime
import os
import jwt
from datetime import datetime, timedelta
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException
from logic.user.schemas import UserCreate, UserUpdate, UserLogin
from logic.user.models import User
from app.util.util import Util
from logic.logs.service import Service as LogService
from logic.client.service import Service as ClientService
from logic.license.service import Service as LicenseService
from logic.user.credential import Credential
from logic.user.exceptions import AuthenticationError
from logic.client.schemas import ClientCreate
from util.logging_decorator import log_action


class Service:
    def __init__(self, user_session: dict | None, db_session: Session):
        self.user_session = user_session
        self.db_session = db_session

    def create_access_token(self, user: User) -> str:
        secret_key = os.getenv('TOKEN_SECRET_KEY')
        algorithm = os.getenv('TOKEN_ALGORITHM')
        expiration = int(os.getenv('TOKEN_EXPIRE_MINUTES', '86400'))
        expire = datetime.utcnow() + timedelta(minutes=expiration)

        payload = {
            "id": user.id,
            "firstname": user.firstname,
            "lastname": user.lastname,
            "type": user.type,
            "email": user.email,
            "client_id": user.client_id,
            "exp": expire
        }
        return jwt.encode(payload, secret_key, algorithm=algorithm)

    # It returns a token if the user is found and the password is correct, None otherwise
    @log_action(
        action="USER_LOGIN",
        detail_template="User with email: {args[0].email} logged in"
    )
    def check_login(self, login_data: UserLogin) -> Credential | None:
        user = self.db_session.query(User).filter(User.email == login_data.email).first()
        if not user:
            raise AuthenticationError(f"Access denied")

        # Calculate the hashed passwd
        salt = user.salt # type: ignore
        passwd_hash = Util.generate_sha256_hash(salt + login_data.passwd)
        logged_user = self.db_session.query(User).filter(User.passwd == passwd_hash, User.email == login_data.email).first()
        if not logged_user:
            raise AuthenticationError(f"Access denied")

        logged_user.last_login = datetime.now()
        self.db_session.commit()
        token = self.create_access_token(logged_user)
        credential = Credential(token)
        return credential

    def get_users(self):
        # return session.query(User).all()
        if (self.user_session['type'] == "SUPERUSER"):
            return self.db_session.query(User).options(joinedload(User.client)).all()
        else:
            return self.db_session.query(User).options(joinedload(User.client)).filter(User.client_id == self.user_session["client_id"]).all()

    @staticmethod
    def get_user(user_id: int, db_session: Session):
        return db_session.query(User).options(joinedload(User.client)).filter(User.id == user_id).first()

    @log_action(
        action="USER_CREATE",
        detail_template="User with email: {args[0].email} created"
    )
    def create_user(self, user_data: UserCreate) -> User:
        new_user = User(**user_data.model_dump())
        new_user.passwd = "NOT_YET_DEFINED"
        new_user.passwd_new_token = Util.generate_random_string(64).lower()
        new_user.salt = Util.generate_random_string(15)

        self.db_session.add(new_user)
        self.db_session.commit()

        return new_user


    @log_action(
        action="USER_UPDATE",
        detail_template="User with email: {args[0].email} updated"
    )
    def update_user(self, id, user_data: UserUpdate) -> User:
        user = self.db_session.get(User, id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found") # TODO: Follow the architecture

        update_data = user_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(user, field, value)

        self.db_session.commit()
        return user

    @staticmethod
    def set_passwd(passwd: str, token: str, db_session: Session):
        user_to_updated = db_session.query(User).filter(User.passwd_new_token == token).first()
        salt = user_to_updated.salt # type: ignore
        if user_to_updated:
            user_to_updated.passwd = Util.generate_sha256_hash(salt + passwd) # TODO .join(salt) # type: ignore
            user_to_updated.passwd_new_token = "" # type: ignore
            db_session.commit()
            return db_session.query(User).all()
        return None # Todo

    @log_action(
        action="SUPERUSER_SETUP",
        detail_template="Setting up superuser password"
    )
    def set_passwd_su(self, passwd: str):
        # The process is to create the default company CFS and super user
        # Then set the superuser password
        # The reason is an user must be belong a company
            # Create the default company
        client_data = ClientCreate(
            address="Suite 420, St James Court Building, St Denis Street, Port Louis, Mauritius",
            email="dylan.chinnasamy@cfs-africa.com", # TODO: Hardcoded email
            name="CFS Africa",
            telephone="(+230) 5499 9696",
            country_code="MU",
            license_type="INTERNAL"
        )
        client_service = ClientService(self.user_session ,self.db_session)
        new_client = client_service.create_client_su(client_data)
        # Create the default super user
        salt = Util.generate_random_string(15) # type: ignore
        user_data = UserCreate(
            email="dylan.chinnasamy@cfs-africa.com", # TODO: Hardcoded email
            lastname="Chinnasamy",
            firstname="Dylan",
            telephone="(+230) 5499 9696",
            client_id=new_client.id,
            type="SUPERUSER"
        )
        passwd = Util.generate_sha256_hash(salt + passwd)
        new_user = User(**user_data.model_dump())
        new_user.passwd = passwd
        new_user.passwd_new_token = None
        new_user.salt = salt
        new_user.last_login = None
        new_user = self.db_session.add(new_user)
        self.db_session.commit()

        # Create the default super user license
        licenseService = LicenseService(self.user_session, self.db_session)
        new_license = licenseService.create_license_su(new_client)

        return new_user # Todo
