---
name: jarkeeper-localization
description: "Which App Store languages to add, from jarkeeper's numbers by country: storefronts already converting on an English page, keyword fields that one storefront also searches, the listing and the app as two halves, and translated listing words left on To Do. Use when the person asks which languages to localize their app or App Store listing into, whether a translation is worth it, or how App Store localization affects keywords."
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

With Read and Draft, propose_listing_text leaves the translated keywords, description, release notes or promotional text for one language on To Do, where they wait for approval. Approved, they go into App Store Connect as a draft on the version being prepared. Once the version ships, jarkeeper records the new language as a change, and get_change_result reads it a week later.
