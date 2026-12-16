---
course: "Data Quality, Labelling and Pipelines for Analysis"
code: "DS-311"
version: "2027.2.1"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-311/slides/day3.html"
---

# Data Quality, Labelling and Pipelines for Analysis

## Day 3: Rules, monitors and contracts

Turn analysts’ requirements into rules, monitors and a contract

#### [day3#title] Rules, monitors and contracts

*SDAIA Academy · Data Quality, Labelling and Pipelines for Analysis*

Day 3: Turn analysts’ requirements into rules, monitors and a contract

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-311

#### [day3#review-day2] Who needs which response?

*Review of Day 2*

**Question:** Over ten days R5 and R6 both average about 0.72 on gold. R5 scored 0.975 in the first five days and 0.375 in the last three; R6 stayed between 0.68 and 0.79. What do you do?

- A. Coach both raters the same way
- B. Re-check R5's recent labels; coach R6 and double-label its work
- C. Re-check R6's recent labels; leave R5, whose average is the same
- D. Wait for more gold answers before doing anything

#### [day3#agenda] Rules, monitors and contracts

*Today*

- **Session 1 · From a profile to owned rules**: Four tables profiled as they arrived; each anomaly becomes a rule with an owner and a threshold, at row or batch level
- **Session 2 · Rules with severity, and a schema at read**: Warn, quarantine or block, judged on seeded defects and on clean data; types declared at read, with a reject table
- **Session 3 · Profile monitoring for unknown defects**: Limits set from normal months catch the defects no rule names, such as missingness that jumps after a release
- **Session 4 · A data contract**: A contract in an open standard that the producer and the consumer of the prepared table both check

### Session 1: From a profile to owned rules

#### [day3#s1] From a profile to owned rules

*Session 1*

- Read anomalies across four related tables from a profile without help
- Tell a row defect from a batch defect, and write the rule at the right level
- Write a rule with an owner, a dimension, a threshold and a business reason

Course map: Day 3 of 4, session 1 of 4

#### [day3#four-tables] Four tables feed one published rate

*What the consumer protection office prepares every month*

- **Complaints.** The portal extract of 5 September: 30,300 rows, one per complaint, with its category from the labels.
- **Merchants.** The registry: 153 rows, Arabic and English names, a commercial registration number.
- **Regions.** Thirteen regions with their populations: the denominator of the rate.
- **Case actions.** 30,148 actions taken by officers: warnings, referrals, refunds.

> **What goes wrong.** Each table can be correct on its own and the join still wrong: a missing region drops a complaint from the rate silently.

#### [day3#six-dimensions] You can profile a table and write a check per dimension; today each check gets an owner

*Recall from DS-202 and DS-203*

| Dimension | The question | In the office's extract |
| --- | --- | --- |
| Completeness | Is the value there? | Region empty on 414 complaints |
| Uniqueness | Is each thing recorded once? | 60 complaint ids appear twice |
| Validity | Is the value allowed? | Category "defect" and "C7"; region R99 |
| Consistency | Do related values agree? | 85 closed before they were received |
| Accuracy | Is the value true? | Amounts of SAR 694,783 |
| Timeliness | Is it recent enough? | Newest complaint against the extract date |

**New today:** owners, thresholds and severities; defects in a batch, not a row; rules that run every month.

#### [day3#profile-as-text] Profile all four tables as they arrived, loaded as text

*Lab 3.1, before any rule*

```sql
-- file: profile(table)
SELECT count(*) FILTER (WHERE c IS NULL
                         OR trim(c) = '') AS empty,
       count(DISTINCT c)  AS distinct_values,
       min(c), max(c), mode(c),
       min(TRY_CAST(c AS DOUBLE)),
       max(TRY_CAST(c AS DOUBLE))
FROM complaints
```

- **Why text.** A typed load turns "warranty" or "2027-06-25" into an error or a NULL before anyone sees it.
- **Across tables.** An orphan action or a region missing from the regions table shows only when two profiles are read together.

#### [day3#profile-findings] The profile points at the anomalies; one query confirms each

*Lab 3.1, read from the profile*

| What the profile shows | Confirmed by | Rows |
| --- | --- | --- |
| 30,300 rows, 30,240 distinct ids | count minus count distinct | 60 |
| 13 category codes for six categories | codes outside the six | 170 |
| Maximum amount SAR 694,783 | amounts above SAR 50,000 | 619 |
| Latest received date 2027-06-25 | after the extract date | 12 |
| 14 region codes for 13 regions; 414 empty | not in the regions table | 600 |
| Actions for 22,676 complaint ids | action without a complaint | 150 |

#### [day3#halala-batch] August's app batch arrived in halalas

*The anomaly the maximum hides*

| Item | Value |
| --- | --- |
| App, June | SAR 545 |
| App, July | SAR 694 |
| App, August | SAR 54,706 |
| Web, August | SAR 530 |

Median amount by month and channel. Multiplied by 100, only 619 of the 1,195 amounts pass SAR 50,000.

#### [day3#rule-anatomy] A rule names its owner, dimension, attributes and threshold

*What a rule must state*

```python
# file: pipeline/rules.py
dict(id="C01", dimension="completeness",
     owner="Head of market monitoring",
     table="complaints",
     description="Every complaint has a region: "
                 "the rate is published by region",
     attributes=["region_code"],
     severity="quarantine", max_rate=0.03,
     sql="SELECT rid FROM complaints WHERE "
         "region_code IS NULL OR trim(region_code) = ''")
```

- **Owner.** Who accepts the threshold and answers when the rule fires.
- **Business description.** Why the figure needs it, in the user's words.
- **Threshold.** The share of failing rows the owner accepts.

#### [day3#checkpoint-1] Is the maximum enough?

*Checkpoint*

**Question:** The profile shows a maximum amount of SAR 694,783. The data engineer proposes one rule: "no amount above SAR 50,000". August's app batch was sent in halalas. What does his rule miss?

- A. The halala amounts that stayed under SAR 50,000; a rule on the batch's median catches them
- B. Nothing: every halala amount is above SAR 50,000
- C. The duplicated complaints of August
- D. Only amounts between SAR 40,000 and 50,000; lower the limit to 40,000

#### [day3#lab-3-1] Profile four tables, propose rules

Lab 3.1 · 25 min

Profile four source tables in DuckDB without AI help, find the anomalies, and propose rules with a dimension, an owner, a threshold and a reason.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-311/blob/main/labs/D3_1_profile_four_source.ipynb)

- [ ] Profile each table in DuckDB (8 min)
- [ ] Five anomalies from the profile (7 min)
- [ ] Rules with dimension, owner and threshold (10 min)
- [ ] ✱ Stretch: Timeliness: how old is the newest complaint in each extract?

### Session 2: Rules with severity, and a schema at read

#### [day3#s2] Rules with severity, and a schema at read

*Session 2*

- Write a rule as a query that returns the failing rows
- Give each rule a severity: warn, quarantine or block
- Show that the rules catch each seeded defect and stay quiet on clean data
- Declare a schema at read and keep the rows that do not fit in a reject table

Course map: Day 3 of 4, session 2 of 4

#### [day3#rule-as-query] A rule is a query that returns the failing rows

*One shape for every rule*

```sql
-- file: K01
SELECT rid FROM complaints
WHERE coalesce(closed_date, '') <> ''
  AND TRY_CAST(closed_date AS DATE)
    < TRY_CAST(received_date AS DATE)
```

- The same query **counts** failures, **lists** them and **moves** them to quarantine.
- Every table gets a row id, `rid`, so a failing row can be named.
- Rules run on text: a bad value fails the rule, not the load.

#### [day3#severity-ladder] Warn, quarantine or block

*What happens when a rule fails*

1. **Warn** log it; the run goes on
2. **Quarantine** set the failing rows aside with the rule id; stop above the threshold
3. **Block** stop before anything is published

> **Choosing.** Quarantine when the remaining rows are still right; block when the error could be in rows that look fine.

#### [day3#rule-results] Two accuracy rules stop the run; the rest quarantine or log

*Lab 3.2, the seeded extract*

| Rule | Dimension | Owner | Failing | Threshold | Action |
| --- | --- | --- | --- | --- | --- |
| U01 one row per id | uniqueness | Data engineer | 60 | 0.5% | quarantined |
| C01 region present | completeness | Market monitoring | 414 | 3% | quarantined |
| V02 category valid | validity | Labelling lead | 170 | 1% | quarantined |
| K01 closed after received | consistency | Data engineer | 85 | 0.5% | quarantined |
| A01 amount ≤ SAR 50,000 | accuracy | Market monitoring | 619 | 0.1% | stop |
| A02 monthly median by channel | accuracy | Market monitoring | 1,195 | 0.1% | stop |
| U02 one entry per CR number | uniqueness | Data engineer | 3 | 0 | logged |

#### [day3#judge-both-ways] Catch every seeded defect, and stay quiet on clean data

*How a rule set is judged*

- **On the seeded extract.** Eight listed defects, each caught in full by the rule meant for it: 60 duplicates, 600 regions, 170 codes, 85 dates out of order, 1,195 halala amounts, 12 future dates, 150 orphan actions, 3 registry duplicates.
- **On the clean extract.** The same eleven rules on the same month without defects: no rule fails a single row.

> **What goes wrong.** A rule that fires on good data trains people to ignore it, and then to switch it off.

#### [day3#schema-at-read] Declare the types at read, and keep the rows that do not fit in a reject table

*Stretch of Lab 3.2: the other way to load*

```sql
-- file: schema at read, DuckDB
SELECT * FROM read_csv('extract_v2.csv',
  columns = {..., 'received_date': 'DATE',
             'amount_sar': 'DECIMAL(12,2)', ...},
  store_rejects = true,
  rejects_table = 'rejects')
```

| The app vendor's new export | Rows |
| --- | --- |
| rows in the file | 30,000 |
| loaded with their types | 29,726 |
| rejected: amount written "SAR 1,613.14" | 269 |
| rejected: date "2026-02-30" | 5 |

Each reject keeps its line, its column, the error and the raw line, so the producer can be shown exactly what broke.

#### [day3#rejects-as-rule] A silent cast turns a format change into missing values

*Text and rules, or types and rejects?*

- **Text, then TRY_CAST.** The 269 amounts become NULL. A01 catches none of them; that week's refund totals drop without a warning.
- **Typed at read, with rejects.** The 269 rows land in the reject table. The reject count is one more rule, with an owner, a threshold and a severity.

> **At the office.** Any reject in a contract column blocks the run: rejected rows are not random. Owner: the data engineer.

#### [day3#checkpoint-2] What should C01 do?

*Checkpoint*

**Question:** C01 (region present) is a quarantine rule with a 3% threshold. This month 414 of 30,300 complaints, 1.4%, have no region. What happens to the run?

- A. The run stops before publishing
- B. The rows are published with an empty region and a warning
- C. The 414 rows go to quarantine with C01; the run goes on
- D. The rows are given the most common region and published

#### [day3#lab-3-2] Warning and blocking rules

Lab 3.2 · 25 min

Implement the rule set as SQL with thresholds and severities, catch every seeded defect in the four tables, and show no false alarm on the clean tables.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-311/blob/main/labs/D3_2_implement_warning_blocking.ipynb)

- [ ] A rule as a query that returns failing rows (5 min)
- [ ] The rule set with thresholds and severities (9 min)
- [ ] Every seeded defect caught (6 min)
- [ ] No alarm on the clean tables (5 min)
- [ ] ✱ Stretch: A schema declared at read, with a reject table

### Session 3: Profile monitoring for unknown defects

#### [day3#s3] Profile monitoring for unknown defects

*Session 3*

- Profile every month as numbers per channel and set limits from normal months
- Read a stability index for a category mix, with its limit set from the baseline
- Trace each alert to its first day and its cause, and decide what happens to the figures

Course map: Day 3 of 4, session 3 of 4

#### [day3#rules-pass-september] Every rule passes, and the delivery is still wrong

*The September 2026 delivery*

- **2,405** complaints in the delivery of 5 October
- **9 of 9** complaint rules of Lab 3.2 pass
- **0** rows fail any rule

> **What goes wrong.** A rule tests a defect someone imagined. An empty merchant id is allowed, and DELIVERY is a valid code, so no rule can see a month in which both suddenly become common.

#### [day3#month-as-numbers] Turn each month of each channel into the same eleven numbers

*A profile you can compare*

| Kind | Numbers | What a change can mean |
| --- | --- | --- |
| Volume | rows | a file is late, cut short or sent twice |
| Missingness | empty share of merchant id, region, closed date | a form or an export stopped sending a field |
| Mix | share of each of the six categories | a default value, a new screen, a relabelling |
| Level | median amount | a unit or a currency changed |

Four channels give 44 numbers a month. Twelve normal months, September 2025 to August 2026, are the baseline.

#### [day3#limits-from-normal-months] Twelve normal months set the limits: the mean plus or minus three standard deviations

*How far is too far?*

- **0.157 to 0.233** limits for the empty share of merchant id in the app: mean 0.195, standard deviation 0.013
- **0.756** the value in September: z = 44

- z = (value - mean) / standard deviation of the normal months.
- Three standard deviations: the usual control-chart line.
- Limits come from your data, not a library default.

#### [day3#five-alerts] Five of 44 numbers are outside their limits

*Lab 3.3, the September delivery*

| Channel | Number | Normal mean | September | z |
| --- | --- | --- | --- | --- |
| app | empty merchant id | 0.195 | 0.756 | 44.3 |
| app | share DELIVERY | 0.212 | 0.392 | 19.1 |
| app | share REFUND | 0.272 | 0.207 | -8.4 |
| call centre | rows | 449 | 298 | -8.1 |
| web | empty closed date | 0.402 | 0.370 | -3.5 |

#### [day3#missingness-jump] The empty merchant id jumped from one in five to nine in ten, on the day of a release

*The first alert, by day*

| Item | Value |
| --- | --- |
| 1 to 7 September | 0.09 to 0.26 a day |
| 8 to 30 September | 0.84 to 1.00 a day |

The producers' change log: on 8 September the portal app 5.0 brought a new merchant search screen. It sends the name the complainant typed, and almost never the registry id.

#### [day3#daily-limit] A day has fewer rows than a month, so its limit is wider

*Finding the first day*

- **The daily limit.** p + 3 x sqrt(p x (1 - p) / n), where p is the normal share and n the rows of that day.
- **In the app.** About 37 complaints a day: the daily limit for an empty merchant id is about 0.39, not 0.233.

With it, both app alerts start on 8 September, the day of the release.

#### [day3#stability-index] A stability index sums the change over all six categories

*One number for a whole mix*

- **Population stability index.** PSI = sum over categories of (new share - normal share) x ln(new share / normal share)
- **Its limit.** Compute each normal month against the other eleven; the largest value is what chance can do.

| Channel | September | Largest normal month |
| --- | --- | --- |
| app | 0.164 | 0.020 |
| web | 0.011 | 0.024 |
| call centre | 0.012 | 0.022 |
| email | 0.020 | 0.032 |

#### [day3#alert-to-cause] An alert says where to look; the change log and the dates say why

*Lab 3.3, task 4*

| Alerts | Evidence | Cause | What happens |
| --- | --- | --- | --- |
| app: merchant id, DELIVERY, REFUND | start on 8 September, the day app 5.0 shipped | release | hold app figures by merchant and category |
| call centre: rows | file ends 19 September; export job moved 20 September | late source | wait, or state completeness (Day 4) |
| web: closed date | small, harmless direction, no change behind it | chance | log it; watch October |

#### [day3#alerts-cost] With 44 numbers a month, the limit decides how often people are called for nothing

*Stretch of Lab 3.3 · recap of DS-307, alerts by chance*

- **39** alerts in the 12 normal months at two standard deviations
- **8** alerts in the same months at three standard deviations

> **What goes wrong.** Three false alerts a month teach people to ignore the monitor. Wider limits, fewer numbers, or a person who reads them once a month: choose, and write the choice down.

#### [day3#checkpoint-3] Which alert do you take to the producer first?

*Checkpoint*

**Question:** The October profile shows four changes. Every rule passes. The web form was updated on 3 October.

- A. Email PRICE share 0.14 to 0.15, inside its limits
- B. App empty closed date 0.40 to 0.37, z = -3.2
- C. Call-centre rows 441, against a normal mean of 449
- D. Web empty merchant id 0.19 to 0.62 from 3 October, z = 31

#### [day3#lab-3-3] A monitor for the defects no rule names

Lab 3.3 · 25 min

Profile twelve normal months and the September 2026 delivery per channel, set three-standard-deviation limits, read a stability index for the category mix, and trace five alerts to an app release, a late file and chance.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-311/blob/main/labs/D3_3_monitor_monthly_profiles.ipynb)

- [ ] A monthly profile per channel (6 min)
- [ ] A baseline and control limits (7 min)
- [ ] A stability index for the category mix (5 min)
- [ ] From alert to cause (7 min)
- [ ] ✱ Stretch: How many alerts would the normal months have raised?

### Session 4: A data contract

#### [day3#s4] A data contract

*Session 4*

- Write a contract for a table in the Open Data Contract Standard
- Compile its quality clauses to SQL checks
- Tell a breaking schema change from a compatible one

Course map: Day 3 of 4, session 4 of 4

#### [day3#producer-consumer] A contract writes down what the consumer relies on

*A data contract*

- **Producer: data engineer.** Runs the preparation pipeline and publishes `complaints_prepared`. Runs the contract before publishing.
- **Consumer: market monitoring.** Builds the monthly rate from it. Agrees the clauses; can run the contract on arrival.

> **What goes wrong.** Without a contract, a renamed column breaks the report on the morning it is due, and nobody knew it was relied on.

#### [day3#odcs-schema] The schema part: one property per column the consumer uses

*The Open Data Contract Standard, v3.2.0*

```yaml
# file: contract.odcs.yaml
apiVersion: v3.2.0
kind: DataContract
id: complaints-prepared
version: 1.0.0
schema:
- name: complaints_prepared
  properties:
  - name: complaint_id
    logicalType: string
    physicalType: VARCHAR
    required: true
    primaryKey: true
  - name: region_code
    ...
```

- An open, vendor-neutral standard maintained by the Bitol project of the Linux Foundation.
- Ten properties for the ten columns of today's table.
- `description` says purpose, usage and limitations, in words.

#### [day3#quality-clauses] A small library of metrics, or a SQL query that returns a number

*Quality clauses*

```yaml
# file: contract.odcs.yaml
- name: category
  quality:
  - metric: invalidValues
    arguments:
      validValues: [REFUND, DEFECT, DELIVERY,
                    PRICE, AD, WARRANTY]
    mustBe: 0
- name: amount_sar
  quality:
  - type: sql
    query: SELECT count(*) FROM ${object}
           WHERE ${property} > 50000
    mustBe: 0
```

- Library metrics: nullValues, missingValues, invalidValues, duplicateValues, rowCount.
- Operators: mustBe, mustBeGreaterThan, mustBeLessThan and their kin.
- Six clauses in Lab 3.4, plus "required" on seven columns.

#### [day3#compile-to-sql] Every clause becomes one query and one comparison

*Lab 3.4, a contract that runs*

```python
# file: compile_clause()
if m == "duplicateValues":
    return (f"SELECT count({col}) - "
            f"count(DISTINCT {col}) FROM {t}")
if m == "invalidValues":
    return (f"SELECT count(*) FROM {t} "
            f"WHERE {col} NOT IN ({vals})")
```

**23 of 23** checks pass on today's 30,000-row table

- **Types first.** Each column's type is checked before its values.

#### [day3#breaking-vs-compatible] A rename fails the contract; an added column passes

*Lab 3.4, two proposed changes*

| Change | Contract result | Version |
| --- | --- | --- |
| A: `region_code` renamed to `region`; `amount_sar` sent as "SAR 120.00" | 3 checks fail: column missing, type changed, amount clause cannot run | 2.0.0 |
| B: a nullable `merchant_name` added | every check passes | 1.1.0 |
| A corrected description | nothing to check | 1.0.1 |

#### [day3#checkpoint-4] Which change breaks the contract?

*Checkpoint*

**Question:** The contract for `complaints_prepared` lists ten columns. Which change by the producer should fail the contract check?

- A. Adding a nullable column `merchant_name`
- B. Sending `amount_sar` as text such as "SAR 120.00"
- C. Correcting the description of `status`
- D. Publishing 31,000 rows instead of 30,000

#### [day3#lab-3-4] A contract that rejects a breaking change

Lab 3.4 · 25 min

Write an ODCS contract for the prepared complaints table, compile its clauses to SQL, pass it on today's table, and make a producer's breaking change fail while an added column passes.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-311/blob/main/labs/D3_4_write_contract_prepared.ipynb)

- [ ] The schema part of the contract (7 min)
- [ ] Quality clauses from the rules (5 min)
- [ ] Compile the clauses to SQL and run them (7 min)
- [ ] A breaking change fails; an added column passes (6 min)
- [ ] ✱ Stretch: The version number each change needs

#### [day3#wrap-up] Three things to keep

*Day 3 · wrap-up*

- **A rule has an owner.** Dimension, attributes, threshold and a reason; judged on seeded defects and on clean data.
- **Monitor what no rule names.** Limits set from normal months; every alert traced to a cause before anyone acts.
- **A contract that runs.** The consumer's columns and clauses, compiled to SQL, checked before publishing.

#### [day3#next] Day 4: Pipelines for analysis

*Next*

From a notebook to a pipeline that gives the same bytes twice, stops on a blocking rule, and explains why August's rate changed.
