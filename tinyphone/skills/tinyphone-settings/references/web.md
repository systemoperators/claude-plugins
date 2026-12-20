# Safari and the web

Safari itself, private browsing, history, cookies and pop-ups. 13 settings. Change any of them with change_mode_settings by the name in brackets.

## Changing the default browser (allowDefaultBrowserModification)

Turned off, no one can pick another app as the default browser.

- takes: on or off (Apple's default: on)
- iOS 18.2; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Safari (allowSafari)

Turned off, Safari is gone and links don't open in it.

- takes: on or off (Apple's default: on)
- iOS 4.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Clearing Safari history (allowSafariHistoryClearing)

Turned off, no one can clear Safari's history.

- takes: on or off (Apple's default: on)
- iOS 26.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Private browsing (allowSafariPrivateBrowsing)

Turned off, Safari has no private tabs.

- takes: on or off (Apple's default: on)
- iOS 26.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## Web results in search (allowSpotlightInternetResults)

Turned off, Spotlight and Siri Suggestions show nothing from the web.

- takes: on or off (Apple's default: on)
- iOS 8.0

## Untrusted sites (allowUntrustedTLSPrompt)

Turned off, the phone refuses sites with a certificate it can't trust, without asking.

- takes: on or off (Apple's default: on)
- iOS 5.0

## Safari cookies (safariAcceptCookies)

Which cookies Safari accepts: none, sites visited only, or all.

- takes: a number, one of:
  - 2: Enables Prevent Cross-Site Tracking, but doesn't enable Block All Cookies. The user can toggle either setting.
  - 1.5: Enables Prevent Cross-Site Tracking, and the user canʼt disable it. Doesn't enable Block All Cookies, but the user can enable it.
  - 1: Enables Prevent Cross-Site Tracking, and the user canʼt disable it. Doesn't enable Block All Cookies, but the user can enable it.
  - 0: Enables Prevent Cross-Site Tracking and Block All Cookies, and the user canʼt disable either setting.
- iOS 4.0

## Safari AutoFill (safariAllowAutoFill)

Turned off, Safari doesn't fill in passwords, contact details or cards.

- takes: on or off (Apple's default: on)
- iOS 4.0; needs a supervised phone (every phone Tinyphone for Mac sets up is)

## JavaScript in Safari (safariAllowJavaScript)

Turned off, Safari doesn't run JavaScript, and many sites break.

- takes: on or off (Apple's default: on)
- iOS 4.0

## Pop-ups in Safari (safariAllowPopups)

Turned off, Safari blocks pop-up windows.

- takes: on or off (Apple's default: on)
- iOS 4.0

## Fraudulent website warning (safariForceFraudWarning)

Turned on, Safari warns before a site known for fraud and no one can turn the warning off.

- takes: on or off (Apple's default: off)
- iOS 4.0

## Home page (safari/NewTabStartPage/HomepageURL)

The address a new Safari tab opens when the new tab page is a home page.

- takes: a web address (https://...)
- iOS 26.0; only a declaration reaches it: a phone with Wireless Changes gets it, nothing goes over the cable

## New tab page (safari/NewTabStartPage/PageType)

What a new Safari tab opens to: the Start page, a home page, or an extension's page.

- takes: one of Start, Home, Extension
- iOS 26.0; only a declaration reaches it: a phone with Wireless Changes gets it, nothing goes over the cable
