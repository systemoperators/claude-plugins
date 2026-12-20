---
name: jarkeeper-release
description: "Plans an App Store release so its effect can be measured with jarkeeper: one platform at a time, the clock starting when the version goes live, what jarkeeper records by itself, what to log by hand, and when the result is due. Use when the person is about to ship an app update, submit a new version, change their listing, or asks how to measure an App Store release."
---

# Ship a release that can be read

## Before

- Change one surface at a time. The Mac and iPhone apps are separate in the store, and changing both in one release makes the result unreadable. The name and subtitle are app level and cannot be set per platform, so touching them moves both.
- Write down what the change is meant to move, and by how much, before it ships.

## What jarkeeper sees by itself

Everything Apple holds is diffed by jarkeeper's sync: keyword fields, subtitles, descriptions, release notes, screenshot sets, languages, price, category and the release itself. Each becomes a dated change in list_changes. Do not log those by hand: they would count twice.

## What to log

Changes outside Apple, on the day they happened, with log_change (Read and Draft): a newsletter, a post, a price test, a site change, an ad. A change logged for one country keeps that country out of the comparison for every read it overlaps.

## When it is read

The clock starts when the version goes live, not at upload. The read takes 7 days from then, and Apple's reports run one to three days behind. get_change_result then says whether it worked (jarkeeper-change-result).

To try a product page change on part of the visitors instead, propose_experiment leaves the experiment on To Do.
