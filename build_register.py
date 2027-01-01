"""Build an asset register from the practice data.
Usage: python build_register.py INPUT.csv OUTPUT.csv
"""
import csv, re, sys

FIELDS = ["event_id", "asset", "service", "severity", "event_type", "decision"]
SEVERITY = {"low", "medium", "high"}
DECISION = {"allow", "deny", "review"}

def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            raise ValueError(f"header must be {FIELDS}, got {reader.fieldnames}")
        rows = list(reader)
    if not rows:
        raise ValueError("no data rows")
    errors, seen = [], set()
    for line, r in enumerate(rows, start=2):
        blank = [k for k in FIELDS if not (r[k] or "").strip()]
        if blank or None in r:
            errors.append(f"line {line}: missing or extra values {blank}")
            continue
        if not re.fullmatch(r"LAB-\d{2}", r["asset"]):
            errors.append(f"line {line}: bad asset '{r['asset']}'")
        if r["severity"] not in SEVERITY:
            errors.append(f"line {line}: bad severity '{r['severity']}'")
        if r["decision"] not in DECISION:
            errors.append(f"line {line}: bad decision '{r['decision']}'")
        if r["event_id"] in seen:
            errors.append(f"line {line}: duplicate event_id '{r['event_id']}'")
        seen.add(r["event_id"])
    if errors:
        raise ValueError("; ".join(errors))
    return rows

def build(rows):
    register = []
    for asset in sorted({r["asset"] for r in rows}):
        mine = [r for r in rows if r["asset"] == asset]
        register.append({
            "asset_id": asset,
            "owner": "NOT SUPPLIED",
            "services_seen": "; ".join(sorted({r["service"] for r in mine})),
            "event_count": len(mine),
            "high_severity_events": sum(r["severity"] == "high" for r in mine),
            "events_marked_review": sum(r["decision"] == "review" for r in mine),
            "source_event_ids": "; ".join(r["event_id"] for r in mine),
        })
    return register

def main(src, dst):
    try:
        rows = load(src)
    except (ValueError, OSError) as e:
        print(f"REJECTED: {e}")
        return 1
    register = build(rows)
    with open(dst, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(register[0]))
        w.writeheader()
        w.writerows(register)
    print(f"OK: read {len(rows)} records, wrote {len(register)} assets")
    return 0

if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
