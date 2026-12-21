---
name: superclock-timers
description: "Superclock timers that ring on the person's iPhone or Mac: start, stop and resume them, naps and power naps included. Use when the person asks for a timer, a countdown, \"in 20 minutes\", a nap or power nap, a cooking, laundry or focus timer, which timers are running, or to stop or resume one."
---

# Superclock timers

A timer rings on the person's iPhone or Mac, through silent and Focus.

## timers

- list_timers shows the timers running or paused, wherever they were started
- start_timer starts one at once. It needs Superclock signed in on an iPhone or a Mac: with both, it rings on the Mac if they are using it at the end, otherwise on the iPhone
- stop_timer stops one, wherever it was started, and asks first
- resume_timer runs a paused one on from the time it had left
- a timer that already rang needs no stop: stop_timer answers that it is over
- name each timer for what it is ("Pasta", "Laundry"), so they know which one rang
- a nap or power nap is a timer named Nap: 20 minutes unless they say how long. Count it from now; Superclock cannot tell when they fall asleep from here
- several things at once are several timers, one each

## asking first

stop_timer asks first. A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.

## feedback

send_feedback, when they ask to tell the people who make Superclock something, or a tool could not do what they asked: a sentence or two about Superclock, never the conversation or anything personal.
