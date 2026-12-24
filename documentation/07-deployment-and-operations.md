# 7. Deployment and Operations

## Deployment sequence
1. Provision storage, SQL, integration runtime and Key Vault.
2. Configure managed identity and scoped RBAC.
3. Deploy datasets, linked services and ADF pipeline parameters.
4. Deploy database schema and versioned transformation code.
5. Run smoke tests and a synthetic batch.
6. Obtain business and operations approval before production scheduling.

## Monitoring
Track batch ID, source counts, accepted/rejected counts, duplicate candidates, golden records, reconciliation status, duration and failure reason. Alert on failed reconciliation, unexpected volume shifts, reject spikes and SLA breach.

## Recovery
Make each batch idempotent. Preserve raw input, checkpoint successful stages, quarantine failed outputs, correct the cause, then rerun with the same batch identifier under controlled approval.
