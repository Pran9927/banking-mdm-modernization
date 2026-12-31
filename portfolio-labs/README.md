# Portfolio Labs

Six independent engineering case studies grouped in this repository under `portfolio-labs/`. The repository's original Banking MDM project remains at the root and is not overwritten.

## Projects
1. [LLM Token Consumption Analytics & Cost Optimization](./01-llm-token-analytics/README.md) — Synthetic token-usage lakehouse pipeline with Bronze/Silver/Gold-style transformations, model and team cost attribution, anomaly flags, and reproducible charts.
2. [Adaptive AI Quantization & Inference Benchmark Lab](./02-adaptive-ai-quantization-lab/README.md) — Reproducible synthetic benchmark harness showing the accuracy/latency/memory trade-off across precision modes. It does not claim to quantize a real model.
3. [Banking Customer MDM Modernization](./03-banking-mdm-modernization/README.md) — Links to the existing executable banking MDM implementation at repository root; includes a portfolio project brief and its output contract.
4. [Kubernetes EKS Deployment & Rollback Engineering](./04-kubernetes-eks-cicd/README.md) — Kubernetes manifest validation and deployment-readiness report. Live EKS deployment is intentionally gated on user-supplied AWS credentials and cluster configuration.
5. [AWS Container Image Security & Vulnerability Gate](./05-aws-container-image-security/README.md) — Container image scanning workflow using Trivy, with SARIF upload and a vulnerability report artifact. No cloud credentials are needed for the CI scan.
6. [Identity Governance & Privileged Access Automation](./06-identity-and-privileged-access/README.md) — Vendor-neutral access review analytics with simulated SailPoint-style identity lifecycle events and CyberArk-style privileged session controls. Real integrations require tenant/API credentials.

## Run locally
Each project documents its own commands. Python examples write reproducible artifacts under that project's `output/` directory. CI workflows run checks and upload generated outputs as GitHub Actions artifacts.

## Accuracy and safety
All datasets and benchmark values are synthetic/illustrative. No employer, customer, banking, identity-provider or privileged-access credentials/data are included. EKS, SailPoint and CyberArk live integrations are not claimed unless separately configured and executed.
