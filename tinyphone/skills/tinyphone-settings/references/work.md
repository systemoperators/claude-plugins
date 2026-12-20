# School and company

Settings for school Classroom, company apps and shared iPads. Accepted everywhere, shown in no menu. 18 settings. Change any of them with change_mode_settings by the name in brackets.

## Company AI workspace (allowedExternalIntelligenceWorkspaceIDs)

Apple Intelligence may use only this company's Claude workspace.

- takes: a list of app bundle ids (com.example.app)
- iOS 18.3; needs a supervised phone (every phone Tinyphone for Mac sets up is); Apple moved it to com.apple.configuration.external-intelligence.settings: a phone with Wireless Changes gets that declaration

## Trusting company apps (allowEnterpriseAppTrust)

Turned off, no one can trust apps signed by a company outside the App Store.

- takes: on or off (Apple's default: on)
- iOS 9.0

## Company book backup (allowEnterpriseBookBackup)

Turned off, books from a company aren't backed up.

- takes: on or off (Apple's default: on)
- iOS 8.0

## Company book sync (allowEnterpriseBookMetadataSync)

Turned off, notes and highlights in a company's books don't sync.

- takes: on or off (Apple's default: on)
- iOS 8.0

## iCloud for company apps (allowManagedAppsCloudSync)

Turned off, apps installed by the phone's manager don't sync with iCloud.

- takes: on or off (Apple's default: on)
- iOS 8.0

## Company apps writing personal contacts (allowManagedToWriteUnmanagedContacts)

Turned on, company apps can save contacts to personal accounts.

- takes: on or off (Apple's default: off)
- iOS 12.0

## Company files into personal apps (allowOpenFromManagedToUnmanaged)

Turned off, files from company apps open only in company apps.

- takes: on or off (Apple's default: on)
- iOS 7.0

## Personal files into company apps (allowOpenFromUnmanagedToManaged)

Turned off, files from personal apps open only in personal apps.

- takes: on or off (Apple's default: on)
- iOS 7.0

## Certificate trust updates (allowOTAPKIUpdates)

Turned off, the phone doesn't take Apple's certificate trust updates over the air.

- takes: on or off (Apple's default: on)
- iOS 7.0

## Classroom screen viewing (allowRemoteScreenObservation)

Turned off, a teacher's Classroom can't see the screen.

- takes: on or off (Apple's default: on)
- iOS 9.3

## Guest sessions on a shared iPad (allowSharedDeviceTemporarySession)

Turned off, a shared iPad offers no guest session.

- takes: on or off (Apple's default: on)
- iOS 13.4; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Personal apps reading company contacts (allowUnmanagedToReadManagedContacts)

Turned on, personal apps can read company contacts.

- takes: on or off (Apple's default: off)
- iOS 12.0

## AirDrop as personal (forceAirDropUnmanaged)

Turned on, AirDrop counts as a personal app, so company files can't go out by AirDrop.

- takes: on or off (Apple's default: off)
- iOS 9.0

## Classroom joins without asking (forceClassroomAutomaticallyJoinClasses)

Turned on, a teacher's Classroom requests are accepted without asking.

- takes: on or off (Apple's default: off)
- iOS 11.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Classroom leave needs permission (forceClassroomRequestPermissionToLeaveClasses)

Turned on, leaving a Classroom class needs the teacher's permission.

- takes: on or off (Apple's default: off)
- iOS 11.3; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Classroom locks without asking (forceClassroomUnpromptedAppAndDeviceLock)

Turned on, a teacher can lock apps or the phone without asking.

- takes: on or off (Apple's default: off)
- iOS 11.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Classroom views without asking (forceClassroomUnpromptedScreenObservation)

Turned on, a teacher can see the screen without asking.

- takes: on or off (Apple's default: off)
- iOS 11.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Copy and paste between company and personal (requireManagedPasteboard)

Turned on, copy and paste follow the same company and personal split as files.

- takes: on or off (Apple's default: off)
- iOS 15.0
