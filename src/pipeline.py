"""Synthetic banking customer ETL and golden-record reference pipeline."""
import argparse, csv, json
from pathlib import Path
from collections import defaultdict
from src.standardize import normalize_name, normalize_email, normalize_phone, normalize_date

REQUIRED = ("source_system", "source_customer_id", "full_name")

def read_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def standardize(rows):
    accepted, rejected = [], []
    for row in rows:
        r = dict(row)
        errors = [c for c in REQUIRED if not (r.get(c) or "").strip()]
        r["full_name"] = normalize_name(r.get("full_name"))
        r["email"] = normalize_email(r.get("email"))
        r["phone"] = normalize_phone(r.get("phone"))
        r["date_of_birth"] = normalize_date(r.get("date_of_birth"))
        if errors or not r["full_name"]:
            r["reject_reason"] = "MISSING_OR_INVALID:" + ",".join(errors or ["full_name"])
            rejected.append(r)
        else:
            accepted.append(r)
    return accepted, rejected

def build_golden(rows):
    groups = defaultdict(list)
    for row in rows:
        key = row["email"] or "NO_EMAIL:{}:{}".format(row["source_system"], row["source_customer_id"])
        groups[key].append(row)
    golden = []
    precedence = {"CORE": 1, "DIGITAL": 2, "LENDING": 3, "CARDS": 4}
    for idx, members in enumerate((groups[k] for k in sorted(groups)), start=1):
        ordered = sorted(members, key=lambda x: precedence.get(x["source_system"].upper(), 99))
        chosen = {field: next((m.get(field, "") for m in ordered if m.get(field)), "")
                  for field in ("full_name", "email", "phone", "date_of_birth", "city", "state")}
        golden.append({"golden_customer_id": "GC{:06d}".format(idx), **chosen,
            "source_member_count": len(members),
            "source_cross_references": ";".join("{}:{}".format(m["source_system"], m["source_customer_id"]) for m in members)})
    return golden

def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        path.write_text("", encoding="utf-8")
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

def run(input_path, output_dir):
    rows = read_rows(input_path)
    accepted, rejected = standardize(rows)
    golden = build_golden(accepted)
    out = Path(output_dir)
    write_csv(out / "customer_standardized.csv", accepted)
    write_csv(out / "customer_rejects.csv", rejected)
    write_csv(out / "golden_customer.csv", golden)
    summary = {"input_count": len(rows), "accepted_count": len(accepted),
        "rejected_count": len(rejected), "golden_record_count": len(golden),
        "source_to_golden_reduction": len(accepted) - len(golden),
        "reconciliation_status": "PASS" if len(rows) == len(accepted) + len(rejected) else "FAIL"}
    (out / "reconciliation.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", default="output")
    args = parser.parse_args()
    print(json.dumps(run(args.input, args.output), indent=2))
