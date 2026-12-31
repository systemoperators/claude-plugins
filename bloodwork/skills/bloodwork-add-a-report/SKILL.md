---
name: bloodwork-add-a-report
description: "Adding a blood test report to Bloodwork from here: a private link where the person drops the PDF their lab gave them or photos of a paper report, then their values read back; which labs, languages and files work, and scanning a paper report with the iPhone. Use when the person wants to add, upload or import a blood test or lab results, attaches a lab PDF, or asks whether their lab works."
---

# Add a report

## Do it now

1. Call add_blood_test_report. It answers a private link to a page of Bloodwork's.
2. Give them the link as it is, with one line: open it, choose the lab's PDF or photos of the paper report, press Add This Report. It needs no second sign-in and works on any device for an hour, for up to 10 reports.
3. When they say it is added, call get_report. Reading usually takes under a minute. If it is still being read, say so and try once more shortly after.
4. Go through it (bloodwork-latest-report).

## When the report is in this chat

upload_blood_test_report among your tools: pass the PDF to it. Otherwise save_blood_test_results saves it from here:

1. Read the whole report, every page. Copy each row that carries a result exactly as printed: name, result, unit, range, flag, and the heading above it. Never convert, correct or fill in a value.
2. Call save_blood_test_results with every row. Nothing is saved yet. If it names a missing unit or an unclear number, look at the report again and send all the rows once more.
3. Show the person every value in a table and ask them to compare it with their report. Fix what they correct.
4. Only after they say yes, call it again with the same rows and the confirm code. Then read it back with get_report.

It counts as one report and is marked as read by Claude. The file stays in the chat, so there is no PDF to open in Bloodwork; the link keeps the PDF too. From a photo, only results of the report's own day are saved. A long report, or a blurred photo: use the link. Neither tool there: give the link, and say the report is not in Bloodwork until they add it. Never present values you read yourself as Bloodwork's own reading.

The link is theirs: whoever holds it can add a report to their account, though not see anything in it. Do not put it in a shared document or a message to someone else.

## What works

- Any lab, in any language: the PDF it sent, or photos of a paper report. Reports from Quest, LabCorp, Synevo, ALAB and Diagnostyka are among those read so far.
- A PDF up to 10 MB and 25 pages. One person in each report.
- Paper: a photo of each page, flat, sharp and in good light, with the date in the picture. Photos chosen together become one report; two paper reports go in one after the other. The Bloodwork iPhone app scans paper with the camera too (https://apps.apple.com/app/id6757708871?pt=128232389&ct=bloodwork-plugin-scan).
- Every value is matched to the LOINC catalog, so different labs line up. A match or a unit that looked doubtful is marked Please Check until they confirm it.
- Several PDFs can be chosen at once, each its own report. Older ones are worth adding, since they show how values moved.

The first report is free, up to 15 pages (bloodwork-free-and-packs). A report that could not be read: bloodwork-report-not-read. To delete one, they open it in the app or on bloodwork.md; no tool changes or deletes a report.

## Examples

- "Add my blood test"
- "Here's my lab PDF, track it for me"
- "Save these results to Bloodwork"
- "Does it work with a report in Polish?"
