import tests.test_config
import pytest
from data_extract import BillingManual
from service_code.reference import Reference

@pytest.fixture
def fake_pdf_file(tmp_path): 
    fake_path = tmp_path / "fake_manual.pdf"
    fake_path.write_bytes(b"%PDF-1.4\n%Fake PDF content\n%%EOF")
    return fake_path

@pytest.fixture
def fake_reference(tmp_path):
    ref_path = tmp_path / "references.json"
    ref_path.write_text('{"references": "Frais de traitement"}')
    return Reference(str(ref_path))
"""
def test_extract_billing_manual_block(fake_pdf_file, fake_reference):
    manual = BillingManual()
    result = manual.extract_billing_manual_block(str(fake_pdf_file), reference=fake_reference)

    assert isinstance(result, dict)
"""