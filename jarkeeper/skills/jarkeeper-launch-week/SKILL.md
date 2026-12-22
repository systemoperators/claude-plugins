---
name: jarkeeper-launch-week
description: "The week a version or a new app goes live, with jarkeeper: where it stands in review, what to check before it is sent, the first 48 hours, what to do outside the store, and the read a week later. Use when the person is about to release, just released, asks how a launch is going, or whether a version is out of review."
---

# Launch week

## Before it goes live

- get_version_status says where each version stands: being prepared, waiting for review, in review, approved and waiting for release, rejected, live.
- One change of each kind per release, so its result can be told apart; the keyword field, name, subtitle and screenshots take effect only on the day the version goes live.
- check_keyword_field and list_localizations before it is sent: every field inside Apple's limits, nothing spent twice.
- A "Major Update" in-app event beside a release with something new (jarkeeper-in-app-events).

## The day it goes live

Write down the day, and anything else that happened that week: a post, a newsletter, a price change. They explain the numbers later.

## The first 48 hours

get_app_summary for the first days against the days before. Apple's numbers run one to three days behind, and the newest days are partial, so a dip on day one is the report catching up. The first reviews come before the numbers do: list_reviews.

## Outside the store

- Answer people who ask for the job the app does, where they ask (Reddit threads, forums).
- Lists and directories that AI answers cite: one ask a week.

## A week later

get_app_numbers for the 7 days after it went live against the 7 before, split by source and then by country, and list_keywords for what moved in search. Say it as an early read when anything else happened that week. Read again at two and three weeks; a release is itself a ranking signal for a few days, so rank gains in the first week are partly the release.
