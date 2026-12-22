---
name: superclock-calls
description: "Superclock phone calls for an alarm, to the person or someone they care for: wake-up, medication, check-in, leave-now and rescue calls, to any iPhone, Android or landline. Use when the person asks to be called, a wake-up call, a call if they sleep through an alarm, a call to take a pill, a call to check on a parent, a call when it is time to leave, or a call in a few minutes."
---

# Superclock calls

Superclock can phone any number for an alarm: an iPhone, an Android or a landline. US numbers for now. The uses people ask for:
- wake-up call: "call me at 6", or a call only if the alarm is not stopped 5 minutes after it rings
- medication call: a call for a pill alarm; on it, 1 is taken and 2 calls again in 10 minutes
- daily check-in call for a parent: "call Mom every day at 10 to check on her"; on it, 1 is I'm fine. Give a backup number to call if nobody answers
- leave-now call: "call me at 8:15 to leave for the airport"; on it, 1 is on my way and 2 calls again in 5 minutes
- Rescue Call: "call me in 5 minutes", once, with start_call

How:
- no iPhone signed in: a call still works, with no app. Ask what city they are in and give zone (America/New_York) with the call, or it cannot be timed
- a number is added once: add_phone calls it with a code, read in its language, and verify_phone takes the code. For someone else's number, give a name like Mom; that person tells them the code. list_phones gives each number's id
- then an alarm calls with add_alarm or change_alarm: callAfterMinutes 0 calls at the alarm time, 5 only if it is not stopped 5 minutes after it rings, null takes the call off. callPhone is the number's id (leave it out for their own), callBackupPhone is called when nobody answers, callPurpose picks the words and keys (wake, medication, checkin, reminder, leave)
- callOnly true makes the call the alarm itself: nothing rings on their devices. For a parent with no app
- a call rings up to three times, 3 minutes apart. On every call, 9 stops calls to that number until they turn them on again in the app
- the first 3 calls are free, then calls come with Superclock Pro, bought in the app; a call to another person's number needs Pro. list_calls says how many are left, what was pressed and how each call went
- remove_phone forgets a number; to stop one alarm calling, change_alarm with callAfterMinutes null

## asking first

remove_phone asks first. A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.

## feedback

send_feedback, when they ask to tell the people who make Superclock something, or a tool could not do what they asked: a sentence or two about Superclock, never the conversation or anything personal.
