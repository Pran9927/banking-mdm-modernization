# Banking Customer MDM Modernization

An independent portfolio reference implementation for a fictional banking environment. It demonstrates customer data ingestion, standardization, validation, entity resolution, survivorship, golden-record creation, source cross-reference, exception handling, reconciliation and CI.

> **Scope honesty:** This is not a Fiserv engagement or a production bank deployment. Core Banking and Digital Banking examples are simulated. Informatica and Azure assets are design references unless deployed and verified in licensed environments.

## Run the executable MDM workflow

Requires Python 3.10+.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m src.mdm_workflow --input sample-data/customer_source.csv --output output/mdm_run
pytest -q
```

Pass `--input` more than once to combine multiple source feeds. The run produces:
- `customer_standardized.csv` — accepted normalized source records
- `customer_rejects.csv` — failed validation with reject reasons
- `match_candidates.csv` — auto-match pairs and evidence
- `stewardship_review.csv` — ambiguous candidate pairs for human review
- `golden_customer.csv` — mastered customer records
- `customer_xref.csv` — source-to-golden cross-reference
- `run_summary.json` — run metrics and reconciliation

See [Operational MDM Workflow](documentation/11-operational-mdm-workflow.md) for the processing stages, match thresholds, survivorship and production gaps.

## Architecture and technology mapping

| Capability | Reference technology / asset |
|---|---|
| Orchestration and file movement | Azure Data Factory, ADLS Gen2 |
| Batch ETL | Informatica PowerCenter design specifications |
| Cloud integration | Informatica IICS / IDMC design specifications |
| Customer mastering | Informatica MDM Hub concepts: landing, staging, Base Object, XREF, match/merge, trust and stewardship |
| Executable logic | Python reference workflow |
| Serving layer | SQL reference schema |
| Delivery controls | GitHub Actions and automated tests |
| Reporting | Power BI Customer 360 design target |

## Repository guide

| Path | Purpose |
|---|---|
| `src/` | Runnable Python MDM workflow and reference utilities |
| `tests/` | Unit tests for standardization, matching and workflow behaviour |
| `sample-data/` | Synthetic portfolio records |
| `database/` | SQL Server MDM operational schema, constraints, indexes and validation queries (`002` / `003`) |
| `informatica/` | Mapping, mapplet, workflow and MDM design specifications |
| `azure/` | ADF starter orchestration definition |
| `documentation/` | Project charter, requirements, architecture, mapping, testing, operations and readiness |
| `presentation/` | Presentation outline |
| `.github/workflows/` | CI workflow |

## Important implementation boundaries

The sample match score is exact normalized email (60), phone (25) and full name (15). Scores >=80 are auto-matched; 40–79 go to a stewardship queue. The sample survivorship precedence is illustrative. These are not approved banking rules.

The current Python candidate comparison is pairwise O(n²), suitable only for a small functional demonstration. A production-scale design needs blocking/indexing, probabilistic matching, labelled test data, precision/recall analysis, steward review, idempotent batch controls, history, unmerge and security governance.

Do not commit real customer data, credentials, secrets or confidential employer/client information. Use synthetic data only. Check the source dataset licence before redistributing derived data.

## Local SQL Server integration

The Python MDM workflow can be loaded into a local SQL Server Developer Edition database using the optional ODBC loader. Follow [Local SQL Server Integration](documentation/13-sql-server-local-integration.md). Install the optional dependency with `pip install -r requirements-sqlserver.txt`; the standard Python CI does not require a SQL Server instance.

## License

MIT. See `LICENSE`.


## Additional portfolio projects

See [Portfolio Labs](portfolio-labs/README.md) for six additional engineering case studies, workflows and generated-output instructions.
