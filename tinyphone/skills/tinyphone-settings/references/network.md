# Wi-Fi, cellular and VPN

Wi-Fi, cellular data, eSIM, Personal Hotspot, VPN, Private Relay and satellite. 14 settings. Change any of them with change_mode_settings by the name in brackets.

## Cellular data per app (allowAppCellularDataModification)

Turned off, no one can change which apps use cellular data.

- takes: on or off (Apple's default: on)
- iOS 7.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Cellular plan (allowCellularPlanModification)

Turned off, no one can change the cellular plan's settings (on some carriers).

- takes: on or off (Apple's default: on)
- iOS 11.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## iCloud Private Relay (allowCloudPrivateRelay)

Turned off, iCloud Private Relay is off. Private Relay can hide browsing from a web filter.

- takes: on or off (Apple's default: on)
- iOS 15.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## eSIM changes (allowESIMModification)

Turned off, no one can add, remove or change an eSIM, or share the number with another device.

- takes: on or off (Apple's default: on)
- iOS 12.1; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Moving the eSIM away (allowESIMOutgoingTransfers)

Turned off, the eSIM can't be moved to another phone.

- takes: on or off (Apple's default: on)
- iOS 18.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Background data when roaming (allowGlobalBackgroundFetchWhenRoaming)

Turned off, apps don't fetch data in the background while roaming.

- takes: on or off (Apple's default: on)
- iOS 4.0

## Personal Hotspot setting (allowPersonalHotspotModification)

Turned off, no one can turn Personal Hotspot on or off.

- takes: on or off (Apple's default: on)
- iOS 12.2; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Satellite (allowSatelliteConnection)

Turned off, the phone doesn't use satellite, including Messages via satellite.

- takes: on or off (Apple's default: on)
- iOS 18.2; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Adding a VPN (allowVPNCreation)

Turned off, only apps the phone's manager installed can add a VPN. A VPN can carry browsing around a web filter.

- takes: on or off (Apple's default: on)
- iOS 11.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Lines kept off iMessage and FaceTime (deniedICCIDsForiMessageFaceTime)

iMessage and FaceTime don't use these cellular lines (by ICCID).

- takes: a list of app bundle ids (com.example.app)
- iOS 26.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Lines kept off RCS (deniedICCIDsForRCS)

RCS messages don't use these cellular lines (by ICCID).

- takes: a list of app bundle ids (com.example.app)
- iOS 26.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Keep the eSIM on erase (forcePreserveESIMOnErase)

Turned on, erasing the phone keeps its eSIM.

- takes: on or off (Apple's default: off)
- iOS 17.2; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Wi-Fi always on (forceWiFiPowerOn)

Turned on, no one can turn Wi-Fi off, even with Airplane Mode.

- takes: on or off (Apple's default: off)
- iOS 13.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Only set-up Wi-Fi networks (forceWiFiToAllowedNetworksOnly)

Turned on, the phone joins only Wi-Fi networks given to it by a profile.

- takes: on or off (Apple's default: off)
- iOS 14.5; needs a supervised phone (every phone Tinyphone for Mac sets up is)
