---
name: jarkeeper-search-ads
description: "Apple Search Ads planned with jarkeeper: which searches to bid on from the app's own ranks, popularity and difficulty, who comes first for each, the spend and installs of running campaigns, and each campaign kept as a dated change so organic reads stay clean. Use when the person asks which keywords to bid on in Apple Ads, whether their ads work, how much they spend, or whether ads hurt their organic numbers."
---

# Apple Search Ads

jarkeeper reads every campaign nightly and keeps it as a dated change. It does not tie one install to one click: Apple passes no click id to the app, so a campaign is judged from the store's own numbers.

## Which searches to bid on

1. list_keywords gives the searches the app already ranks in, with popularity and difficulty.
2. search_store for each candidate shows who comes first today and where the app stands.
3. Good bids: a popular search where the app ranks just off the first screen, or its own name when a competitor shows above it. Poor bids: a search whose top ten are apps unlike theirs.

## Running campaigns

list_ad_campaigns gives Apple Ads and Google Ads campaigns: spend, budget, impressions, clicks, installs and page views, running or ended, and the total spend. jarkeeper reads campaigns; it does not create or change them.

## Ads and the other reads

- Every campaign with an app and a start is a dated change, so it is named in every read its days overlap.
- A country running ads in a read's window is neither a clean comparison nor a clean subject. If the ads ran in the same country as the change being read, there is no read: say that instead of a number.
- A campaign jarkeeper cannot match to an app is recorded with log_change (surface ads), with its country and what it is meant to move.
