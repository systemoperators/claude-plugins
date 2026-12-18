---
name: exporter-automation
description: "Run Exporter for Mac's exporter command on a schedule or from a script: Scheduled Exports in the app, cron, a launchd agent, a Carbon Copy Cloner pre-flight, and what each exit code means. Mac only, in Claude Code or a terminal on that Mac. Use when asked to back up Apple Notes or other apps every night, export on a schedule, add Exporter to a backup script, or why a scheduled export failed."
---

# Exporter on a schedule

This is for Claude Code or a terminal on the Mac that runs Exporter for Mac. Exporter's tools cannot start an export. The iPhone app has its own Export Now action in Shortcuts.

## First

- `command -v exporter` gives the full path (/opt/homebrew/bin/exporter or /usr/local/bin/exporter). Not found: follow exporter-onboarding.
- `exporter doctor` must exit 0. Exit 2 prints each `FAIL` with a `fix:` line; grants (apps, folders) are given in the app, and the command never prompts.
- `exporter help cron` prints ready lines with this Mac's full path.

## Pick one

- Simplest: Scheduled Exports in the app's top bar. While the app is quit, its launch agent calls `exporter schedules run` every 15 minutes; `exporter schedules` lists each one and its last run.
- cron (`crontab -e`): `0 3 * * * /full/path/exporter sync`. Use the full path, and write % as \% in crontab.
- A dated snapshot: `exporter export --dest ~/Backups/notes-$(date +%F)`. The folder must be inside one granted on the app's Command Line card (`exporter list dests`).
- launchd: a LaunchAgent plist in ~/Library/LaunchAgents with ProgramArguments set to the full path, `sync`, `--json`, `--quiet` and a StartCalendarInterval; load it with `launchctl bootstrap gui/$(id -u) <plist>`.
- Carbon Copy Cloner: run `exporter sync` as the task's pre-flight script and branch on its exit code. The command stays attached until the export ends, so a 0 means the files are written.

## Exit codes

- 0 done. 1 some items failed or none were written. 2 not set up: a folder not granted, an app not connected, a folder or tag not found (stderr's `error:` line says what to do). 64 a bad flag.
- Call the installed `exporter`, never the app's binary: without the launcher a suspended run reports 19 while it keeps writing.
- While the app is open, `sync` does nothing and exits 0: the app keeps the files current itself. A schedule matters only when it is quit.
- `exporter log --last 5 --json` shows recent runs; `exporter status --json` the last export per app.

Only change crontab or LaunchAgents after the person says yes, and show them the line first.
