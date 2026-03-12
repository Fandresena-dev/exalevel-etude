import pytest
import pandas as pd
import tests.test_config
from loader import DataLoader

@pytest.fixture
def fake_excel_file(tmp_path):
    df = pd.DataFrame({
        'client' : ['Alice', 'Bob'],
        'montant': [100, 200]
    })
    file_path = tmp_path/"test.xsls"
    df.to_excel(file_path, index=False)
    return file_path

def test_load_billing_info(fake_excel_file):
    loader = DataLoader(fake_excel_file)
    result = loader.load_billing_information()

    assert isinstance(result, pd.DataFrame)