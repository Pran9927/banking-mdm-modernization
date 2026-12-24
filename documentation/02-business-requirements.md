# 2. Business Requirements

| ID | Requirement | Acceptance evidence |
|---|---|---|
| BR-01 | Ingest customer records from multiple source systems | Source counts and batch audit |
| BR-02 | Standardize names, emails, phones and dates | Unit tests and standardized output |
| BR-03 | Reject records missing mandatory identity fields | Reject file with reason |
| BR-04 | Identify potential duplicate customers | Match score and rule trace |
| BR-05 | Create a golden customer profile | Golden record output |
| BR-06 | Preserve source-to-golden relationships | Cross-reference table |
| BR-07 | Apply documented survivorship precedence | Attribute-level lineage |
| BR-08 | Reconcile input, accepted and rejected counts | Reconciliation result |
| BR-09 | Provide repeatable deployment validation | CI test run |

## Non-functional requirements
Security by default; least privilege; encrypted transport and storage; auditable changes; deterministic reruns; observable failures; configurable thresholds; recoverable batches; and no PII in source control.
