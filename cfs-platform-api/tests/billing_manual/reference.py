import os
import json
import tests.test_config

from reference import Reference

path = "references/references.json"

def test_get_references():
    with open(path) as f:
        expected = json.load(f)

    ref = Reference()
    result = ref.get_references()

    assert result == list(expected.keys())

def test_search_reference():   
    ref = Reference()
    result = ref.search_reference('SO')

    assert result == 'Acquirer Money Transfer'
