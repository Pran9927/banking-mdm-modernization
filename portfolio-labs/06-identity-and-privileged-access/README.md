# Identity Governance & Privileged Access Automation

Vendor-neutral access review analytics with simulated identity lifecycle events (joiner/mover/leaver), access approvals, remediation and privileged-session decisions.

## Run
`pip install -r portfolio-labs/06-identity-and-privileged-access/requirements.txt`
`python portfolio-labs/06-identity-and-privileged-access/src/run.py`

## Outputs
`access_events.csv`, `summary.json`, `access_governance.png`.

## Flow
```mermaid
flowchart LR
 A[Identity lifecycle events] --> B[Policy evaluation]
 B --> C[Approval and remediation queue]
 C --> D[Access review metrics]
 D --> E[Audit report and chart]
```

This is a simulation only. No SailPoint or CyberArk tenant is connected and no privileged account is modified. Live integrations require a test tenant, documented API scopes, secrets management and human approval gates.
