---
name: bloodwork-kidney
description: "Kidney tests and electrolytes in Bloodwork: creatinine, eGFR, BUN, cystatin C, the albumin to creatinine ratio, sodium and potassium, from the person's own reports over time with their lab's ranges, and what each test measures. Use when the person asks about their kidney tests, creatinine, eGFR, BUN, sodium or potassium, or what is in a metabolic panel."
---

# Kidney tests and electrolytes

## Their own values

1. get_biomarker_history for each test they ask about, the calls made together. For the whole group: `creatinine`, `egfr`, `bun`, `cystatin-c`, `albumin-creatinine`, `sodium`, `potassium`, `uric-acid`. One they never had tested answers the ones they do have; leave it out.
2. Show a short table: test, latest value with its date, the lab's range, the lab's flag, and the value before it.
3. Then one or two sentences on what moved, in plain words. eGFR is worked out from creatinine or cystatin C by the lab. Give the lab's printed eGFR and never work one out.

Give each value with its date, its unit and the range the lab printed beside it. High and low are the lab's flags: say "the lab flagged it high", and never call a value normal, good or bad yourself. When they have no reports yet, there is nothing to read: offer to add one now (bloodwork-add-a-report).

## What the tests are

get_biomarker with a slug above answers what a test measures, the ranges named labs publish, and what a cited guideline says moves it. Pass on the page's link, and name the lab beside every published range. get_panel answers what the panel holds (`renal-function-panel`, `basic-metabolic-panel`). get_condition answers the tests followed for `chronic-kidney-disease`, and how often a cited guideline repeats them.

A value the lab marked critical comes first, with the plain advice to call their doctor or the lab today. What a result means for them, and any change to a medicine, a supplement or a diet, is a question for their doctor. Nothing here is a diagnosis.

## Examples

- "How has my creatinine changed?"
- "Go through my kidney results"
- "What is in a basic metabolic panel?"
