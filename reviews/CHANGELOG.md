# Changes

## 2027.5.0 (2026-12-22)

Source: the Director's answers of 22 December 2026 (point C13). Slide ids, checkpoint keys, correct options and practice questions are unchanged.

- Lineage events carry the three fields that OpenLineage requires (schema 2-0-2, in release 1.56.0): `eventTime`, `producer` and `schemaURL`. `eventTime` takes the place of `eventDate`, which the standard does not have. Changed in `labs/pipeline/run.py`, `labs/prepare_data.py`, both files `labs/data/runs/*/lineage.jsonl`, the slide `lineage-event` (day 4) with its notes, and the introduction of Lab 4.3. The run ids and facets are still simplified, and the notes say so.
- The intervals on the slides now come from the full run of Labs 1.3 and 1.4 (1,000 resamples), which is what learners see. They came from the short run (200). Six category intervals on day 1, for example WARRANTY 0.063 to 0.260 (it said 0.061 to 0.267); mixed text 0.10 to 0.53 (0.11 to 0.54); round 2 overall 0.744 to 0.829 (0.744 to 0.825), also in the opening question of day 2.
- Labs 1.3, 1.4, 4.1, 4.2 and 4.3 were run before and after: every check passes.

## 2027.4.0 (2026-12-20)

The course now promises only what it holds.

- Assessment: the supervised check is no longer promised, because the course holds no items for it. Its 20% is shared between the other two parts: the capstone repository counts for 75% and the live review for 25%. Passing stays at 70% overall and at least 60% on the capstone rubric. Changed in the README and in the notes of `rubric` (capstone day).
- AI policy: AI stays off in Labs 1.1 and 3.1. Changed in the README and on `measure-then-decide` (day 1).
- The pre-work and the follow-up task (`labs/follow_up.md`) stay as they are.
- No slide id, checkpoint key, outcome, practice question, data file or lab changed.

## 2027.3.1 (2026-12-20)

- Corrected figures: the new dedupe key of Lab 4.3 dropped 72 complaints in R04, of which 2 were resubmissions, not 4; the late complaints in R04 are 30, not 260 (all regions); 1,194 amounts are in halalas (rule A02 counts 1,195, one of them a correct amount); the four source tables hold 60,614 rows; a pattern for Latin-digit mobile numbers leaves 20 of 40 complaints with an identifying number, and 30 of the 40 carry personal data; the keyword pre-label is right about seven times in ten; the mixed-WARRANTY stratum holds 16 complaints.
- Corrected explanations: 927 in Lab 3.2 counts rule failures and 915 counts complaints; the shuffle in the old notebook of Lab 4.1 can change all three files within one Python process; leaving R3 out shows in the WARRANTY alpha, not in the overall alpha; R6's accuracy is stated as two averages; the capstone boundaries follow the reference category.
- Corrected lab text: the kappa in checkpoint 1 of Lab 1.3 is about 0.44; the message and the hint on R5 in Lab 2.2; the number of alerts six shares can give in Lab 3.3; the channels and the row count in Lab 3.4; checkpoint 1 of Lab 4.2.
- Corrected against official pages: the SQL clauses of the contract use `{object}` and `{property}`, as ODCS v3.2.0 defines them; the lineage events are described as a simplified model of OpenLineage, which requires fields they leave out; Argilla's latest release is from March 2025.
- Reworded: `checkpoint-1` on Days 1, 3 and 4, so that only the key answers the question. No data, result, check, answer key or outcome changed.

## 2027.3.0 (2026-12-20)

- Teaching pace: the decks now introduce each term before they use it and reveal ideas one press at a time, with notes that follow the presses. Questions the room is asked are no longer answered by the heading, the breadcrumb or a highlighted row.
- Added: a course map and a refresher, `course-assumes`, on Day 1; one-line recaps for kappa, the bootstrap, quality dimensions and the standard deviation; the `terms` list in `course.json`.
- Moved: on Day 4, `dedupe-key` now follows `one-at-a-time`, so that the room finds which change moved the figure before the slide explains why. The sentence on the 40 WARRANTY labels moved from `coincidence-matrix` to `alpha-by-category`.
- Reworded: Lab 1.3 and the pre-work in `labs/follow_up.md` no longer presume another course. No code, data, figure, checkpoint or practice answer, or outcome changed.
- Corrected: the recap on `alpha-by-category` and the notes say that the printed bootstrap intervals use 200 resamples (quick mode) and give the values for the default 1,000. `workload-and-limits` no longer calls R6 the least accurate rater (R5 is, 57 of 80 against 58). The trainers' key of Lab 1.4 says R3 chose DEFECT six times where R1 chose WARRANTY, as the lab counts.

## 2027.2.1 (2026-12-15)

- Day 2, session 2: the notes of `gold-accuracy-interval`, the first use of the Wilson interval, now say that DS-309 teaches it and why it suits a proportion (it stays inside 0 to 1 and keeps its coverage with small counts). The interval is used here as a tool; DS-309 is not a prerequisite.

## 2027.2.0 (2026-12-14)

- Replaced: Day 3 Session 3 "Duplicates and merchant matching" by "Profile monitoring for unknown defects". Matching names without a clean key is taught in DS-202. The new session profiles each month per channel, sets three-standard-deviation limits from twelve normal months, reads a population stability index for the category mix with its limit set from the baseline, and traces five alerts to an app release, a late file and chance. New slides `rules-pass-september`, `month-as-numbers`, `limits-from-normal-months`, `five-alerts`, `missingness-jump`, `daily-limit`, `stability-index`, `alert-to-cause`, `alerts-cost` and checkpoint `checkpoint-3`.
- Replaced: Lab 3.3 "Merchant names across two scripts" by "A monitor for the defects no rule names" (`D3_3_monitor_monthly_profiles`), with its solution, checks and reference results. New data in `labs/data/monitoring/` (the September 2026 delivery and the producers' change log), written by `labs/prepare_data.py` with its own seed; every earlier data file keeps its bytes. Removed: `labs/data/matching/` and the Lab 3.3 matching reference files.
- Added: an outcome, LO7 (profile monitoring). LO4 now names the schema declared at read and the reject table; LO5 the decision on a late source; LO6 the run logs and lineage events.
- Re-aimed: Day 3 Session 1 is now "From a profile to owned rules", with one recall slide for DS-202 and DS-203 (`six-dimensions`) and the profile read across the four tables. Day 3 Session 2 is now "Rules with severity, and a schema at read": the Pandera slide became `schema-at-read` and `rejects-as-rule`, and the stretch of Lab 3.2 is now a schema declared at read with a DuckDB reject table.
- Added: Day 4 Session 2 is now "Gates and late sources", with `late-source`, `late-choices` and `checkpoint-late` (wait, publish with the completeness stated, or revise). Day 4 Session 3 is now "Lineage and a changed figure", with `lineage-event` and `dedupe-key` (the resubmission content moved here from Day 3). Day 4 Session 4 gained `known-limits`.
- Tightened: Day 1 slide text (2,790 to 2,572 words on slides) without removing a slide.
- Added: 20 exam-style practice questions, one for each teaching session and four more on monitoring, reject tables, late sources and lineage. Removed `q-d3-precision`; `q-d3-resubmission` moved to Day 4 Session 3. Options of 13 older questions rewritten so that the key is not the longest option.
- Sources: the NIST/SEMATECH e-Handbook page on control charts and the DuckDB page on reading faulty CSV files.
- Review: kappa is recalled from AE-201 in one slide, `cohen-kappa`, which absorbs `percent-agreement-flatters` and `prevalence-paradox` (removed; ids not reused); AE-201 is a prerequisite. Lab 1.3 step 2 names AE-201.
- Review: `alerts-cost` recalls DS-307 (alerts raised by chance) and `dedupe-key` recalls DS-307 (what a metric counts).
- Review: Lab 4.2 gains step 5, "A late source: provisional or not" (4 minutes; steps 1 to 4 now 6, 6, 6 and 3): completeness per channel of the September delivery, by last day received and by rows against the normal months.
- Review: twelve practice questions corrected or reworded: they state the rule or figure their key depends on (`q-d4-attribute-key` recomputed: 40.0, 42.4, 40.8, 34.5); "golden set" throughout.
