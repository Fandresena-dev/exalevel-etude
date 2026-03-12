import traceback

import boto3, requests, pandas as pd
import polars as pl
from io import BytesIO
from sqlalchemy.orm import Session
from sqlalchemy import Numeric, Integer, Float  
from app.logic.billing_invoice.models import BillingInvoiceLine, FileMetadata
from datetime import datetime

def get_numeric_fields(model) -> list[str]:
    """Retourne la liste des colonnes numériques d’un modèle SQLAlchemy."""
    numeric_fields = []
    for column in model.__table__.columns:
        if isinstance(column.type, (Numeric, Integer, Float)):
            numeric_fields.append(column.name.upper())  # Excel = uppercase
    return numeric_fields


def clean_row(row: dict, numeric_fields: list[str]) -> dict:
    cleaned = {}
    for k, v in row.items():
        # Normaliser le nom de colonne (maj → snake_case simplifié)
        key_norm = k.strip().lower().replace(" ", "_")
        
        # Si c’est une colonne numérique
        if key_norm.upper() in [f.upper() for f in numeric_fields]:
            if v is None or (isinstance(v, str) and v.strip() == ""):
                cleaned[k] = None
            else:
                try:
                    cleaned[k] = float(v)  # conversion auto
                except Exception:
                    cleaned[k] = v
        else:
            # Champ texte
            if isinstance(v, str) and v.strip() == "":
                cleaned[k] = None
            else:
                cleaned[k] = v
    return cleaned


def ingest_invoice_file(
    aws_access_key: str,
    aws_secret_key: str,
    bucket: str,
    key: str,
    db: Session,
    country: str,
    region_name: str = "us-east-1",
    company: str = "s3",
    filename:str = None
):
    # Générer une URL signée
    s3 = boto3.client(
        "s3",
        aws_access_key_id=aws_access_key,
        aws_secret_access_key=aws_secret_key,
        region_name=region_name
    )
    signed_url = s3.generate_presigned_url(
        "get_object",
        Params={"Bucket": bucket, "Key": key},
        ExpiresIn=3600
    )

    # Évite de retraiter un fichier déjà ingéré
    if db.query(FileMetadata).filter(FileMetadata.path == key).first():
        print(f"File already processed: {key}")
        return

    # Télécharger le fichier
    response = requests.get(signed_url)
    if response.status_code != 200:
        raise Exception(f"Erreur de téléchargement : {response.status_code}")

    file_bytes = BytesIO(response.content)

    # Lire le fichier Excel (ou CSV si besoin)
    if key.endswith(".csv"):
        df = pl.read_csv(file_bytes)
    elif key.endswith(".xlsx"):
        df = pl.read_excel(file_bytes)
    elif key.endswith(".xls"):
        try:
            df = pl.from_pandas(pd.read_excel(file_bytes))  # fallback car polars ne supporte pas .xls
        except Exception as e:
            print("pl.read_excel failed:", repr(e))
            traceback.print_exc()
            raise
    else:
        raise ValueError("Unsupported file format. Only .csv, .xlsx, or .xls supported.")

    # Création de FileMetadata
    file_meta = FileMetadata(
        filename=filename,
        path=key,
        source=company,
        uploaded_at=datetime.utcnow(),
        processed="yes"
    )
    db.add(file_meta)
    db.flush()
    # Détecte automatiquement les colonnes numériques du modèle
    numeric_fields = get_numeric_fields(BillingInvoiceLine)
    for row in df.iter_rows(named=True):
        row = clean_row(row, numeric_fields)

        invoice = BillingInvoiceLine(
            document_type=row.get("DOCUMENT TYPE"),
            invoice_number=row.get("INVOICE NUMBER"),
            currency=row.get("CURRENCY"),
            billing_cycle_date=row.get("BILLING CYCLE DATE"),
            invoice_ica=row.get("INVOICE ICA"),
            activity_ica=row.get("ACTIVITY ICA"),
            billable_ica=row.get("BILLABLE ICA"),
            collection_method=row.get("COLLECTION METHOD"),
            service_code=row.get("SERVICE CODE"),
            service_code_desc=row.get("SERVICE CODE DESCRIPTION"),
            period_start=row.get("PERIOD START DATE"),
            period_end=row.get("PERIOD END DATE"),
            original_invoice_number=row.get("ORIGINAL INVOICE NUMBER"),
            event_id=row.get("EVENT ID"),
            event_description=row.get("EVENT DESCRIPTION"),
            affiliate=row.get("AFFILIATE"),
            uom=row.get("UOM"),
            quantity_amount=row.get("QUANTITY AMOUNT"),
            rate=row.get("RATE"),
            charge=row.get("CHARGE"),
            tax_charge=row.get("TAX CHARGE"),
            total_charge=row.get("TOTAL CHARGE"),
            vat_charge=row.get("VAT CHARGE"),
            vat_currency=row.get("VAT CURRENCY"),
            vat_code=row.get("VAT CODE"),
            vat_rate=row.get("VAT RATE"),
            sbf_text=row.get("SBF EXPLANATORY TEXT"),
            country=country,
            file_metadata_id=file_meta.id
        )
        db.add(invoice)

    db.commit()
    print(f"Ingestion completed for file: {key}")
