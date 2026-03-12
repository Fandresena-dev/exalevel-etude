import re
import pdfplumber
import boto3
import requests
from io import BytesIO
from typing import Dict
import app.logic.billing_manual.reference as reference
from app.util.country_catalog import CountryCatalog
import logging

country = CountryCatalog.default()
logging.basicConfig(filename='app.log', level=logging.INFO)


def extract_scheme_country(
    aws_access_key: str,
    aws_secret_key: str,
    bucket: str,
    key: str,
    country_name:str,
    region_name: str = "us-east-1"
) -> dict:
    __country_list = country.country_names_lower()
    __scheme_list = ["mastercard", "visa", "upi"]
    data = {}
    country_name = country_name.lower()
    
    print(country_name)
    # Création du client S3
    s3 = boto3.client(
        "s3",
        aws_access_key_id=aws_access_key,
        aws_secret_access_key=aws_secret_key,
        region_name=region_name
    )

    # Générer une URL signée pour accéder au fichier
    signed_url = s3.generate_presigned_url(
        "get_object",
        Params={"Bucket": bucket, "Key": key},
        ExpiresIn=3600
    )

    # Télécharger le fichier PDF via l'URL signée
    response = requests.get(signed_url)
    if response.status_code != 200:
        raise Exception(f"Erreur lors du téléchargement du fichier PDF : {response.status_code}")

    # Lecture du PDF en mémoire
    pdf_bytes = BytesIO(response.content)
    with pdfplumber.open(pdf_bytes) as pdf:
        first_page = pdf.pages[0]
        words = first_page.extract_words()
        for word in words:
            clean_word = word['text'].strip().lower()
            if clean_word in __scheme_list:
                data['Scheme'] = clean_word.capitalize()
            elif country_name in __country_list:
                data['Country'] = country_name
    return data

def extract_billing_manual_block(
    aws_access_key: str,
    aws_secret_key: str,
    bucket: str,
    key: str,
    region_name: str = "us-east-1"
) -> Dict[str, list]:
    references = reference.get_references()
    prefixes = [f"2{c}" for c in references] + [f"T{c}" for c in references]
    prefix_regex = "|".join(prefixes)

    # Nouveau pattern : code + description + suffixe 2 lettres
    pattern_code_title = re.compile(
        rf"^\s*((({prefix_regex})[A-Za-z0-9]{{1,10}}))\s+.+?\s+([A-Z0-9]{{2}})$"
    )

    # Pagination à ignorer
    pattern_pagination = re.compile(r"^\s*\d+\s*of\s*\d+\s*$", re.IGNORECASE)

    blocs_par_code = {}
    current_code = None
    current_block = []

    # --- Génération de l'URL signée depuis S3 ---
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

    # --- Télécharger et lire le PDF ---
    response = requests.get(signed_url)
    if response.status_code != 200:
        raise Exception(f"Erreur lors du téléchargement du fichier PDF : {response.status_code}")

    pdf_bytes = BytesIO(response.content)

    with pdfplumber.open(pdf_bytes) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if not text:
                continue

            lines = [line.strip() for line in text.split("\n") if line.strip()]
            if len(lines) == 1 and pattern_pagination.match(lines[0]):
                break

            clean_lines = [line for line in lines if not pattern_pagination.match(line)]

            for line in clean_lines:
                match = pattern_code_title.match(line)

                if match:
                    new_code = match.group(1)

                    # Si le code change, on sauvegarde l'ancien bloc
                    if current_code and current_code != new_code:
                        blocs_par_code[current_code] = current_block
                        current_block = []

                    # Démarrer ou continuer le bloc
                    current_code = new_code
                    current_block.append(line)

                else:
                    if current_block:
                        current_block.append(line)

    # Sauvegarder le dernier bloc
    if current_code and current_block:
        blocs_par_code[current_code] = current_block

    return blocs_par_code

def extract_event_header(bloc: list[str]) -> dict:
    event = {}

    if not bloc:
        return {
            "Event ID": "",
            "Event name": "",
            "Service code": ""
        }

    header = bloc[0]

    parts = header.strip().split()

    if len(parts) >= 2:
        event["Event ID"] = parts[0]
        event["Service code"] = reference.search_reference(parts[-1])
        event["Event name"] = " ".join(parts[1:-1])
    else:
        event["Event ID"] = header.strip()
        event["Event name"] = ""
        event["Service code"] = ""

    if len(bloc) > 1:
        next_line = bloc[1]
        if not next_line.startswith("This event"):
            event["Event name"] += " " + next_line.strip()

    return event

def extract_type_from_rates(rate_section: dict, country_detected: str) -> dict:
    rates = rate_section.get("Rates", [])

    if not rates:
        return {"Type": None}

    types_detected = set()

    for rate in rates:
        issuer = rate.get("issuer", "").lower()
        acquirer = rate.get("acquirer", "").lower()
        country = country_detected.lower()

        if issuer == country:
            types_detected.add("Issuer")
        if acquirer == country:
            types_detected.add("Acquirer")

    if "Issuer" in types_detected and "Acquirer" in types_detected:
        return {"Type": "Both"}
    elif "Issuer" in types_detected:
        return {"Type": "Issuer"}
    elif "Acquirer" in types_detected:
        return {"Type": "Acquirer"}
    else:
        return {"Type": None}

def extract_rate_section(bloc: list[str], country_detected: str) -> dict:
    rates = []
    tiers = []
    headers = []
    current_mode = None

    for i, line in enumerate(bloc):
        stripped = line.strip()

        if "The rate billed for this event is variable" in stripped:
            rates.append({
                "rate": "variable"
            })
            continue
            
        if "Rate Sub Type Definition Rate" in stripped:
            current_mode = "subtype_rates"
            subtype_descriptions = []
            continue

        if current_mode == "subtype_rates":
            # Si la ligne ressemble à "USD 0.0012"
            match = re.match(r"(USD|EUR|GBP)\s+([\d.,]+)", stripped)
            if match and subtype_descriptions:
                currency = match.group(1)
                rate = float(match.group(2).replace(",", ""))
                description = subtype_descriptions.pop(0)  # On prend la première description

                rates.append({
                    "rate_subtype": description,
                    "rate": rate,
                    "currency": currency
                })
                continue

            # Sinon on suppose que c’est une ligne de description
            elif stripped:
                subtype_descriptions.append(stripped)
                continue

        if "The following rates apply:" in stripped:
            current_mode = "rate_table"
            headers = []
            continue

        elif re.search(r"tier\s+tier\s+ending\s+value\s+rate", stripped.lower()):
            current_mode = "tiers"
            headers = ["tier", "ending_value", "currency", "rate"]
            continue

        if current_mode == "rate_table":
            # Capture des headers une seule fois
            if not headers and "rate" in stripped.lower():
                headers = [h.lower() for h in stripped.split() if h.lower() != "rate"]
                continue

            # Extraction USD + montant à la fin
            match = re.search(r"(USD|EUR|GBP)\s+([\d.,]+)[\.\s]*$", stripped)
            if not match:
                continue

            currency = match.group(1)
            rate_str = match.group(2).replace(",", "").rstrip(".")
            try:
                rate_val = float(rate_str)
            except ValueError:
                continue

            before = stripped[:match.start()].strip()

            # if country_detected not in before:
            #    continue  # le pays n'est pas dans cette ligne
            # Séparation autour du pays
            parts = before.split(country_detected)
            left = parts[0].strip()
            right = parts[1].strip() if len(parts) > 1 else ""

            # Position du pays dans la ligne → on déduit le rôle via headers
            country_index = 0 if not left else 1

            record = {}
            for idx, header in enumerate(headers):
                if idx == country_index:
                    record[header] = country_detected
                else:
                    value = left if idx < country_index else right
                    record[header] = value.strip()

            record["rate"] = rate_val
            record["currency"] = currency
            rates.append(record)

        elif current_mode == "tiers":
            match = re.match(r"(\d+)\s+([>a-zA-Z,\d \-]+?)\s+(USD|EUR|GBP)\s+([\d.,]+)", stripped)
            if match:
                tiers.append({
                    "tier": int(match.group(1)),
                    "ending_value": match.group(2).strip(),
                    "currency": match.group(3),
                    "rate": float(match.group(4).replace(",", ""))
                })

    return {
        "Tiers": tiers if tiers else None,
        "Rates": rates if rates else None
    }
