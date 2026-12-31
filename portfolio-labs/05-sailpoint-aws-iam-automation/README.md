# SailPoint Identity Governance with AWS IAM Automation

Portfolio simulation of identity lifecycle governance: joiner/mover/leaver events, access request decisions, AWS IAM role assignment recommendations, orphaned-access detection and review metrics.

## Run
`pip install -r portfolio-labs/05-sailpoint-aws-iam-automation/requirements.txt`
`python portfolio-labs/05-sailpoint-aws-iam-automation/src/run.py`

## Outputs
`identity_events.csv`, `role_recommendations.csv`, `summary.json`, `access_review.png`.

## Workflow
```mermaid
flowchart LR
 A[SailPoint identity lifecycle event] --> B[Policy and entitlement evaluation]
 B --> C[AWS IAM role recommendation]
 C --> D[Approval and review]
 D --> E[Audit metrics and report]
```

This is a simulated integration. It does not connect to SailPoint or AWS, create IAM users, attach policies, or revoke access. A real implementation needs a test tenant, AWS IAM Identity Center/role mapping, least-privilege credentials, approvals and audit logging.
