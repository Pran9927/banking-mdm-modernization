from pathlib import Path
import json
out=Path("output"); out.mkdir(exist_ok=True)
policy={"scanner":"Trivy","image":"portfolio-demo:local","fail_on":["CRITICAL","HIGH"],
"note":"This policy file is not a scan result. The GitHub Actions workflow runs Trivy against the built demo image."}
(out/"scan-policy.json").write_text(json.dumps(policy,indent=2))
print(json.dumps(policy,indent=2))
