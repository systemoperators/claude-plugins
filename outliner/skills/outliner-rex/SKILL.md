---
name: outliner-rex
description: "Explains Outliner in the Rex terminal: one line in Rex's config puts Outliner's search and a quick reminder in Rex's command palette and in rex do, with a key of their own, and Outliner's status on Rex's tabs. Use when the person uses Rex, asks how to search their Apple apps or add a reminder from the terminal, or sees Outliner's status on a Rex tab."
---

# Outliner in Rex

Outliner Pro brings the file. Add this line to `~/.config/rex/init.lua`, then run `rex config reload`:

```lua
dofile("/Applications/Outliner Pro.app/Contents/Resources/rex/outliner.lua")
```

## The command palette

Under Outliner in the palette:

- Search Outliner opens a split with Outliner's own screen, or with what it finds when given words.
- Outliner Quick Add Reminder asks what and when, in a small split, and adds the reminder.

Both work with `rex do`:

```sh
rex do outliner_search words="lisbon flat"
rex do outliner_quick_add text="Call Maria" due="tomorrow 9:00"
```

To give one a key, bind it in init.lua, as `rex.bind("cmd+shift+o", "outliner_search")`.

## Rex's tabs

`outliner sync` and Outliner's terminal app tell Rex what they are doing: working, waiting on the person (a delete or a send waits for its second press), done or failed, with one line. Rex shows it on a tab they are not looking at. Other terminals ignore it. `OUTLINER_STATUS=0` turns it off.
