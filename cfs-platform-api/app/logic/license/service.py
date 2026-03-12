
from sqlalchemy.orm import Session, joinedload
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException
from logic.license.models import License, LicenseDetail
from datetime import date, datetime, timedelta
from logic.logs.service import Service as LogService
from logic.file_manager.service import Service as FileManagerService
from logic.license.schemas import LicenseCreate, LicenseDetailCreate, LicenseDetailUpdate
from logic.client.models import Client
from logic.client.service import Service as ClientService

class Service:
    def __init__(self, user_session: dict | None, db_session: Session):
        self.user_session = user_session
        self.db_session = db_session

    def get_license(self, license_id: int):
        license = self.db_session.query(License).options(joinedload(License.details)).filter(License.id == license_id).first()
        return license

    def create_license_su(self, client: Client):
        license_data = LicenseCreate(
            client_id = client.id,
            date_start = datetime.today(),
            date_expiration = datetime.today() + timedelta(days= 365 * 99),
            is_active = True,
            duration = 12 * 99, # in months
            max_users = 1000
        )
        new_license = License(**license_data.model_dump())
        self.db_session.add(new_license)
        self.db_session.commit()
        self.db_session.refresh(new_license)

        # Create a license detail for the new license
        tokens = [
            "RECONCILIATION-SETTLEMENT-ISSUING-MASTERCARD",
            "RECONCILIATION-SETTLEMENT-ISSUING-VISA",
            "RECONCILIATION-SETTLEMENT-ISSUING-UPI",
            "RECONCILIATION-SETTLEMENT-ACQUIRING-MASTERCARD",
            "RECONCILIATION-SETTLEMENT-ACQUIRING-VISA",
            "RECONCILIATION-SETTLEMENT-ACQUIRING-UPI",

            "GOVERNANCE-ANNOUNCEMENT-MASTERCARD",
            "GOVERNANCE-ANNOUNCEMENT-VISA",
            "GOVERNANCE-ANNOUNCEMENT-UPI",
            "GOVERNANCE-VISA-BUSINESS-NEWS-MASTERCARD",
            "GOVERNANCE-VISA-BUSINESS-NEWS-VISA",
            "GOVERNANCE-VISA-BUSINESS-NEWS-UPI",

            "P-L-ISSUING-MASTERCARD",
            "P-L-ISSUING-VISA",
            "P-L-ISSUING-UPI",
            "P-L-ACQUIRING-MASTERCARD",
            "P-L-ACQUIRING-VISA",
            "P-L-ACQUIRING-UPI",

            "EXPENSE-MANAGEMENT-MASTERCARD-INVOICE-MASTERCARD",
            "EXPENSE-MANAGEMENT-MASTERCARD-INVOICE-VISA",
            "EXPENSE-MANAGEMENT-MASTERCARD-INVOICE-UPI",
            "EXPENSE-MANAGEMENT-VISA-BILLING-INVOICE-MASTERCARD",
            "EXPENSE-MANAGEMENT-VISA-BILLING-INVOICE-VISA",
            "EXPENSE-MANAGEMENT-VISA-BILLING-INVOICE-UPI",

            "DISPUTE-MANAGEMENT-CHARGEBACK-MASTERCARD",
            "DISPUTE-MANAGEMENT-CHARGEBACK-VISA",
            "DISPUTE-MANAGEMENT-CHARGEBACK-UPI",

            "REPORTING-COMPLIANCE-REPORTING-MASTERCARD",
            "REPORTING-COMPLIANCE-REPORTING-VISA",
            "REPORTING-COMPLIANCE-REPORTING-UPI",
        ]

        for token in tokens:
            license_detail_data = LicenseDetailCreate(
               license_id = new_license.id,
               license_token = token,
               license_token_value = True
            )
            new_license_detail = LicenseDetail(**license_detail_data.model_dump())
            self.db_session.add(new_license_detail)
        self.db_session.commit()
        #return new_license

    def create_license(self, client):
        license_data = LicenseCreate(
            client_id = client.id,
            date_start = datetime.today(),
            date_expiration = datetime.today() + timedelta(days= 31),
            is_active = True,
            duration = 1, # in months
            max_users = 0
        )
        new_license = License(**license_data.model_dump())
        self.db_session.add(new_license)
        self.db_session.commit()
        self.db_session.refresh(new_license)

        # Create a license detail for the new license
        tokens = [
            "RECONCILIATION-SETTLEMENT-ISSUING-MASTERCARD",
            "RECONCILIATION-SETTLEMENT-ISSUING-VISA",
            "RECONCILIATION-SETTLEMENT-ISSUING-UPI",
            "RECONCILIATION-SETTLEMENT-ACQUIRING-MASTERCARD",
            "RECONCILIATION-SETTLEMENT-ACQUIRING-VISA",
            "RECONCILIATION-SETTLEMENT-ACQUIRING-UPI",

            "GOVERNANCE-ANNOUNCEMENT-MASTERCARD",
            "GOVERNANCE-ANNOUNCEMENT-VISA",
            "GOVERNANCE-ANNOUNCEMENT-UPI",
            "GOVERNANCE-VISA-BUSINESS-NEWS-MASTERCARD",
            "GOVERNANCE-VISA-BUSINESS-NEWS-VISA",
            "GOVERNANCE-VISA-BUSINESS-NEWS-UPI",

            "P-L-ISSUING-MASTERCARD",
            "P-L-ISSUING-VISA",
            "P-L-ISSUING-UPI",
            "P-L-ACQUIRING-MASTERCARD",
            "P-L-ACQUIRING-VISA",
            "P-L-ACQUIRING-UPI",

            "EXPENSE-MANAGEMENT-MASTERCARD-INVOICE-MASTERCARD",
            "EXPENSE-MANAGEMENT-MASTERCARD-INVOICE-VISA",
            "EXPENSE-MANAGEMENT-MASTERCARD-INVOICE-UPI",
            "EXPENSE-MANAGEMENT-VISA-BILLING-INVOICE-MASTERCARD",
            "EXPENSE-MANAGEMENT-VISA-BILLING-INVOICE-VISA",
            "EXPENSE-MANAGEMENT-VISA-BILLING-INVOICE-UPI",

            "DISPUTE-MANAGEMENT-CHARGEBACK-MASTERCARD",
            "DISPUTE-MANAGEMENT-CHARGEBACK-VISA",
            "DISPUTE-MANAGEMENT-CHARGEBACK-UPI",

            "REPORTING-COMPLIANCE-REPORTING-MASTERCARD",
            "REPORTING-COMPLIANCE-REPORTING-VISA",
            "REPORTING-COMPLIANCE-REPORTING-UPI",
        ]

        for token in tokens:
            license_detail_data = LicenseDetailCreate(
               license_id = new_license.id,
               license_token = token,
               license_token_value = False
            )
            new_license_detail = LicenseDetail(**license_detail_data.model_dump())
            self.db_session.add(new_license_detail)
        self.db_session.commit()

    @staticmethod
    def create_license2(license_data:dict, current_user, session: Session):
        try:
            license_data['token'] = 'token'
            license_data['date_start'] = date.today()
            license_data['date_expiration'] = date.today()
            new_license = License(**license_data)
            session.add(new_license)
            session.commit()
            return new_license
        except SQLAlchemyError as e:
            session.rollback()
            print(f"Database error during license creation: {e}")
            raise HTTPException(status_code=500, detail="Database error during license creation.")
        except Exception as e:
            session.rollback()
            raise HTTPException(status_code=500, detail="An unexpected error occurred during licene creation.")

    def get_license_by_client(self, client_id: int) -> License:
        # TODO No license valid found
        return self.db_session.query(License).options(joinedload(License.details)).filter(License.client_id == client_id, License.is_active == True).first()

    def get_license_detail_by_license(self, license_id: int, license_token: str) -> LicenseDetail:
        return self.db_session.query(LicenseDetail).filter(LicenseDetail.license_id == license_id).first()

    def update_license_detail(self, client_id: int, license_detail_data: LicenseDetailUpdate):
       # Retrieve the license based on the client
       license = self.get_license_by_client(client_id)
       license_detail = self.get_license_detail_by_license(license.id, license_detail_data.license_token)
       license_detail.license_token_value = license_detail_data.license_token_value
       self.db_session.commit()
