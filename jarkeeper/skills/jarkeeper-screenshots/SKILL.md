---
name: jarkeeper-screenshots
description: "App Store screenshots read with jarkeeper: a new set as a dated change, its result on page views and downloads a week later against a country it did not touch, the order and count that matter, and sets left behind on old devices. Use when the person asks whether new screenshots worked, which screenshots to change, how many to upload, or why their page converts worse after a redesign."
---

# Are the new screenshots working?

A screenshot set is a change like a keyword field: it starts when the version goes live, and a week later it has a verdict.

## Reading a set

1. list_changes for the app finds the screenshot change, per device and language, with its change_id.
2. get_change_result with that id reads it. Screenshots move page views to downloads, not impressions: a set that moved impressions moved with something else, so name what else shipped.
3. get_store_listing shows how many screenshots each device has in one country today.

## What to look for

- The first two slots carry the set: most people never swipe. The everyday thing a buyer recognises goes first, technical features last.
- Every slot on the main device filled, up to 10. A page with no app preview video is weaker than one with one.
- Each language with its own set. A language that shows the English set reads as unfinished.
- A device size nobody uploads to any more keeps its old set, so older phones still see the old screenshots. Remove that set.
- One change at a time: new screenshots and new keywords in the same version cannot be told apart.

To try a set on part of the visitors first, with Read and Draft, propose_experiment leaves the experiment on To Do, where it waits for the person.
