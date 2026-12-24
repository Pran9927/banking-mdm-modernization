# Operational Customer MDM Workflow

## Executable workflow
This reference implements seven stages: **ingest → standardize → validate → match → merge → survivorship → publish/reconcile**. It accepts one or more CSV files and preserves each source system and source customer ID.

## Run
```bash
python -m src.mdm_workflow --input sample-data/customer_source.csv --output output/mdm_run
pytest -q
```
Repeat `--input` for each source feed.

## Match policy used in this demo
- Exact normalized email: 60 points.
- Exact normalized phone: 25 points.
- Exact normalized full name: 15 points.
- Score >=80: auto-match and merge.
- Score 40–79: route to manual stewardship review.
- Score <40: retain as separate customer.
- Same-source records are not compared in this simple reference implementation.

These are illustrative thresholds, not bank-approved rules. Production match policy requires labelled data, precision/recall analysis, blocking keys, false-positive controls and steward approval.

## Survivorship
The demonstration uses source precedence (CORE, DIGITAL, LENDING, CARDS) and selects the first non-empty value per attribute. Real MDM should define attribute-level trust, effective dating, source authority and conflict handling with data owners. A single global source rank is usually too simplistic.

## Outputs
| File | Meaning |
|---|---|
| customer_standardized.csv | Accepted normalized source records |
| customer_rejects.csv | Invalid records with reject reasons |
| match_candidates.csv | Auto-match pairs and evidence |
| stewardship_review.csv | Ambiguous pairs for human review |
| golden_customer.csv | Golden customer records |
| customer_xref.csv | Source-to-golden cross-reference |
| run_summary.json | Batch counts and reconciliation result |

## Informatica and Azure mapping
- **PowerCenter:** source extract, expression/validation, standardization, reject routing, session/workflow dependencies.
- **IICS / IDMC:** cloud ingestion, parameterized connections, taskflows, monitoring and notifications.
- **Informatica MDM:** landing, staging, Base Object, XREF, match/merge, trust/survivorship and stewardship.
- **ADF / ADLS Gen2:** schedule, file-arrival checks, landing zones, movement and orchestration.
- **SQL serving:** publish governed golden records and XREF for downstream consumption.

The Python implementation is executable. Informatica and Azure definitions elsewhere in this repository are design assets until deployed and tested in licensed/configured environments.

## Production gaps
Pairwise matching here is O(n²) and unsuitable for millions of records. Replace it with blocking/indexing, distributed candidate generation, tuned probabilistic matching and a governed stewardship process. Add batch idempotency, replay, schema drift handling, history, unmerge, audit, encryption, RBAC, managed identity, masking and operational alerting before production use.
