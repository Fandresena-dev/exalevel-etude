from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException
from datetime import datetime
from logic.client.schemas import ClientCreate
from logic.file_manager.schemas import FileUploadCreate
from logic.client.models import Client
from logic.logs.service import Service as LogService
from logic.file_manager.service import Service as FileManagerService
# from logic.license.service import Service as LicenseService
from logic.client.schemas import ClientCreate, ClientUpdate
from util.logging_decorator import log_action

class Service:
    def __init__(self, user_session: dict, db_session: Session):
        self.user_session = user_session
        self.db_session = db_session

    def init_cfs_folder(self):
        new_object = FileUploadCreate(
            client_id = 1,
            object_name = "CFS",
            object_size = 0,
            path = "/",
            type="D",
            s3_key=""
        )
        file_manager_service = FileManagerService(self.user_session, self.db_session)
        file_manager_service.create_object(new_object)

    def init_client_folder(self, client):
        new_object = FileUploadCreate(
            client_id = client.id,
            object_name = f"{client.name}",
            object_size = 0,
            path = "/",
            type="D",
            s3_key=""
        )
        file_manager_service = FileManagerService(self.user_session, self.db_session)
        file_manager_service.create_object(new_object)

    def init_client_folder_detail(self, client):
        bucket_names = [
            "IP727010 – Clearing Cycle Acknowledgement",
            "IP727020 – Clearing Cycle Notification",
            "IP776020 – Issuer Chargeback report",
            "IP776020 – Acquirer Chargeback report",
            "IP755120 – Acquirer Clearing report",
            "IP755020 – Acquirer Interchange report",
            "IP857010 – Error Report",
            "CMS Daily Incoming Report",
            "CMS Daily transaction Report",
            "CMS Daily Chargeback Report",
            "CMS - Quarterly Report for QMR",
            "CMS Monthly Incoming Report",
            "CMS Monthly Transaction Report",
            "CMS Monthly On us Transaction ATM,POS, Ecom",
            "CMS Monthly Domestic Transaction ATM, Ecom",
            "CMS Monthly Foreign Transaction ATM, POS, Ecom",
            "Interchange report",
            "Account Architecture / Schemas",
            "All issuing GL daily accounts",
            "All acquiring GL daily accounts",
            "Daily CMS Outgoing Report",
            "Daily CMS ATM Acquiring Report",
            "Daily CMS POS Acquiring Report",
            "Daily CMS E Com Acquiring Report (CP and CNP)",
            "Daily CMS Chargeback Report",
            "Monthly CMS ATM Acquiring Report",
            "Monthly CMS POS Acquiring Report",
            "Monthly CMS E Com Acquiring Report (CP and CNP)",
            "CMS - Quarterly Report for QMR (including CP and CNP for ecom)",
            "All Visa Edit Package Reports",
            "CMS - Quarterly Report for QOC Reporting",
            "CMS - Quarterly Report for QOC (including CP and CNP for ecom)",
            "Mastercard - Announcement",
            "Visa – Visa Business New",
            "To choose invoices on Operational Report",
            "Available on VOL on Visa Invoice Portal",
            "MCI Invoice / Credit Note",
            "Visa Billing",
            "Billing Collection",
        ]

        for name in bucket_names:
            new_object = FileUploadCreate(
                client_id = client.id,
                object_name = name,
                object_size = 0,
                path =  f"/{client.name}",
                type="D",
                s3_key=""
            )
            file_manager_service = FileManagerService(self.user_session, self.db_session)
            file_manager_service.create_object(new_object)

    def get_clients(self):
        if (self.user_session['type'] == "SUPERUSER"):
            return self.db_session.query(Client).all()
        else:
            return self.db_session.query(Client).filter(Client.id == self.user_session["client_id"]).all()

    def get_client_by_id(self, id: int):
        return self.db_session.query(Client).filter(Client.id == id).first()

    def get_client_by_country_code(self, country_code: str):
        code = (country_code or "").strip().upper()
        return (
            self.db_session.query(Client)
            .filter(Client.country_code == code)
            .all()
        )

    def create_client_su(self, client_data: ClientCreate) -> Client | None:
        try:
            new_client = Client(**client_data.model_dump())
            self.db_session.add(new_client)
            self.db_session.commit()
            self.db_session.refresh(new_client)

            # Create client default folders based on specification requirements
            self.init_cfs_folder()
            return new_client
        except SQLAlchemyError as e:
            self.db_session.rollback()
            print(f"Database error during client creation: {e}")
            raise HTTPException(status_code=500, detail="Database error during client creation.")
        except Exception as e:
            self.db_session.rollback()
            raise HTTPException(status_code=500, detail="An unexpected error occurred during client creation.")

    @log_action(
        action="COMPANY_CREATION", detail_template="New company created: {result.name}"
    )
    def create_client(self, client_data: ClientCreate):
        # license_data = client_data.pop("license", None)
        new_client = Client(**client_data.model_dump())
        self.db_session.add(new_client)
        self.db_session.flush()

        # Create client default folders based on specification requirements
        self.init_client_folder(new_client)
        self.init_client_folder_detail(new_client)

        # Setup default license
        # LicenseService.create_license(new_client, current_user, session) # type: ignore
        #
        # print("License data:", license_data)
        # if license_data:
        #     license_data['client_id'] = new_client.id
        #     LicenseService.create_license(license_data, current_user, session) # type: ignore

        return new_client

    @log_action(
        action="COMPANY_UPDATE", detail_template="Company updated: {result.name}"
    )
    def update_client(self, id: int, client_data: ClientUpdate) -> Client:
        client = self.db_session.get(Client, id)
        if not client:
            raise HTTPException(status_code=404, detail="Client not found") # TODO: Follow the architecture

        update_data = client_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(client, field, value)

        self.db_session.commit()
        self.db_session.refresh(client)
        return client
