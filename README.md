# Banking Customer MDM Modernization

An end-to-end reference implementation for modernizing customer master data in a fictional banking environment. The project demonstrates ingestion, standardization, data quality, entity resolution, survivorship, golden-record creation, reconciliation, and CI automation.

## Architecture

- **Ingestion/orchestration:** Azure Data Factory starter pipeline and ADLS zone conventions.
- **Transformation:** Python reference ETL and SQL reference schema.
- **MDM design:** Informatica mapping, mapplet, workflow, match/merge, and survivorship specifications.
- **Quality and controls:** required-field validation, reject handling, reconciliation, and automated tests.
- **CI:** GitHub Actions executes the Python test suite.

## Quick start

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m src.pipeline --input sample-data/customer_source.csv --output-dir output
python -m pytest -q
```

The sample dataset is synthetic. Do not use real customer, account, or personally identifiable information in this repository.

## Repository guide

| Path | Purpose |
|---|---|
| `src/` | Runnable Python standardization, matching, and pipeline reference |
| `tests/` | Unit tests |
| `sample-data/` | Synthetic source records |
| `database/` | SQL reference schema |
| `informatica/` | Mapping, mapplet, workflow, and MDM design specifications |
| `azure/` | Azure Data Factory starter pipeline |
| `documentation/` | Charter, requirements, architecture, mapping, migration, testing, operations, case study, readiness |
| `presentation/` | Project presentation outline |
| `.github/workflows/` | CI workflow |

## Important implementation boundaries

This is a portfolio/reference project, not a deployed bank platform. Informatica assets are implementation specifications, not importable Informatica export packages. The ADF JSON is a starter orchestration definition and requires environment-specific linked services, datasets, credentials, and integration-runtime configuration before deployment. Matching thresholds and survivorship rules are illustrative and must be validated with business data owners before production use.

## Example processing measures

The bundled sample run is expected to demonstrate accepted/rejected record counts, golden-record counts, and source-to-golden reduction. Results are data-dependent; see `documentation/08-case-study.md` for the sample scenario and caveats.

## License

MIT. See `LICENSE`.