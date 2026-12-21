---
name: jarkeeper-keywords
description: "App Store keywords, the name and the subtitle with jarkeeper: where the app ranks and what moved in search, competitors above it, the 100-character keyword field rules, what counts as evidence for a swap, and new words left on To Do for approval. Use when the person asks for ASO help, to improve App Store keywords, rewrite a subtitle for search, why their app does not rank, or what to drop from a full keyword field."
---

# Keywords, name and subtitle

The name carries the most weight in App Store search, then the subtitle, then the keyword field. So a keyword pass is three fields, and the field is written last.

## Look first

- list_keywords gives where the app ranks and what moved, for the iPhone store, or the Mac's with mac, over the days asked.
- list_competitors gives who ranks above them, in the App Store's own words.
- get_app_numbers gives the funnel the change should move, such as impressions to page views.

## What counts as evidence for a swap

- A rank the app already holds without the word in its fields: cheap to make official.
- Who else ranks on the term: check that the store's results are apps like theirs before chasing a word.
- The funnel number the change is meant to move, named in advance.
- Not evidence: a word nobody searches, a rank that is not found, or a rank that rose on every app in the category at once.

## The field's rules

- 100 characters, comma separated, per language, per version. No space after a comma.
- A word already in the name or subtitle is indexed; repeating it in the field wastes room.
- Apple builds phrases from single words, so buy words, not phrases.
- Changing the subtitle means recomputing the field: words it stops covering come back, words it starts covering leave.
- These fields change only with a new version, so the result is read from the release (jarkeeper-change-result).

## Writing it

With Read and Draft, propose_listing_text leaves the new keywords or subtitle, with why, on To Do for one language, where they wait for the person's approval. Approved, they go into App Store Connect as a draft on the version being prepared. Nothing is submitted for review, and no tool changes the live listing.
