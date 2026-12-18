---
name: exporter-apple-health
description: "Read the person's Apple Health data as the Markdown files Exporter for iPhone writes, one file per day plus one per workout, from the folder they picked on the iPhone. Use when asked about their sleep, steps, heart rate, HRV, workouts, runs, weight or medications on a day or over weeks, or how to export Apple Health to Markdown or CSV."
---

# Apple Health with Exporter

Only Exporter for iPhone exports Apple Health: a Mac has no Health data to read. The files go to the folder the person picked in Files on the iPhone, often iCloud Drive › Exporter.

## Through Exporter's tools

Call list_sources. If it names a Health source, use search_files and list_files with it, then read_file. Today the iPhone's files stay in the folder it writes to and are not in Exporter Cloud, so list_sources usually does not name Health. Then say so, and that the person can read the files where the iPhone writes them, or ask in Claude Code on a Mac that has that folder.

## In Claude Code on a Mac

- When the iPhone writes to iCloud Drive › Exporter, the files are on the Mac at ~/Library/Mobile Documents/iCloud~dev~exporter~app/Documents/Health. A folder in another service that syncs to the Mac (Dropbox) works the same way. On My iPhone stays on the phone.
- There is no `exporter` command for Health: the iPhone keeps the files current (within the hour, through Apple Health's background delivery), and its Shortcuts action Export Now runs an export.
- Read the day files with your own tools. For weeks or months, grep the front matter or read Health/CSV.

## The files

- Health/<year>/<day>.md, like Health/2026/2026-10-09.md. Front matter: day, steps, sleep (like "7h 12m"), resting_heart_rate, hrv, weight, weather.
- The body: # the day in words, then ## Sleep, ## Activity, ## Heart, ## Workouts, ## Medications, ## State of Mind, ## Cycle, ## Nutrition and more. A section is there only when the day has data, in the person's own units.
- Health/Workouts/<day> <kind>.md per workout (day, workout, start, duration, distance_km, average_heart_rate, max_heart_rate, calories), its route as a .gpx of the same name.
- With Numbers as CSV on, Health/CSV/<kind>.csv has a row per day, oldest first (activity, heart, sleep, workouts and more).
- Nothing is written that Apple Health did not share. A missing day or section means no data was shared, not zero.

This is health data: give only what the person asked for, and say a number is what Apple Health recorded, not medical advice.
