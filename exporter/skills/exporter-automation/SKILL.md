---
name: exporter-automation
description: "Run Exporter for Mac's exporter command on a schedule or from a script: Scheduled Exports (exporter schedule add), cron, a launchd agent, a Carbon Copy Cloner pre-flight, and what each exit code means. Mac only, in Claude Code or a terminal on that Mac. Use when asked to back up Apple Notes or other apps every night, export on a schedule, add Exporter to a backup script, or why a scheduled export failed."
---

# Exporter on a schedule

This is for Claude Code or a terminal on the Mac that runs Exporter for Mac. Exporter's tools cannot start an export. The iPhone app has its own Export Now action in Shortcuts.

## First

- `command -v exporter` gives the full path (/usr/local/bin/exporter or /opt/homebrew/bin/exporter). Not found: see Get Exporter below.
- `exporter doctor` must exit 0. Exit 2 prints each `FAIL` with a `fix:` line; grants (apps, folders) are given in the app, and the command never prompts.
- `exporter help cron` prints ready lines with this Mac's full path.

## Pick one

- Simplest: Scheduled Exports, run by Exporter itself, no crontab. `exporter schedule add notes --to ~/Backups/notes --daily 03:00` (or `--hourly`, `--weekly mon 03:00`, `--monthly 1 03:00`; `--each mirror|update|fresh|dated` says what each run does to the folder). `exporter schedule list` shows each one and its last run; `exporter schedule remove <n>` asks first unless `--yes`. Add and remove need Exporter quit; with it open, use Scheduled Exports in its top bar. While the app is quit, its launch agent runs them every 15 minutes. An older command has only `exporter schedules`, which lists them.
- cron (`crontab -e`): `0 3 * * * /full/path/exporter sync`, or `sync notes messages` for some apps. Use the full path, and write % as \% in crontab.
- A dated snapshot: `exporter export notes --to ~/Backups/notes-$(date +%F)` (an older command: `--dest`). The folder must be inside one granted on the app's Command Line card (`exporter list dests`).
- launchd: a LaunchAgent plist in ~/Library/LaunchAgents with ProgramArguments set to the full path, `sync`, `--json`, `--quiet` and a StartCalendarInterval; load it with `launchctl bootstrap gui/$(id -u) <plist>`.
- Carbon Copy Cloner: run `exporter sync` as the task's pre-flight script and branch on its exit code. The command stays attached until the export ends, so a 0 means the files are written.

## Exit codes

- 0 done. 1 some items failed or none were written. 2 not set up: a folder not granted, an app not connected, a folder or tag not found (stderr's `error:` line says what to do). 3 another export is running. 64 a bad flag.
- Call the installed `exporter`, never the app's binary: without the launcher a suspended run reports 19 while it keeps writing.
- While the app is open, `sync` does nothing and exits 0: the app keeps the files current itself. A schedule matters only when it is quit.
- `exporter log --last 5 --json` shows recent runs; `exporter status --json` the last export per app; `exporter changes --since 1d` the files a run wrote.

Only add or remove a Scheduled Export, or change crontab or LaunchAgents, after the person says yes, and show them the line first.

## Get Exporter

- Exporter for Mac comes from the Mac App Store, https://apps.apple.com/app/id6741618455, or as a download from https://exporter.dev/download, unlocked with a license key bought there. Both are the same app; a Mac has one of them at a time.
- The `exporter` command: in the App Store app, press Copy Install Command on the Command Line card and paste the line in Terminal (it may ask for the password). The downloaded app installs the command itself: press Install on the Command Line card, and it goes in /usr/local/bin.
