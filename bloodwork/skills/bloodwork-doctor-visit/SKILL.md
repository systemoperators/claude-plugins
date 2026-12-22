---
name: bloodwork-doctor-visit
description: "A one-page summary of the person's blood tests to take to a doctor: what the lab flagged, how those values moved, what has not been measured in a while, and questions to ask. Use when the person has an appointment coming, asks what to ask their doctor about their results, or wants their blood tests summed up to print or send."
---

# Get ready for a doctor's visit

1. Ask what the visit is for, if they have not said. One question, then start.
2. get_flagged_markers and list_my_results, together.
3. get_biomarker_history for each flagged marker and for what the visit is about.
4. For a condition they name, get_condition answers which tests are followed for it and how often a cited guideline repeats them. Say which of those their reports do not hold, as a question for the doctor.

## The page

Keep it to one page, in plain words, in this order:

- **Latest tests**: the date and the lab of the newest report.
- **Flagged by the lab**: a table with test, latest value, the lab's range, and the two values before it with dates.
- **Asked about**: the values the visit is about, the same way.
- **Questions**: three to five, written from the values, such as "My LDL was flagged on the last two tests. Should it be repeated, and when?" Questions only, never a suggested answer or a treatment.

What they tell you about symptoms or medicines goes in only when they ask for it, in their own words.

Give each value with its date, its unit and the range the lab printed beside it. High and low are the lab's flags: say "the lab flagged it high", and never call a value normal, good or bad yourself. A value the lab marked critical comes first, with the plain advice to call their doctor or the lab today. What a result means for them, and any change to a medicine, a supplement or a diet, is a question for their doctor. Nothing here is a diagnosis. When they have no reports yet, there is nothing to read: offer to add one now (bloodwork-add-a-report).

## Examples

- "I see my doctor on Thursday, sum up my blood tests"
- "What should I ask about my results?"
- "Make a one-page summary I can print"
