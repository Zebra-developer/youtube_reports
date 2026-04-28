import pytest
from app.csv_reader import read_csv_files


def test_file_not_found():
    with pytest.raises(FileNotFoundError):
        read_csv_files(["missing.csv"])