from pathlib import Path
import csv,json
import matplotlib.pyplot as plt
out=Path("portfolio-labs/05-sailpoint-aws-iam-automation/output"); out.mkdir(parents=True,exist_ok=True)
events=[("u001","joiner","engineering","approved"),("u002","mover","analytics","pending"),
("u003","leaver","support","revoked"),("u004","joiner","finance","approved"),
("u005","leaver","engineering","revoked"),("u006","mover","support","approved"),
("u007","access_review","finance","remediated")]
roles={"engineering":"DeveloperReadOnly","analytics":"DataAnalyst","support":"SupportReadOnly","finance":"FinanceReadOnly"}
with (out/"identity_events.csv").open("w",newline="") as f:
 w=csv.writer(f); w.writerow(["identity","lifecycle_event","department","decision"]); w.writerows(events)
recs=[{"identity":u,"department":d,"recommended_role":roles[d],"decision":s} for u,k,d,s in events if k in ("joiner","mover")]
with (out/"role_recommendations.csv").open("w",newline="") as f:
 w=csv.DictWriter(f,fieldnames=recs[0].keys()); w.writeheader(); w.writerows(recs)
counts={}
for _,kind,_,decision in events: counts[f"{kind}:{decision}"]=counts.get(f"{kind}:{decision}",0)+1
plt.figure(figsize=(8,4)); plt.bar(list(counts),list(counts.values())); plt.xticks(rotation=35,ha="right"); plt.ylabel("Events"); plt.title("Identity lifecycle and access review"); plt.tight_layout(); plt.savefig(out/"access_review.png"); plt.close()
summary={"simulated_identities":len(events),"role_recommendations":len(recs),"decisions":counts,"live_api_calls":0}
(out/"summary.json").write_text(json.dumps(summary,indent=2)); print(json.dumps(summary,indent=2))
