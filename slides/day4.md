---
course: "Data Quality, Labelling and Pipelines for Analysis"
code: "DS-311"
version: "2027.5.0"
deck: "day4"
day: 4
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-311/slides/day4.html"
---

# Data Quality, Labelling and Pipelines for Analysis

## Day 4: Pipelines for analysis

Package the preparation as a gated, traceable pipeline

#### [day4#title] Pipelines for analysis

*SDAIA Academy · Data Quality, Labelling and Pipelines for Analysis*

Day 4: Package the preparation as a gated, traceable pipeline

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-311

#### [day4#review-day3] What should the producer's change do to the contract?

*Review of Day 3*

**Question:** The data engineer renames `region_code` to `region` in the prepared table, to match another system. The contract lists `region_code` as required. What should happen?

- A. The contract passes: the data is the same
- B. The contract passes with a warning; the version goes to 1.1.0
- C. The head of market monitoring updates her report the morning it breaks
- D. The contract fails; the change waits for a 2.0.0 contract both agree

#### [day4#agenda] Pipelines for analysis

*Today*

- **Session 1 · From notebook to pipeline**: Hidden state out, steps with explicit inputs and outputs in, a run log, a lock file, and the same bytes twice
- **Session 2 · Gates and late sources**: Rules run inside the pipeline: warnings logged, bad rows quarantined, publication stopped by a blocking rule, and a late source either waited for or stated
- **Session 3 · Lineage and a changed figure**: Run logs and lineage events show which change moved a published figure, one change at a time
- **Session 4 · Handing over prepared data**: The preparation section of a datasheet, with every number traceable to a run

### Session 1: From notebook to pipeline

#### [day4#s1] From notebook to pipeline

*Session 1*

- Find the hidden state that makes a notebook give different results
- Write preparation steps as functions with explicit inputs and outputs
- Show with a run log and a hash that two runs give the same table

Course map: Day 4 of 4, session 1 of 4

#### [day4#notebook-twice] Same notebook, same extract: do we get the same tables?

*The old notebook, run on Monday and on Tuesday*

A hash is a short fingerprint of a file: same bytes, same hash.

| File | Monday | Tuesday |  |
| --- | --- | --- | --- |
| complaints_prepared.csv | `1fdbe892…` | `6796c999…` | different |
| monthly_rate.csv | `001a5f51…` | `56adaf2e…` | different |
| category_by_region.csv | `1cdc3da2…` | `1cdc3da2…` | same, today |

On Tuesday one cell was re-run after a comment was edited. Nothing else changed.

#### [day4#four-causes] Four ways a notebook stops being repeatable

*Why Tuesday differed*

Hidden state: anything that changes the result but is not written down as an input.

- **The clock.** A `prepared_at` column from `now()`: every run is new bytes.
- **State changed in place.** Population multiplied by 1.01 inside a cell: run it twice, grow twice.
- **Unseeded randomness.** A shuffle before keeping the first copy: a different copy each run.
- **Unordered iteration.** Columns from a set of strings: the order follows Python's hash seed.

> **What goes wrong.** None of the four raises an error; the figure is simply different, and nobody can say which one is right.

#### [day4#steps-explicit] Each step names its inputs and outputs and returns its counts

*From cells to steps*

1. **extract** four files → tables with a row id
2. **gate** a check that can stop the run
3. **clean** types, trimmed text
4. **dedupe** repeats of one complaint removed
5. **enrich** merchant, region, days to close
6. **publish** written last, renamed into place

Every step returns `rows_in`, `rows_out` and its parameters: the record of the run.

#### [day4#run-log] A run log answers "what made this table?" months later

*The runner's record*

```json
// file: run_log.json
{"run_id": "lab41", "extract_date": "2026-09-05",
 "code_version": "4f8d7d5",
 "lock_file_sha256": "…", "duckdb": "2.0.0",
 "inputs":  {"complaints_extract.csv.gz": "…"},
 "steps": [{"step": "dedupe", "rows_in": 30000,
            "rows_out": 30000, "params": {…}}],
 "rules": [...], "contract": {"checks": 23},
 "outputs": {"complaints_prepared.csv":
             "26132fbc707b22b3"}}
```

**same bytes** two runs a second apart wrote identical tables

- **Pinned versions.** A lock file fixes the exact version of every package, here DuckDB 2.0.0; the log records which one ran.

#### [day4#checkpoint-1] Which change makes the step repeatable and explainable?

*Checkpoint*

**Question:** A dedupe cell shuffles the complaints with `df.sample(frac=1)`, then keeps the first copy of each customer, merchant and product. Two runs keep different copies. Which fix is repeatable and tells readers which copy is kept?

- A. Sort by received date and complaint id, then keep the first: a rule anyone can state
- B. Add `random_state=1` to the shuffle
- C. Run the cell only once per month
- D. Remove the dedupe step

#### [day4#lab-4-1] Steps, a runner and a lock file

Lab 4.1 · 25 min

Find four sources of nondeterminism in a preparation notebook, rewrite it as steps with a runner that writes a run log, and show two runs give the same bytes with the versions the lock file pins.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-311/blob/main/labs/D4_1_convert_preparation_notebook.ipynb)

- [ ] Four sources of nondeterminism (5 min)
- [ ] Steps with explicit inputs and outputs (9 min)
- [ ] A runner that writes a run log (6 min)
- [ ] Two runs, the same bytes, the pinned versions (5 min)
- [ ] ✱ Stretch: A task runner for the steps

### Session 2: Gates and late sources

#### [day4#s2] Gates and late sources

*Session 2*

- Quarantine failing rows with the rule that caught them
- Stop the pipeline on a blocking rule before anything is published
- Decide what a scheduled build does when a source is late: wait, publish with its completeness stated, or revise
- Show from a clean checkout that a run passes on clean data and fails on a seeded defect

Course map: Day 4 of 4, session 2 of 4

#### [day4#gates-in-pipeline] Two gates stand between the extract and the published table

*Between the extract and the reader*

1. **extract**
2. **Gate 1 · rules** quarantine rows; stop on a block
3. **clean · dedupe · enrich**
4. **Gate 2 · contract** stop if the table breaks it
5. **publish**

> **Exit codes.** 0 published; 2 stopped, nothing written to `published/`, the run log says why.

#### [day4#quarantine-order] Why does one rule count 970 orphans, or 150?

*One rule, one extract*

- **970** orphan actions when each rule deletes before the next runs
- **150** orphan actions when all rules judge the untouched tables

Deleting a quarantined complaint orphans its actions, so the next rule judges a different table. Judge every rule before deleting anything.

#### [day4#seeded-vs-corrected] What does the pipeline publish from each extract?

*Three extracts of the same month, one pipeline*

| Extract | Exit | Published | Quarantined |
| --- | --- | --- | --- |
| Seeded, amounts in halalas | 2 | nothing; blocked by A01 and A02 | counted in the run log only |
| Corrected by the vendor (÷ 100) | 0 | 29,154 complaints | 915 complaints, 150 actions |
| Clean | 0 | 30,000 complaints | none |

#### [day4#clean-checkout] Run it from a clean checkout, not from your own folder

*Evidence that it works*

- `git clone` into an empty folder, then run there.
- A forgotten file or a package only you have breaks the clone, not your folder.
- In the lab, the clone published the **same bytes** as the working folder, and stopped on the seeded extract.
- Continuous integration (CI) does the same on every push.

```yaml
# file: pipeline/ci/pipeline.yml
- run: uv sync --locked
- run: uv run run.py --raw ../data/sources_clean ...
- run: |
    uv run run.py --raw ../data/sources ...
    test $? -eq 2
```

#### [day4#late-source] How much of August did the 5 September build hold?

*The build of 5 September*

- **2,721** August complaints in the extract of 5 September
- **2,981** August complaints by 5 October: 260 more, received 20 to 31 August
- **91%** of August was in the published figure

> **What goes wrong.** A scheduled build cannot tell "no complaints" from "not arrived yet": both are fewer rows, and every gate passes. This is a late source.

#### [day4#late-choices] Wait, publish with the completeness stated, or revise later

*Decide before the build runs*

| Choice | When it fits | What the published figure says |
| --- | --- | --- |
| Wait | the figure triggers an action that is hard to undo | "August: published once the call-centre file is complete" |
| Publish, with completeness | readers can use a provisional figure, one marked as likely to change | "R04, August: 48.06, provisional: about 91% of the expected complaints" |
| Revise later | a later run brings the late rows | "Revised on 5 October from 48.06: 30 late complaints added" |

Completeness of a source: rows received against the rows its normal months lead you to expect, or the last day received against the last day of the period.

#### [day4#checkpoint-2] What does the report show after a blocked run?

*Checkpoint*

**Question:** The October run stops on A02: a channel's median amount more than tripled. Market monitoring's monthly report reads `published/monthly_rate.csv`. What does it show the next morning?

- A. October's figures, with the bad channel removed
- B. Nothing: the file is deleted
- C. September's figures, unchanged, while the run log says why October stopped
- D. October's figures with a warning in the log

#### [day4#checkpoint-late] The call-centre file stops on the 19th

*Checkpoint*

**Question:** The build runs on 5 October and every gate passes, but the call-centre file holds September complaints only up to the 19th. The call centre is about 18% of a month's complaints. What should the published September figure do?

- A. Be published as usual, because every gate passed
- B. Be marked provisional, stating the call-centre file is about 63% complete, and be revised when the rest arrives
- C. Fill the 11 missing days with the call centre's daily average
- D. Leave out the call-centre channel for September

#### [day4#lab-4-2] Quarantine and block

Lab 4.2 · 25 min

Add the rules to the pipeline so it quarantines bad rows and stops on a blocking rule, run it from a clean checkout on a clean extract and on the August batch, and decide whether a month with a late source is published as provisional.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-311/blob/main/labs/D4_2_make_pipeline_quarantine.ipynb)

- [ ] Quarantine rows with a reason (6 min)
- [ ] Stop on a blocking rule; publish only after every gate (6 min)
- [ ] From a clean checkout: pass on clean, fail on the defect (6 min)
- [ ] The CI workflow that runs it (3 min)
- [ ] A late source: provisional or not (4 min)
- [ ] ✱ Stretch: A warning that becomes a block after three runs

### Session 3: Lineage and a changed figure

#### [day4#s3] Lineage and a changed figure

*Session 3*

- Read run logs and lineage events to list what changed between two runs
- Attribute a changed figure to each change by recomputing one change at a time
- Write an incident note with root cause, affected outputs and correction

Course map: Day 4 of 4, session 3 of 4

#### [day4#which-is-right] "Which figure for R04 in August is right: 48.06 or 39.14?"

*A stakeholder asks*

- **48.06** complaints per 100,000, published in September (run A)
- **39.14** the same month, republished in October (run B)

> **What goes wrong.** Answering "the newer one" because it has more data and newer code.

#### [day4#what-changed] Three things changed between the runs

*Two run logs, side by side*

| What | Run A, September | Run B, October |
| --- | --- | --- |
| Extract rows | 30,240 | 30,500 |
| Regions table | 2026.1 | 2026.2 (R04 population +5.5%) |
| Dedupe key: the fields that make two rows one complaint | complaint id | customer, merchant, day |
| Code | a41c2e7 | c9d05b3 "dedupe on customer, merchant and day" |

#### [day4#lineage-event] A lineage event records which job ran, on what, with which parameters

*One event per step and run*

```json
// file: run_b/lineage.jsonl, the dedupe step
{"eventType": "COMPLETE",
 "eventTime": "2026-10-05T06:02:00Z",
 "producer": "https://github.com/SDAIAAcademy/ds-311",
 "schemaURL": "https://openlineage.io/spec/2-0-2/
   OpenLineage.json#/$defs/RunEvent",
 "run": {"runId": "run_b-dedupe",
   "facets": {"code_version": "c9d05b3",
     "params": {"key": ["customer_key",
       "merchant_name_raw", "received_date"]}}},
 "job": {"namespace": "complaints-prep",
         "name": "dedupe"},
 "inputs":  [{"name": "complaints_clean",
              "facets": {"rows": 30500}}],
 "outputs": [{"name": "complaints_dedupe",
              "facets": {"rows": 28371}}]}
```

- **Job**: the step. **Run**: this execution, with its code version and parameters.
- **Datasets**: what it read and wrote, with row counts.
- Set run A's five events beside run B's: two parameters changed, dedupe's key and the regions version.

#### [day4#one-at-a-time] Which change caused the fall?

*R04 in August, recomputed after each change*

| Item | Value |
| --- | --- |
| September run | 48.06 |
| + late arrivals | 52.90 |
| + new population | 50.15 |
| + new dedupe key | 39.14 |

Giving each change its share is attribution. The new key dropped 72 complaints; only 2 were the same complaint sent again.

#### [day4#dedupe-key] A dedupe key is a claim about what counts as the same complaint

*What counts as one complaint*

- **Exact duplicates.** The same complaint id twice: the export wrote a row again. Rule U01 quarantines the second copy.
- **Resubmissions.** A new id, the same customer, merchant and product within a day: the complainant tried again. Each row is valid.

> **What goes wrong.** Drop the product from the key and two purchases from one shop on one day become one complaint. Too wide a key removes real complaints; too narrow counts one problem twice.

#### [day4#corrected-answer] What do you tell the stakeholder?

*The decision*

- Keep the late arrivals and the 2026.2 population.
- De-duplicate resubmissions only: same customer, merchant **and product** within one day.
- R04: 324 complaints, **49.53** per 100,000. Neither figure was right.
- All 13 regions' October figures were off by more than 1%; R04 by 21%.

- **The incident note.** What happened, root cause, other changes, affected outputs, correction, the answer to the stakeholder, prevention.

#### [day4#checkpoint-3] How do you find which change moved the figure?

*Checkpoint*

**Question:** Between two runs, the extract gained 260 rows, the population table changed and the dedupe key changed. R04's rate fell from 48.06 to 39.14. How do you attribute the fall?

- A. Blame the extract: it changed the most rows
- B. Divide the fall equally among the three changes
- C. Re-run October and see whether it repeats
- D. Start from September and apply the changes one at a time, recomputing each time

#### [day4#lab-4-3] Why the August rate changed

Lab 4.3 · 25 min

Use the run logs and lineage of two runs to find why August's complaint rate for one region changed, attribute the change, list the affected outputs and write the incident note.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-311/blob/main/labs/D4_3_use_run_logs.ipynb)

- [ ] What changed between the two runs (6 min)
- [ ] Recompute one change at a time (9 min)
- [ ] Which outputs are affected (4 min)
- [ ] The incident note, and the answer to the stakeholder (6 min)
- [ ] ✱ Stretch: A lineage check that would have warned

### Session 4: Handing over prepared data

#### [day4#s4] Handing over prepared data

*Session 4*

- Write the preparation section of a datasheet for a prepared table
- Report agreement by language variety and the known limits
- Check every number in the section against the run that produced it

Course map: Day 4 of 4, session 4 of 4

#### [day4#datasheet-why] A datasheet tells the next analyst what was done to the data

*For analysts who were not in the room*

- **Preprocessing.** Which extract and code; what was removed, by which rule; how duplicates were treated.
- **Labelling.** The guideline version; agreement overall and by language variety; the weakest category.
- **Known limits.** What the table cannot support, in plain words.

#### [day4#section-from-log] Every number comes from the run log

*The preprocessing part*

| Statement | Number | Taken from |
| --- | --- | --- |
| Complaints in the extract | 30,300 | extract rows_in |
| Set aside in quarantine | 915 | gate rows_in − rows_out |
| Resubmissions removed | 231 | dedupe rows_in − rows_out |
| Published | 29,154 | publish rows_out |
| Contract checks passed | 23 | contract.checks |

#### [day4#agreement-in-datasheet] Report agreement where it is weakest

*The labelling part*

| Item | Value |
| --- | --- |
| All, round 2 | 0.789 |
| MSA | 0.795 |
| Gulf dialect | 0.782 |
| English | 0.791 |
| Mixed | 0.743 |
| WARRANTY | 0.680 |

Krippendorff's alpha, pilot round 2 under guideline v1.1. Known limits follow from the lowest bars.

#### [day4#known-limits] A known limit names a use the table cannot support

*What the table is not for*

| Limit | So do not |
| --- | --- |
| Mixed Arabic-English text has the lowest agreement, 0.743 | compare categories across language varieties without intervals |
| WARRANTY is still confused with DEFECT, alpha 0.680 | publish a WARRANTY trend on its own |
| Complaints without a region are quarantined, not filled in | read a regional rate as a count of all complaints |
| A month's last days may be incomplete on the 5th | treat a provisional figure as final |

#### [day4#checkpoint-4] Where should the datasheet's numbers come from?

*Checkpoint*

**Question:** The market monitoring datasheet says "about 900 rows were removed by quality rules". The run log of the published table says 915 complaints and 150 actions were quarantined. What should the section say?

- A. "About 900 rows": close enough for readers
- B. "915 complaints and 150 case actions", taken from the run log, with the rules
- C. Nothing: the quarantine is an internal detail
- D. The counts from Lab 3.2's seeded run

#### [day4#lab-4-4] The datasheet's preparation section

Lab 4.4 · 25 min

Write the preparation section of the datasheet for the prepared complaints table from the run log, the rule results and the agreement report, and check every number against the run.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-311/blob/main/labs/D4_4_write_preparation_section.ipynb)

- [ ] What a user of the table needs to know (4 min)
- [ ] Fill the section from the run log and rule results (9 min)
- [ ] Agreement by variety, and the known limits (7 min)
- [ ] Every number traced to the run (5 min)
- [ ] ✱ Stretch: The contract and the datasheet name the same columns

#### [day4#wrap-up] Three things to keep

*Day 4 · wrap-up*

- **Same bytes twice.** No clock, no unseeded randomness, sorted outputs, pinned versions, a run log.
- **Gates before publishing.** Quarantine with a reason, block before anything is written, and say which sources are late.
- **One change at a time.** Lineage events say what changed; recomputing says how much; the note says which figure is right.

#### [day4#next] Capstone: a municipality's maintenance requests

*Next*

A guideline, agreement, rules, a contract and a gated pipeline for maintenance requests, presented with the seeded defect your pipeline must stop.
