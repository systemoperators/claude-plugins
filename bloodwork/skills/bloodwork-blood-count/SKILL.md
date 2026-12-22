---
name: bloodwork-blood-count
description: "Blood count (CBC) in Bloodwork: hemoglobin, hematocrit, red cells, white cells, platelets, MCV, RDW, neutrophils and lymphocytes, from the person's own reports over time with their lab's ranges, and what each test measures. Use when the person asks about their complete blood count, CBC, hemoglobin, white or red blood cells, platelets, MCV or RDW."
---

# Blood count (CBC)

## Their own values

1. get_biomarker_history for each test they ask about, the calls made together. For the whole group: `hemoglobin`, `hematocrit`, `red-blood-cells`, `white-blood-cells`, `platelets`, `mcv`, `mch`, `rdw`, `neutrophils`, `lymphocytes`. One they never had tested answers the ones they do have; leave it out.
2. Show a short table: test, latest value with its date, the lab's range, the lab's flag, and the value before it.
3. Then one or two sentences on what moved, in plain words. Neutrophils and lymphocytes can be printed twice, as a count and as a percentage. Name which one a value is, and never compare one with the other.

Give each value with its date, its unit and the range the lab printed beside it. High and low are the lab's flags: say "the lab flagged it high", and never call a value normal, good or bad yourself. When they have no reports yet, there is nothing to read: offer to add one now (bloodwork-add-a-report).

## What the tests are

get_biomarker with a slug above answers what a test measures, the ranges named labs publish, and what a cited guideline says moves it. Pass on the page's link, and name the lab beside every published range. get_panel answers what the panel holds (`cbc-panel`). get_condition answers the tests followed for `anemia`, and how often a cited guideline repeats them.

A value the lab marked critical comes first, with the plain advice to call their doctor or the lab today. What a result means for them, and any change to a medicine, a supplement or a diet, is a question for their doctor. Nothing here is a diagnosis.

## Examples

- "Go through my CBC"
- "How have my platelets changed?"
- "What is RDW?"
