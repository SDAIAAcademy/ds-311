# %% [markdown]
# # Lab 3.2 · Warning and blocking rules
#
# Day 3 · Session 2 (Rules with severity) · 25 min · AI-tutor: an assistant may explain a SQL error,
# not write the rules.
#
# A rule is a query that returns the failing rows, a threshold its owner accepts, and a severity:
# **warn** (log and go on), **quarantine** (set the failing rows aside; stop if there are too many) or
# **block** (stop before anything is published). You implement four rules of the set of a consumer
# protection office (the case organisation), run the
# whole set on the seeded tables, show that every seeded defect is caught, and show that the same
# rules raise no alarm on clean tables.
#
# **Reference state.** `data/sources/` (seeded) and `data/sources_clean/` (the same extract without
# defects); the reference rule set in `pipeline/rules.py`; the trainer's list of seeded defects in
# `data/reference/seeded_defects.json`.
#
# **Tasks**
# - [ ] 1 · A rule as a query that returns failing rows (5')
# - [ ] 2 · The rule set with thresholds and severities (9')
# - [ ] 3 · Every seeded defect caught (6')
# - [ ] 4 · No alarm on the clean tables (5')
# - [ ] ✱ Stretch · A schema declared at read, with a reject table

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ds-311.git"
    if not Path("/content/ds-311").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ds-311"], check=True)
    os.chdir("/content/ds-311/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("_tools").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())
sys.path.insert(0, os.path.join(os.getcwd(), "pipeline"))

import copy
import json
import pandas as pd
import office as B
import steps
from rules import RULES as REFERENCE_RULES

pd.set_option("display.width", 160)


def load(kind: str):
    con = steps.connect()
    steps.extract(con, B.DATA / kind, B.DATA / kind / "regions.csv", "2026-09-05")
    return con


seeded = load("sources")
print({t: steps.count(seeded, t) for t in ("complaints", "actions", "merchants", "regions")})

# %% [markdown]
# ## 1 · A rule as a query that returns failing rows (5')
#
# Every table has a row id, `rid`. A rule's query returns the `rid` of each failing row, nothing else,
# so the same query counts failures, lists them and moves them to quarantine.
#
# ✏️ **Exercise** · Write the query of K01: "a complaint is closed on or after the day it was
# received" (`closed_date` may be empty; dates are text in `YYYY-MM-DD`).

# %%
try:
    # BEGIN SOLUTION
    K01_SQL = ("SELECT rid FROM complaints WHERE coalesce(closed_date, '') <> '' "
               "AND TRY_CAST(closed_date AS DATE) < TRY_CAST(received_date AS DATE)")
    # END SOLUTION
except NotImplementedError:
    K01_SQL = next(r["sql"] for r in REFERENCE_RULES if r["id"] == "K01")
print("K01 fails on", seeded.execute(f"SELECT count(*) FROM ({K01_SQL})").fetchone()[0], "rows")

# %% [markdown]
# ## 2 · The rule set with thresholds and severities (9')
#
# `RULES` starts as a copy of the reference set with three queries removed: uniqueness of the id
# (U01), the batch-level accuracy rule on monthly medians (A02), and orphan actions (I01).
#
# ✏️ **Exercise** · Write the three queries, then `run_rules(con, rules)` returning one row per rule:
# failing rows, rate, threshold, severity, status (`pass`/`fail`) and the action
# (`none`/`logged`/`quarantined`/`stop`).

# %%
RULES = copy.deepcopy(REFERENCE_RULES)
by_id = {r["id"]: r for r in RULES}
by_id["K01"]["sql"] = K01_SQL
try:
    # BEGIN SOLUTION
    by_id["U01"]["sql"] = ("SELECT rid FROM (SELECT rid, row_number() OVER (PARTITION BY complaint_id ORDER BY rid) AS k "
                           "FROM complaints) WHERE k > 1")
    by_id["A02"]["sql"] = """WITH m AS (SELECT left(received_date, 7) AS mon, channel, median(TRY_CAST(amount_sar AS DOUBLE)) AS med
                                      FROM complaints GROUP BY ALL),
                                  b AS (SELECT channel, median(med) AS base FROM m GROUP BY channel)
                             SELECT c.rid FROM complaints c JOIN m ON left(c.received_date, 7) = m.mon AND c.channel = m.channel
                             JOIN b ON b.channel = m.channel WHERE m.med > 3 * b.base"""
    by_id["I01"]["sql"] = "SELECT rid FROM actions WHERE complaint_id NOT IN (SELECT complaint_id FROM complaints)"
    # END SOLUTION
except NotImplementedError:
    for k in ("U01", "A02", "I01"):
        by_id[k]["sql"] = next(r["sql"] for r in REFERENCE_RULES if r["id"] == k)


def run_rules(con, rules) -> pd.DataFrame:
    rows = []
    for r in rules:
        # BEGIN SOLUTION
        failing = con.execute(f"SELECT count(*) FROM ({r['sql']})").fetchone()[0]
        total = steps.count(con, r["table"])
        rate = failing / total
        status = "pass" if rate <= r["max_rate"] else "fail"
        action = {"warn": "logged", "quarantine": "quarantined", "block": "stop"}[r["severity"]] if failing else "none"
        if r["severity"] == "quarantine" and status == "fail":
            action = "stop"
        if r["severity"] == "block" and status == "pass" and failing:
            action = "logged"
        rows.append(dict(rule=r["id"], dimension=r["dimension"], owner=r["owner"], failing=failing,
                         rate=round(rate, 5), threshold=r["max_rate"], severity=r["severity"], status=status, action=action))
        # END SOLUTION
    return pd.DataFrame(rows).set_index("rule")


try:
    res = run_rules(seeded, RULES)
except NotImplementedError:
    res = pd.DataFrame(B.reference("d3_2_rule_results")["seeded"])
print(res.to_string())
B.check(set(res[res.action == "stop"].index) == {"A01", "A02"}, "the two accuracy rules stop the run; everything else is quarantined or logged")

# %% [markdown]
# 🔍 **Look at** A01 and A02. The row rule catches the large amounts; the batch rule catches the whole
# August app batch, including the small amounts that stayed under SAR 50,000 after the unit error.

# %% [markdown]
# ## 3 · Every seeded defect caught (6')
#
# The trainer's list names each defect and how many rows carry it. A rule set is judged on it:
# every defect caught by at least one rule, with the same count.
#
# ✏️ **Exercise** · Fill `CATCHES`: the rule (or rules) that should catch each defect, then compare.

# %%
defects = json.loads((B.REF / "seeded_defects.json").read_text(encoding="utf-8"))
try:
    # BEGIN SOLUTION
    CATCHES = {"D1_exact_duplicate": ["U01"], "D3_closed_before_received": ["K01"], "D4_halalas": ["A02"],
               "D5_region": ["C01", "V01"], "D6_orphan_action": ["I01"], "D7_category_code": ["V02"],
               "D8_future_date": ["V03"], "D9_registry_duplicate": ["U02"]}
    # END SOLUTION
except NotImplementedError:
    CATCHES = {}
cmp = pd.DataFrame([dict(defect=d, rules="+".join(rs), seeded=defects[d]["count"], caught=int(res.loc[rs, "failing"].sum()))
                    for d, rs in CATCHES.items()], columns=["defect", "rules", "seeded", "caught"]).set_index("defect")
print(cmp.to_string())
print("not in this rule set:", sorted(set(defects) - set(CATCHES)))
B.check(len(cmp) >= 8 and (cmp.caught >= cmp.seeded).all(), "every listed defect caught in full")

# %% [markdown]
# D2, the resubmissions, is not a rule's job: the rows are valid one by one. The pipeline's dedupe step
# removes them on Day 4, and Lab 4.3 shows what a wrong dedupe key does to a published figure.

# %% [markdown]
# ## 4 · No alarm on the clean tables (5')
#
# A rule that fires on good data trains people to ignore it.

# %%
clean = load("sources_clean")
try:
    res_clean = run_rules(clean, RULES)
except NotImplementedError:
    res_clean = pd.DataFrame(B.reference("d3_2_rule_results")["clean"])
print(res_clean[["failing", "status", "action"]].to_string())
B.check((res_clean.failing == 0).all(), "no rule fires on the clean tables")
_ = (B.art("d3_2") / "rule_results.json").write_text(json.dumps({"seeded": json.loads(res.to_json()), "clean": json.loads(res_clean.to_json())}, indent=1), encoding="utf-8")

# %% [markdown]
# ## ✱ Stretch · A schema declared at read, with a reject table
#
# The rules above read every column as text and judge it afterwards. The other way is to declare the
# types when the file is read and keep every row that does not fit in a reject table, with its line,
# its column and the error. Here the app vendor's new export writes one week of amounts as text
# ("SAR 1,613.14"), and five dates are impossible ("2026-02-30").
#
# ✏️ **Exercise** · Load `v2` with `received_date` and `closed_date` as DATE and `amount_sar` as
# DECIMAL(12,2), with `store_rejects = true`. Count the loaded rows and the rejects by column. Then
# count how many of the text amounts the rule set of task 2 would have caught.

# %%
src = B.read("sources_clean/complaints_extract.csv.gz")
week = src[(src.channel == "app") & src.received_date.between("2026-03-01", "2026-03-07")].index
v2 = src.copy()
v2.loc[week, "amount_sar"] = v2.loc[week, "amount_sar"].astype(float).map(lambda a: f"SAR {a:,.2f}")
bad = v2.sample(5, random_state=311).index
v2.loc[bad, "received_date"] = v2.loc[bad, "received_date"].str[:5] + "02-30"
v2_file = B.art("d3_2") / "extract_v2.csv"
v2.to_csv(v2_file, index=False)
try:
    # BEGIN SOLUTION
    import duckdb
    rc = duckdb.connect()
    types = {c: "VARCHAR" for c in v2.columns}
    types.update(received_date="DATE", closed_date="DATE", amount_sar="DECIMAL(12,2)")
    loaded = rc.execute(f"SELECT * FROM read_csv(?, header = true, columns = {types}, store_rejects = true, "
                        "rejects_table = 'rejects', rejects_scan = 'reject_scan')", [str(v2_file)]).df()
    print(len(loaded), "rows loaded of", len(v2))
    print(rc.execute("SELECT column_name, error_type, count(*) AS rows FROM rejects GROUP BY ALL ORDER BY rows DESC").df().to_string(index=False))
    tc = duckdb.connect()
    caught = tc.execute("SELECT count(*) FROM read_csv(?, all_varchar = true, header = true) "
                        "WHERE TRY_CAST(amount_sar AS DOUBLE) > 50000", [str(v2_file)]).fetchone()[0]
    print("text amounts caught by A01 after TRY_CAST:", caught, "(TRY_CAST turns them into NULL, and no rule looks at a NULL amount)")
    # END SOLUTION
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Why does the halala batch need two rules?
#    <details><summary>Answer</summary>Multiplying by 100 pushes only the larger amounts above SAR 50,000; the batch rule on the monthly median by channel catches the whole batch.</details>
# 2. C01 fails on 1.4% of rows with a 3% threshold. What happens?
#    <details><summary>Answer</summary>The rows are quarantined with the rule id and the run goes on; above 3% the run would stop.</details>
# 3. Why run the rules on clean data at all?
#    <details><summary>Answer</summary>To show they do not fire falsely: a rule that cries wolf gets switched off.</details>
#
# **Carry forward.** `pipeline/rules.py` holds the same rule set; Day 4 runs it inside the pipeline.
