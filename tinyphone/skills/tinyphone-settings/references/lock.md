# Lock Screen and unlocking

What shows on the Lock Screen, Face ID and Touch ID, and the passcode. 18 settings. Change any of them with change_mode_settings by the name in brackets.

## Siri on the Lock Screen (allowAssistantWhileLocked)

Turned off, Siri doesn't answer while the phone is locked.

- takes: on or off (Apple's default: on)
- iOS 5.1; Apple moved it to com.apple.configuration.siri.settings: a phone with Wireless Changes gets that declaration

## Face ID and Touch ID to unlock (allowFingerprintForUnlock)

Turned off, only the passcode unlocks the phone.

- takes: on or off (Apple's default: on)
- iOS 7.0

## Changing Face ID and Touch ID (allowFingerprintModification)

Turned off, no one can add or change a face or fingerprint.

- takes: on or off (Apple's default: on)
- iOS 8.3; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Control Center on the Lock Screen (allowLockScreenControlCenter)

Turned off, Control Center doesn't open while the phone is locked.

- takes: on or off (Apple's default: on)
- iOS 7.0

## Old notifications on the Lock Screen (allowLockScreenNotificationsView)

Turned off, past notifications can't be read on the Lock Screen.

- takes: on or off (Apple's default: on)
- iOS 7.0

## Today view on the Lock Screen (allowLockScreenTodayView)

Turned off, widgets don't show while the phone is locked.

- takes: on or off (Apple's default: on)
- iOS 7.0

## Wallet on the Lock Screen (allowPassbookWhileLocked)

Turned off, Wallet passes don't show while the phone is locked.

- takes: on or off (Apple's default: on)
- iOS 6.0

## Changing the passcode (allowPasscodeModification)

Turned off, no one can add, change or remove the passcode.

- takes: on or off (Apple's default: on)
- iOS 9.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Wrong tries before erasing (passcode/MaximumFailedAttempts)

After this many wrong passcodes, from 2 to 11, the phone erases itself or locks.

- takes: a number from 2 to 11 (Apple's default: 11)
- iOS 15.0; only a declaration reaches it: a phone with Wireless Changes gets it, nothing goes over the cable

## Unlock without the passcode for (passcode/MaximumGracePeriodInMinutes)

The longest time after locking that the phone opens without its passcode.

- takes: a number
- iOS 15.0; only a declaration reaches it: a phone with Wireless Changes gets it, nothing goes over the cable

## Auto-Lock at most (passcode/MaximumInactivityInMinutes)

The longest Auto-Lock time that can be picked, up to 15 minutes.

- takes: a number from 0 to 15
- iOS 15.0; only a declaration reaches it: a phone with Wireless Changes gets it, nothing goes over the cable

## Passcode changes every (passcode/MaximumPasscodeAgeInDays)

After this many days the passcode must be changed, up to 730.

- takes: a number from 0 to 730
- iOS 16.2; only a declaration reaches it: a phone with Wireless Changes gets it, nothing goes over the cable

## Symbols in the passcode (passcode/MinimumComplexCharacters)

How many symbols like & or % the passcode needs, up to 4.

- takes: a number from 0 to 4 (Apple's default: 0)
- iOS 16.2; only a declaration reaches it: a phone with Wireless Changes gets it, nothing goes over the cable

## Shortest passcode (passcode/MinimumLength)

The fewest characters a passcode may have, up to 16.

- takes: a number from 0 to 16 (Apple's default: 0)
- iOS 15.0; only a declaration reaches it: a phone with Wireless Changes gets it, nothing goes over the cable

## Passcodes not reused (passcode/PasscodeReuseLimit)

How many earlier passcodes can't be used again, up to 50.

- takes: a number from 1 to 50
- iOS 15.0; only a declaration reaches it: a phone with Wireless Changes gets it, nothing goes over the cable

## Letters and numbers in the passcode (passcode/RequireAlphanumericPasscode)

Turned on, the passcode needs at least one letter and one number.

- takes: on or off (Apple's default: off)
- iOS 16.2; only a declaration reaches it: a phone with Wireless Changes gets it, nothing goes over the cable

## No easy passcodes (passcode/RequireComplexPasscode)

Turned on, a passcode like 1234 or 1111 is refused.

- takes: on or off (Apple's default: off)
- iOS 15.0; only a declaration reaches it: a phone with Wireless Changes gets it, nothing goes over the cable

## Passcode required (passcode/RequirePasscode)

Turned on, the phone must have a passcode.

- takes: on or off (Apple's default: off)
- iOS 15.0; only a declaration reaches it: a phone with Wireless Changes gets it, nothing goes over the cable
