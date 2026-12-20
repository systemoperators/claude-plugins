# The phone's own settings

The same in every mode. 31 settings. Change any of them with change_phone_settings by the name in brackets; null clears one.

## Name (deviceName)

The name the phone shows in Settings, AirDrop and Find My.

- takes a word
- needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Time zone (timeZone)

The phone's time zone by its IANA name, Europe/Kyiv or America/New_York.

- takes a time zone name like Europe/Kyiv
- needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Data roaming (dataRoaming)

Turned off, the phone uses no mobile data abroad.

- takes true or false

## Voice roaming (voiceRoaming)

Turned off, the phone makes and takes no calls on another country's network.

- takes true or false

## Personal Hotspot (personalHotspot)

Turned off, other devices can't use the phone's internet.

- takes true or false
- needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Bluetooth (bluetooth)

Turns Bluetooth on or off.

- takes true or false
- needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Share iPhone Analytics (diagnostics)

Whether the phone sends Apple its diagnostics.

- takes true or false

## Share with App Developers (appAnalytics)

Whether the phone shares app crashes and use with the apps' developers.

- takes true or false

## Which update is offered (updateCadence)

0 offers every update, 1 only the oldest one Apple still supports, 2 only the newest.

- takes one of 0, 1, 2
- needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Bold Text (accessibility.boldText)

Text across the phone in bold.

- takes true or false
- needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Text size (accessibility.textSize)

From 0, the smallest, to 11, the largest accessibility size.

- takes a whole number from 0 to 11
- needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Increase Contrast (accessibility.increaseContrast)

Stronger colors and edges.

- takes true or false
- needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Reduce Motion (accessibility.reduceMotion)

Less movement on screen.

- takes true or false
- needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Reduce Transparency (accessibility.reduceTransparency)

Solid backgrounds in place of see-through ones.

- takes true or false
- needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Grayscale (accessibility.grayscale)

The whole screen in shades of gray.

- takes true or false
- needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Zoom (accessibility.zoom)

Turns on Zoom, which magnifies the screen.

- takes true or false
- needs a supervised phone (every phone Tinyphone for Mac sets up is)

## VoiceOver (accessibility.voiceOver)

Turns on VoiceOver, which reads the screen aloud.

- takes true or false
- needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Touch Accommodations (accessibility.touchAccommodations)

Turns on Touch Accommodations for hands that tap twice or hold too long.

- takes true or false
- needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Default browser (defaultApps.browser)

The app a web link opens in, by its bundle id.

- takes an app bundle id (com.example.app)
- iOS 18.2

## Default calling app (defaultApps.calling)

The app a phone number calls with, by its bundle id.

- takes an app bundle id (com.example.app)
- iOS 18.2

## Default messaging app (defaultApps.messaging)

The app a message link opens in, by its bundle id.

- takes an app bundle id (com.example.app)
- iOS 18.2

## Managed by (organization.name)

The name the phone shows as the one who manages it, the family's.

- takes a word

## Managed by, short (organization.shortName)

The same name, short.

- takes a word

## Who to call (organization.phone)

The number the phone shows for help.

- takes a word

## Who to write to (organization.email)

The email the phone shows for help.

- takes a word

## Live Recognition (liveRecognition)

Magnifier describes what the camera sees.

- takes true or false
- iOS 27.0
- needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Math Notes (math.mathNotes)

Notes and other apps solve the math typed in them.

- takes true or false
- needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Math answers in the keyboard (math.keyboardSuggestions)

The keyboard suggests the answer to a sum.

- takes true or false
- needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Encrypted DNS (dns)

A private address book for the web: protocol HTTPS with serverUrl (https://...), or TLS with serverName; prohibitDisablement keeps it on.

- takes protocol HTTPS with an https:// serverUrl, or TLS with a serverName
- iOS 27.0

## Subscribed calendars (calendars)

The whole list of calendars the phone subscribes to, each a url (https:// or webcal://) and a name.

- takes a list of calendars, each with an https:// or webcal:// url

## Google accounts (googleAccounts)

The whole list of Google accounts added to the phone, each an email and a name; the person signs in on the phone.

- takes a list of accounts, each with an email
