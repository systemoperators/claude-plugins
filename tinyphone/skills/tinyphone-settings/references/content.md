# Age ratings and content

The highest age rating for apps, films and TV, and explicit music, books and podcasts. 13 settings. Change any of them with change_mode_settings by the name in brackets.

## Book Store (allowBookstore)

Turned off, the Book Store tab is gone from Books.

- takes: on or off (Apple's default: on)
- iOS 6.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Erotica in Books (allowBookstoreErotica)

Turned off, books marked as erotica can't be downloaded.

- takes: on or off (Apple's default: on)
- iOS 6.0

## Explicit music, podcasts and films (allowExplicitContent)

Turned off, explicit music, podcasts and video are hidden.

- takes: on or off (Apple's default: on)
- iOS 4.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## iTunes Store (allowiTunes)

Turned off, the iTunes Store is gone: no music or films bought there.

- takes: on or off (Apple's default: on)
- iOS 4.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Apple Music streaming (allowMusicService)

Turned off, Music plays only songs on the phone.

- takes: on or off (Apple's default: on)
- iOS 9.3; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Apple News (allowNews)

Turned off, News is gone.

- takes: on or off (Apple's default: on)
- iOS 9.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Podcasts (allowPodcasts)

Turned off, Podcasts is gone.

- takes: on or off (Apple's default: on)
- iOS 8.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Apple Music Radio (allowRadioService)

Turned off, Apple Music Radio is off.

- takes: on or off (Apple's default: on)
- iOS 9.3; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Highest app age rating (ratingApps)

The highest App Store age rating an app may have, for example 12+.

- takes: a number, the highest band allowed:
  - 1000: All
  - 621: 21+
  - 620: 20+
  - 619: 19+
  - 618: 18+
  - 600: 17+
  - 416: 16+
  - 415: 15+
  - 314: 14+
  - 313: 13+
  - 300: 12+
  - 211: 11+
  - 210: 10+
  - 200: 9+
  - 108: 8+
  - 107: 7+
  - 106: 6+
  - 105: 5+
  - 100: 4+
  - 3: 3+
  - 2: 2+
  - 1: 1+
  - 0: None
- iOS 4.0

## Apps outside the age rating (ratingAppsExemptedBundleIDs)

These apps open whatever their age rating.

- takes: a list of app bundle ids (com.example.app)
- iOS 26.1

## Highest film rating (ratingMovies)

The highest rating a film may have, in the region's ratings.

- takes: a number, the highest band allowed:
  - 1000: All
  - 500: NC-17
  - 400: R
  - 300: PG-13
  - 200: PG
  - 100: G
  - 0: None
- iOS 4.0

## Ratings region (ratingRegion)

The country whose ratings the film and TV limits use.

- takes: one of us, au, ca, de, fr, ie, jp, nz, gb
- iOS 4.0

## Highest TV rating (ratingTVShows)

The highest rating a TV show may have, in the region's ratings.

- takes: a number, the highest band allowed:
  - 1000: All
  - 600: TV-MA
  - 500: TV-14
  - 400: TV-PG
  - 300: TV-G
  - 200: TV-Y7
  - 100: TV-Y
  - 0: None
- iOS 4.0
