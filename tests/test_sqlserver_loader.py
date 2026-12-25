from datetime import date
from pathlib import Path

from src.sqlserver_loader import parse_date, read_csv


def test_parse_date_accepts_iso_date():
    assert parse_date("1985-12-31") == date(1985, 12, 31)


def test_parse_date_returns_none_for_blank_or_invalid():
    assert parse_date("") is None
    assert parse_date("not-a-date") is None


def test_read_csv_reads_utf8_csv(tmp_path: Path):
    path = tmp_path / "records.csv"
    path.write_text("source_system,source_customer_id\nCORE,C1001\n", encoding="utf-8")
    assert read_csv(path) == [{"source_system": "CORE", "source_customer_id": "C1001"}]
