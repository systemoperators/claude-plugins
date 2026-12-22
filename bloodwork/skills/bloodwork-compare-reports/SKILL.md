---
name: bloodwork-compare-reports
description: "Two blood test reports in Bloodwork side by side: every test both hold, what went up or down, what the lab flagged in one and not the other, and what only one report has. Use when the person asks to compare blood tests, what changed since last time, or for before and after a diet, a medicine or a training block."
---

# Compare two reports

1. list_my_results answers the reports with their dates. "Since last time" is the newest two; for a before and after, ask for the date it started and take the report on each side of it.
2. get_report for each, both calls together.
3. Match the tests by biomarker_slug, never by name: two labs can print the same test differently.

## The answer

- One sentence first: how many tests both reports hold, how many moved from flagged to not flagged, and the other way.
- A table of what changed most or changed its flag: test, earlier value, later value, each with its own lab's range and flag.
- Then what only one of the reports holds, on one line.

## Careful with

- different units: compare a pair only when the unit is the same. When it is not, show both as printed and say so (bloodwork-units).
- different labs: the ranges can differ, so a flag can change while the value barely does. Say that when it happens (bloodwork-reference-ranges).
- two dates are not a trend: with more than two reports, offer bloodwork-marker-trend.
- what caused a change: give the dates and leave the cause to them and their doctor.

Give each value with its date, its unit and the range the lab printed beside it. High and low are the lab's flags: say "the lab flagged it high", and never call a value normal, good or bad yourself. A value the lab marked critical comes first, with the plain advice to call their doctor or the lab today. What a result means for them, and any change to a medicine, a supplement or a diet, is a question for their doctor. Nothing here is a diagnosis. When they have no reports yet, there is nothing to read: offer to add one now (bloodwork-add-a-report).

## Examples

- "What changed since my last blood test?"
- "Compare my March and September results"
- "Did anything move after I started running?"
