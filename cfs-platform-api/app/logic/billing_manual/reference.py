import json
import polars as pl

_reference_path = "data/references.json"

def save_references(file_output_path, file_path=_reference_path):
    df = pl.read_excel(file_path, sheet_name="Reference")
    df = pl.concat([
        df.select(['ID', 'Name']),
        df.select(['ID_1', 'Name_1']).rename({'ID_1': 'ID', 'Name_1': 'Name'}),
        df.select(['ID_2', 'Name_2']).rename({'ID_2': 'ID', 'Name_2': 'Name'}),
        df.select(['ID_3', 'Name_3']).rename({'ID_3': 'ID', 'Name_3': 'Name'}),
    ])
    
    reference_list = {}

    df_cleaned = df.drop_nulls(['ID', 'Name'])

    reference_list = dict(zip(df_cleaned["ID"].to_list(), df_cleaned["Name"].to_list()))

    with open(file_output_path, "w", encoding="utf8") as f:
        json.dump(reference_list, f, indent=2, ensure_ascii=False)

def get_references(file_path=_reference_path):
    with open(file_path, "r", encoding="utf8") as f:
        data = json.load(f)
        references = list(data.keys())
    return references

def search_reference(reference_id, file_path=_reference_path):
    with open(file_path, "r", encoding="utf8") as f:
        references = json.load(f)
        
    return references.get(reference_id)
