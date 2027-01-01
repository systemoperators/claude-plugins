---
name: jarkeeper-localization
description: "Which App Store languages to add by Jarkeeper's numbers for each country: storefronts already converting on an English page, keyword fields that one storefront also searches, and the listing and the app as two halves. Use when the person asks which languages to localize their app or App Store listing into, whether a translation is worth it, or how App Store localization affects keywords."
---

# Add a language

A language has two halves: the store listing and the app itself. Translating only the listing while the app stays in English is a cheap play that can be right, as long as the person knows which one they did.

## Decide with numbers

- get_app_numbers split by country shows where the app already sells. A storefront converting on an English page is proof of demand.
- One storefront can search more than one language's keyword field: the US store also indexes the Mexican Spanish one, so that language adds keyword room in the largest store.

## The listing

- A new language waits for the next version: Apple refuses a new language on a version already in review.
- Every language in a submission needs its own release notes and its own privacy policy link, or it blocks submission. From the first extra language on, that is a cost every release.
- Keep the name; the subtitle is where a language earns its keywords, and it should not repeat a word the name already covers.
- No price figures in the words: prices differ by country.

## Writing it

Write the translated subtitle, keywords, description and release notes for one language at a time, check its keywords with check_keyword_field, and give them to the person to paste into App Store Connect. A week after the version ships, get_app_numbers for that country, with days 7 and compare previous, shows whether page views and downloads moved there.
