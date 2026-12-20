# Updates and security

When iOS updates show up and Apple's security fixes. 8 settings. Change any of them with change_mode_settings by the name in brackets.

## Installing security fixes (allowRapidSecurityResponseInstallation)

Turned off, Apple's quick security fixes don't install.

- takes: on or off (Apple's default: on)
- iOS 16.0; needs a supervised phone (every phone Tinyphone for Mac sets up is); Apple moved it to com.apple.configuration.softwareupdate.settings: a phone with Wireless Changes gets that declaration

## Removing security fixes (allowRapidSecurityResponseRemoval)

Turned off, no one can remove an installed security fix.

- takes: on or off (Apple's default: on)
- iOS 16.0; needs a supervised phone (every phone Tinyphone for Mac sets up is); Apple moved it to com.apple.configuration.softwareupdate.settings: a phone with Wireless Changes gets that declaration

## Days to hold an update (enforcedSoftwareUpdateDelay)

How many days an iOS update stays hidden after Apple releases it (1 to 90).

- takes: a number from 1 to 90 (Apple's default: 30)
- iOS 11.3; needs a supervised phone (every phone Tinyphone for Mac sets up is); Apple moved it to com.apple.configuration.softwareupdate.settings: a phone with Wireless Changes gets that declaration

## Hold iOS updates (forceDelayedSoftwareUpdates)

Turned on, a new iOS version stays hidden for the days set in Days to hold an update.

- takes: on or off (Apple's default: off)
- iOS 11.3; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Install updates automatically (softwareupdate/AutomaticActions/InstallOSUpdates)

Always on, always off, or left to the phone.

- takes: one of Allowed, AlwaysOn, AlwaysOff (Apple's default: Allowed)
- iOS 18.0; only a declaration reaches it: a phone with Wireless Changes gets it, nothing goes over the cable

## Beta updates (softwareupdate/Beta/ProgramEnrollment)

Whether the phone can join Apple's beta updates: always, never, or left to the phone.

- takes: one of Allowed, AlwaysOn, AlwaysOff (Apple's default: Allowed)
- iOS 18.0; only a declaration reaches it: a phone with Wireless Changes gets it, nothing goes over the cable

## Update reminders (softwareupdate/Notifications)

Turned off, the phone doesn't remind about an update that must be installed.

- takes: on or off (Apple's default: on)
- iOS 18.0; only a declaration reaches it: a phone with Wireless Changes gets it, nothing goes over the cable

## Which update is offered (softwareupdate/RecommendedCadence)

With two updates out, offer both, only the older one, or only the newest.

- takes: one of All, Oldest, Newest
- iOS 18.0; only a declaration reaches it: a phone with Wireless Changes gets it, nothing goes over the cable
