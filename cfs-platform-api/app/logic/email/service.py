import boto3
from botocore.client import Config
import os
from dotenv import load_dotenv

load_dotenv()
ses_client = boto3.client(
    "ses",
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
    region_name=os.getenv("AWS_REGION"),
    config=Config(signature_version="s3v4")
)

def send_email_ses(to_address: str, subject: str, body_text: str, body_html: str = ""):
    response = ses_client.send_email(
        Source = "aws@exalevel.com",
        Destination={
            'ToAddresses': [to_address],
        },
        Message={
            'Subject': {'Data': subject},
            'Body': {
                'Text': {'Data': body_text},
                'Html': {'Data': body_html} if body_html else {'Data': body_text}
            }
        }
    )
    return response
