from math import e
import os
from fastapi import HTTPException
from fastapi import APIRouter, Query, Depends
from sqlalchemy.orm import Session
from logic.user.service import Service
from app.util.database import get_db
from logic.email.service import send_email_ses
from logic.auth.dependencies import get_current_user
from logic.user.models import User
from logic.user.schemas import UserLogin, UserCreate, UserUpdate, SuperUserPasswd


router = APIRouter()

# Email detail setting
email_subject = "Confirmation email"
email_body_text = ""
email_body_html = """
<!doctype html>
<html>
    <head>
        <meta charset="UTF-8" />
        <title>Account Created</title>
        <style>
            body {
                margin: 0;
                padding: 0;
                font-family: Arial, sans-serif;
                background-color: #f4f4f4;
            }
            .email-container {
                max-width: 600px;
                margin: 40px auto;
                background-color: #ffffff;
                border-radius: 8px;
                overflow: hidden;
                box-shadow: 0 2px 5px rgba(0, 0, 0, 0.1);
            }
            .header {
                background-color: #004aad;
                color: white;
                padding: 30px 20px;
                text-align: center;
            }
            .logo {
                max-width: 100px;
                margin-bottom: 10px;
            }
            .content {
                padding: 30px 20px;
                color: #333333;
                line-height: 1.6;
            }
            .button {
                display: inline-block;
                background-color: #004aad;
                color: white;
                padding: 12px 24px;
                text-decoration: none;
                border-radius: 5px;
                margin-top: 20px;
            }
            .footer {
                text-align: center;
                padding: 20px;
                font-size: 13px;
                color: #777;
                background-color: #f9f9f9;
            }
        </style>
    </head>
    <body>
        <div class="email-container">
            <div class="header">
                <img
                    src="data:image/png;base64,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"
                    alt="Logo"
                    class="logo"
                />
                <h1>Welcome to CFS Platform!</h1>
            </div>
            <div class="content">
                <p>Hi,</p>
                <p>
                    Your account has been successfully created. We're excited to
                    have you on board!
                </p>
                <p>
                    Please confirm your account and set your password by
                    clicking the following button.
                </p>
                <a href="{{WEB_APP_URL}}/passwd?token={{TOKEN}}" class="button"
                    >Confirm my account</a
                >
            </div>
            <div class="footer">
                &copy; 2025 CFS Africa. All rights reserved.<br />
            </div>
        </div>
    </body>
</html>

"""


@router.get("/")
async def get_users(user_session: dict = Depends(get_current_user), db_session: Session = Depends(get_db)):
    service = Service(user_session = user_session, db_session = db_session)
    return service.get_users()

@router.get("/{user_id}")
async def get_user(user_id: int, user_session: dict = Depends(get_current_user), db_session: Session = Depends(get_db)):
    return Service.get_user(user_id, db_session)

@router.post("/")
async def create_user(user_data: UserCreate, user_session: dict = Depends(get_current_user), db_session: Session = Depends(get_db)):
    service = Service(user_session = user_session, db_session = db_session)
    new_user = service.create_user(user_data)
    # Send confirmation email
    web_app_url = os.getenv('WEB_APP_URL')
    body = email_body_html.replace("{{WEB_APP_URL}}", web_app_url).replace("{{TOKEN}}", new_user.passwd_new_token) # type: ignore
    email_response = send_email_ses(user_data.email, email_subject, email_body_text, body)

    status_code = email_response.get("ResponseMetadata", {}).get("HTTPStatusCode", 0)
    if status_code != 200:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to send email. SES responded with status code {status_code}"
        )
    return new_user

@router.put("/{id}")
async def update_user(id: int, user_data: UserUpdate, user_session: dict = Depends(get_current_user), db_session: Session = Depends(get_db)):
    service = Service(user_session = user_session, db_session = db_session)
    client = service.update_user(id, user_data)
    return client

@router.post("/signin")
async def check_login(login_data: UserLogin, db_session: Session = Depends(get_db)):
    service = Service(user_session = None, db_session = db_session)
    result = service.check_login(login_data)
    return result


@router.post("/passwd")
async def set_password(passwd_data:dict, token: str = Query(...), db_session: Session = Depends(get_db)):
    passwd = passwd_data['passwd']
    user = Service.set_passwd(passwd, token, db_session)
    return user

@router.post("/passwdsu")
async def set_password_su(login_data: SuperUserPasswd, db_session: Session = Depends(get_db)):
    service = Service(user_session = None, db_session = db_session)
    user = service.set_passwd_su(login_data.passwd)
    return user

@router.post("/sendmail")
async def send_email(email_data: dict):
    email_status = send_email_ses(email_data['to'], email_data['subject'], email_data['body_text'], email_data['body_html'])
    return email_status

#@router.get("/")
#async def get_users(
#    page: int = Query(1, ge=1),
#    limit: int = Query(10, ge=1, le=100),
#    sort: str = Query("id"),
#    order: str = Query("asc"),
#    auth: Auth = Depends(get_auth)
#):
#    return await user_service.get_users(page, limit, sort, order)
#
