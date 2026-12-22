---
name: bloodwork-liver
description: "Liver tests in Bloodwork: ALT, AST, GGT, bilirubin, alkaline phosphatase and albumin, from the person's own reports over time with their lab's ranges, and what each test measures. Use when the person asks about their liver tests, ALT, AST, GGT, bilirubin or alkaline phosphatase, or what is in a liver panel."
---

# Liver tests

## Their own values

1. get_biomarker_history for each test they ask about, the calls made together. For the whole group: `alt`, `ast`, `ggt`, `bilirubin-total`, `bilirubin-direct`, `alkaline-phosphatase`, `albumin`. One they never had tested answers the ones they do have; leave it out.
2. Show a short table: test, latest value with its date, the lab's range, the lab's flag, and the value before it.
3. Then one or two sentences on what moved, in plain words. Show the liver tests from one report together, since the same draw is what a doctor reads side by side.

Give each value with its date, its unit and the range the lab printed beside it. High and low are the lab's flags: say "the lab flagged it high", and never call a value normal, good or bad yourself. When they have no reports yet, there is nothing to read: offer to add one now (bloodwork-add-a-report).

## What the tests are

get_biomarker with a slug above answers what a test measures, the ranges named labs publish, and what a cited guideline says moves it. Pass on the page's link, and name the lab beside every published range. get_panel answers what the panel holds (`hepatic-function-panel`).

A value the lab marked critical comes first, with the plain advice to call their doctor or the lab today. What a result means for them, and any change to a medicine, a supplement or a diet, is a question for their doctor. Nothing here is a diagnosis.

## Examples

- "Has my ALT come down?"
- "Go through my liver results"
- "What does GGT measure?"
