---
name: jarkeeper-keywords
description: "App Store keywords, the name and the subtitle with Jarkeeper: where the app ranks and what moved in search, competitors above it, the 100-character keyword field rules, and what counts as evidence for a swap. Use when the person asks for ASO help, to improve App Store keywords, rewrite a subtitle for search, why their app does not rank, or what to drop from a full keyword field."
---

# Keywords, name and subtitle

The name carries the most weight in App Store search, then the subtitle, then the keyword field. So a keyword pass is three fields, and the field is written last.

## Look first

- list_keywords gives where the app ranks and what moved, for the iPhone store, or the Mac's with mac, over the days asked.
- list_competitors gives who ranks above them, in the App Store's own words; compare_keywords sets one of them against the app, search by search.
- check_keyword_field checks one language's field as Apple and the store read it: its length, spaces after commas, words the name or subtitle carry, and words repeated. It also says where another of the app's languages carries a word in a store that searches both.
- get_app_numbers gives the funnel the change should move, such as impressions to page views.
- A word the app is not tracked on has no rank yet: search_store shows which apps come up for it, and track_keyword has it searched every night from the next one.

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
- These fields change only with a new version, so the result is read from the day the version goes live.

## Writing it

Check the new field with check_keyword_field and keywords set to it, then give the person the finished line with why each word is in it. They paste it into App Store Connect on the version being prepared: no tool here writes to the App Store. Track the new words with track_keyword (Read and Track) before the version ships, so list_keywords shows each one's rank before and after.
