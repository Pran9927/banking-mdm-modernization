# SQL MDM Data Model and Operational Runbook

## Purpose and platform

This reference model targets SQL Server / Azure SQL Database. It gives the portfolio workflow a relational persistence and operational-control layer. It is a logical implementation model, not a claim that these are Informatica MDM Hub physical table names. Informatica Hub Base Object, landing, staging and XREF tables are generated/configured by the MDM implementation and must be mapped to this logical model.

## Object inventory

| Object | Role | Key control |
|---|---|---|
| \`mdm.etl_batch\` | Batch control and counts | One row per pipeline execution |
| \`mdm.customer_landing\` | Immutable-ish source landing envelope | Preserve raw payload, source key and batch |
| \`mdm.customer_staging\` | Standardized validated attributes | One staged row per landing row |
| \`mdm.customer_reject\` | Validation and processing exceptions | Coded reason and remediation status |
| \`mdm.customer\` | Golden customer / mastered record | Stable golden ID and version |
| \`mdm.customer_xref\` | Source-to-golden relationship | One current link per source key |
| \`mdm.customer_match_candidate\` | Candidate pair and decision evidence | Pending steward queue |
| \`mdm.customer_history\` | Before/after record version history | Unique customer/version |
| \`mdm.customer_publish_audit\` | Downstream publish outcome | Target and batch audit |
| \`mdm.vw_batch_reconciliation\` | Batch control view | Unresolved landing count |

## End-to-end operational sequence

1. **Create batch.** Insert a row in \`mdm.etl_batch\` with \`batch_status='RUNNING'\`. Capture the generated \`batch_id\`.
2. **Land source records.** Insert each source row into \`mdm.customer_landing\` with source system, source customer ID, raw JSON payload, payload hash and batch ID. Do not overwrite raw payload to correct data.
3. **Validate and stage.** Parse the raw payload, standardize values and write valid rows to \`mdm.customer_staging\`. For each invalid row, insert a coded exception in \`mdm.customer_reject\` and set landing status to \`REJECTED\`. Set successfully staged landing rows to \`STAGED\`.
4. **Generate match candidates.** Apply blocking keys (for example normalized email or phone) before scoring pairs. Store score, rule and evidence in \`mdm.customer_match_candidate\`. Avoid an unrestricted all-pairs comparison at scale.
5. **Resolve candidates.** Auto-match only candidates meeting approved thresholds and deterministic controls. Route ambiguous pairs to the steward queue. Record the decision, reviewer and timestamp. Never silently merge solely because two records share a common name.
6. **Create or update golden record.** Apply attribute-level survivorship using documented source trust, recency, completeness and business rules. Preserve the source-to-golden relationship in XREF.
7. **Write history.** Before changing a golden record, persist before/after images and increment \`record_version\`. Define an explicit unmerge and correction procedure before production use.
8. **Publish.** Publish approved golden records to downstream consumers and insert a \`customer_publish_audit\` row per target and batch.
9. **Reconcile and close.** Check \`mdm.vw_batch_reconciliation\`. Landing count must equal staged plus rejected plus any explicitly documented duplicate/exception state. Unresolved rows must be zero before a successful close. Update batch counts, completion time and status.

## Example source-to-target mapping

| Source / workflow attribute | Target | Rule |
|---|---|---|
| source system name | \`customer_landing.source_system\` | Required; controlled code |
| source customer key | \`customer_landing.source_customer_id\` | Required; preserve original |
| raw source row | \`customer_landing.raw_payload\` | JSON text; do not normalize in landing |
| full name | \`customer_staging.full_name\` | Trim, collapse whitespace, normalize punctuation per agreed rule |
| email | \`customer_staging.email_normalized\` | Trim and lowercase; validate syntax separately |
| phone | \`customer_staging.phone_normalized\` | Parse with country context; do not blindly strip to last 10 digits globally |
| country | \`customer_staging.country_code\` | Map source values to ISO-3166-1 alpha-2 reference |
| source record key | \`customer_xref.source_customer_id\` | Retain source system + source key |
| mastered customer key | \`customer.golden_customer_id\` | Stable enterprise identifier |
| match evidence | \`customer_match_candidate.match_evidence\` | Persist rule and contributing attributes |

## Two example stewardship cases

**Example A — deterministic match:** two simulated source records have the same normalized email and phone, with compatible names. They can be auto-match candidates under the configured rule, but production policy must still define collision and shared-contact handling.

**Example B — ambiguous match:** same name and country but different email and phone. Keep separate or send to stewardship; do not auto-merge based on name alone.

## Data quality and operational controls

- Required source identifiers must be present and unique within a source system.
- Rejects must carry a stable code, human-readable reason and remediation status.
- A source key must have at most one current XREF relationship; the filtered unique index enforces this.
- Match score must be between 0 and 100.
- Every batch must reconcile input, accepted, rejected and unresolved records.
- Golden-record changes must be versioned and attributable.
- Restrict access to raw payload, DOB and financial attributes; apply least privilege, encryption, retention and masking according to the real data classification.
- Never use public GitHub for real customer data or secrets.

## Execution

1. Run \`database/002_customer_mdm_operational_model.sql\` in a disposable SQL Server or Azure SQL development database.
2. Run \`database/003_mdm_operational_queries.sql\` after loading test records.
3. Capture screenshots or query exports showing table creation, a sample batch, reconciliation, XREF traceability and stewardship queue.
4. Keep test evidence in the repository only after removing credentials, connection strings and any non-synthetic data.

## Known limitations and production decisions

This schema does not implement a full ingestion stored procedure, transaction coordinator, survivorship engine, merge/unmerge API, role model, temporal retention policy, CDC, partition strategy or high-volume performance tuning. The DDL supplies the persistence structures and integrity controls; the Python workflow and Informatica specifications describe the processing logic. Before production, define transaction boundaries, retry/idempotency keys, concurrency handling, stewardship authorization, data retention, audit immutability, encryption, backup/recovery, SLAs and volume-based indexing/partitioning.

The SQL model uses logical customer and XREF names for learning. Do not assume these names match generated Informatica Hub tables in a real installation.
