from pathlib import Path
import json
import matplotlib.pyplot as plt
base=Path("portfolio-labs/04-kubernetes-eks-cicd")
out=base/"output"; out.mkdir(parents=True,exist_ok=True)
manifest=(base/"k8s/deployment.yaml").read_text()
checks={"deployment_manifest_present":(base/"k8s/deployment.yaml").exists(),
"service_manifest_present":(base/"k8s/service.yaml").exists(),
"readiness_probe_defined":"readinessProbe:" in manifest,
"liveness_probe_defined":"livenessProbe:" in manifest,
"resource_requests_defined":"requests:" in manifest}
report={"checks":checks,"passed":sum(checks.values()),"total":len(checks),
"live_cluster_deployment":"not run; requires configured AWS/EKS credentials"}
(out/"deployment_readiness.json").write_text(json.dumps(report,indent=2))
plt.figure(figsize=(7,4)); plt.bar(["Passed","Failed"],[report["passed"],report["total"]-report["passed"]]); plt.ylabel("Checks"); plt.title("EKS deployment manifest readiness"); plt.tight_layout(); plt.savefig(out/"readiness_checks.png"); plt.close()
if not all(checks.values()): raise SystemExit("Manifest readiness checks failed")
print(json.dumps(report,indent=2))

# Re-run CI after dependency setup update.
