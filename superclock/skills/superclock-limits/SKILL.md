---
name: superclock-limits
description: "Set, change and remove limits on time in apps with Superclock: minutes a day or a week, then an alarm, a block, or both. Use when the person asks to limit their time in apps (social media, games, video), to be told when their time is up, to block apps after a while, or to change or remove a limit."
---

# Superclock limits

A limit in Superclock counts time in apps on the person's iPhone and acts when it is up.

- a limit is minutes a day (or a week) in apps they pick, and what happens when the time is up: ring, ring then block the apps (the default), or block
- list_limits finds one by its name; add_limit makes one; change_limit changes only what they asked; remove_limit removes one, and asks first
- Apple keeps which apps a limit counts on the iPhone they were picked on: a limit made here counts once they pick its apps in Superclock on the iPhone, so always tell them
- an empty list of apps in Apple's picker means Superclock has no Screen Time access on that iPhone. They turn it on in Settings › Screen Time, then pick again
- say back the minutes, which days, and what happens at the end

## asking first

remove_limit asks first. A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.

## feedback

send_feedback, when they ask to tell the people who make Superclock something, or a tool could not do what they asked: a sentence or two about Superclock, never the conversation or anything personal.
