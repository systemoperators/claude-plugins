---
name: jarkeeper-launch-week
description: "Launch week with Jarkeeper for a version or a new app: where it stands in review, what to check before it is sent, the first 48 hours, what to do outside the store, and the read a week later. Use when the person is about to release, just released, asks how a launch is going, or whether a version is out of review."
---

# Launch week

## Before it goes live

- get_version_status says where each version stands: being prepared, waiting for review, in review, approved and waiting for release, rejected or live.
- Make one change of each kind per release, so that its result can be told apart. The keyword field, name, subtitle and screenshots take effect only on the day the version goes live.
- Before it is sent, check_keyword_field and list_localizations say whether every field is inside Apple's limits and whether a word is spent twice.
- Put a "Major Update" in-app event beside a release with something new (jarkeeper-in-app-events).

## The day it goes live

Write down the day and anything else that happened that week, such as a post, a newsletter or a price change. They explain the numbers later.

## The first 48 hours

get_app_summary says how many devices updated to the new version. Once it has been out three days it sets that against the version before. Apple publishes each day's numbers the day after, so the first day shows up a day later. The first reviews come before the numbers do: list_reviews.

## Outside the store

- Answer people who ask for the job the app does in the places where they ask (Reddit threads and forums).
- Ask one of the lists and directories that AI answers cite each week.

## A week later

get_app_numbers with days 7 is that week against the one before, once Apple has reported seven days since it went live. Split it by source and then by country. list_keywords with most_moved gives what moved in search. Say it as an early read when anything else happened that week. Read again two and three weeks on with split_by week. A release is itself a ranking signal for a few days, so rank gains in the first week are partly the release.
