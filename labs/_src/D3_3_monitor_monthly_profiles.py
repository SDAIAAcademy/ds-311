# %% [markdown]
# # Lab 3.3 · A monitor for the defects no rule names
#
# Day 3 · Session 3 (Profile monitoring for unknown defects) · 25 min · AI-tutor: an assistant may
# explain a pandas error, not choose the limits or name the causes.
#
# The rules of Lab 3.2 catch the defects someone thought of. The September 2026 delivery passes every
# one of them, and it is still wrong in three ways. You profile every month as a row of numbers per
# channel, set limits from twelve normal months, read a stability index for the category mix, and
# take each alert back to its cause with the upstream change log.
#
# **Reference state.** `data/sources_clean/complaints_extract.csv.gz` (September 2025 to August 2026,
# the baseline months), `data/monitoring/delivery_2026_09.csv.gz` (the new delivery, extracted on
# 2026-10-05) and `data/monitoring/upstream_changes.csv` (what the producers announced).
#
# **Tasks**
# - [ ] 1 · A monthly profile per channel (6')
# - [ ] 2 · A baseline and control limits (7')
# - [ ] 3 · A stability index for the category mix (5')
# - [ ] 4 · From alert to cause (7')
# - [ ] ✱ Stretch · How many alerts would the normal months have raised?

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

import json
import numpy as np
import pandas as pd
import office as B
import steps
from rules import RULES

pd.set_option("display.width", 160)
base = B.read("sources_clean/complaints_extract.csv.gz")
sept = B.read("monitoring/delivery_2026_09.csv.gz")
changes = B.read("monitoring/upstream_changes.csv")
both = pd.concat([base, sept], ignore_index=True)
both["month"] = both.received_date.str[:7]
print(len(base), "baseline rows,", len(sept), "rows in the September delivery")

# %% [markdown]
# First, the rules. The complaint rules of Lab 3.2 run on the September delivery exactly as they ran
# on the August extract.

# %%
con = steps.connect()
con.execute("CREATE TABLE params AS SELECT DATE '2026-10-05' AS extract_date")
con.execute("CREATE TABLE complaints AS SELECT row_number() OVER () AS rid, * FROM read_csv(?, all_varchar = true, header = true)",
            [str(B.DATA / "monitoring" / "delivery_2026_09.csv.gz")])
con.execute("CREATE TABLE regions AS SELECT * FROM read_csv(?, all_varchar = true, header = true)",
            [str(B.DATA / "sources_clean" / "regions.csv")])
rule_check = pd.DataFrame([dict(rule=r["id"], dimension=r["dimension"],
                                failing=con.execute(f"SELECT count(*) FROM ({r['sql']})").fetchone()[0])
                           for r in RULES if r["table"] == "complaints"])
print(rule_check.to_string(index=False))
B.check(rule_check.failing.sum() == 0, "every complaint rule passes on the September delivery")

# %% [markdown]
# ## 1 · A monthly profile per channel (6')
#
# A profile turns one month of one channel into numbers that can be compared with other months:
# the row count, the share of empty values in three columns, the share of each category, and the
# median amount.
#
# ✏️ **Exercise** · Write `profile(g)` for one month and channel. Return a Series with `rows`,
# `missing:merchant_ref`, `missing:region_code`, `missing:closed_date`, `share:<CATEGORY>` for the
# six categories of `B.CATS`, and `median_amount`. Empty text counts as missing.

# %%
def profile(g: pd.DataFrame) -> pd.Series:
    # BEGIN SOLUTION
    out = {"rows": len(g)}
    for c in ["merchant_ref", "region_code", "closed_date"]:
        out[f"missing:{c}"] = (g[c].str.strip() == "").mean()
    for k in B.CATS:
        out[f"share:{k}"] = (g.category_code == k).mean()
    out["median_amount"] = g.amount_sar.astype(float).median()
    return pd.Series(out)
    # END SOLUTION


try:
    prof = both.groupby(["month", "channel"])[list(base.columns)].apply(profile)
    long = prof.stack().rename("value").reset_index().rename(columns={"level_2": "metric"})
except NotImplementedError:
    long = B.read("reference/d3_3_profile.csv", dtype={"value": float})
print(long.metric.nunique(), "metrics x", long.channel.nunique(), "channels x", long.month.nunique(), "months")
print(long[(long.channel == "app") & (long.metric == "missing:merchant_ref")].round(3).to_string(index=False))

# %% [markdown]
# ## 2 · A baseline and control limits (7')
#
# The twelve months before September are the baseline. For each channel and metric, the limits are
# the baseline mean plus or minus three standard deviations of the monthly values. A value outside
# its limits is an alert; the z-score says how far outside.
#
# ✏️ **Exercise** · Write `limits(long, k)` returning one row per channel and metric with `mean`,
# `sd`, `lo`, `hi`, the September `value`, `z` and `alert`.

# %%
def limits(long: pd.DataFrame, k: float = 3.0) -> pd.DataFrame:
    # BEGIN SOLUTION
    bl = long[long.month < "2026-09"].groupby(["channel", "metric"]).value.agg(mean="mean", sd="std")
    new = long[long.month == "2026-09"].set_index(["channel", "metric"]).value
    t = bl.join(new)
    t["lo"], t["hi"] = t["mean"] - k * t.sd, t["mean"] + k * t.sd
    t["z"] = (t.value - t["mean"]) / t.sd
    t["alert"] = (t.value < t.lo) | (t.value > t.hi)
    return t.reset_index()
    # END SOLUTION


try:
    lim = limits(long)
except NotImplementedError:
    lim = pd.DataFrame(B.reference("d3_3_limits"))
alerts = lim[lim.alert].sort_values("z", key=abs, ascending=False)
print(alerts.round(3).to_string(index=False))
print(f"{len(lim)} metrics watched, {len(alerts)} alerts")
B.check(len(alerts) == 5, "five metrics are outside their three-standard-deviation limits")

# %% [markdown]
# 🔍 **Look at** the alerts. Which ones move together? Two are in the same channel's category mix,
# one is a row count, and one is small and in the "good" direction.

# %% [markdown]
# ## 3 · A stability index for the category mix (5')
#
# Six category shares can give any number of alerts, from none to six. A population stability index (PSI) gives one number for
# the whole mix: the sum over categories of (new share - baseline share) x ln(new share / baseline share).
# There is no universal limit: set it from the baseline, by computing each normal month against the
# other eleven.
#
# ✏️ **Exercise** · Write `psi(new, old)` for two Series of shares over the same categories.

# %%
def psi(new: pd.Series, old: pd.Series) -> float:
    # BEGIN SOLUTION
    p, q = new.clip(lower=1e-4), old.clip(lower=1e-4)
    return float(((p - q) * np.log(p / q)).sum())
    # END SOLUTION


def shares(df):
    return df.category_code.value_counts(normalize=True).reindex(B.CATS).fillna(0.0)


rows = []
for ch in ["app", "web", "call_centre", "email"]:
    b = both[(both.channel == ch) & (both.month < "2026-09")]
    try:
        normal = [psi(shares(b[b.month == m]), shares(b[b.month != m])) for m in sorted(b.month.unique())]
        rows.append(dict(channel=ch, psi_september=round(psi(shares(both[(both.channel == ch) & (both.month == "2026-09")]), shares(b)), 4),
                         largest_normal_month=round(max(normal), 4)))
    except NotImplementedError:
        rows = B.reference("d3_3_psi")
        break
psi_t = pd.DataFrame(rows)
print(psi_t.to_string(index=False))
app_row = psi_t[psi_t.channel == "app"].iloc[0]
B.check(app_row.psi_september > 5 * app_row.largest_normal_month, "the app's category mix moved far more than in any normal month")

# %% [markdown]
# ## 4 · From alert to cause (7')
#
# An alert says where to look, not what happened. Split each alert by day, find the first day it
# appears, and match that day with the change log. Then decide, for each alert, the cause and what
# happens to the published figures.
#
# A day holds about 37 app complaints, not 1,100, so a daily share needs a wider limit: the baseline
# share p plus 3 x sqrt(p x (1 - p) / n), with n the rows of that day.
#
# ✏️ **Exercise** · Compute the daily share of empty `merchant_ref` and of `DELIVERY` in the app
# channel, the first day each is above its daily limit, and the last day in each channel's file.
# Then fill `CAUSES`: one entry per alert, with the cause (`release`, `late source` or `chance`).

# %%
app = sept[sept.channel == "app"]
try:
    # BEGIN SOLUTION
    daily = app.groupby("received_date").agg(n=("complaint_id", "size"),
                                              missing_ref=("merchant_ref", lambda s: (s == "").mean()),
                                              delivery=("category_code", lambda s: (s == "DELIVERY").mean()))
    p = lim.set_index(["channel", "metric"])["mean"]
    first = {}
    for col, metric in (("missing_ref", "missing:merchant_ref"), ("delivery", "share:DELIVERY")):
        pm = p["app", metric]
        daily[col + "_hi"] = pm + 3 * np.sqrt(pm * (1 - pm) / daily.n)
        first[col] = daily.index[daily[col] > daily[col + "_hi"]].min()
    last_day = sept.groupby("channel").received_date.max()
    # END SOLUTION
except NotImplementedError:
    ref = B.reference("d3_3_causes")
    daily, first, last_day = None, ref["first_day"], pd.Series(ref["last_day"])
if daily is not None:
    print(daily.round(2).head(10).to_string())
print("first day over the limit:", first)
print("last day in each file:", last_day.to_dict())
print(changes.to_string(index=False))

# %%
try:
    # BEGIN SOLUTION
    CAUSES = {("app", "missing:merchant_ref"): "release", ("app", "share:DELIVERY"): "release",
              ("app", "share:REFUND"): "release", ("call_centre", "rows"): "late source",
              ("web", "missing:closed_date"): "chance"}
    # END SOLUTION
except NotImplementedError:
    CAUSES = {}
alerts = alerts.assign(cause=[CAUSES.get((c, m), "?") for c, m in zip(alerts.channel, alerts.metric)])
print(alerts[["channel", "metric", "mean", "value", "z", "cause"]].round(3).to_string(index=False))
B.check(first.get("missing_ref") == "2026-09-08" and first.get("delivery") == "2026-09-08", "both app alerts start on 8 September, the day of the release")
B.check(set(alerts.cause) == {"release", "late source", "chance"}, "three causes behind five alerts")

# %% [markdown]
# 🔍 **Decide** with the owners. The release makes the app's per-merchant and per-category figures
# wrong from 8 September: the head of market monitoring holds them and the portal product owner fixes
# the screen. The call-centre file stops on 19 September: the September rate waits for the rest, or is
# published with its completeness stated (Day 4). The web alert is a small move in the harmless
# direction with no change behind it: log it and watch October.

# %%
out = B.art("d3_3")
long.to_csv(out / "profile.csv", index=False)
(out / "limits.json").write_text(lim.round(6).to_json(orient="records", indent=1), encoding="utf-8")
(out / "psi.json").write_text(psi_t.to_json(orient="records", indent=1), encoding="utf-8")
_ = (out / "causes.json").write_text(json.dumps({"first_day": {k: str(v) for k, v in first.items()},
                                                 "last_day": {k: str(v) for k, v in last_day.items()}}, indent=1), encoding="utf-8")

# %% [markdown]
# ## ✱ Stretch · How many alerts would the normal months have raised?
#
# Treat each baseline month in turn as "new" and the other eleven as its baseline. Count the alerts at
# two and at three standard deviations. With 44 metrics a month, what does each limit cost in false
# alarms?

# %%
try:
    # BEGIN SOLUTION
    b = long[long.month < "2026-09"]
    counts = {2: 0, 3: 0}
    for m in sorted(b.month.unique()):
        rest = b[b.month != m].groupby(["channel", "metric"]).value.agg(["mean", "std"])
        z = ((b[b.month == m].set_index(["channel", "metric"]).value - rest["mean"]) / rest["std"]).abs()
        for k in counts:
            counts[k] += int((z > k).sum())
    print({f"{k} SD": f"{v} alerts in 12 normal months" for k, v in counts.items()})
    # END SOLUTION
except NotImplementedError:
    print("stretch not done")

# %% [markdown]
# ## Checkpoint
#
# 1. Every rule passed on the September delivery. Why did the monitor still find three problems?
#    <details><summary>Answer</summary>Each row was valid: an empty merchant id is allowed and DELIVERY is a valid code. The defects show only in the shares and counts of the month compared with normal months.</details>
# 2. Why set the PSI limit from the baseline months instead of a fixed number?
#    <details><summary>Answer</summary>How much a mix moves by chance depends on the volume and the categories; the normal months show how large a move is ordinary for this channel.</details>
# 3. Why is the web alert not treated like the others?
#    <details><summary>Answer</summary>It is small, in the harmless direction, and matches no change; with 44 metrics a month, a chance alert now and then is expected.</details>
#
# **Carry forward.** `artifacts/d3_3/limits.json`; Day 4 asks what the pipeline should publish when a
# source arrives late.
