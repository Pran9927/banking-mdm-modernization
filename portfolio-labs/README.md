# Portfolio Labs

Six independent engineering case studies grouped in this repository under `portfolio-labs/`. The repository's original Banking MDM project remains at the root and is not overwritten.

## Projects
1. [LLM Token Consumption Analytics & Cost Optimization](./01-llm-token-analytics/README.md) — Synthetic token-usage lakehouse pipeline with Bronze/Silver/Gold-style transformations, model and team cost attribution, anomaly flags, and reproducible charts.
2. [Adaptive AI Quantization & Inference Benchmark Lab](./02-adaptive-ai-quantization-lab/README.md) — Reproducible synthetic benchmark harness showing the accuracy/latency/memory trade-off across precision modes. It does not claim to quantize a real model.
3. [Banking Customer MDM Modernization](./03-banking-mdm-modernization/README.md) — Links to the existing executable banking MDM implementation at repository root; includes a portfolio project brief and its output contract.
4. [Kubernetes EKS Deployment & Rollback Engineering](./04-kubernetes-eks-cicd/README.md) — Kubernetes manifest validation and deployment-readiness report. Live EKS deployment is intentionally gated on user-supplied AWS credentials and cluster configuration.
5. [SailPoint Identity Governance with AWS IAM Automation](./05-sailpoint-aws-iam-automation/README.md) — Simulated joiner/mover/leaver lifecycle, access recommendations and AWS role governance.
6. [CyberArk Privileged Access Automation](./06-identity-and-privileged-access/README.md) — Simulated privileged access approvals, session monitoring and audit reporting.

## Run locally
Each project documents its own commands. Python examples write reproducible artifacts under that project's `output/` directory. CI workflows run checks and upload generated outputs as GitHub Actions artifacts.

## Accuracy and safety
All datasets and benchmark values are synthetic/illustrative. No employer, customer, banking, identity-provider or privileged-access credentials/data are included. EKS, SailPoint and CyberArk live integrations are not claimed unless separately configured and executed.
