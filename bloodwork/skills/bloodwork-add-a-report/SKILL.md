---
name: bloodwork-add-a-report
description: "Adding a blood test report to Bloodwork from here: a private link where the person drops the PDF their lab gave them, then their values read back; which labs, languages and files work, and scanning a paper report with the iPhone. Use when the person wants to add, upload or import a blood test or lab results, attaches a lab PDF, or asks whether their lab works."
---

# Add a report

## Do it now

1. Call add_blood_test_report. It answers a private link to a page of Bloodwork's.
2. Give them the link as it is, with one line: open it, choose the lab's PDF, press Add This Report. It needs no second sign-in and works on any device for an hour, for up to 10 reports.
3. When they say it is added, call get_report. Reading usually takes under a minute. If it is still being read, say so and try once more shortly after.
4. Go through it (bloodwork-latest-report).

When upload_blood_test_report is among your tools and the PDF is in the chat, pass the PDF to it instead of giving a link.

When the PDF is in the chat and that tool is not there, you can read the PDF for them, but it is not in Bloodwork until they add it with the link. Say that. Never present values you read yourself as Bloodwork's.

The link is theirs: whoever holds it can add a report to their account, though not see anything in it. Do not put it in a shared document or a message to someone else.

## What works

- Any lab whose report is a PDF with text you can select, in any language. Reports from Quest, LabCorp, Synevo, ALAB and Diagnostyka are among those read so far.
- Up to 10 MB and 25 pages. One person's report at a time.
- Paper: scan it with the camera in the Bloodwork iPhone app (https://apps.apple.com/app/id6757708871?pt=128232389&ct=bloodwork-plugin-scan).
- Every value is matched to the LOINC catalog, so different labs line up. A match or a unit that looked doubtful is marked Please Check until they confirm it.
- Several reports: older ones are worth adding too, since they show how values moved.

The first 3 reports are free (bloodwork-free-and-packs). A report that could not be read: bloodwork-report-not-read. To delete one, they open it in the app or on bloodwork.md; no tool changes or deletes a report.

## Examples

- "Add my blood test"
- "Here's my lab PDF, track it for me"
- "Does it work with a report in Polish?"
