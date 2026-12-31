from pathlib import Path
import csv,json
import matplotlib.pyplot as plt
out=Path("portfolio-labs/06-identity-and-privileged-access/output"); out.mkdir(parents=True,exist_ok=True)
sessions=[("req-001","linux-admin","approved","closed",32),("req-002","db-admin","approved","closed",18),("req-003","windows-admin","denied","not_started",0),("req-004","cloud-operator","approved","closed",41),("req-005","db-admin","approved","open",12),("req-006","linux-admin","approved","closed",27)]
with (out/"privileged_sessions.csv").open("w",newline="") as f:
 w=csv.writer(f); w.writerow(["request_id","safe_account_alias","decision","session_state","duration_minutes"]); w.writerows(sessions)
counts={}
for _,_,decision,state,_ in sessions: counts[f"{decision}:{state}"]=counts.get(f"{decision}:{state}",0)+1
plt.figure(figsize=(7,4)); plt.bar(list(counts),list(counts.values())); plt.xticks(rotation=30,ha="right"); plt.ylabel("Sessions"); plt.title("Privileged session governance"); plt.tight_layout(); plt.savefig(out/"session_governance.png"); plt.close()
summary={"simulated_requests":len(sessions),"approved":sum(1 for r in sessions if r[2]=="approved"),"denied":sum(1 for r in sessions if r[2]=="denied"),"live_vault_calls":0,"session_minutes":sum(r[4] for r in sessions)}
(out/"summary.json").write_text(json.dumps(summary,indent=2)); print(json.dumps(summary,indent=2))
