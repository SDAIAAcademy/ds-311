---
course: "Data Quality, Labelling and Pipelines for Analysis"
code: "DS-311"
version: "2027.5.0"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-311/"
---

# Data Quality, Labelling and Pipelines for Analysis

Build the labels, rules, contract and gated pipeline an analysis depends on, and trace a figure that changed

Participants build the data an analysis depends on for a consumer protection office, a fictional regulator holding 30,000 synthetic complaint records in Arabic and English. They write a labelling guideline, pilot it, measure agreement and adjudicate, run golden-question checks and review queues across a rater team, turn analysts' requirements into quality rules, monitors that catch the defects no rule names, and a data contract, and package the preparation as a reproducible pipeline that stops on those rules. Measuring model-made labels is DS-306; platform-scale data engineering is AE-306.

- **Audience:** Practitioners. Data scientists and analysts who have completed the level 200 set or can show equivalent work: an analysis they framed, carried out and explained to a stakeholder.
- **Prerequisites:** DS-202 Data Acquisition, Preparation and Quality; DS-203 Exploratory Analysis and Visualisation; AE-201 Machine Learning Foundations and Model Evaluation; FN-102 Command Line, Git and Reproducible Projects; Writes Python functions and SQL queries; Uses Git and a lock-file environment; Setup: a laptop CPU with uv, or Google Colab. Nothing downloads a model; one lab calls a free hosted model and runs without a key on a stand-in. Run 00_setup_check before Day 1; see labs/README.md.
- **Case study:** A consumer protection office: The case organisation is a fictional consumer protection office, a regulator with 30,000 synthetic complaints in Modern Standard Arabic, Gulf dialect, English and code-switched text, four source tables and a monthly complaint rate per 100,000 residents that its analysts publish. Participants write and pilot a six-category labelling guideline, measure and adjudicate agreement, run gold checks, review queues and drift monitoring over six raters, turn requirements into severity rules, profile monitors and an open-standard contract, and package the preparation as a pipeline that quarantines, blocks and leaves lineage. All data is synthetic and generated with a fixed seed.

## Outcomes

- LO1 (Applied): Draft a labelling guideline with definitions, decision rules and edge cases, and revise it after a pilot, given 300 synthetic complaints labelled by three raters
- LO2 (Applied): Compute chance-corrected agreement by category and rater, and adjudicate the disagreements, given two rounds of pilot labels
- LO3 (Applied): Configure a labelling workflow with golden-question checks, review queues and rater-drift monitoring, given a simulated round of 2,000 items from six raters, one of whom drifts
- LO4 (Applied): Implement quality rules with owners, thresholds and severities, a schema declared at read with a reject table, and a data contract for the prepared table, given four source tables with seeded defects
- LO5 (Performance): Build a reproducible preparation pipeline from raw extracts to an analysis-ready table that stops on a blocking rule, and decide what it publishes when a source is late, given a repository with continuous integration
- LO6 (Performance): Diagnose why an analytical figure changed after a data refresh and decide on the correction, given two runs, their run logs and lineage events, and a stakeholder asking which figure is right
- LO7 (Applied): Configure profile monitoring that flags defects no rule names, such as missingness that jumps after an upstream release, with limits set from normal months, given twelve monthly deliveries and a new one

## Day 1: Labels are measurements

Write, pilot and measure a labelling guideline

#### [day1#title] Labels are measurements

*SDAIA Academy · Data Quality, Labelling and Pipelines for Analysis*

Day 1: Write, pilot and measure a labelling guideline

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-311

#### [day1#agenda] Labels are measurements

*Today*

- **Session 1 · What a label measures**: A label is a measurement of a construct, and disagreement shows where the construct is unclear
- **Session 2 · Writing a guideline**: Definitions, ordered decision rules, edge cases and the rules for raters' wellbeing, written as a versioned document
- **Session 3 · Agreement statistics**: Cohen's kappa for each pair of three raters on six categories, then Krippendorff's alpha by category, rater and language, with intervals
- **Session 4 · Adjudication and revision**: Disagreements decided against the guideline with a reason, and a revision that the next round measures

#### [day1#course-map] The course at a glance

*Data Quality, Labelling and Pipelines for Analysis*

#### [day1#four-days-one-table] Four days build the table an analysis depends on

*The course at a glance*

- **Day 1 · Labels.** Write rules for labelling, try them, measure, revise.
- **Day 2 · Operations.** Check a team of labellers, the raters, every day, and count the cost.
- **Day 3 · Rules.** Quality rules with owners, and a written promise to users.
- **Day 4 · The run.** One repeatable run that stops on bad data.

> **Day 5 · Capstone.** A second case, reviewed live while the assessor plants a defect.

#### [day1#measure-then-decide] Every claim about the data is measured before it is trusted

*How this course works*

- **Labels are measurements.** Two people can read one complaint differently.
- **Rules have owners.** A limit is a decision someone signs, not a software default.
- **Runs leave evidence.** Written records explain a changed number.

> **AI policy.** AI off in the first lab of Days 1 and 3. Elsewhere an assistant may explain an error, not write your rules.

#### [day1#case-office] A consumer protection office and its complaints

*One case study all week*

The case organisation: a fictional regulator with 30,000 synthetic complaints in Arabic and English, and a monthly complaint rate per 100,000 residents by region.

- **Head of market monitoring.** Owns the monthly rate.
- **Labelling lead.** Decides when raters disagree.
- **Data engineer.** Owns the preparation code.
- **Data protection officer.** Rules on what personal data may leave the office.

#### [day1#what-the-data-holds] Five sets of data, all synthetic

*What you will work with*

| Data | Size | Used on |
| --- | --- | --- |
| Complaint texts in four language varieties | 30,000 | Days 1 and 2 |
| Trial labels (the pilot): three raters, two rounds | 300 x 3 x 2 | Day 1 |
| Six raters over ten days | 2,986 labels | Day 2 |
| Four source tables with planted defects | 60,614 rows | Days 3 and 4 |
| Two runs of the preparation, with their records | 2 runs | Day 4 |

About 18% of the texts carry invented personal data, hidden before any model call on Day 2.

#### [day1#setup-check] Clone, sync, run the setup check

*Lab environment*

1. Every lab starts from a **supplied state** in `labs/data/`; no lab needs an earlier one.
2. Run `00_setup_check.ipynb` once.
3. One Day 2 lab can call a free hosted model; without a key a scripted stand-in (fixed rules) answers.

```bash
# file: terminal (local option)
git clone https://github.com/SDAIAAcademy/ds-311
cd ds-311/labs
uv sync
uv run jupyter lab
```

### Session 1: What a label measures

#### [day1#s1] What a label measures

*Session 1*

- Explain a label as a measurement with a construct, a scale and an error
- Label complaints without a guideline and measure raw agreement with two neighbours
- Name the category pairs where people disagree and why

Course map: Day 1 of 4, session 1 of 4

#### [day1#course-assumes] What this course assumes you know

*Refresher*

- An extract is a copy of a system's table, taken on one date.
- A pipeline is a chain of steps, in code, that turns raw files into a table.
- A seed fixes the random choices, so every run draws the same data.
- A 95% interval is the range the data support for a figure; more data makes it narrower.

More depth: FN-102, DS-201.

#### [day1#label-is-a-measurement] A label is a measurement

*What a label is*

- **Construct.** What the label is meant to capture, such as the reason for the complaint.
- **Instrument.** A rater (the person who labels) reading under a guideline: the written rules for labelling. Change it and you change the instrument.
- **Error.** Two people reading the same complaint give different labels. That spread is measurable.

> **So.** A rate by category is only as reliable as the labels under it.

#### [day1#labels-feed-decisions] Labels become figures, and figures become enforcement

*Why it matters at the office*

1. **1 · Complaint** free text, any dialect
2. **2 · Label** one of six categories
3. **3 · Figure** rate by category, region, merchant
4. **4 · Action** inspection, warning, public notice

If the raters change how they read, a rise in one category can come from them, not from merchants.

#### [day1#six-categories] Six categories, and their overlaps

*The categories*

| Code | Short name | Overlaps with |
| --- | --- | --- |
| **REFUND** | refund refused | DEFECT, DELIVERY |
| **DEFECT** | defective or not as described | REFUND, WARRANTY |
| **DELIVERY** | late or missing delivery | REFUND |
| **PRICE** | charged more than displayed | AD |
| **AD** | misleading advert or offer | PRICE |
| **WARRANTY** | warranty or repair refused | DEFECT |

The list of codes a rater may use is the label schema.

#### [day1#one-complaint-two-labels] A broken product and a refused refund: which is it?

*One complaint, Gulf dialect*

**Complaint C103462:** شريت خزانة من التاجر 04 للأثاث المحدودة. خرب بعد 5 أيام. طلبت فلوسي ورفضوا.

- **Rater who says DEFECT.** Measured "what is wrong with the product".
- **Rater who says REFUND.** Measured "what did the merchant refuse".

> **Neither is careless.** The schema never said which question the label answers.

#### [day1#disagreement-is-signal] Disagreement shows where the construct is unclear

*What to do with a split*

- **Random** disagreement: tiredness, a misread word. It spreads over every pair of categories.
- Systematic disagreement: two readings of the same categories. It piles up on one pair.
- The **guideline** fixes systematic splits; training and checks fix random ones.
- Genuinely ambiguous items become decided examples, not votes.

#### [day1#forty-complaint-splits] How often do three people agree on 40 complaints?

*Before any guideline*

- **26 of 40** the same label from all three
- **0.68 to 0.85** percent agreement: the share of items a pair labels alike

| Item | Value |
| --- | --- |
| DEFECT and REFUND | 6 |
| AD and PRICE | 6 |
| DEFECT and DELIVERY | 4 |
| DELIVERY and REFUND | 4 |
| AD and DELIVERY | 2 |

The largest disagreeing pairs; three more have 2 each.

#### [day1#annotation-tools] The tool records labels; it does not define them

*Where labelling happens*

- **Annotation platforms.** Label Studio, Argilla: queues, several raters per item.
- **A locked spreadsheet.** Validation lists, protected columns, one sheet per rater.
- **What all need.** Rater id, item id, guideline version and time spent on every label.

#### [day1#checkpoint-1] What does a pile of splits on one pair tell you?

*Checkpoint*

**Question:** In a pilot, 70% of all disagreements fall on DEFECT against REFUND, across all three rater pairs; the rest spread thinly. What is the most likely cause?

- A. The schema does not say which question the label answers
- B. The raters were tired and misread the texts
- C. One rater needs retraining on the six codes
- D. The pilot is too small to show anything

#### [day1#lab-1-1] Label 40 complaints, then compare

Lab 1.1 · 25 min

Label 40 complaints with only the six category names (AI-off), compare with two neighbours' labels, and find the category pairs and complaints that split you.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-311/blob/main/labs/D1_1_label_40_complaints.ipynb)

- [ ] Label 40 complaints with only the six category names (12 min)
- [ ] Load two neighbours' labels (3 min)
- [ ] Percent agreement and the pairs that split you (5 min)
- [ ] Three disagreements: what each of you measured (5 min)
- [ ] ✱ Stretch: Agreement by language variety: Arabic, Gulf dialect, English, mixed

### Session 2: Writing a guideline

#### [day1#s2] Writing a guideline

*Session 2*

- Write a definition with includes and excludes for each category
- Order decision rules so that every overlap resolves to one label
- Record edge cases, dialect notes and the limits on distressing content

Course map: Day 1 of 4, session 2 of 4

#### [day1#guideline-parts] A guideline is the instrument, written down

*What a labelling guideline holds*

- **Definitions.** What each label measures, with includes and excludes.
- **Decision rules.** An order that resolves every overlap to one label.
- **Edge cases.** Hard examples, already decided, to match against.
- **Language notes.** Dialect words that signal a fact.
- **Wellbeing.** Who labels distressing content.
- **Version and change log.** What changed, when and why.

#### [day1#definition-with-excludes] An exclude names where the case goes instead

*Writing a definition*

| Part | DEFECT in guideline v1.0 |
| --- | --- |
| **Definition** | The product is faulty, damaged or not as described, and no refund or warranty repair was refused. |
| **Includes** | arrived broken; a different model from the listing |
| **Excludes** | a refund asked and refused: **REFUND**; a warranty repair refused: **WARRANTY** |

> **What goes wrong.** "Excludes: other issues" leaves the rater to guess. The lab's automatic check fails an exclude that does not name another code.

#### [day1#decision-rules-in-order] The first rule that applies decides

*Resolving overlaps*

1. A repair refused under warranty is **WARRANTY**, whatever else the complaint says.
2. A refund asked for and refused is **REFUND**, even when the product was faulty or never arrived.
3. A faulty, damaged or not-as-described product is **DEFECT**.
4. A late or missing delivery is **DELIVERY**.
5. A charge above the displayed price is **PRICE**, even when an advert was involved.
6. An advert or offer not honoured, at the displayed price, is **AD**.

#### [day1#rules-as-code] Write the rules as code, and test them like code

*Rules that can be tested*

```python
# file: decide(f)
def decide(f):
    if f["within_warranty"] and f["repair_refused"]:
        return "WARRANTY"
    if f["asked_refund"] and f["refund_refused"]:
        return "REFUND"
    if f["faulty"] or f["not_as_described"]:
        return "DEFECT"
    ...
```

- **Facts, not words.** Ten yes-or-no facts read from the text, in any language.
- **A test set.** Twelve decided edge cases; all must pass.

#### [day1#dialect-and-code-switching] The same fact, written four ways

*Language notes*

| Variety | "I asked for a refund and they refused" |
| --- | --- |
| Modern Standard Arabic (MSA) | طلبت استرداد المبلغ فرفضوا. |
| Gulf dialect | طلبت فلوسي ورفضوا. |
| Mixed, or code-switched | طلبت refund ورفضوا. |
| English | I asked for a refund and they refused. |

About 28% of the office's complaints are in Gulf dialect and 6% mix Arabic and English. A guideline written only for MSA leaves a third of the corpus to guesswork.

#### [day1#distressing-content-rule] The guideline says who labels distressing content, and for how long

*Responsible labelling*

- About 3% of complaints describe threats or abuse by a merchant's staff.
- Only raters who opted in and were briefed label them.
- A daily limit of 60 minutes, with a break after every 20.
- A safety risk goes to the duty officer the same day.

- **Why in the guideline.** An unwritten limit cannot be checked. Day 2 checks it from the workload log.

#### [day1#guideline-versions] Every label carries the guideline version it was made under

*A guideline changes*

1. **v0.1** category names only: pilot round 1
2. **v1.0** definitions, rules, edge cases
3. **v1.1** after adjudication: one person decides each split under the rules. Pilot round 2

> **Rule of thumb.** A change in meaning needs a new version; old labels are re-checked or flagged, never silently mixed.

#### [day1#checkpoint-2] Which rule decides this complaint?

*Checkpoint*

**Question:** "The washing machine is still under warranty. The service centre refused to repair it, and the shop also refused my refund." Under guideline v1.0, which label?

- A. REFUND, because the refund refusal is the last fact stated
- B. DEFECT, because the machine is faulty
- C. WARRANTY, because rule 1 applies first
- D. None: it must go to adjudication

#### [day1#lab-1-2] Guideline v1.0 for six categories

Lab 1.2 · 25 min

Write guideline v1.0 as data, render it to Markdown, lint it for missing parts, and test its decision rules on twelve edge cases.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-311/blob/main/labs/D1_2_write_definitions_rules.ipynb)

- [ ] Definitions with includes and excludes (7 min)
- [ ] Decision rules in order (6 min)
- [ ] Edge cases and language notes (5 min)
- [ ] Who labels distressing content, and for how long (2 min)
- [ ] Test the rules on twelve edge cases (5 min)
- [ ] ✱ Stretch: One Gulf-dialect and one code-switched example per category

### Session 3: Agreement statistics

#### [day1#s3] Agreement statistics

*Session 3*

- Apply Cohen's kappa to each pair of three raters on six categories
- Compute Krippendorff's alpha from a coincidence matrix
- Report agreement by category and language with bootstrap intervals

Course map: Day 1 of 4, session 3 of 4

#### [day1#cohen-kappa] How much agreement is left once chance is taken out?

*Agreement and luck*

> **Recap.** Cohen's kappa is the agreement of two raters above chance, as a share of what chance leaves: 0 is chance, 1 is perfect.

| Round 1, 300 complaints | Value |
| --- | --- |
| All three raters agree | 0.54 |
| Agreement of each pair | 0.65 to 0.70 |
| Pair agreement expected by chance | 0.20 |

| Item | Value |
| --- | --- |
| R1 and R2 | 0.601 |
| R1 and R3 | 0.619 |
| R2 and R3 | 0.564 |

Three raters give three kappas, and none of them uses every label.

#### [day1#krippendorff-alpha] Krippendorff's alpha compares observed with expected disagreement

*Any number of raters, missing labels allowed*

1. Each complaint with m labels adds 1/(m-1) to the cell of every ordered pair of its labels: the coincidence matrix.
2. Do: the share of that matrix off its diagonal.
3. De: the disagreement expected from the label totals alone.
4. alpha = 1 - Do / De

**0.594** alpha, round 1, three raters, 300 complaints

- With twenty labels missing it is 0.591: alpha uses the labels each item has.

#### [day1#coincidence-matrix] The off-diagonal cells name the pairs to fix

*Reading the matrix*

| Largest off-diagonal pairs, round 1 | Size | The guideline rule that should separate them |
| --- | --- | --- |
| DEFECT and REFUND | 36.5 | rule 2: a refused refund is REFUND |
| WARRANTY and DEFECT | 20.0 | rule 1: warranty first |
| DELIVERY and REFUND | 19.5 | rule 2: a refused refund is REFUND |
| PRICE and AD | 14.5 | rule 5: compare the charge with the displayed price |

#### [day1#alpha-by-category] Which category do the raters agree on least?

*Round 1, one category at a time*

| Category | Labels | Alpha | 95% interval |
| --- | --- | --- | --- |
| REFUND | 193 | 0.512 | 0.420 to 0.594 |
| DEFECT | 241 | 0.575 | 0.486 to 0.655 |
| DELIVERY | 221 | 0.736 | 0.666 to 0.802 |
| PRICE | 87 | 0.593 | 0.452 to 0.715 |
| AD | 118 | 0.678 | 0.576 to 0.766 |
| WARRANTY | 40 | **0.164** | 0.063 to 0.260 |

> **Recap.** The bootstrap redraws the complaints many times, here 1,000, to see how far a figure moves.

Of 40 WARRANTY labels, the coincidences put 20 against DEFECT and only 8 on WARRANTY itself.

#### [day1#alpha-by-variety] Is agreement the same in every language variety?

*Round 1, one language variety at a time*

| Item | Value |
| --- | --- |
| MSA (136) | 0.669 |
| Gulf dialect (94) | 0.470 |
| Mixed (15) | 0.340 |
| English (55) | 0.674 |

> **Fifteen mixed complaints give an interval from 0.10 to 0.53.** Report it, and say it is too wide to rank.

#### [day1#agreement-report] Report the number, its interval, and where it is weak

*What the agreement report says*

- Overall alpha with a bootstrap interval over items.
- Alpha by category, with the number of labels each rests on.
- Alpha by rater pair or with each rater left out, to find one reader who differs.
- Alpha by language variety.
- The guideline version, raters and sample.

#### [day1#checkpoint-3] Which agreement figure do you trust?

*Checkpoint*

**Question:** Two raters label whether a complaint is WARRANTY. They agree on 96% of 300 complaints; each says WARRANTY about 3% of the time. What is the best next step?

- A. Accept: 96% agreement is excellent
- B. Compute a chance-corrected figure and count the WARRANTY labels it rests on
- C. Add a third rater and recompute percent agreement
- D. Merge WARRANTY into DEFECT to raise agreement

#### [day1#lab-1-3] Kappa and alpha on the pilot

Lab 1.3 · 25 min

Compute percent agreement, kappa by pair and Krippendorff's alpha on 300 pilot complaints labelled by three raters, by category and language variety, with bootstrap intervals.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-311/blob/main/labs/D1_3_compute_kappa_alpha.ipynb)

- [ ] Percent agreement, and why it flatters (4 min)
- [ ] Kappa for each pair of raters (6 min)
- [ ] Krippendorff's alpha from the coincidence matrix (7 min)
- [ ] By category and by variety, with intervals (8 min)
- [ ] ✱ Stretch: Alpha when one rater skipped twenty complaints

### Session 4: Adjudication and revision

#### [day1#s4] Adjudication and revision

*Session 4*

- Adjudicate disagreements with a decision and a reason code
- Tie every guideline revision to a measured disagreement in a change log
- Measure whether the revision raised agreement in the next round

Course map: Day 1 of 4, session 4 of 4

#### [day1#majority-is-not-adjudication] When two raters outvote one, are the two right?

*Three labels, one decision*

Of 30 disagreements in the pilot, 28 were two against one.

**8 of 28** majorities overturned by the adjudicator

- Two raters who share a misreading outvote the one who read the rule.
- A vote has no reason, so it teaches the guideline nothing.
- Adjudication applies the guideline, and records why.

#### [day1#adjudication-methods] Choose the adjudication method by the kind of disagreement

*Ways to decide*

| Method | Good for | Risk |
| --- | --- | --- |
| Majority vote | random slips, many raters | shared misreadings win |
| Expert adjudicator | systematic splits, a pilot | one person's reading becomes the rule |
| Discussion to consensus | new edge cases | the loudest voice wins |
| Keep the disagreement | genuinely ambiguous items | analysts must handle two labels for one item |

#### [day1#reason-codes] Every decision gets a reason code: one word for why

*Deciding with a reason*

- **RULE_ORDER.** Two categories applied; the order decided. The rule may need an example.
- **MISREAD.** A rater missed a fact, often in dialect or mixed text. The language notes may need a line.
- **DEFINITION.** The definition did not cover the case. The guideline must change.

Counted over 30 disagreements, the codes say what to revise.

#### [day1#adjudicate-from-facts] Agree on the facts, and the rules give the label

*One disagreement, decided*

- complaint: C103462, Gulf dialect: the wardrobe broke after 5 days; "I asked for my money and they refused"
- raters: R1 DEFECT · R2 DEFECT · R3 REFUND
- facts: `faulty=1 asked_refund=1 refund_refused=1`
- rule: rule 2 applies before rule 3
- decision: REFUND · reason RULE_ORDER · the majority overturned

#### [day1#change-log-with-evidence] Each revision cites the disagreement that caused it

*Guideline v1.1*

| Change | Evidence from the 30 |
| --- | --- |
| Rule 2 gets the example "broken and refund refused is REFUND" | DEFECT and REFUND split 5 times |
| DEFECT's excludes name WARRANTY first, with the Gulf wording | WARRANTY and DEFECT split 5 times; R3 said DEFECT 6 times |
| Rule 5: read the charge against the displayed price first | AD and PRICE split 3 times |
| Language notes: code-switched "refund", "no refund policy" | 8 MISREAD decisions |

#### [day1#round-two-agreement] Did the revision raise agreement, and where most?

*Alpha, before and after the revision*

| Alpha | Round 1 | Round 2 |
| --- | --- | --- |
| All categories | 0.594 | 0.789 |
| WARRANTY | 0.164 | 0.680 |
| REFUND | 0.512 | 0.791 |
| Gulf dialect | 0.470 | 0.782 |
| Mixed | 0.340 | 0.743 |

Round 2 interval for all categories: 0.744 to 0.829. Mixed text stays the weakest variety.

#### [day1#checkpoint-4] Which change-log entry would you accept?

*Checkpoint*

**Question:** The labelling lead reviews four proposed entries for guideline v1.1. Which one meets the standard of this course?

- A. "Definitions clarified throughout for consistency"
- B. "REFUND and DEFECT split 5 of 30: raters to take more care"
- C. "Rule 5 restated because AD seems clearer than PRICE"
- D. "Rule 2 example added: broken and refund refused is REFUND (split 5 of 30)"

#### [day1#lab-1-4] Adjudicate 30, revise, measure again

Lab 1.4 · 25 min

Adjudicate 30 pilot disagreements with reason codes, revise the guideline to v1.1 with a change log tied to the counts, and compare alpha in round 1 and round 2.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-311/blob/main/labs/D1_4_adjudicate_30_disagreements.ipynb)

- [ ] Sort the 30 disagreements by category pair (5 min)
- [ ] Adjudicate: a decision and a reason code each (8 min)
- [ ] Guideline v1.1: a change log tied to the counts (7 min)
- [ ] Round 2: did agreement rise, and where (5 min)
- [ ] ✱ Stretch: How often was the majority of three raters wrong?

#### [day1#wrap-up] Three things to keep

*Day 1 · wrap-up*

- **Labels are measurements.** Measure their error before trusting a figure.
- **Correct for chance.** Report alpha with an interval, by category and by language, not percent agreement alone.
- **Revise with evidence.** Adjudicate with reasons; tie each change to a count; measure again.

#### [day1#next] Day 2: Labelling operations

*Next*

Keep guideline v1.1 and your agreement report. Tomorrow: six raters checked against known answers, and what each label costs.

## Day 2: Golden sets and labelling operations

Run a rater team with gold questions, queues and a cost

#### [day2#title] Golden sets and labelling operations

*SDAIA Academy · Data Quality, Labelling and Pipelines for Analysis*

Day 2: Run a rater team with gold questions, queues and a cost

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-311

#### [day2#review-day1] Which number goes in the agreement report?

*Review of Day 1*

**Question:** Round 2 of the pilot gives alpha 0.789 overall, with an interval from 0.744 to 0.829, and 0.743 for mixed text from 15 complaints. Which sentence belongs in the report?

- A. "Agreement is 0.789."
- B. "Agreement is 0.789 (0.744 to 0.829), so every variety is reliable."
- C. "Agreement is 0.789 (0.744 to 0.829); mixed text is lowest, on only 15 complaints."
- D. "Mixed text is excluded because 15 complaints are too few."

#### [day2#agenda] Golden sets and labelling operations

*Today*

- **Session 1 · Sampling a golden set**: A golden set stratified on what is known before labelling, with floors for rare categories and dialects
- **Session 2 · Gold questions and review queues**: Gold questions mixed into the work, a pass rule with a minimum count, and routing rules that send each item where it belongs
- **Session 3 · Rater drift and workload**: Each rater against their own baseline, drift told apart from steady low accuracy, and workload against the guideline's limits
- **Session 4 · Cost and model pre-labels**: Cost per accepted label across three designs, with personal data masked and classified before any model call

### Session 1: Sampling a golden set

#### [day2#s1] Sampling a golden set

*Session 1*

- Explain why a simple random sample misses rare categories and dialects
- Stratify on fields known before labelling, with a floor per stratum
- Weight a stratified sample back to the population

Course map: Day 2 of 4, session 1 of 4

#### [day2#what-gold-is-for] Gold questions measure each rater against a known answer

*Is each rater right?*

- **What it is.** A golden set: complaints labelled by experts and adjudicated, so the answer is known.
- **How it is used.** Mixed into each rater's work, unmarked. Accuracy on them estimates accuracy on the rest.
- **What it must cover.** Every category and every language variety, including the rare ones a rater might miss.

> **What goes wrong.** A golden set of easy, common complaints scores everyone highly and tests nothing.

#### [day2#random-sample-misses] How many rare complaints does a random sample hold?

*A random sample of 240*

WARRANTY is about 2.5% of the 30,000 complaints; mixed text is about 6%.

- **4** WARRANTY complaints of 240
- **18** mixed Arabic and English
- **2** WARRANTY in mixed text

A rater who misses every WARRANTY complaint still scores above 98% on this golden set.

#### [day2#stratify-on-known-fields] Split the complaints into groups, then draw from each

*Drawing rare cases on purpose*

Each group is a stratum; to stratify, use what is known before labelling.

- The **true category** is what labelling produces: not available yet.
- The **language variety** is known from language detection.
- A pre-label, a first guess from keywords or a model, is known, and right about seven times in ten.
- Four varieties times six pre-labels: 24 strata.

- **The smallest strata.** Mixed text pre-labelled WARRANTY, English pre-labelled WARRANTY: the ones that matter most for gold.

#### [day2#floor-per-stratum] Each stratum gets a minimum, its floor; the rest follow size

*How many from each stratum*

1. **1 · Floor** six from each, or all if fewer
2. **2 · Share the rest** in proportion to what is left
3. **3 · Round** so the total is exactly 240
4. **4 · Draw** with a fixed seed

> **The trade.** A floor costs precision in the large strata and buys enough rare cases to test raters on them.

#### [day2#stratified-coverage] What does the floor buy in a set of 240?

*The same size of set, after expert labelling*

| 240 complaints | WARRANTY | Mixed text | WARRANTY in mixed |
| --- | --- | --- | --- |
| Simple random sample | 4 | 18 | 2 |
| Stratified, floor of six | 29 | 42 | 7 |

Coverage is counted on the experts' labels, not on the pre-labels the strata used.

#### [day2#weight-back] A set with extra rare cases cannot estimate shares as it stands

*Using gold for estimates*

| Item | Value |
| --- | --- |
| WARRANTY, as drawn | 12.1% |
| WARRANTY, weighted | 3.4% |
| WARRANTY, whole corpus | 2.5% |

Each drawn complaint stands for Nh / nh complaints of its stratum: its weight.

#### [day2#hidden-gold] Raters learn gold questions they see too often

*Gold that stays useful*

- Draw gold from the same mix of varieties and lengths as the work, so it cannot be spotted.
- Rotate: each gold item appears to a rater at most a few times.
- Keep a hidden half for audits nobody has seen.
- Version the golden set with the guideline: a changed rule changes some gold answers.

#### [day2#checkpoint-1] How do you get enough rare cases into the golden set?

*Checkpoint*

**Question:** The office must build a 240-complaint golden set that tests raters on WARRANTY, about 2.5% of complaints. No complaint is labelled yet. What do you stratify on?

- A. The true category of each complaint
- B. Nothing: draw a random sample of 480 instead
- C. The channel the complaint came through
- D. The language variety and a pre-label, with a floor per stratum

#### [day2#lab-2-1] A stratified golden set

Lab 2.1 · 25 min

Draw a 240-complaint golden set stratified by language variety and pre-label with a floor per stratum, compare its coverage with a random sample, and weight it back to the population.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-311/blob/main/labs/D2_1_draw_stratified_golden.ipynb)

- [ ] What a random sample of 240 misses (4 min)
- [ ] Strata from what is known before labelling (6 min)
- [ ] Allocate with a floor per stratum, and draw (8 min)
- [ ] Coverage under expert labels, and the weights (7 min)
- [ ] ✱ Stretch: Keep half of the gold hidden for later audits

### Session 2: Gold questions and review queues

#### [day2#s2] Gold questions and review queues

*Session 2*

- Estimate each rater's gold accuracy with an interval
- Set a pass rule that needs a minimum number of gold answers
- Route items to acceptance, adjudication or a restricted queue

Course map: Day 2 of 4, session 2 of 4

#### [day2#operations-round] Ten days, six raters, eight gold questions each a day

*The operations round*

- **2,015** work items
- **2,986** labels in all
- **480** gold answers
- **1 in 4** items labelled twice

Distressing complaints go only to the two raters approved for them, R2 and R4.

#### [day2#gold-accuracy-interval] Which raters are clearly above the 0.80 line?

*80 gold answers per rater*

| Rater | Right | Accuracy | 95% Wilson interval |
| --- | --- | --- | --- |
| R1 | 76 | 0.950 | 0.878 to 0.980 |
| R2 | 75 | 0.938 | 0.862 to 0.973 |
| R3 | 71 | 0.888 | **0.7998** to 0.940 |
| R4 | 72 | 0.900 | 0.815 to 0.948 |
| R5 | 57 | 0.712 | **0.605** to 0.800 |
| R6 | 58 | 0.725 | **0.619** to 0.811 |

The Wilson interval suits a share from few answers: it never leaves 0 to 1.

#### [day2#pass-rule-minimum] Judge the lower end of the interval, after a minimum count

*Turning scores into a decision*

```python
# file: Lab 2.2
MIN_GOLD, LOWER = 30, 0.80

def status(row):
    if row.n < MIN_GOLD:
        return "too few"
    return "pass" if row.lo >= LOWER else "watch"
```

- **Why a minimum.** 9 of 9 right has an interval reaching down to about 0.70.
- **Why the lower bound.** A rater passes when we are fairly sure they are good enough, not when they might be. Others are on watch.

#### [day2#routing-rules] Routing sends every item to exactly one queue

*After labelling*

1. **Distressing?** restricted queue: approved raters only
2. **Two labels that disagree?** adjudication
3. **One label from a rater on watch?** re-label
4. **Otherwise** accept

#### [day2#queue-sizes] How much of the round needs a second look?

*2,015 work items, routed*

| Item | Value |
| --- | --- |
| Accept | 1,081 |
| Re-label | 731 |
| Adjudicate | 139 |
| Restricted | 64 |

Together 934 of 2,015, almost half. Tomorrow's work: 3.5 adjudicator hours, 8.3 hours of re-labelling, 3.6 hours in the restricted queue.

#### [day2#restricted-compliance] The restricted queue is audited, not assumed

*Checking the wellbeing rule*

**0** restricted items labelled by a rater who is not approved

- The check reads the labels, not the routing settings.
- A zero is evidence; an unchecked setting is a hope.
- The time limit is checked separately, per rater and day, in Session 3.

#### [day2#checkpoint-2] Does this rater pass?

*Checkpoint*

**Question:** A new rater has answered 12 gold questions and got all 12 right. The office's rule needs 30 gold answers and a lower bound of at least 0.80. What is their status?

- A. Pass: 100% accuracy
- B. Too few: keep giving gold questions until 30
- C. Watch: the interval is too wide
- D. Re-label all their work

#### [day2#lab-2-2] Gold checks and routing

Lab 2.2 · 25 min

Score six raters on the gold questions of a 2,000-item round with Wilson intervals, set a pass rule, and route every item to acceptance, adjudication or the restricted queue.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-311/blob/main/labs/D2_2_set_gold_question.ipynb)

- [ ] Gold accuracy per rater, with an interval (6 min)
- [ ] A pass rule with a minimum count (5 min)
- [ ] Routing: accept, adjudicate, restricted queue (8 min)
- [ ] Queue sizes and adjudicator hours (6 min)
- [ ] ✱ Stretch: Gold questions a rater cannot spot

### Session 3: Rater drift and workload

#### [day2#s3] Rater drift and workload

*Session 3*

- Track gold accuracy per rater over time
- Flag drift against a rater's own baseline, not the team average
- Check workload and distressing-content time against the guideline

Course map: Day 2 of 4, session 3 of 4

#### [day2#drift-versus-steady] The same average can come from two different problems

*Two raters far below the line*

Over ten days R5 scores 0.712 on gold and R6 scores 0.725.

- **Steadily low.** Always below the team. Needs coaching and double labelling (a second label on every item); past work is as good as it ever was.
- **Drift.** Was good, then changed. Needs a conversation about what changed, and recent work re-checked.

Only the daily picture tells the two apart.

#### [day2#daily-accuracy] Which of the two raters drifted?

*Gold accuracy by day, eight answers a day*

| Rater | D1 | D2 | D3 | D4 | D5 | D6 | D7 | D8 | D9 | D10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | 1.00 | 0.88 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.88 | 0.88 | 0.88 |
| R5 | 1.00 | 1.00 | 1.00 | 1.00 | 0.88 | 0.50 | 0.62 | 0.50 | 0.38 | 0.25 |
| R6 | 0.38 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.75 | 0.88 |

R5 falls from day 6; R6 was low from the start. One answer moves a cell by 0.125.

#### [day2#own-baseline-rule] Compare each rater with their own first days

*Deciding when to act*

1. Baseline, the usual level: days 1 to 5, 40 gold answers.
2. Recent: days 8 to 10, 24 gold answers.
3. z: the drop divided by its standard error, the size chance alone would give.
4. Flag when the drop is at least 0.10 and z is at least 2.

| Rater | Base | Recent | z |
| --- | --- | --- | --- |
| R5 | 0.975 | 0.375 | 5.37 |
| R4 | 0.925 | 0.792 | 1.56 |
| R6 | 0.675 | 0.792 | -1.00 |

#### [day2#team-rule-fails] A team rule flags who is lowest, not who changed

*Why not a team-average rule?*

| Rater | Ten-day accuracy | Team rule | Own-baseline rule | Diagnosis |
| --- | --- | --- | --- | --- |
| R5 | 0.712 | flagged | flagged | **drift** |
| R6 | 0.725 | flagged | not flagged | **steady-low** |

> **The response follows the diagnosis.** R5's 211 work labels since day 6 go back for re-checking; R6 stays on double labelling and gets coaching.

#### [day2#what-r5-confuses] What does R5 get wrong from day 6?

*The gold answers R5 got wrong*

| Gold label, days 6 to 10 | R5 said REFUND | R5 right |
| --- | --- | --- |
| DEFECT | 8 | 2 |
| DELIVERY | 7 | 1 |
| REFUND | 6 | 6 |

A pattern like this points at a reading of rule 2 that spread too far: "any mention of money is REFUND".

#### [day2#workload-and-limits] Did anyone pass the 60-minute limit for distressing content?

*Workload against the guideline*

**69 min** R4 on day 7, against a limit of 60

| Item | Value |
| --- | --- |
| R6 | 150 an hour |
| R1 | 93 |
| R5 | 89 |
| R2 | 56 |

R6 labels almost three times as fast as R2 and was below the line from the start: speed is a quality signal too.

#### [day2#checkpoint-3] Which response fits R5?

*Checkpoint*

**Question:** R5 scored 0.975 on gold for five days and 0.375 for the last three. R6 averages about 0.72 over the ten days, with no fall. What should happen to R5's work?

- A. Put R5 on double labelling from now on, like R6
- B. Re-label everything R5 has ever labelled
- C. Re-check R5's work since the drift began, and find out what changed
- D. Nothing: R5's ten-day average is close to R6's

#### [day2#lab-2-3] Find the drifting rater

Lab 2.3 · 25 min

Track gold accuracy per rater over ten days, flag the rater who drifts against their own baseline, tell drift from steady low accuracy, and check distressing-content minutes against the guideline.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-311/blob/main/labs/D2_3_find_drifting_rater.ipynb)

- [ ] Gold accuracy by rater and day (5 min)
- [ ] A drift rule against each rater's own baseline (8 min)
- [ ] Drift or steadily low? (5 min)
- [ ] Workload and distressing-content minutes (7 min)
- [ ] ✱ Stretch: Which categories does the drifting rater now confuse?

### Session 4: Cost and model pre-labels

#### [day2#s4] Cost and model pre-labels

*Session 4*

- Compute cost per accepted label for a labelling design
- Mask personal data and classify what may leave the organisation before a model call
- Compare double, audited single and model-assisted labelling on cost and error

Course map: Day 2 of 4, session 4 of 4

#### [day2#cost-per-accepted-label] Cost per accepted label counts every check, not only the first pass

*What a label costs*

- **Rater time.** Seconds per label times the hourly rate, for every label made.
- **Review time.** Audits and adjudication: 90 seconds of a more senior person.
- **Divide by accepted.** Only labels that passed the design's own checks count.

> **What goes wrong.** A cheap first pass whose error is too high is not cheap: the analysts pay for it later in a wrong figure.

#### [day2#mask-and-classify] Only what is safe leaves the office

*Before any model call*

1. **Raw text** names, phones, IDs, IBANs: classified Restricted
2. **Mask** identifiers replaced by tags
3. **Classify** anything that still looks like an identifier stays Restricted
4. **Send** only what the owner cleared

SDAIA's Generative AI Guidelines for Government tell staff not to enter data classified Restricted or higher into generative AI tools.

#### [day2#arabic-digits-leak] Does one phone-number pattern hide every identifier?

*40 complaints, 30 with personal data*

**20 of 40** complaints still carry an identifying number after a pattern for mobile numbers in Latin digits

```python
# file: mask(text)
t = text.translate(B.TO_LATIN)   # ٠١٢ → 012
for name in ["IBAN", "EMAIL", "PHONE",
             "NATIONAL_ID"]:
    t = re.sub(B.PII_PATTERNS[name],
               f"[{name}]", t)
```

Arabic-Indic digits become Latin digits first; then one pattern for each kind of identifier.

After full masking, 40 of 40 are classified safe to send.

#### [day2#prelabel-call] One request to a language model for each masked complaint

*The pre-labelling step*

Prompt for System message:

```text
You label consumer complaints for a consumer protection office. Reply with exactly one code: REFUND, DEFECT, DELIVERY, PRICE, AD or WARRANTY. Rules in order: warranty repair refused is WARRANTY; refund asked and refused is REFUND; …
```

- **A free hosted model.** An open-weight model through OpenRouter's free tier; any chat-completions endpoint (the common request format) works.
- **Without a key.** A scripted stand-in answers, and the notebook says so. Its labels are keyword rules, not a model's.

#### [day2#three-designs-cost] Which design stays within 5% errors at the lowest cost?

*A trial on 300 gold complaints*

| Design | SAR per accepted label | Error against gold | Adjudicated |
| --- | --- | --- | --- |
| Double labelling, splits adjudicated | 1.94 | 0.3% | 51 |
| Audited single labelling: one label, 15% checked | 0.93 | 5.0% | 5 |
| Model-assisted: every pre-label checked by a person | 0.37 | 10.0% | 0 |

With a limit of 5% wrong labels, audited single labelling is the cheapest design that qualifies.

#### [day2#anchoring] What happens when the pre-label is wrong?

*Why the model-assisted design errs*

**28%** of 60 wrong pre-labels confirmed by the person checking

- Anchoring: a suggested answer pulls people towards it. Confirming is fast; disagreeing takes thought.
- Hide the pre-label on a sample of items to measure the effect.
- Never accept a pre-label unseen.

#### [day2#qc-report] The quality-control report in five lines

*Today's labs, on one page*

1. Gold accuracy per rater with intervals; R3 (by a hair), R5 and R6 on watch.
2. R5 drifted from day 6; 211 work labels re-checked. R6 steadily low: coaching and double labelling.
3. Queues: 1,081 accepted, 731 re-label, 139 adjudication, 64 restricted; 15 hours of review.
4. One breach of the distressing-content limit (R4, day 7, 69 minutes); routing cap added.
5. Audited single labelling at SAR 0.93 per accepted label and 5.0% error.

#### [day2#checkpoint-4] Which design would you choose?

*Checkpoint*

**Question:** Analysts accept at most 5% wrong labels. Double labelling costs SAR 1.94 at 0.3% error; audited single SAR 0.93 at 5.0%; model-assisted SAR 0.37 at 10.0%. Which design, and why?

- A. Model-assisted: it is the cheapest
- B. Double labelling: it has the fewest errors
- C. A mix of all three in equal shares
- D. Audited single: the cheapest design within the error limit

#### [day2#lab-2-4] Cost per accepted label

Lab 2.4 · 25 min

Mask and classify complaints before any model call, pre-label the masked ones through a chat-completions endpoint, and compare cost per accepted label and error across double, audited single and model-assisted labelling.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-311/blob/main/labs/D2_4_compare_cost_per.ipynb)

- [ ] Mask personal data; classify what may leave (7 min)
- [ ] Pre-label masked complaints through the endpoint (5 min)
- [ ] Cost and error of three designs (9 min)
- [ ] Choose a design, and the condition that would change it (4 min)
- [ ] ✱ Stretch: Anchoring: how often do people confirm a wrong pre-label?

#### [day2#wrap-up] Three things to keep

*Day 2 · wrap-up*

- **Gold that covers the rare.** Stratify on what you know before labelling, with a floor; weight before you estimate.
- **Own baseline for drift.** A team rule finds the lowest; an own-baseline rule finds who changed.
- **Mask, classify, then count cost.** Nothing Restricted leaves; cost is compared within the error limit.

#### [day2#next] Day 3: Rules and monitors

*Next*

Four source tables with planted defects. The first lab is AI-off: find what is wrong and propose rules on your own.

## Day 3: Rules, monitors and contracts

Turn analysts’ requirements into rules, monitors and a contract

#### [day3#title] Rules, monitors and contracts

*SDAIA Academy · Data Quality, Labelling and Pipelines for Analysis*

Day 3: Turn analysts’ requirements into rules, monitors and a contract

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-311

#### [day3#review-day2] Who needs which response?

*Review of Day 2*

**Question:** Over ten days R5 and R6 both average about 0.72 on gold. R5 scored 0.975 in the first five days and 0.375 in the last three; R6 scored 0.68, then 0.79. What do you do?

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

- **Complaints.** The portal extract of 5 September: 30,300 rows, one per complaint, with its label.
- **Merchants.** The registry: 153 rows, with a commercial registration (CR) number.
- **Regions.** Thirteen regions with their populations: the denominator of the rate.
- **Case actions.** 30,148 actions taken by officers: warnings, referrals, refunds.

> **What goes wrong.** Each table can be correct on its own and the join still wrong: a missing region drops a complaint from the rate silently.

#### [day3#six-dimensions] Six questions to ask of any column

*Before writing any rule*

> **Recap.** A quality dimension names one way data can be wrong.

| Dimension | The question | In the office's extract |
| --- | --- | --- |
| Completeness | Is the value there? | Region empty on 414 complaints |
| Uniqueness | Is each thing recorded once? | 60 complaint ids appear twice |
| Validity | Is the value allowed? | Category "defect" and "C7"; region R99 |
| Consistency | Do related values agree? | 85 closed before they were received |
| Accuracy | Is the value true? | Amounts of SAR 694,783 |
| Timeliness | Is it recent enough? | Newest complaint against the extract date |

**New today:** an owner for each rule, defects in a batch and not a row, and rules that run every month.

#### [day3#profile-as-text] Summarise every column, loaded as text

*A first look*

A profile is one row of facts per column: empty, distinct, smallest, largest, most common.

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

- **Why text.** A typed load fails on a value that does not fit, before anyone sees what was sent.
- **Across tables.** An orphan action, one whose complaint is missing, shows only when two profiles are read together.

#### [day3#profile-findings] The profile points at the anomalies; one query confirms each

*Read from the profile*

| What the profile shows | Confirmed by | Rows |
| --- | --- | --- |
| 30,300 rows, 30,240 distinct ids | count minus count distinct | 60 |
| 13 category codes for six categories | codes outside the six | 170 |
| Maximum amount SAR 694,783 | amounts above SAR 50,000 | 619 |
| Latest received date 2027-06-25 | after the extract date | 12 |
| 14 region codes for 13 regions; 414 empty | not in the regions table | 600 |
| Actions for 22,676 complaint ids | action without a complaint | 150 |

#### [day3#halala-batch] What happened to the app's amounts in August?

*Median amount, by month and channel*

| Item | Value |
| --- | --- |
| Web, August | SAR 530 |
| App, June | SAR 545 |
| App, July | SAR 694 |
| App, August | SAR 54,706 |

The new app export sent halalas, 100 to a riyal. A batch defect moves every row; a limit on one row sees only some.

Only 619 of the 1,194 amounts pass SAR 50,000.

#### [day3#rule-anatomy] A rule says who owns it, what it checks and how much failure is accepted

*What a rule must state*

```python
# file: pipeline/rules.py
dict(id="C01", dimension="completeness",
     owner="Head of market monitoring",
     table="complaints",
     description="Every complaint has a region: "
                 "the rate is published by region",
     attributes=["region_code"],
     ..., max_rate=0.03,
     sql="SELECT rid FROM complaints WHERE "
         "region_code IS NULL OR trim(region_code) = ''")
```

- **Owner.** Who accepts the limit and answers when the rule fires.
- **Business description.** Why the figure needs it, in the user's words.
- **Threshold.** The share of failing rows the owner accepts.

#### [day3#checkpoint-1] Is the maximum enough?

*Checkpoint*

**Question:** The profile shows a maximum amount of SAR 694,783. The data engineer proposes one rule: "no amount above SAR 50,000". August's app batch was sent in halalas. Which of those amounts does his rule miss?

- A. The halala amounts that stayed under SAR 50,000; a rule on the batch's median catches them
- B. None: every halala amount is above SAR 50,000
- C. Only the amounts of August's duplicated complaints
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

- The same query **counts** failures, **lists** them and **sets** them aside.
- Every table gets a row id, `rid`, so a failing row can be named.
- Rules run on text: a bad value fails the rule, not the load.

#### [day3#severity-ladder] What should happen when a rule fails?

*One failing rule*

1. **Warn** log it; the run goes on
2. **Quarantine** set the failing rows aside with the rule id; stop above the threshold
3. **Block** stop before anything is published

> **The rule's severity.** Quarantine when the remaining rows are still right; block when the error could be in rows that look fine.

#### [day3#rule-results] Which rules stop the run?

*Seven of the eleven rules, on the September extract*

| Rule | Dimension | Owner | Failing | Threshold | Action |
| --- | --- | --- | --- | --- | --- |
| U01 one row per id | uniqueness | Data engineer | 60 | 0.5% | quarantined |
| C01 region present | completeness | Market monitoring | 414 | 3% | quarantined |
| V02 category valid | validity | Labelling lead | 170 | 1% | quarantined |
| K01 closed after received | consistency | Data engineer | 85 | 0.5% | quarantined |
| A01 amount up to SAR 50,000 | accuracy | Market monitoring | 619 | 0.1% | stop |
| A02 monthly median by channel | accuracy | Market monitoring | 1,195 | 0.1% | stop |
| U02 one entry per CR number | uniqueness | Data engineer | 3 | 0 | logged |

#### [day3#judge-both-ways] Catch every planted defect, and stay quiet on clean data

*How a rule set is judged*

- **On the extract with defects.** Eight seeded defects, planted on purpose: each one caught in full by the rule meant for it.
- **On the clean extract.** The same eleven rules on the same month without defects: no row fails.

> **What goes wrong.** A rule that fires on good data trains people to ignore it, and then to switch it off.

#### [day3#schema-at-read] Declare the types while reading the file

*The other way to load*

A schema at read states the type of each column. Rows that do not fit go to a reject table.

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

Each reject keeps its line, its column, the error and the raw line: proof for whoever sent the file.

#### [day3#rejects-as-rule] What if the same file is loaded as text and converted later?

*Text and rules, or types and rejects?*

- **Text, then TRY_CAST.** The 269 amounts become NULL: a silent cast. A01 catches none; that week's refund totals drop without a warning.
- **Typed at read, with rejects.** The 269 rows land in the reject table. The reject count is one more rule, with an owner, a threshold and a severity.

> **At the office.** Any reject in a column readers use blocks the run: rejected rows are not random. Owner: the data engineer.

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

> **What goes wrong.** A rule tests a defect someone imagined. A value can be allowed and still be far too common, and no rule sees that.

#### [day3#month-as-numbers] Turn each month of each channel into the same eleven numbers

*Comparing months*

| Kind | Numbers | What a change can mean |
| --- | --- | --- |
| Volume | rows | a file is late, cut short or sent twice |
| Missingness | empty share of merchant id, region, closed date | a form or an export stopped sending a field |
| Mix | share of each of the six categories | a default value, a new screen, a relabelling |
| Level | median amount | a unit or a currency changed |

Four channels give 44 numbers a month. Comparing them with twelve normal months is profile monitoring.

#### [day3#limits-from-normal-months] Twelve normal months set the limits

*How far is too far?*

> **Recap.** The standard deviation is the typical distance of values from their mean.

- **Control limits.** The usual choice: the mean plus or minus three standard deviations.

- **0.157 to 0.233** limits for the empty share of merchant id in the app: mean 0.195, standard deviation 0.013
- **0.756** the value in September: z = 44

z = (value - mean) / standard deviation of the normal months.

#### [day3#five-alerts] Five of 44 numbers are outside their limits

*The September delivery*

| Channel | Number | Normal mean | September | z |
| --- | --- | --- | --- | --- |
| app | empty merchant id | 0.195 | 0.756 | 44.3 |
| app | share DELIVERY | 0.212 | 0.392 | 19.1 |
| app | share REFUND | 0.272 | 0.207 | -8.4 |
| call centre | rows | 449 | 298 | -8.1 |
| web | empty closed date | 0.402 | 0.370 | -3.5 |

#### [day3#missingness-jump] When did the app's merchant ids go missing?

*The first alert, day by day*

| Item | Value |
| --- | --- |
| 1 to 7 September | 0.09 to 0.26 a day |
| 8 to 30 September | 0.84 to 1.00 a day |

The change log of the producers, the teams that send the files: on 8 September app 5.0 brought a new merchant search. It sends the name as typed, and almost never the registry id.

#### [day3#daily-limit] A day has fewer rows than a month, so its limit is wider

*Finding the first day*

- **The daily limit.** p + 3 x sqrt(p x (1 - p) / n), where p is the normal share and n the rows of that day.
- **In the app.** About 37 complaints a day: the daily limit for an empty merchant id is about 0.39, not 0.233.

With it, both app alerts start on 8 September, the day of the release.

#### [day3#stability-index] A stability index sums the change over all six categories

*One number for a whole mix*

- **Population stability index.** PSI = sum over categories of (new share - normal share) x ln(new share / normal share)
- **Its limit.** Compute each normal month against the other eleven; the largest value is what chance alone can do.

| Channel | September | Largest normal month |
| --- | --- | --- |
| app | 0.164 | 0.020 |
| web | 0.011 | 0.024 |
| call centre | 0.012 | 0.022 |
| email | 0.020 | 0.032 |

#### [day3#alert-to-cause] An alert says where to look; the change log and the dates say why

*What each alert turned out to be*

| Alerts | Evidence | Cause | What happens |
| --- | --- | --- | --- |
| app: merchant id, DELIVERY, REFUND | start on 8 September, the day app 5.0 shipped | release | hold app figures by merchant and category |
| call centre: rows | file ends 19 September; export job moved 20 September | late file | wait, or state completeness (Day 4) |
| web: closed date | small, harmless direction, no change behind it | chance | log it; watch October |

#### [day3#alerts-cost] With 44 numbers a month, the limit decides how often people are called for nothing

*Alerts when nothing is wrong*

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

#### [day3#producer-consumer] A data contract writes down what a table's users rely on

*A promise about a table*

- **Producer: data engineer.** Runs the preparation pipeline and publishes `complaints_prepared`. Runs the contract before publishing.
- **Consumer: market monitoring.** Builds the monthly rate from it. Agrees what it says; can run the contract on arrival.

> **What goes wrong.** Without one, a renamed column breaks the report on the morning it is due, and nobody knew it was relied on.

#### [day3#odcs-schema] One entry for each column the consumer uses

*An open standard, v3.2.0*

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

- The Open Data Contract Standard (ODCS): open, vendor-neutral, from the Linux Foundation's Bitol project.
- Ten properties for the ten columns of today's table.
- `description` says purpose, usage and limitations, in words.

#### [day3#quality-clauses] A ready-made metric, or a SQL query that returns a number

*What the values must satisfy*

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
    query: SELECT count(*) FROM {object}
           WHERE {property} > 50000
    mustBe: 0
```

- A quality clause sets a limit on one number.
- Ready-made metrics: nullValues, missingValues, invalidValues, duplicateValues, rowCount.
- Six clauses in Lab 3.4, plus "required" on seven columns.

#### [day3#compile-to-sql] Every clause becomes one query and one comparison

*A contract that runs*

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

#### [day3#breaking-vs-compatible] Which of these changes break the contract?

*Three proposed changes*

| Change | Contract result | Version |
| --- | --- | --- |
| A: `region_code` renamed to `region`; `amount_sar` sent as "SAR 120.00" | 3 checks fail: column missing, type changed, amount clause cannot run | 2.0.0 |
| B: a nullable `merchant_name` added | every check passes: a compatible change | 1.1.0 |
| C: a corrected description | nothing to check | 1.0.1 |

A breaking change fails the contract: it needs a new major version, agreed by both sides.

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

## Capstone: Capstone project presentations

A labelled, quality-gated table for a municipality, reviewed live with a seeded defect

#### [capstone#title] Capstone project presentations

*SDAIA Academy · Data Quality, Labelling and Pipelines for Analysis*

Capstone: A labelled, quality-gated table for a municipality, reviewed live with a seeded defect

Data Science Track · 4 teaching days + capstone day · 10 min talk and demo · DS-311

#### [capstone#agenda] How the presentations run

*Capstone*

- **Expectations and final prep**: the case, the rubric, a last rehearsal
- **Presentations with a seeded defect**: ten minutes each, the defect run live
- **Review and closing**: peer feedback, the trainer's review, what next

#### [capstone#the-case] A municipality wants a figure it can defend

*The capstone case*

- **The requests.** 2,000 maintenance requests in Arabic, Gulf dialect, English and a mix; five categories with three boundaries to decide.
- **The tables.** The request extract, seven districts with populations, contractors and work orders with costs.
- **The figure.** Requests per 10,000 residents by district and category, and repair cost per contractor.

The same chain as the consumer protection office's: guideline and agreement, rules and a contract, a gated pipeline, an incident note.

#### [capstone#hand-in] What each repository holds

*The repository*

- A **guideline** with a change log tied to measured disagreements, and agreement for two pilot rounds.
- **Rules** with owners, dimensions, thresholds and severities, and an **ODCS contract**.
- A **pipeline** with a lock file and a CI workflow, run from a clean checkout.
- **Two run logs**: one passing on clean data, one stopped by a defect the team seeded, with its **incident note**.
- A **README** reporting agreement and rule results from the two runs, and a datasheet section.

#### [capstone#rubric] The rubric

*How presentations are scored*

| Item | Value |
| --- | --- |
| Guideline and agreement | 25% |
| Rules and contract | 25% |
| Pipeline | 25% |
| Incident handling | 15% |
| Reproducibility | 10% |

> **Show results from at least two measured runs.** A claim without a number is a plan, not a result.

#### [capstone#format] 10 minutes for each team, most of it live

*Format*

- **1 · Your table · 2'.** The figure, your agreement by variety, your rules. One slide or the README.
- **2 · The seeded defect · 6'.** Clone, run on the assessor's extract, show it stop or quarantine, trace it to its rule and rows.
- **3 · Questions · 2'.** Two questions on the guideline and the agreement figures.

> **Peer feedback.** After each talk, everyone writes one strength, one question and one suggestion.

#### [capstone#seeded-review] What the assessor looks for in six minutes

*The live review*

1. **1 · Clean clone** no local files
2. **2 · Run** on the seeded extract
3. **3 · Stop or set aside** by which rule, how many rows
4. **4 · Trace** rows, cause, affected outputs

> **The question to answer.** "Which figure would have been wrong, and by how much?"

#### [capstone#running-order] Who presents when

*Running order*

| # | Team | Seed and defect |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#final-prep] Final prep · 20 minutes

*Before the first presentation*

Clone your repository on this laptop, run it once on clean data, and check your README's numbers.

#### [capstone#now-presenting] Table, defect and questions

*Now presenting*

#### [capstone#review] What the presentations showed

*Trainer review*

- **Strongest patterns.** What several projects got right.
- **Common gaps.** What most projects would fix next.
- **One surprise.** Something nobody expected.

#### [capstone#what-next] Keep going

*After the course*

- **The follow-up task:** apply one rule set and a contract to a table from your own work within four weeks, and send the run logs (labs/follow_up.md).
- **Your project stays yours:** keep it reproducible and add the next improvement you named today.
- **DS-306:** measuring the labels a model makes against a gold set, the step after this week's.
- **AE-306:** contracts, orchestration and quality tests at platform scale.

#### [capstone#thanks] Thank you

*SDAIA Academy*

Data Quality, Labelling and Pipelines for Analysis
