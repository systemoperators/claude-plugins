# Sharing and nearby devices

AirDrop, AirPrint, NFC, screenshots and devices nearby. 12 settings. Change any of them with change_mode_settings by the name in brackets.

## AirDrop (allowAirDrop)

Turned off, the phone can't send or receive anything by AirDrop.

- takes: on or off (Apple's default: on)
- iOS 7.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## AirPrint (allowAirPrint)

Turned off, the phone can't print with AirPrint.

- takes: on or off (Apple's default: on)
- iOS 11.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Saved printer passwords (allowAirPrintCredentialsStorage)

Turned off, the phone doesn't keep printer user names and passwords.

- takes: on or off (Apple's default: on)
- iOS 11.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Printers found by Bluetooth beacon (allowAirPrintiBeaconDiscovery)

Turned off, the phone ignores printers that announce themselves over Bluetooth, which stops fake printers.

- takes: on or off (Apple's default: on)
- iOS 11.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Camera (allowCamera)

Turned off, the camera is gone and no app can take photos.

- takes: on or off (Apple's default: on)
- iOS 4.0

## Apps that keep the camera (allowedCameraRestrictionBundleIDs)

With the camera off, these apps can still use it.

- takes: a list of app bundle ids (com.example.app)
- iOS 26.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Network drives in Files (allowFilesNetworkDriveAccess)

Turned off, Files can't connect to drives on the network.

- takes: on or off (Apple's default: on)
- iOS 13.1; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## USB drives in Files (allowFilesUSBDriveAccess)

Turned off, Files can't open a USB drive plugged into the phone.

- takes: on or off (Apple's default: on)
- iOS 13.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## NFC (allowNFC)

Turned off, the phone doesn't read or send NFC, such as tags and tap to share.

- takes: on or off (Apple's default: on)
- iOS 14.2; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Screenshots and screen recording (allowScreenShot)

Turned off, no one can take a screenshot or record the screen.

- takes: on or off (Apple's default: on)
- iOS 3.1

## AirPlay pairing password (forceAirPlayOutgoingRequestsPairingPassword)

Turned on, every screen the phone plays to must ask for a pairing password.

- takes: on or off (Apple's default: off)
- iOS 7.1

## Printers with trusted certificates (forceAirPrintTrustedTLSRequirement)

Turned on, the phone prints only to printers with a certificate it trusts.

- takes: on or off (Apple's default: off)
- iOS 11.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)
