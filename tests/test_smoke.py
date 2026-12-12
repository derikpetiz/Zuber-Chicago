"""Smoke tests: the source CSVs are external (see README), so validate the
committed notebook and project files instead of inventing data."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "Zuber Chicago.ipynb"
EXPECTED_DATASETS = [
    "project_sql_result_01.csv",
    "project_sql_result_04.csv",
    "project_sql_result_07.csv",
]


def test_notebook_is_valid_json_with_cells():
    notebook = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
    assert notebook["cells"]
    assert notebook["metadata"]["kernelspec"]["language"] == "python"


def test_notebook_references_documented_external_datasets():
    source = NOTEBOOK.read_text(encoding="utf-8")
    for filename in EXPECTED_DATASETS:
        assert filename in source


def test_project_files_exist():
    assert (ROOT / "README.md").is_file()
    assert (ROOT / "requirements.txt").is_file()
    assert (ROOT / "LICENSE").is_file()
