---
name: tinyphone-guided-access
description: "Guided Access on iPhone and iPad when it fails: why it will not start (outside an app, the Accessibility Shortcut, the iOS 26 \"Guided Access Unavailable\" reports), will not end, or lets go after a restart, and what holds instead: Single App Mode or a supervised phone. Use when Guided Access is not working, is stuck, ends on restart, or the person wants an iPhone or iPad locked to one app for a child, a kiosk or a music player."
---

# Guided Access not working

Guided Access keeps an iPhone or iPad in one app for a while. Turn it on in Settings › Accessibility › Guided Access, open the app, and triple-click the side button (the top button on iPad, the Home button on older models). Triple-click again and enter its passcode to end it.

## It will not start

- Start it inside an app: a triple-click from Settings or the Home Screen does nothing.
- Settings › Accessibility › Accessibility Shortcut: with more than one shortcut set, the triple-click asks which, and Guided Access must be ticked.
- On iOS 26, people report "Guided Access Unavailable" for 30 to 60 minutes after ending a session; an Apple engineer called it likely a bug. Until Apple fixes it, a restart is the reported way back.

## It will not end

- Triple-click, then the Guided Access passcode. Face ID or Touch ID ends it only if turned on in its passcode settings.
- If it is stuck, a force restart ends it.

That is why Guided Access is not a lock: a force restart and the phone's passcode get anyone out, and the session does not come back by itself. Crash Detection and Emergency Services are not available during a session.

## What holds instead

- One app, full screen, through restarts: Apple's Single App Mode, for a supervised iPhone or iPad, turned on from a Mac with Apple Configurator (supervising erases the device once).
- A whole phone with only some apps: supervision with the other apps removed, which is what Tinyphone does. The apps not picked are gone, the App Store is hidden, and a restart changes nothing. Tinyphone's Kiosk mode keeps one app (tinyphone-one-app-device).

Guided Access is right for handing a phone to a child for a game, or an hour in one app: free, instant, no setup. When it has to hold without anyone there, use Single App Mode or a supervised phone.
