---
name: folder-claude-code
description: "Explains undoing what Claude Code did to a project: Folder for Mac copies a folder before each Claude Code session and lists every file the session changed, added or deleted, to put back; what Claude Code's own checkpoints and /rewind bring back and what they miss; and the two hook lines Folder adds to .claude/settings.json. Use when the person asks how to undo an agent's changes, restore files Claude Code deleted, how /rewind or checkpoints work, or what Folder's hooks do."
---

# Undo what Claude Code changed

Folder for Mac keeps a copy of a folder before each Claude Code session, so every change the session made can be put back, file by file. It works in a folder On This Mac (folder-on-this-mac).

## Set it up

1. In Folder, File › Add a Folder… (⌘N), On This Mac, and pick the project folder.
2. The first time, in Agents, choose Connect… on the Claude Code row. It asks for their `.claude` folder, turns Keep a Copy Before Each Agent Session on and adds two hook lines to `.claude/settings.json`. For the next folder, the switch is on in the Add sheet unless they turn it off.
3. Start Claude Code in the folder as usual. The session waits until the copy exists, which takes a fraction of a second: the copy uses APFS clones and takes almost no space.

## Put changes back

History (View › Sessions, ⌘2) lists each session with every file it changed, added or deleted. Select files and Restore This File…, or Restore All… or Keep All. Restore puts the current version in the Trash first, so a restore can be undone too. The earlier versions are kept for 30 days.

Without Claude Code, File › Save Restore Point (⌥⌘S) takes the same copy by hand, and History lists what changed since.

## Claude Code's own checkpoints

Claude Code takes a checkpoint before each prompt. `/rewind`, or Esc twice with an empty prompt, picks a prompt and restores the code, the conversation, or both. What a checkpoint does not bring back, from Claude Code's docs:

- a file only shell commands changed (an `rm`, `mv` or `cp` on a file Claude never edited with its own tools)
- a subagent's edits to files Claude had not edited itself
- changes made outside Claude Code, and edits from other sessions at the same time
- symlinked and hard-linked files

Folder's copy looks at the disk, not at Claude's tools, so a file a shell command deleted shows in History as deleted and can be put back. In a git repository, `git diff` shows what changed since the last commit; changes not committed before the session are in Folder's copy, not in git.

## The two hook lines

While any folder has the switch on, Folder keeps two hooks in `.claude/settings.json`, after saving the old file as `settings.json.folder-backup`. Each ends with the comment `# folder.dev on this mac`.

- SessionStart (startup and resume, 30 seconds): runs Folder's own program, `hook start --agent claude`, which makes the copy and quits. It prints nothing and always exits 0, so a Mac without Folder never notices.
- SessionEnd (10 seconds): hands the session to `hook end --agent claude` in the background and returns at once. It sends something over the network only when the folder backs up After Each Agent Session.

Neither opens Folder's window. When no folder has the switch on, both lines come out.
