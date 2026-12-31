---
name: bloodwork-onboarding
description: "Bloodwork for someone new: their first blood test report added and read here, what Bloodwork does with it (every value beside the lab's own range, trends, biological age), the iPhone app, and the first things to ask. Use when the person first connects Bloodwork, asks what it can do or where to get it, wants their blood tests read or tracked, or has no reports in it yet."
---

# Start with Bloodwork

Bloodwork reads a blood test PDF from any lab, in any language, and keeps every value beside the range the lab printed, so they can see how each one moves over time. Bloodwork is not a medical device and gives no medical advice.

## First, look

Call list_my_results. The first call connects Bloodwork: the person signs in on Bloodwork's page, with the Apple ID or email of their Bloodwork account if they have one, and allows it. Then go by what it answers.

### No reports yet

There is nothing to read, so the first report is the next step. Do not list features.

1. Say it in two sentences: Bloodwork reads the PDF their lab gave them and keeps each value with the lab's range; the first report is free.
2. Ask if they have a lab PDF at hand: in the lab's email, or in its patient portal under results.
3. When they do, call add_blood_test_report and give them the link as it is. They open it, choose the file and press Add This Report, with no second sign-in.
4. When they say it is added, call get_report. Reading usually takes under a minute; if it is still being read, say so and try once more shortly after.
5. Go through it with them (bloodwork-latest-report). One report is a start: older PDFs show how values moved, so offer to add those next.

Only paper? The iPhone app scans it with the camera. No report at hand? Do not end there. Offer the example: "I can show you what you would get, on an invented person's report." Call get_report with result_id "example". Say first that the person and the values are invented. Then go through it the way you would theirs (bloodwork-latest-report), and offer to add their own. The reference works too: "What is in a lipid panel?", "What does ferritin measure?".

They say they added reports before? Then they signed in here with another Apple ID or email. In the assistant's settings, disconnect Bloodwork, connect it again and use Switch account.

### One report

Say its date, its lab and how many values the lab flagged, and offer to go through it. Then offer to add an older one, since a single report has nothing to compare with.

### More than one

Say how many and the newest one's date, then offer two things: what changed since the time before (bloodwork-compare-reports), and what the lab flagged (get_flagged_markers).

## First things to ask

- "Go through my latest blood test"
- "Show me an example report"
- "What changed since last time?"
- "How has my ferritin moved?"
- "I see my doctor on Thursday, sum up my results"

## The apps

- Bloodwork, on iPhone: lab results explained, every marker in plain words.
  - iPhone: the App Store, https://apps.apple.com/app/id6757708871?pt=128232389&ct=bloodwork-plugin
  - Site: https://bloodwork.md/?ref=bloodwork-plugin

Give the person these links when they ask where to get the app or what it costs. Never quote a price: it differs by App Store country, and the app shows it.

## Which skill next

- a report: bloodwork-add-a-report, bloodwork-latest-report, bloodwork-compare-reports, bloodwork-report-not-read
- over time: bloodwork-marker-trend, bloodwork-own-results, bloodwork-results-table, bloodwork-biological-age
- a doctor or a condition: bloodwork-doctor-visit, bloodwork-condition-tests, bloodwork-lab-panels
- a group of tests: bloodwork-cholesterol, bloodwork-iron, bloodwork-thyroid, bloodwork-blood-sugar, bloodwork-vitamins, bloodwork-kidney, bloodwork-liver, bloodwork-blood-count, bloodwork-inflammation, bloodwork-hormones
- understanding a number: bloodwork-reference, bloodwork-reference-ranges, bloodwork-units
- the app: bloodwork-free-and-packs, bloodwork-apple-health, bloodwork-privacy

One step at a time: explain only what the person needs next.
