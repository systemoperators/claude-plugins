---
name: jarkeeper-change-result
description: "Reads whether an App Store change worked with jarkeeper: a release, keywords, a subtitle, screenshots, a price or a new language, the week after against the week before and a country it did not touch, whether it held at two and three weeks, and when to refuse a verdict. Use when the person asks \"did my keyword change work\", whether a release, new screenshots or a price change helped downloads, or about A/B results for their App Store listing."
---

# Did the change work?

A number without its comparison is not evidence. Give a verdict, or the reason there cannot be one; both are good answers.

## Reading one

1. list_changes for the app finds the change and its change_id.
2. get_change_result with that id answers the verdict, what it means and the decision, and whether it held at one, two and three weeks. It names what else shipped in the same days, and gives each number before and after against a country where nothing changed. A change still measuring says when its verdict comes.

## What it compares

- Before is the 7 days ending the day before the change; after is the 7 days starting the day after. The release day belongs to neither.
- The clock starts when the version goes live, not at upload: a keyword field, a name, a subtitle and a category take effect only with a new version.
- The comparison is a storefront the change did not touch, with similar volume and no other listing change in the window.
- Four numbers: impressions, page views, downloads and purchases. Which one moved is usually the finding.
- Week two and week three say whether it held, grew or faded. A keyword that lifts in week one and is gone by week three was ranking noise.

## Refuse the verdict when

- there is no untouched country to compare with (the change touched every storefront)
- the after week is not complete yet: say "early read, not the verdict"
- the week before was empty, so a percentage means nothing
- the same week moved several of their apps at once: borrowed traffic is no credit to either listing

## Name what else moved

Other changes in the window, app level changes (a subtitle, a name, a category, a price, another release), Apple's report lag, and which countries had numbers. Add what no number sees: a press mention, a holiday, a competitor's launch.

A change jarkeeper cannot see (a newsletter, a post, a price test, an ad) is recorded with log_change so it is read the same way.
