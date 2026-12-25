# SQL Server integration: Python MDM output loader

## Purpose

This step connects the executable Python mastering workflow to the SQL Server reference schema in `database/001_mdm_reference_schema.sql`. It loads accepted standardized source records, golden records, source cross-references and rejected records.

This is a local portfolio integration, not a production-grade database ingestion service.

## Prerequisites

1. Install SQL Server Database Engine and SSMS.
2. Create the `BankingMDM` database.
3. Open SSMS and execute `database/001_mdm_reference_schema.sql` in the `BankingMDM` database.
4. Install Microsoft ODBC Driver 18 for SQL Server.
5. In the project virtual environment, run:

```powershell
python -m pip install -r requirements.txt
python -m pip install -r requirements-sqlserver.txt
```

## Execute the end-to-end local flow

First run the mastering workflow:

```powershell
python -m src.mdm_workflow --input sample-data/customer_source.csv --output output/mdm_run
```

Then load its output into SQL Server:

```powershell
python -m src.sqlserver_loader --input sample-data/customer_source.csv --output output/mdm_run --server localhost --database BankingMDM --replace-demo-data
```

The loader uses Windows Authentication by default. If SQL authentication is deliberately configured, pass `--username` and set the `SQLSERVER_PASSWORD` environment variable. Do not put passwords in source code or command history.

## Validate in SSMS

```sql
USE BankingMDM;
GO

SELECT COUNT(*) AS source_count FROM mdm.customer_source;
SELECT COUNT(*) AS golden_count FROM mdm.golden_customer;
SELECT COUNT(*) AS xref_count FROM mdm.customer_xref;
SELECT COUNT(*) AS reject_count FROM mdm.data_quality_reject;

SELECT g.golden_customer_id, g.full_name, g.email, x.source_system, x.source_customer_id
FROM mdm.golden_customer AS g
JOIN mdm.customer_xref AS x ON x.golden_customer_id = g.golden_customer_id
ORDER BY g.golden_customer_id, x.source_system;
```

## Safety and limitations

- `--replace-demo-data` deletes rows from the four target tables before loading. Use it only in the isolated demo database. Without it, source rows are inserted only when their source key is new, while golden and XREF rows are appended; therefore use the replacement flag for repeatable demo runs.
- The current schema has no batch ID, source-to-golden audit history, steward decision table or idempotent golden-record key. Those are required before production use.
- This loader uses the existing reference schema, not the later expanded operational model. It does not claim to implement Informatica MDM Hub.
- SQL Server connectivity and data writes must be tested on the user's own installed SQL Server instance. GitHub CI does not provision SQL Server.
