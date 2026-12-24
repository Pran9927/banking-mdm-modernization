# 6. Test Strategy

- Unit: standardization functions, null handling, invalid formats and match scoring.
- Component: CSV ingestion, reject handling, golden record generation and output schema.
- Integration: ADF to storage, transformation to SQL and MDM platform interfaces in a provisioned environment.
- Reconciliation: input = accepted + rejected; source cross-references reconcile to mastered members.
- Regression: known match/non-match pairs and survivorship edge cases.
- Security: least privilege, secret scanning, encryption and access tests.
- Performance: representative volumes, skew, batch duration and restart behavior.

Run locally with `pytest -q` and `python -m src.pipeline --input sample-data/customer_source.csv --output output`.
