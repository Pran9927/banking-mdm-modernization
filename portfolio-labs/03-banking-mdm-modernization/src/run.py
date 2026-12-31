from pathlib import Path
import subprocess,sys,json
import matplotlib.pyplot as plt
cmd=[sys.executable,"-m","src.mdm_workflow","--input","sample-data/customer_source.csv","--output","output/mdm_run"]
print("Running existing repository MDM workflow:", " ".join(cmd))
subprocess.run(cmd,check=True)
out=Path("output/mdm_run"); summary=json.loads((out/"run_summary.json").read_text())
labels=["Accepted","Rejected","Golden records","Duplicate reduction"]
values=[summary["accepted_records"],summary["rejected_records"],summary["golden_records"],summary["duplicate_reduction"]]
plt.figure(figsize=(7,4)); plt.bar(labels,values); plt.ylabel("Records"); plt.title("Customer MDM run metrics"); plt.xticks(rotation=20,ha="right"); plt.tight_layout(); plt.savefig(out/"mdm_run_metrics.png"); plt.close()
print(json.dumps(summary,indent=2))
