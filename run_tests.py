"""Run the three validation cases. Run from the task01 folder: python scripts/run_tests.py"""
import csv, os, subprocess, sys

CASES = [
    ("T01", "Normal input", "input/practice-data.csv", 0,
     "OK: read 24 records, wrote 3 assets", "Accepted; 24 records become 3 assets"),
    ("T02", "Missing or empty input", "tests/synthetic_missing_asset.csv", 1,
     "line 2: missing or extra values ['asset']", "Rejected; blank asset reported; no output"),
    ("T03", "Constraint violation", "tests/synthetic_bad_severity.csv", 1,
     "line 2: bad severity 'critical'", "Rejected; invalid severity reported; no output"),
]

results = []
for tid, name, src, code, text, expected in CASES:
    out = "output/asset_register.csv" if tid == "T01" else f"output/{tid}_should_not_exist.csv"
    p = subprocess.run([sys.executable, "scripts/build_register.py", src, out],
                       capture_output=True, text=True)
    observed = (p.stdout + p.stderr).strip()
    ok = p.returncode == code and text in observed and (code == 0 or not os.path.exists(out))
    log = f"evidence/{tid}.log"
    with open(log, "w", encoding="utf-8") as f:
        f.write(f"command: python scripts/build_register.py {src} {out}\n"
                f"exit code: {p.returncode}\noutput: {observed}\n"
                f"output file exists: {os.path.exists(out)}\n")
    results.append([tid, name, expected, observed, "PASS" if ok else "FAIL", log])
    print(tid, results[-1][4], observed)

with open("validation-results.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"])
    w.writerows(results)
