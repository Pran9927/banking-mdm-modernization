from pathlib import Path
import csv, json
import matplotlib.pyplot as plt
OUT=Path("portfolio-labs/02-adaptive-ai-quantization-lab/output"); OUT.mkdir(exist_ok=True)
rows=[
 {"precision":"FP32","accuracy":0.941,"latency_ms":42.0,"memory_mb":4096},
 {"precision":"FP16","accuracy":0.939,"latency_ms":27.0,"memory_mb":2048},
 {"precision":"INT8","accuracy":0.931,"latency_ms":16.0,"memory_mb":1024},
 {"precision":"INT4","accuracy":0.907,"latency_ms":11.0,"memory_mb":512}]
with (OUT/"benchmark.csv").open("w",newline="") as f:
 w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
fig,ax=plt.subplots(figsize=(7,4))
ax.scatter([r["latency_ms"] for r in rows],[r["accuracy"] for r in rows],s=[r["memory_mb"]/8 for r in rows])
for r in rows: ax.annotate(r["precision"],(r["latency_ms"],r["accuracy"]))
ax.set_xlabel("Latency (ms)"); ax.set_ylabel("Accuracy"); ax.set_title("Precision trade-off (illustrative data)")
fig.tight_layout(); fig.savefig(OUT/"accuracy_latency.png"); plt.close(fig)
with (OUT/"memory_by_precision.png").open("wb") as f: pass
plt.figure(figsize=(6,4)); plt.bar([r["precision"] for r in rows],[r["memory_mb"] for r in rows])
plt.ylabel("Memory (MB)"); plt.title("Memory by precision"); plt.tight_layout(); plt.savefig(OUT/"memory_by_precision.png"); plt.close()
(OUT/"summary.json").write_text(json.dumps({"benchmark_type":"synthetic illustration","rows":rows},indent=2))
print("Generated illustrative precision benchmark outputs.")