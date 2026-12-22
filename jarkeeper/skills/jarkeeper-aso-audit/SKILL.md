---
name: jarkeeper-aso-audit
description: "An App Store listing audit with jarkeeper: the name, subtitle, keyword field, description, screenshots and ratings checked against the App Store's limits and the app's own ranks, with one fix for each. Use when the person asks to audit or review their App Store listing, for an ASO audit, why their page does not convert, or what to fix first on their product page."
---

# Audit an App Store listing

An audit ends in a short list: one fix per field, the strongest first, each with the number it should move. A fix that cannot be measured is a guess.

## Read the listing

1. get_store_listing gives the public page in one country with its checks: the name's 30 characters, the description's 4000, up to 10 screenshots per device, languages, rating and what's new. It works before App Store Connect is connected.
2. list_keywords gives the searches it ranks in and what moved; search_store shows who comes first for the word it should be found by.
3. Connected, get_app_numbers with impressions, page_views and first_time_downloads gives the funnel. Few impressions is a search problem: the words. Many impressions and few page views is the icon, the name and the first screenshot. Many page views and few downloads is the page itself.

## Field by field

- Name (30 characters): the most weight in search. The brand and the one word the app should rank for.
- Subtitle (30 characters): the second most. No word the name already covers.
- Keyword field (100 characters): single words, commas and no spaces, no word already in the name or subtitle (jarkeeper-keywords).
- Description: App Store search does not read it, people and web crawlers do. The first sentence names the app and says what it does.
- Screenshots: the first two are what most people see. The everyday thing a buyer recognises first, every slot filled on the main device, each language with its own set (jarkeeper-screenshots).
- Ratings: few ratings or an unanswered low one weighs on the page (jarkeeper-ratings).

## Making the fixes

Give each fix as finished words the person can paste into App Store Connect; no tool here writes to the App Store. Promotional text changes without a new version; everything else waits for the next one. A week after the version goes live, get_app_numbers against the days before shows whether the number each fix was meant to move did.
