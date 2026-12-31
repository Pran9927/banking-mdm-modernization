# Kubernetes EKS Deployment & Rollback Engineering

Kubernetes manifest validation and deployment-readiness report. Live EKS deployment is intentionally gated on user-supplied AWS credentials and cluster configuration.

## What this demonstrates
- A reproducible, version-controlled engineering workflow.
- Automated execution through GitHub Actions.
- Machine-readable outputs and, where relevant, visual charts.
- Clear separation between simulated portfolio evidence and real production integrations.

## Run
```bash
python -m venv .venv
# Activate the virtual environment, then:
pip install -r portfolio-labs/04-kubernetes-eks-cicd/requirements.txt
python portfolio-labs/04-kubernetes-eks-cicd/src/run.py
```

## Outputs
Generated files are written to `portfolio-labs/04-kubernetes-eks-cicd/output/` and uploaded by the matching GitHub Actions workflow.

## Architecture
```mermaid
flowchart LR
  A[Sample or synthetic input] --> B[Python workflow]
  B --> C[Validation and transformation]
  C --> D[CSV / JSON outputs]
  C --> E[Charts and metrics]
  D --> F[GitHub Actions artifact]
  E --> F
```

## Scope and limitations
All sample records and metrics are synthetic. This is a portfolio reference implementation, not a production deployment.
Live EKS deployment is not attempted. Configure AWS OIDC, IAM permissions, cluster access and an explicit deployment environment before adding a protected deploy job.



## Security
Never commit access keys, API tokens, kubeconfig files, customer data or privileged credentials. Use GitHub Actions secrets/OIDC and least-privilege permissions for any future integration.
