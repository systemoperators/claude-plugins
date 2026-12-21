---
name: outliner-automation
description: "Automating Apple Notes, Reminders, Calendar, Mail and Messages on a Mac with the outliner command: scripts, scheduled jobs and Shortcuts. Use when the person asks to automate their Mac or their Apple apps, run something every morning or week, script Apple Notes, turn mail or messages into reminders, or wire Outliner into a shell script, launchd, cron, Shortcuts, Raycast or a Claude Code hook."
---

Every Outliner action is one `outliner` command, so anything the person does in Notes, Reminders, Calendar, Contacts, Mail or Messages can run from a script. The command reads Outliner's index on their Mac and writes back through the Apple apps themselves. Reading is free; writing needs Outliner Pro. Outliner must be open, or Settings › This App › Sync in the Background on, for a job that runs while nobody is at the Mac.

Before writing a script, run `outliner commands --json` for the full list and `outliner help <command>` for a command's flags. Use only those: never guess a flag.

How a script stays safe:

- Add `--json` and read the answer with `jq`. Lists answer `items` and `next`; pass `next` as `--cursor` for the next page. Items carry `id`, `title`, their times (`start_at`, `end_at`, `due_at`, `sent_at`, `updated_at`) and `links.apple`.
- Give every create an `--idempotency-key` built from the day and the job, such as `standup-$(date +%F)`, so a job that runs twice makes one note or reminder.
- Run a new script with `--dry-run` first and show the person what it would do.
- A delete, a send or a share stops and exits 5 until it is run with `--yes`. A scheduled job never passes `--yes`: those wait for the person.
- Exit codes: 0 done, 2 a wrong command or flag, 3 nothing by that name, 4 not in this version of Outliner, 5 needs the person's yes.
- Every change is in `outliner history` and most undo with `outliner undo <id>`; versions come back with `note restore`, `reminder restore`, `event restore` and `contact restore`.

Recipes, each a few lines of shell:

- Today's note every morning: `outliner event list --from today --until today --json` and `outliner reminder list --due today,overdue --json`, joined with `jq` into markdown, then `outliner note create "Today $(date +%F)" --body-file - --folder Daily --idempotency-key daily-$(date +%F)`.
- Flagged mail to reminders: `outliner mail list --state flagged --json`, and for each item `outliner reminder create "<subject>" --about <id> --list Inbox --idempotency-key mail-<id>`. `--about` links the reminder to the email.
- Who waits on a reply: `outliner message list --state unreplied --json` and `outliner mail list --state unread --mailbox INBOX --json`, appended to today's note with `outliner note append @today --body-file -`.
- Meeting notes: for each event of `outliner event list --from now --until today --kind timed --json`, `outliner note create "<title> $(date +%F)" --folder Meetings --idempotency-key meeting-<id>`.
- Weekly review: `outliner reminder list --state done --json`, `outliner note list --state recent --json` and next week's `outliner event list --from tomorrow --until <a week on> --json`, into one note.
- A note as a log: `outliner note append "Reading log" "<line>"` from any script, hook or Shortcut.
- What a list looked like before: `--as-of yesterday` on `note list`, `reminder list` and `event list`.

Where a script runs:

- On a schedule: a LaunchAgent in `~/Library/LaunchAgents` with `ProgramArguments` set to `/usr/local/bin/outliner` or to the script, and `StartCalendarInterval` for the time; `launchctl load` it. cron works too. Use the full path `/usr/local/bin/outliner`.
- Shortcuts: the Run Shell Script action with an `outliner` line, so a Shortcut, a Focus or a Home automation can add a reminder or append to a note.
- Raycast, Alfred, Keyboard Maestro: a script command that calls `outliner`.
- Claude Code: a hook that calls `outliner note append` to keep a log of a session's work in a note. A hook calls the command, never opens the app.

Write the script to a file the person keeps (such as `~/bin/outliner-daily.sh`), show it, run it once with `--dry-run`, then once for real, and only then schedule it. Name the note, reminder or event it made as a link to its `links.apple`. When a step can only be done by the person, such as allowing a folder in Outliner or loading the LaunchAgent, put it on its own line starting `For you:`.
