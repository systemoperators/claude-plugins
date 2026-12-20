---
name: exporter-screen-time
description: "Read the person's Screen Time days as the Markdown files Exporter for Mac writes, time per app and website, notifications and sessions, in Claude Code or Codex on that Mac with the exporter command and the files. Use when asked how much time went to an app or a site, a day's or a week's screen time, or to export or back up Screen Time to Markdown."
---

# Screen Time with Exporter

Exporter for Mac exports Screen Time from the Mac, a file per day. The iPhone app cannot: iOS gives no app Screen Time's data.

## In Claude or ChatGPT

Exporter's connector, the Exporter tools in Claude or ChatGPT, reads Linear and Notion only. It cannot read Screen Time: its exported files stay in a folder on the Mac. Say so, and read them on that Mac:
- in Claude Code, Codex or a terminal, with the `exporter` command and the files (below)
- in Claude Desktop on that Mac, through Exporter's own local server: the person turns it on in the app's MCP Server card, which shows how to add it (`exporter mcp`). Its list_sources names each export folder it serves; then search_files, list_files and read_file.

## In Claude Code, Codex or a terminal on the Mac

- `exporter status --json` says whether Screen Time is connected and whether the app is running; `exporter list dests --json` gives its export folder.
- `exporter files screen-time` lists the days, newest first; `exporter read <path>` prints one; `exporter search "<app or site>" --app screen-time` finds the days that name it.
- When the app is closed: `exporter sync screen-time --json --quiet`.
- An older Exporter's command has no `search`, `read` or `changes` (bare `exporter` does not list them): then `exporter sync --source screentime` works, and grep the folder.
- If `exporter` is not found, see Get Exporter below.

## The files

- The folder is screen-time-export, or Screen Time in iCloud Drive › Exporter.
- `<day>.md` with total_screen_time, apps_used, domains_visited, then ## App Usage, ## Web Usage, ## Notifications, ## Screen Sessions, and a section per other device when the Biome folder was given.
- summary.md has the top apps and daily totals.
- macOS keeps about a week; older days come from Biome (about a month).

## Get Exporter

- Exporter for Mac comes from the Mac App Store, https://apps.apple.com/app/id6741618455, or as a download from https://exporter.dev/download, unlocked with a license key bought there. Both are the same app; a Mac has one of them at a time.
- The `exporter` command: in the App Store app, press Copy Install Command on the Command Line card and paste the line in Terminal (it may ask for the password). The downloaded app installs the command itself: press Install on the Command Line card, and it goes in /usr/local/bin.
