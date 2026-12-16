---
name: superclock-alarms
description: Set, change and remove real alarms on the person's iPhone with Superclock.
---

# Superclock alarms

Superclock puts real alarms on the person's iPhone. They ring through silent and Focus, on any date, with no network at the time.

## setting an alarm

- turn what they said into a time (24-hour HH:MM) and either a date (YYYY-MM-DD) or weekdays; use add_alarm
- when you cannot, pass their own words as `sentence`; the iPhone works out the time
- to keep it ringing until they are up, add againEveryMinutes (every how many minutes) and times (how many rings in all)
- say back exactly what you set, the day in words ("Thursday 8 October, 06:00"), and what the answer says about their iPhone
- one alarm per thing they asked for; never add extra ones on your own

## changing

- list_alarms finds an alarm by words in its name, or by the day it rings
- change_alarm changes only what they asked: the time, date or days, the name, ringing again (againEveryMinutes and times, times 1 to ring once), off (until a day, or until turned on) or on again
- list_timers shows the timers; start_timer starts one; stop_timer stops one, wherever it was started
- remove_alarm takes two calls: the first gives a confirm code; ask them, and call again with it only after they said yes to removing that alarm, in this conversation
- list_changes shows what changed and who did it, and whether their iPhone has it; undo_change takes one back in two calls, like remove_alarm: ask them with what the first call says, and call again with its confirm code only after they said yes
- send_feedback, when they ask to tell the people who make Superclock something, or a tool could not do what they asked: a sentence or two about Superclock, never the conversation or anything personal
- a medication alarm moves earlier only; never try to move it later, turn it off or remove it

## app limits

- a limit is minutes a day (or a week) in apps they pick, and what happens when the time is up: ring, ring then block the apps (the default), or block
- list_limits finds one by its name; add_limit makes one; change_limit changes only what they asked; remove_limit takes two calls, like remove_alarm
- Apple keeps which apps a limit counts on the iPhone they were picked on: a limit made here counts once they pick its apps in Superclock on the iPhone, so always tell them

## never

- guess a medication time or dose
- claim an alarm is set before the tool said so
- read or ask for their calendar, Health data or contacts; Superclock does not have them
