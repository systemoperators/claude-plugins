---
name: jarkeeper-aso-audit
description: "An App Store listing audit with Jarkeeper: the name, subtitle, keyword field, description, screenshots and ratings checked against the App Store's limits and the app's own ranks. It gives one fix for each. Use when the person asks to audit or review their App Store listing, for an ASO audit, why their page does not convert, or what to fix first on their product page."
---

# Audit an App Store listing

An audit ends in a short list with one fix per field. The strongest comes first and each names the number it should move. A fix that cannot be measured is a guess.

Judge only what was seen. Each finding quotes the words or the figure it rests on and names the country. A part nobody could read is "not assessed". Say what would show it. Do not guess and do not count it against the listing.

## Read the listing

1. get_store_listing gives the public page in one country with its checks: the name's 30 characters, the description's 4000, up to 10 screenshots per device, languages, rating and what's new. It works before App Store Connect is connected.
2. list_keywords gives the searches it ranks in and what moved; search_store shows who comes first for the word it should be found by.
3. Connected, get_app_numbers with impressions, page_views and first_time_downloads gives the funnel. Few impressions is a search problem: the words. Many impressions and few page views is the icon, the name and the first screenshot. Many page views and few downloads is the page itself.

## Field by field

- Name (30 characters): it carries the most weight in search. It holds the brand and the one word the app should rank for.
- Subtitle (30 characters): it carries the second most. It repeats no word the name already covers.
- Keyword field (100 characters): it holds single words with commas and no spaces. It repeats no word of the name or subtitle. check_keyword_field reads it once App Store Connect is connected; before that, ask the person for it (jarkeeper-keywords).
- Description: App Store search does not read it, people and web crawlers do. The first sentence names the app and says what it does.
- Screenshots: the tools give how many there are, not what they show. Ask the person for the pictures before judging them. The first two are what most people see. Put the everyday thing a buyer recognises first, fill every slot on the main device and give each language its own set (jarkeeper-screenshots).
- Ratings: few ratings or an unanswered low one weighs on the page (jarkeeper-ratings).

## The report

1. One line that says whether search, the first look or the page itself loses people and which figure shows it.
2. A table with a row per field. It says what is there now, whether that is good, to fix or not assessed, and the evidence.
3. The three fixes to make first and the number each should move.
4. What already works and should stay.

No score out of 100: nothing in the App Store gives one.

## Making the fixes

Give each fix as finished words the person can paste into App Store Connect; no tool here writes to the App Store. Promotional text changes without a new version; everything else waits for the next one. A week after the version goes live, get_app_numbers against the days before shows whether the number each fix was meant to move did.
