"""Run from the task01 folder: python3 src/validate.py"""
import csv, itertools, sys

FIELDS = ["reset", "enable", "input_a", "input_b"]

def evaluate(row):
    for f in FIELDS:
        v = (row.get(f) or "").strip()
        if v == "":
            return f"REJECTED: missing {f}"
        if v not in ("0", "1"):
            return f"REJECTED: {f} must be 0 or 1"
    rst, en, a, b = (int(row[f]) for f in FIELDS)
    return str(int(not rst and en and a and b))

def read(path):
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))

log = []
def say(line):
    print(line); log.append(line)

data = read("input/practice-data.csv")
combos = {tuple(r[f] for f in FIELDS) for r in data}
complete = len(data) == 16 and combos == set(itertools.product("01", repeat=4))
say(f"Coverage: {len(data)} rows, {len(combos)} unique combinations, complete={complete}")

table, passed = [], 0
for r in data:
    obs = evaluate(r); ok = obs == r["expected_output"]; passed += ok
    say(f"{r['case_id']} rst={r['reset']} en={r['enable']} a={r['input_a']} b={r['input_b']} "
        f"expected={r['expected_output']} observed={obs} {'PASS' if ok else 'FAIL'}")
    table.append({**{k: r[k] for k in ["case_id"] + FIELDS}, "output_y": obs})
say(f"Full table: {passed}/{len(data)} passed")

bad = {r["case_id"]: r for r in read("input/synthetic-invalid-inputs.csv")}
rows = {r["case_id"]: r for r in data}
cases = [
    ("T01", "Normal input", rows["T08"], "1", "T08"),
    ("T02", "Missing or empty input", bad["S01"], "REJECTED: missing input_a", "S01"),
    ("T03", "Constraint violation", bad["S02"], "REJECTED: input_a must be 0 or 1", "S02"),
]
results = []
for tid, name, row, exp, src in cases:
    obs = evaluate(row); status = "PASS" if obs == exp else "FAIL"
    say(f"VALIDATION {tid} ({name}, source {src}): expected={exp} | observed={obs} | {status}")
    results.append(dict(test_id=tid, test_case=name, expected=exp, observed=obs, pass_fail=status,
                        evidence=f"evidence/test_log.txt line 'VALIDATION {tid}' (input {src})"))

def write(path, rs):
    with open(path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=rs[0].keys()); w.writeheader(); w.writerows(rs)

write("output/truth-table.csv", table)
write("output/validation-results.csv", results)
open("evidence/test_log.txt", "w").write("\n".join(log) + "\n")
sys.exit(0 if complete and passed == len(data) and all(r["pass_fail"] == "PASS" for r in results) else 1)
