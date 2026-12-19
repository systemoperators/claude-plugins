---
name: tinyphone-schedules
description: "Make a phone change mode by itself at set hours with Tinyphone schedules: school hours, nights and bedtime, weekends, working hours. Use when someone wants a phone quieter at night, during school or work, or on weekends, or asks why a phone is in a mode nobody put it in."
---

# Schedules: school hours, nights, weekends

A schedule puts one of the phone's modes on, on set days from one time to another, and takes it off by itself. For example Kid from 8:00 to 15:00 on weekdays, or Dumbphone from 21:00 to 7:00 every night.

## making one

- on the phone's Schedules page at tinyphone.app: Add a Schedule…, then a name, the mode, the days, from and to. Not from the chat
- the phone needs Wireless Changes, because the account switches it at the hour (tinyphone-setup says how to turn it on)
- the mode is one the phone has. A Tinyphone mode it lacks is added first, with Add a Mode on the phone's page or change_mode here; either also puts it on now
- a window under 15 minutes is refused

## from the chat

- get_phone lists the phone's schedules, their hours and whether each is on
- list_phones and get_phone say why a mode is on: "by Bedtime" means that schedule holds it now
- change_mode while a schedule holds the phone: the chosen mode goes on when the schedule ends. Say so
- switch_mode_for_a_while is the exception for tonight: it goes before a schedule for 15 minutes, an hour or 3 hours, then the phone goes back by itself
