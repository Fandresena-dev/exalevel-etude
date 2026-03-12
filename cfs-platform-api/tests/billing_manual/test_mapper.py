import tests.test_config
from data_mapper import DataMapper

def map_fee_category_info():
    blocs = {
            "21L7SNA": [
        "21L7SNA Priority Pass Associate Non-Premium Admin Fees 1L",
        "This event bills bi-annual admin fees for Priority Pass Non-Premium programs.",
        "The following rates apply:",
        "Issuer Rate",
        "Paraguay USD 250.00"
    ]
    }

    expected_rows = [
        {
            "Type": "Issuer",
            "Category": None,
            "Fee Type": None,
            "Billing frequency": "Bi-annual",
            "Product": None,
            "Product sub-type": None,
            "Product Type": None,
            "Region": None,
            "Geography": None
        }
    ]
    
    data_mapper = DataMapper("references/category.json")

    for i, (code, bloc_lines) in enumerate(blocs.items()):
        actual_row = data_mapper.map_bloc_to_row(code, bloc_lines)
        expected_row = expected_rows[i]

        assert actual_row == expected_row, f"Erreur pour le code {code}:\nAttendu: {expected_row}\nObtenu: {actual_row}"


    