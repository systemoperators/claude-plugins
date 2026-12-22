---
name: bloodwork-results-table
description: "The person's blood test results as a table or a CSV: one report, or chosen markers across every report, with dates, units, the lab's ranges and flags. Use when the person wants their lab results in a spreadsheet, as a table, as CSV, or copied somewhere else."
---

# Results as a table

- One report: get_report, a row a value. Columns: test, value, unit, range low, range high, flag, please check.
- Markers over time: get_biomarker_history for each marker, the calls together. A row a date and a column a marker, with the unit in the heading. A marker that has two units gets two columns.
- Everything: list_my_results, then get_report for each. With more than ten reports, say how many and ask whether they want all of them.

Copy every number exactly as the tool answered it: never round, convert or fill in a gap. An empty cell stays empty. A value given in words (negative, trace) stays in words. Keep the date the blood was taken, not the date the report was added.

Make a file when you can, else a table in the chat. Bloodwork also gives everything it holds about them as one file: Account › Download My Data on bloodwork.md.

When they have no reports yet, there is nothing to read: offer to add one now (bloodwork-add-a-report).

## Examples

- "Put my last blood test in a spreadsheet"
- "A table of my cholesterol and glucose by date"
- "Export all my results as CSV"
