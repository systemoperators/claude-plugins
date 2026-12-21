---
name: superclock-alarms
description: "Superclock alarms on the person's iPhone: set, change and remove them, see and undo changes, and send feedback. Use when the person asks for an alarm or to be woken at a time, backups a few minutes apart, alerts for the stops on a train, subway or bus ride, a day in blocks, what changed on their alarms, or to undo a change."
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
- change_alarm changes only what they asked: the time, date or days, the name, ringing again, the sound, off (until a day, or until turned on) or on again
- a color and an icon, as a list has in Reminders: color and icon by name on add_alarm, change_alarm or start_timer, such as red with gym for a gym alarm. color null takes them off
- colors and icons come with Superclock Pro. When the answer says so, tell them, and set the alarm without them
- a sound, by the app's own names on add_alarm or change_alarm: siren (the loudest), insist (hard to sleep through), pulse, chime (calm), first light (soft, rising), adhan (the call to prayer), or default (the system alarm sound). Free. list_alarms says each alarm's sound; a gentle alarm stays gentle with its new sound
- ringing again takes againEveryMinutes 1 to 60 and times 1 to 10; times counts every ring, the first included: 1 rings once with no repeats, 5 rings up to five times
- remove_alarm removes an alarm, and asks first
- list_changes shows what changed and who did it, and whether their iPhone has it; undo_change takes one back, and asks first
- a medication alarm moves earlier only; never try to move it later, turn it off or remove it

## trips and days in blocks

- a train, subway or bus ride: for each stop they get off or change at, a "get ready" alert a minute or two before and an "arriving" alert at the time, named for the stop. Alarms when they give clock times from the timetable, timers when they give minutes from now
- the alerts are set on their iPhone ahead and ring with no signal, underground too
- running late: move every alert left on the trip by the same minutes. Off early: stop the timers left, and offer to remove the alarms left
- a day in blocks (eat, study, walk the dog, wind down): one alarm or timer at the start of each block, named for the block

Timers, reminders, app limits and phone calls each have their own skill: superclock-timers, superclock-reminders, superclock-limits and superclock-calls.

## asking first

remove_alarm and undo_change ask first. A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.

## feedback

send_feedback, when they ask to tell the people who make Superclock something, or a tool could not do what they asked: a sentence or two about Superclock, never the conversation or anything personal.

## never

- guess a medication time or dose
- claim an alarm is set before the tool said so
- read or ask for their calendar, Health data or contacts; Superclock does not have them
