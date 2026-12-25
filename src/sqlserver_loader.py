"""Load a completed Python MDM run into the SQL Server reference schema.

Install the optional dependency with:
    python -m pip install -r requirements-sqlserver.txt

Run the Python mastering workflow first, then:
    python -m src.sqlserver_loader --input sample-data/customer_source.csv --output output/mdm_run --server localhost --database BankingMDM --replace-demo-data

The replacement flag is intentionally explicit and is only for this isolated demo database.
Never use it against shared or production data.
"""
from __future__ import annotations

import argparse
import csv
import os
from datetime import date
from pathlib import Path
from typing import Any

def read_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        raise FileNotFoundError(f"Required workflow output not found: {path}")
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))

def parse_date(value: str | None) -> date | None:
    if not value:
        return None
    try:
        return date.fromisoformat(value[:10])
    except ValueError:
        return None

def connect(server: str, database: str, driver: str, trusted: bool, username: str | None, password: str | None):
    try:
        import pyodbc
    except ImportError as exc:
        raise RuntimeError("pyodbc is not installed. Run: python -m pip install -r requirements-sqlserver.txt") from exc
    parts = [f"DRIVER={{{driver}}}", f"SERVER={server}", f"DATABASE={database}", "Encrypt=yes", "TrustServerCertificate=yes"]
    if trusted:
        parts.append("Trusted_Connection=yes")
    else:
        if not username or password is None:
            raise ValueError("SQL authentication requires both --username and SQLSERVER_PASSWORD.")
        parts.extend([f"UID={username}", f"PWD={password}"])
    return pyodbc.connect(";".join(parts), autocommit=False)

def load(conn: Any, source_rows: list[dict[str, str]], output_dir: Path, replace_demo_data: bool) -> dict[str, int]:
    standardized = read_csv(output_dir / "customer_standardized.csv")
    rejects = read_csv(output_dir / "customer_rejects.csv")
    golden = read_csv(output_dir / "golden_customer.csv")
    xrefs = read_csv(output_dir / "customer_xref.csv")

    cursor = conn.cursor()
    if replace_demo_data:
        # Delete in FK-safe order. This is destructive by design and requires an explicit flag.
        cursor.execute("DELETE FROM mdm.customer_xref")
        cursor.execute("DELETE FROM mdm.data_quality_reject")
        cursor.execute("DELETE FROM mdm.golden_customer")
        cursor.execute("DELETE FROM mdm.customer_source")

    for row in standardized:
        cursor.execute("""
            IF NOT EXISTS (
                SELECT 1 FROM mdm.customer_source
                WHERE source_system=? AND source_customer_id=?
            )
            INSERT INTO mdm.customer_source
                (source_system, source_customer_id, full_name, email, phone, date_of_birth, city, state_code)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, row.get("source_system", ""), row.get("source_customer_id", ""),
             row.get("source_system", ""), row.get("source_customer_id", ""),
             row.get("full_name", ""), row.get("email") or None, row.get("phone") or None,
             parse_date(row.get("date_of_birth")), row.get("city") or None,
             row.get("state_code") or row.get("state") or None)

    id_map: dict[str, int] = {}
    for row in golden:
        cursor.execute("""
            INSERT INTO mdm.golden_customer
                (full_name, email, phone, date_of_birth, city, state_code, record_status)
            OUTPUT INSERTED.golden_customer_id
            VALUES (?, ?, ?, ?, ?, ?, 'ACTIVE')
        """, row.get("full_name") or "UNKNOWN", row.get("email") or None,
             row.get("phone") or None, parse_date(row.get("date_of_birth")),
             row.get("city") or None, row.get("state_code") or row.get("state") or None)
        id_map[row["golden_customer_id"]] = int(cursor.fetchone()[0])

    for row in xrefs:
        golden_id = id_map.get(row.get("golden_customer_id", ""))
        if golden_id is None:
            raise ValueError(f"XREF points to unknown golden ID: {row.get('golden_customer_id')}")
        cursor.execute("""
            INSERT INTO mdm.customer_xref
                (source_system, source_customer_id, golden_customer_id, match_rule, match_score)
            VALUES (?, ?, ?, ?, ?)
        """, row["source_system"], row["source_customer_id"], golden_id, "PYTHON_REFERENCE", None)

    for row in rejects:
        cursor.execute("""
            INSERT INTO mdm.data_quality_reject (source_system, source_customer_id, reject_reason)
            VALUES (?, ?, ?)
        """, row.get("source_system") or "UNKNOWN", row.get("source_customer_id") or None,
             row.get("reject_reason") or "UNSPECIFIED")

    conn.commit()
    return {
        "source_records_loaded": len(standardized),
        "golden_records_loaded": len(golden),
        "xref_records_loaded": len(xrefs),
        "reject_records_loaded": len(rejects),
    }

def main() -> None:
    parser = argparse.ArgumentParser(description="Load Python MDM output into SQL Server.")
    parser.add_argument("--input", required=True, help="Original combined source CSV (used for reconciliation count).")
    parser.add_argument("--output", default="output/mdm_run")
    parser.add_argument("--server", default="localhost")
    parser.add_argument("--database", default="BankingMDM")
    parser.add_argument("--driver", default="ODBC Driver 18 for SQL Server")
    parser.add_argument("--username")
    parser.add_argument("--replace-demo-data", action="store_true",
                        help="Delete existing rows in the four demo tables before loading.")
    args = parser.parse_args()

    source_rows = read_csv(Path(args.input))
    trusted = not bool(args.username)
    password = os.getenv("SQLSERVER_PASSWORD")
    conn = connect(args.server, args.database, args.driver, trusted, args.username, password)
    try:
        counts = load(conn, source_rows, Path(args.output), args.replace_demo_data)
        counts["input_records"] = len(source_rows)
        counts["accepted_plus_rejected"] = counts["source_records_loaded"] + counts["reject_records_loaded"]
        counts["reconciliation_pass"] = int(counts["input_records"] == counts["accepted_plus_rejected"])
        print(counts)
        if not counts["reconciliation_pass"]:
            raise RuntimeError("Input-to-loaded record reconciliation failed.")
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

if __name__ == "__main__":
    main()
