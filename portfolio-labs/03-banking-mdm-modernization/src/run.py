from pathlib import Path
import subprocess, sys
# Reuse the repository's existing MDM workflow; never duplicate its mastering logic.
cmd=[sys.executable,"-m","src.mdm_workflow","--input","sample-data/customer_source.csv","--output","output/mdm_run"]
print("Running existing repository MDM workflow:", " ".join(cmd))
subprocess.run(cmd,check=True)
print("MDM workflow completed. Inspect output/mdm_run/ for golden records, rejects, XREF and reconciliation.")