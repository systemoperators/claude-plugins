---
name: superclock-sleep
description: "Explains Superclock for sleep: alarms that ring again until they are up and get louder, a silent alarm on Apple Watch that wakes nobody else, the Bedside clock for the nightstand and StandBy, a nap timer with a 20-minute power nap, and the sleep calculator in 90-minute cycles. Use when the person asks how to wake up on time, a heavy sleeper or snooze-proof alarm, an alarm that does not wake a partner, a nightstand clock, a nap or power nap, or when to go to bed."
---

# Superclock for sleep and waking up

## Waking up

- Several alarms as one: 06:00, 06:10, 06:20 until they are up. Stopping any one ends the rest.
- Louder each time: when an alarm keeps ringing, each ring takes a louder sound, up to Siren, the loudest. Gentle lets the first ring rise over 10 seconds.
- On Apple Watch, an alarm can ring on the wrist only, with taps and no sound, so nobody beside them wakes up. If they do not stop it, the iPhone rings a few minutes later.
- A wake-up call: Superclock can phone them if they sleep through it (superclock-calls).

## At night

- Bedside: a clock for the nightstand. The screen stays on, dark and dimmed, with the time large and the next alarm under it. Open it from the ••• menu, or let a Shortcuts automation open it when the iPhone starts charging.
- StandBy: with the iPhone on its side and charging, the Next alarm widget shows the time large.

## Naps and bedtime

- A nap is a timer. superclock.app/nap-timer runs one in the browser with no app: 20 minutes for a power nap, 90 for a whole sleep cycle.
- superclock.app/sleep-calculator says when to wake for a bedtime, or when to go to bed for a wake time, counted with 15 minutes to fall asleep and 90 minutes a sleep cycle.

## Through this connection

- An alarm that rings until they are up: one alarm with againEveryMinutes and times (superclock-alarms), never a row of alarms.
- A nap: start_timer named Nap, 20 minutes unless they say (superclock-timers).
