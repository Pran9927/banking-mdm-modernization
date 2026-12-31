from pathlib import Path
import csv,json
import matplotlib.pyplot as plt
out=Path("output"); out.mkdir(exist_ok=True)
events=[("joiner","approved"),("mover","approved"),("leaver","revoked"),
("privileged_request","approved"),("leaver","revoked"),("access_review","remediated"),
("privileged_request","denied"),("mover","pending")]
counts={}
for kind,status in events: counts[f"{kind}:{status}"]=counts.get(f"{kind}:{status}",0)+1
with (out/"access_events.csv").open("w",newline="") as f:
 w=csv.writer(f); w.writerow(["event","status"]); w.writerows(events)
plt.figure(figsize=(9,4)); plt.bar(list(counts),list(counts.values()))
plt.xticks(rotation=35,ha="right"); plt.ylabel("Events"); plt.title("Identity governance event summary")
plt.tight_layout(); plt.savefig(out/"access_governance.png"); plt.close()
summary={"simulated_events":len(events),"counts":counts,"integration_status":"simulation only"}
(out/"summary.json").write_text(json.dumps(summary,indent=2)); print(json.dumps(summary,indent=2))
