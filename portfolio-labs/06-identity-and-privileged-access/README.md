# CyberArk Privileged Access Automation Lab

Simulated privileged access request and session governance. Demonstrates approval gates, session state tracking, credential rotation evidence and exception reporting without connecting to a live vault.

## Run
`pip install -r portfolio-labs/06-identity-and-privileged-access/requirements.txt`
`python portfolio-labs/06-identity-and-privileged-access/src/run.py`

## Outputs
`privileged_sessions.csv`, `summary.json`, `session_governance.png`.

## Workflow
```mermaid
flowchart LR
 A[Privileged access request] --> B[Policy and approval]
 B --> C[Vault session checkout]
 C --> D[Session monitoring]
 D --> E[Checkout close and rotation evidence]
 E --> F[Audit report]
```

Simulation only. No CyberArk vault is connected, no credentials are checked out, and no account is modified. Live integration requires a CyberArk test tenant, approved API permissions, secure secret storage, session audit and human approval.
