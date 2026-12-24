# 3. Solution Architecture

```mermaid
flowchart LR
 A[Core Banking] --> B[ADF Ingestion]
 C[Digital Banking] --> B
 D[Lending / Cards] --> B
 B --> E[ADLS Raw Zone]
 E --> F[Standardize and Validate]
 F -->|Valid| G[MDM Match and Merge]
 F -->|Invalid| H[Reject and Remediate]
 G --> I[Golden Customer]
 I --> J[SQL Serving Layer]
 I --> K[Downstream Consumers]
```

## Zones
- Landing/raw: immutable source extracts with batch metadata.
- Standardized: normalized values and quality outcomes.
- MDM: match candidates, golden records and cross-references.
- Curated: governed customer views for approved consumers.

## Controls
Use managed identities, Key Vault, private networking, encryption, RBAC, audit logs, schema validation and batch reconciliation. The diagram is conceptual; deployment topology and services require environment design.
