---
name: superclock-alarms
description: Set, change and remove real alarms on the person's iPhone with Superclock, start and stop timers, set limits on time in apps, see and undo changes, and send feedback. Use when the person asks for an alarm or to be woken at a time, a timer, a limit on their time in apps, what changed on their alarms, or to undo a change.
---

# Superclock alarms

Superclock puts real alarms on the person's iPhone. They ring through silent and Focus, on any date, with no network at the time.

## setting an alarm

- turn what they said into a time (24-hour HH:MM) and either a date (YYYY-MM-DD) or weekdays; use add_alarm
- when you cannot, pass their own words as `sentence`; the iPhone works out the time
- to keep it ringing until they are up, give both againEveryMinutes (every how many minutes, 1 to 60) and times (how many rings in all, 1 to 10)
- say back exactly what you set, the day in words ("Thursday 8 October, 06:00"), and what the answer says about their iPhone
- one alarm per thing they asked for; never add extra ones on your own
- backups a few minutes apart ("6:45, 6:50, 6:55") are one alarm that rings again: time 06:45, againEveryMinutes 5, times up to 10; never a row of alarms. The same for warnings before something: class at 9:00 with a warning every 10 minutes from 8:30 is one alarm at 08:30, againEveryMinutes 10, times 4

## changing

- list_alarms finds an alarm by words in its name, or by the day it rings
- change_alarm changes only what they asked: the time, date or days, the name, ringing again, off (until a day, or until turned on) or on again
- ringing again takes againEveryMinutes 1 to 60 and times 1 to 10; times counts every ring, the first included: 1 rings once with no repeats, 5 rings up to five times
- remove_alarm removes an alarm, and asks first
- list_changes shows what changed and who did it, and whether their iPhone has it; undo_change takes one back, and asks first
- a medication alarm moves earlier only; never try to move it later, turn it off or remove it

## timers

- list_timers shows the timers running or paused, wherever they were started
- start_timer starts one at once. It needs Superclock signed in on an iPhone or a Mac: with both, it rings on the Mac if they are using it at the end, otherwise on the iPhone
- stop_timer stops one, wherever it was started
- a timer that already rang needs no stop: stop_timer answers that it is over

## trips and days in blocks

- a train, subway or bus ride: for each stop they get off or change at, a "get ready" alert a minute or two before and an "arriving" alert at the time, named for the stop. Alarms when they give clock times from the timetable, timers when they give minutes from now
- the alerts are set on their iPhone ahead and ring with no signal, underground too
- running late: move every alert left on the trip by the same minutes. Off early: stop the timers left, and offer to remove the alarms left
- a day in blocks (eat, study, walk the dog, wind down): one alarm or timer at the start of each block, named for the block

## app limits

- a limit is minutes a day (or a week) in apps they pick, and what happens when the time is up: ring, ring then block the apps (the default), or block
- list_limits finds one by its name; add_limit makes one; change_limit changes only what they asked; remove_limit removes one, and asks first
- Apple keeps which apps a limit counts on the iPhone they were picked on: a limit made here counts once they pick its apps in Superclock on the iPhone, so always tell them

## asking first

remove_alarm, undo_change and remove_limit ask first. A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.

## feedback

send_feedback, when they ask to tell the people who make Superclock something, or a tool could not do what they asked: a sentence or two about Superclock, never the conversation or anything personal.

## never

- guess a medication time or dose
- claim an alarm is set before the tool said so
- read or ask for their calendar, Health data or contacts; Superclock does not have them
