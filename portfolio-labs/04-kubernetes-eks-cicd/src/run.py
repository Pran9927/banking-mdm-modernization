from pathlib import Path
import json
OUT=Path("portfolio-labs/04-kubernetes-eks-cicd/output"); OUT.mkdir(exist_ok=True)
checks={
 "deployment_manifest_present":Path("portfolio-labs/04-kubernetes-eks-cicd/k8s/deployment.yaml").exists(),
 "service_manifest_present":Path("portfolio-labs/04-kubernetes-eks-cicd/k8s/service.yaml").exists(),
 "readiness_probe_defined":"readinessProbe:" in Path("portfolio-labs/04-kubernetes-eks-cicd/k8s/deployment.yaml").read_text(),
 "liveness_probe_defined":"livenessProbe:" in Path("k8s/deployment.yaml").read_text(),
 "resource_requests_defined":"requests:" in Path("k8s/deployment.yaml").read_text()}
report={"checks":checks,"passed":sum(checks.values()),"total":len(checks),
 "live_cluster_deployment":"not run; requires configured AWS/EKS credentials"}
(OUT/"deployment_readiness.json").write_text(json.dumps(report,indent=2))
if not all(checks.values()): raise SystemExit("Manifest readiness checks failed")
print(json.dumps(report,indent=2))