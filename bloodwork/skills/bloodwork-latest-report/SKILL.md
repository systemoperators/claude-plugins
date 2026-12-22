---
name: bloodwork-latest-report
description: "The person's latest blood test, gone through in plain words: what the lab flagged first, then the rest by group, what changed since the time before, and what each flagged test measures. Use when the person asks to go through, explain or summarize a blood test report, or says new results are in."
---

# Go through a report

## Read it, in one go

1. get_report with no result_id answers the newest report. For an older one, take its result_id from list_my_results.
2. For each test the lab flagged, get_biomarker_history (was it flagged before?) and get_biomarker (what it measures). Make these calls together. With more than six flagged, take the ones flagged for the first time and offer the rest.

## The answer

- First line: the lab, the date, how many values and how many the lab flagged.
- **Flagged by the lab**: each one with its value, the lab's range, the value before it, and one sentence on what the test measures.
- **Marked Please Check**: values whose match or unit looked doubtful. Ask them to compare these with the PDF on the report's page; do not read anything into them until they do.
- **The rest**: grouped (blood count, cholesterol, liver, kidney, sugar, thyroid, iron, vitamins), one short line a group. Do not list forty values unless asked.
- The report's page link at the end.

Give each value with its date, its unit and the range the lab printed beside it. High and low are the lab's flags: say "the lab flagged it high", and never call a value normal, good or bad yourself. A value the lab marked critical comes first, with the plain advice to call their doctor or the lab today. What a result means for them, and any change to a medicine, a supplement or a diet, is a question for their doctor. Nothing here is a diagnosis.

When they have no reports yet, there is nothing to read: offer to add one now (bloodwork-add-a-report).

## Examples

- "Go through my latest blood test"
- "My new results are in, what changed?"
- "Explain my September report"
