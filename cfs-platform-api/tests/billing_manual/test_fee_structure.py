import tests.test_config

from fee_structure import FeeStructure

def test_extract_fee_structure_from_bloc():
    extractor = FeeStructure("references/category.json")

    bloc = {
        "2AE39CHPFEE": """
        This event bills principals or associates a chip migration levy at 0.5 basis points (0.005
        percent) based on information submitted in the Quarterly Mastercard Report (QMR)
        questionnaire for issuing gross dollar volume (GDV) and gross acquiring volume (GAV).
        The chip migration levy is billed quarterly.
        """
    }

    result = extractor.extract_fee_structure(bloc)
    expected_rows = {'billing_frequency': 'Quarterly', 'fee_structure': 'Fixed'}

    assert result ==expected_rows