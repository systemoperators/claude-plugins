---
name: bloodwork-thyroid
description: "Thyroid tests in Bloodwork: TSH, free T4, free T3 and thyroid peroxidase antibodies, from the person's own reports over time with their lab's ranges, and what each test measures. Use when the person asks about their thyroid, TSH, free T4, free T3 or thyroid antibodies, or how often thyroid tests are repeated."
---

# Thyroid tests

## Their own values

1. get_biomarker_history for each test they ask about, the calls made together. For the whole group: `tsh`, `free-t4`, `free-t3`, `thyroperoxidase-ab`. One they never had tested answers the ones they do have; leave it out.
2. Show a short table: test, latest value with its date, the lab's range, the lab's flag, and the value before it.
3. Then one or two sentences on what moved, in plain words. Labs print different ranges for free T4 and free T3, often in different units. Compare each value with the range on its own report.

Give each value with its date, its unit and the range the lab printed beside it. High and low are the lab's flags: say "the lab flagged it high", and never call a value normal, good or bad yourself. When they have no reports yet, there is nothing to read: offer to add one now (bloodwork-add-a-report).

## What the tests are

get_biomarker with a slug above answers what a test measures, the ranges named labs publish, and what a cited guideline says moves it. Pass on the page's link, and name the lab beside every published range. get_condition answers the tests followed for `hypothyroidism` and `hyperthyroidism`, and how often a cited guideline repeats them.

A value the lab marked critical comes first, with the plain advice to call their doctor or the lab today. What a result means for them, and any change to a medicine, a supplement or a diet, is a question for their doctor. Nothing here is a diagnosis.

## Examples

- "How has my TSH changed?"
- "Go through my thyroid results"
- "How often is TSH checked in hypothyroidism?"
