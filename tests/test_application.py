
import sys
from pathlib import Path

import pandas as pd
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from data_loader import load_data


def test_valid_csv(tmp_path):
    data = {
        "incident_id": [1],
        "date": ["2026-01-01"],
        "time": ["10:30"],
        "crime_type": ["Theft"],
        "location": ["Market"],
        "district": ["Shillong"],
        "severity": ["Medium"],
        "status": ["Reported"]
    }

    df = pd.DataFrame(data)
    file_path = tmp_path / "valid.csv"
    df.to_csv(file_path, index=False)

    result = load_data(str(file_path))

    assert len(result) == 1
    assert "crime_type" in result.columns


def test_missing_file():
    with pytest.raises(FileNotFoundError):
        load_data("missing_file.csv")


def test_invalid_format():
    with pytest.raises(ValueError):
        load_data("incorrect_file.txt")


def test_missing_columns(tmp_path):
    df = pd.DataFrame({
        "incident_id": [1],
        "crime_type": ["Theft"]
    })

    file_path = tmp_path / "incomplete.csv"
    df.to_csv(file_path, index=False)

    with pytest.raises(ValueError):
        load_data(str(file_path))
