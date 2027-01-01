---
name: jarkeeper-keywords
description: "App Store keywords, the name and the subtitle with Jarkeeper: where the app ranks and what moved in search, competitors above it, the 100-character keyword field rules, and what counts as evidence for a swap. Use when the person asks for ASO help, to improve App Store keywords, rewrite a subtitle for search, why their app does not rank, or what to drop from a full keyword field."
---

# Keywords, name and subtitle

The name carries the most weight in App Store search, then the subtitle, then the keyword field. So a keyword pass is three fields, and the field is written last.

## 1. What the app is and what it is not

Read get_store_listing before any word. Write two short lists from its description: what the app does, and what apps of its kind often do and this one does not. A word from the second list brings people who leave, however searched it is. The subtitle and the keyword field are not in it: check_keyword_field reads both once App Store Connect is connected, and before that the person gives them.

## 2. What it holds already

- list_keywords gives where the app ranks in the iPhone store over the days asked, and in the Mac store with mac. With most_moved it gives what rose and fell most. With keyword it answers one search in every country read.
- Mark the words it ranks in the top ten for. They stay unless the person decides otherwise.

## 3. New words in rounds

1. find_keywords on each thing the app does gives what people search for around it and how popular and difficult each word is.
2. list_competitors for who ranks above the app, then list_app_searches on two or three of them for the words they come up in. compare_keywords sets one against the app, search by search.
3. Put the best new words back into step 1. Stop when a round brings nothing better.

A popularity marked worldwide is not the country's own, and a low one never means nobody searches the word there. A missing difficulty means that nobody looked yet. It does not mean easy. Never fill in a number no tool gave.

## 4. Look at who comes up

For every word about to be recommended, search_store shows the apps the store answers with. Keep it when most of them do what this app does. Drop it when they are another kind of app, or when the word is somebody's brand: Apple refuses other apps' names in these fields.

## What counts as evidence for a swap

- A rank the app already holds without the word in its fields: cheap to make official.
- Who else ranks on the term: check that the store's results are apps like theirs before chasing a word.
- The funnel number the change is meant to move. Name it in advance (get_app_numbers gives impressions and page views).
- Popularity and difficulty of that word in that country. One country's figures say nothing about another's.
- Not evidence: a rank that is not found, or a rank that rose on every app in the category at once.

## The field's rules

- Each language of each version has 100 characters. Commas separate the words and no space follows a comma.
- A word already in the name or subtitle is indexed; repeating it in the field wastes room.
- Apple builds phrases from single words, so spend the characters on words and not on phrases.
- Changing the subtitle means recomputing the field: words it stops covering come back and words it starts covering leave.
- These fields change only with a new version, so the result is read from the day the version goes live.

## Writing it

Check the new field with check_keyword_field and keywords set to it: its length, spaces after commas, words the name or subtitle carry, and words another of the app's languages already carries in the same store.

Then give the person:

- the finished name, subtitle and field and the character count of each
- a table of the words that went in: popularity and whose it is, difficulty, the app's rank now and why it went in
- what came out and the searches it was holding
- two or three tempting words left out and why

They paste it into App Store Connect on the version being prepared: no tool here writes to the App Store. Track the new words with track_keyword (Read and Track) before the version ships, so list_keywords shows each one's rank before and after.
