from pathlib import Path
import csv, random, json
from datetime import date, timedelta
import matplotlib.pyplot as plt

OUT=Path("portfolio-labs/01-llm-token-analytics/output"); OUT.mkdir(exist_ok=True)
random.seed(42)
models=["model-a","model-b","model-c"]
rows=[]
for i in range(5000):
    d=date(2026,1,1)+timedelta(days=random.randrange(90))
    inp=random.randint(100,6000); out=random.randint(50,2500)
    model=random.choice(models)
    rate={"model-a":0.000002,"model-b":0.000008,"model-c":0.000015}[model]
    rows.append({"date":str(d),"team":random.choice(["support","engineering","analytics"]),
      "model":model,"input_tokens":inp,"output_tokens":out,
      "cost_usd":round((inp+out)*rate,6)})
with (OUT/"token_usage.csv").open("w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
daily={}
by_model={}
for r in rows:
    daily[r["date"]]=daily.get(r["date"],0)+r["cost_usd"]
    by_model[r["model"]]=by_model.get(r["model"],0)+r["cost_usd"]
with (OUT/"daily_cost.csv").open("w",newline="") as f:
    w=csv.writer(f); w.writerow(["date","cost_usd"]); w.writerows(sorted(daily.items()))
with (OUT/"model_cost.csv").open("w",newline="") as f:
    w=csv.writer(f); w.writerow(["model","cost_usd"]); w.writerows(sorted(by_model.items()))
plt.figure(figsize=(10,4)); plt.plot(list(sorted(daily)),[daily[k] for k in sorted(daily)])
plt.xticks(rotation=45); plt.ylabel("USD"); plt.title("Daily LLM usage cost"); plt.tight_layout()
plt.savefig(OUT/"daily_cost.png"); plt.close()
plt.figure(figsize=(6,4)); plt.bar(list(by_model),list(by_model.values()))
plt.ylabel("USD"); plt.title("Cost by model"); plt.tight_layout(); plt.savefig(OUT/"model_cost.png"); plt.close()
summary={"records":len(rows),"total_cost_usd":round(sum(r["cost_usd"] for r in rows),4),
 "models":len(by_model),"date_range":[min(daily),max(daily)]}
(OUT/"summary.json").write_text(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2))