import json, tempfile
from fastapi import APIRouter, Query, Depends, HTTPException, UploadFile, File, Form
from fastapi.responses import JSONResponse, StreamingResponse
from sqlalchemy.orm import Session
from app.logic.billing_manual.schemas import UpdateSingleEventDetailRequest
from app.util.database import get_db
from app.util.country_catalog import CountryCatalog
from logic.auth.dependencies import get_current_user
from typing import Optional
from pathlib import Path
import app.logic.billing_manual.filters as filters
import app.logic.billing_manual.services as services
import app.logic.billing_manual.utils as utils
import app.logic.billing_manual.utils_visa as utils_visa
import logging
import os

router = APIRouter()
country = CountryCatalog.default()

logging.basicConfig(filename='app.log', level=logging.INFO)

@router.post("/mastercard/extract")
async def extractMastercard(data: dict,
                    current_user: dict = Depends(get_current_user),
                    db: Session = Depends(get_db)):
    try:
        keyS3 = data['keyS3']
        country_code = data['countryCode']
        country_name = services.get_country_name(country_code)
        user = f"{current_user.get('firstname', '')} {current_user.get('lastname', '')}".strip()
        structured_billing_manual = utils.get_billing_manual_info(keyS3,country_name)

        # logging.info(f"Structured billing manual before normalization: {structured_billing_manual}")
        
        normalized_structured_billing_manual = utils.normalize_keys(structured_billing_manual)

        # logging.info(f"Normalized structured billing manual: {normalized_structured_billing_manual}")

        services.insert_billing_manual(db, normalized_structured_billing_manual, keyS3, user)
        return {"message": "Extraction and insertion completed successfully"}

    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})
    
@router.post("/visa/extract")
async def extractVisa(
    data: dict,
    current_user: dict = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    # try:
    keyS3 = data["keyS3"]
    country_code = data["countryCode"]
    country_name = services.get_country_name(country_code)
    user = f"{current_user.get('firstname', '')} {current_user.get('lastname', '')}".strip()

    # 1) Download Excel file from S3 to a temp local path
    local_path = utils_visa.download_from_s3_to_temp(keyS3)

    try:
        # 2) Parse VISA Excel to same structure as PDF parser returns
        structured_billing_manual = utils_visa.parse_billing_manual_excel(
            file_path=local_path,
            country_name=country_name,
            scheme="Visa",
        )

        # 3) Normalize keys (same as your PDF flow)
        normalized_structured_billing_manual = utils_visa.normalize(structured_billing_manual)
        logging.info(f"Normalized structured billing manual: {normalized_structured_billing_manual}")

        # 4) Insert into DB (same as your PDF flow)
        services.insert_billing_manual(db, normalized_structured_billing_manual, keyS3, user)

        return {"message": "Visa Excel extraction and insertion completed successfully"}

    finally:
        # Cleanup temp file
        if local_path and os.path.exists(local_path):
            os.remove(local_path)

    # except Exception as e:
    #    return JSONResponse(status_code=500, content={"error": str(e)})

@router.post("/complete_event_id")
async def complete_event_id(current_user: dict = Depends(get_current_user),
                    db: Session = Depends(get_db)):
    try:
        utils.complete_globally_no_priority(db)
        return {"message": "Event completed successfully"}

    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})


@router.get("/filter")
def filter(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
    manual_id: Optional[str] = None,
    event_id: Optional[str] = None,
    scheme: Optional[str] = None,
    country_code: Optional[str] = None,
    product: Optional[str] = None,
    product_type: Optional[str] = None,
    type: Optional[str] = None,
    fee_type: Optional[str] = None,
    factor: Optional[str] = None,
    frequency: Optional[str] = None,
    region: Optional[str] = None,
    geography: Optional[str] = None,
    status: str = Query("all", regex="^(all|incomplete|completed)$"),
    page: int = 1,
    page_size: int = 20,
):
    try:

        filtered_data = filters.get_filtered_billing_data(
            db,
            manual_id=manual_id,
            event_id=event_id,
            scheme=scheme,
            country_code=country_code,
            product=product,
            product_type=product_type,
            type=type,
            fee_type=fee_type,
            factor=factor,
            frequency=frequency,
            region=region,
            geography=geography,
            status=status,
            page=page,
            page_size=page_size
        )

        return utils.normalize_keys(filtered_data)

    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

@router.get("/missing-fields")
def missing_fields(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user),
    country_code: Optional[str] = Query(None)
):
    try:
        missing_counts, rows_with_missing = filters.missing_summary(db)

        if country_code:
            df_filtered = filters.filter_missing_by_country(rows_with_missing, country_code)
            return {
                "country_code": country_code,
                "count": len(df_filtered),
                "event_ids": df_filtered["event_id"].to_list(),
                "rows_with_missing": df_filtered.to_dicts()
            }

        return {
            "missing_counts": missing_counts,
            "rows_with_missing": rows_with_missing
        }

    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

@router.put("/{manual_id}")
def update_info(
    manual_id: int,
    req: UpdateSingleEventDetailRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    try:
        return services.update_event_detail(manual_id, req.updates, req.modified_by, db)

    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

@router.get("/fees/categorized")
def get_categorized_fees(
    db: Session = Depends(get_db), 
    current_user: dict = Depends(get_current_user)
    ):
    try:
        return services.get_categorized_fee(db)

    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

@router.get("/categories")
def get_categories(
    current_user: dict = Depends(get_current_user)
    ):
    try:
        json_path = Path("data/category.json")
        if not json_path.exists():
            raise HTTPException(status_code=404, detail="Metadata file not found")

        with open(json_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        return utils.normalize_keys(data)

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur lecture catégories : {str(e)}")

@router.get("/countries")
def get_countries(
    current_user: dict = Depends(get_current_user)
    ):
    try:
        countries = country.to_simple_list()
        return countries
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur récupération pays : {str(e)}")

@router.get("/existing-countries")
def get_existing_country(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
    ):
    try:
        return services.get_distinct_existing_country(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur récupération pays existants : {str(e)}")

@router.get("/count-event-id")
def get_total_manuals_count(
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
    ):
    try:
        count = services.get_number_event_id(db)
        return {"total": count}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erreur comptage event_id : {str(e)}")

@router.get("/event-counts")
def event_counts_by_country(
    country_code: str = Query(...), 
    scheme: str = Query(...),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
    ):
    try:
        missing_counts, rows_with_missing = filters.missing_summary(scheme, db)
        return {
            "country": country_code,
            "nb_pending": services.get_nb_pending_event_id(rows_with_missing, country_code),
            "nb_completed": services.get_nb_completed_event_id(db, rows_with_missing, country_code, scheme),
        }
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

@router.post("/billing-manual/bulk-update")
async def bulk_update_billing_manual(
    modified_by: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    try:
        # Stocke temporairement le fichier uploadé
        with tempfile.NamedTemporaryFile(delete=False, suffix=".csv") as tmp:
            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name

        # Applique la logique de mise à jour
        result = services.apply_csv_updates(
            file_path=tmp_path,
            modified_by=modified_by,
            db=db
        )

        return result

    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

@router.get("/export-incomplete")
def export_missing_billing_manual(
    country: str = Query(...),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    try:
        _, rows_with_missing = filters.missing_summary(db)

        filename, output = services.generate_missing_billing_csv(
            country=country,
            db=db,
            rows_with_missing=rows_with_missing
        )

        if not filename:
            return {"message": f"Aucune donnée avec champs manquants pour le pays {country}"}

        return StreamingResponse(
            output,
            media_type="text/csv",
            headers={"Content-Disposition": f"attachment; filename={filename}"}
        )

    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

@router.get("/export-complete")
def export_complete_billing_manual(
    country: str = Query(...),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    try:
        _, rows_with_complete = filters.complete_summary(db)

        filename, output = services.generate_complete_billing_csv(
            country=country,
            db=db,
            rows_with_complete=rows_with_complete
        )

        if not filename:
            return {"message": f"Aucune donnée complète pour le pays {country}"}

        return StreamingResponse(
            output,
            media_type="text/csv",
            headers={"Content-Disposition": f"attachment; filename={filename}"}
        )

    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

@router.get("/export-both")
def export_both_billing_manual(
    country: str = Query(...),
    scheme: str = Query(...),
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    try:
        filename, output = services.generate_both_billing_csv_via_country(
            country=country,
            scheme=scheme,
            db=db
        )

        if not filename:
            return {"message": f"Aucune donnée pour le pays {country}"}

        return StreamingResponse(
            output,
            media_type="text/csv",
            headers={"Content-Disposition": f"attachment; filename={filename}"}
        )

    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})
