---
name: bloodwork-marker-trend
description: "One blood marker over the years in Bloodwork: every measurement with its date, lab and range, the highest and the lowest, and when the lab's flag came or went. Use when the person asks how a blood value changed over time, for its history or a chart of it, or what it was on a date."
---

# One marker over time

1. get_biomarker_history with the marker's slug or the person's own word for it (A1C, vitamin D). When it has none, it answers the markers they do have: offer the closest.
2. With three measurements or more, draw a line chart when you can: dates along the bottom, one point a measurement, the lab's range as a band. Points from labs with different ranges keep their own; say so under the chart.
3. In words: the latest value and its date, the highest and the lowest with their dates, and when the lab started or stopped flagging it.

- Two measurements are a before and an after, not a trend. Say how many there are.
- Never draw one line through different units or two people. Each answer names the person when there is one.
- Never predict the next value.

Give each value with its date, its unit and the range the lab printed beside it. High and low are the lab's flags: say "the lab flagged it high", and never call a value normal, good or bad yourself. A value the lab marked critical comes first, with the plain advice to call their doctor or the lab today. What a result means for them, and any change to a medicine, a supplement or a diet, is a question for their doctor. Nothing here is a diagnosis. When they have no reports yet, there is nothing to read: offer to add one now (bloodwork-add-a-report).

## Examples

- "Show my ferritin over time"
- "What was my cholesterol in 2024?"
- "When did my TSH first go high?"
