"""Runnable, small Customer MDM reference workflow: ingest, standardize, validate,
match, merge, apply survivorship, publish golden records/XREF, and reconcile.
This is a transparent teaching implementation, not a production MDM engine.
"""
from __future__ import annotations
import argparse, csv, json, re
from pathlib import Path
from datetime import datetime, timezone

REQUIRED=("source_system","source_customer_id")
PRECEDENCE={"CORE":1,"CORE_BANKING_SIM":1,"DIGITAL":2,"DIGITAL_BANKING_SIM":2,"LENDING":3,"CARDS":4}

def read_csv(path):
    with Path(path).open(newline="",encoding="utf-8-sig") as f: return list(csv.DictReader(f))
def norm_text(v): return re.sub(r"\\s+"," ",re.sub(r"[^A-Za-z0-9 ]"," ",str(v or ""))).strip().upper()
def norm_email(v): return str(v or "").strip().lower()
def norm_phone(v):
    d=re.sub(r"\\D","",str(v or "")); return d[-10:] if len(d)>=10 else d

def standardize(rows):
    accepted,rejects=[],[]
    for raw in rows:
        r=dict(raw); errors=[f"MISSING_{k.upper()}" for k in REQUIRED if not str(r.get(k,"")).strip()]
        full=norm_text(r.get("full_name")) or norm_text(" ".join([r.get("first_name",""),r.get("last_name","")]))
        parts=full.split(" ",1)
        r["full_name"]=full; r["first_name"]=parts[0] if parts else ""; r["last_name"]=parts[1] if len(parts)>1 else ""
        r["email"]=norm_email(r.get("email")); r["phone"]=norm_phone(r.get("phone"))
        r["country"]=norm_text(r.get("country") or r.get("country_code"))
        if not full: errors.append("MISSING_OR_INVALID_NAME")
        if errors: r["reject_reason"]=";".join(errors); rejects.append(r)
        else: accepted.append(r)
    return accepted,rejects

def match_score(a,b):
    score=0; evidence=[]
    if a["email"] and a["email"]==b["email"]: score+=60; evidence.append("EMAIL_EXACT")
    if a["phone"] and a["phone"]==b["phone"]: score+=25; evidence.append("PHONE_EXACT")
    if a["full_name"] and a["full_name"]==b["full_name"]: score+=15; evidence.append("NAME_EXACT")
    return score,evidence

class DSU:
    def __init__(self,n): self.p=list(range(n))
    def find(self,x):
        if self.p[x]!=x: self.p[x]=self.find(self.p[x])
        return self.p[x]
    def union(self,a,b): self.p[self.find(a)]=self.find(b)

def resolve(rows,auto_threshold=80,review_threshold=40):
    d=DSU(len(rows)); matched=[]; review=[]
    for i in range(len(rows)):
        for j in range(i+1,len(rows)):
            if rows[i]["source_system"]==rows[j]["source_system"]: continue
            score,evidence=match_score(rows[i],rows[j]); item=(i,j,score,evidence)
            if score>=auto_threshold: d.union(i,j); matched.append(item)
            elif score>=review_threshold: review.append(item)
    groups={}
    for i,r in enumerate(rows): groups.setdefault(d.find(i),[]).append(r)
    return list(groups.values()),matched,review

def survivor(members,field):
    ordered=sorted(members,key=lambda r:PRECEDENCE.get(r["source_system"],99))
    return next((r.get(field,"") for r in ordered if str(r.get(field,"")).strip()),"")
def write_csv(path,rows):
    path=Path(path); path.parent.mkdir(parents=True,exist_ok=True)
    if not rows: path.write_text("",encoding="utf-8"); return
    fields=list(dict.fromkeys(k for row in rows for k in row))
    with path.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
def run(inputs,output):
    raw=[r for p in inputs for r in read_csv(p)]; accepted,rejects=standardize(raw)
    groups,matched,review=resolve(accepted); out=Path(output); out.mkdir(parents=True,exist_ok=True)
    golden=[]; xref=[]
    for n,members in enumerate(sorted(groups,key=lambda g:min(r["source_system"]+r["source_customer_id"] for r in g)),1):
        gid=f"GC{n:06d}"; fields=sorted({k for r in members for k in r if k not in {"source_system","source_customer_id","full_name","first_name","last_name","reject_reason"}})
        record={"golden_customer_id":gid}
        for f in ("full_name","first_name","last_name","email","phone","country")+tuple(fields): record[f]=survivor(members,f)
        record["source_member_count"]=len(members); record["mastering_status"]="MASTERED" if len(members)>1 else "SINGLE_SOURCE"; golden.append(record)
        for r in members: xref.append({"golden_customer_id":gid,"source_system":r["source_system"],"source_customer_id":r["source_customer_id"],"is_current":"true"})
    def pair_rows(items,status):
        return [{"source_a":f"{accepted[i]['source_system']}:{accepted[i]['source_customer_id']}","source_b":f"{accepted[j]['source_system']}:{accepted[j]['source_customer_id']}","score":s,"evidence":"|".join(e),"decision":status} for i,j,s,e in items]
    write_csv(out/"customer_standardized.csv",accepted); write_csv(out/"customer_rejects.csv",rejects)
    write_csv(out/"match_candidates.csv",pair_rows(matched,"AUTO_MATCH")); write_csv(out/"stewardship_review.csv",pair_rows(review,"MANUAL_REVIEW"))
    write_csv(out/"golden_customer.csv",golden); write_csv(out/"customer_xref.csv",xref)
    summary={"run_timestamp_utc":datetime.now(timezone.utc).isoformat(),"input_records":len(raw),"accepted_records":len(accepted),"rejected_records":len(rejects),"auto_match_pairs":len(matched),"stewardship_candidate_pairs":len(review),"golden_records":len(golden),"xref_records":len(xref),"duplicate_reduction":len(accepted)-len(golden),"reconciliation_pass":len(raw)==len(accepted)+len(rejects),"note":"Sample-only metrics; not a production scale benchmark."}
    (out/"run_summary.json").write_text(json.dumps(summary,indent=2),encoding="utf-8"); return summary

if __name__=="__main__":
    p=argparse.ArgumentParser(); p.add_argument("--input",action="append",required=True); p.add_argument("--output",default="output/mdm_run"); a=p.parse_args()
    print(json.dumps(run(a.input,a.output),indent=2))
