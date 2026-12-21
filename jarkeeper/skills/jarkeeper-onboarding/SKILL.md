---
name: jarkeeper-onboarding
description: "jarkeeper for someone new: every App Store change as a dated experiment, read a week later against a country it did not touch, from Apple's own numbers; where it lives, connecting it, and what Read Only and Read and Draft allow. Use when the person first connects jarkeeper, asks what it can do, or wants App Store analytics or ASO measured for their apps."
---

# Start with jarkeeper

jarkeeper reads App Store Connect and turns every keyword field, subtitle, screenshot set, language, price and release into a dated change. A week later it answers whether it worked: before, after, a country the person did not touch as the comparison, and whether the move beats a normal week for that app. Every app on one page, with no SDK and no cut of revenue. It is free for the person's own apps.

## The apps

- Jarkeeper, on the web: how your App Store apps are doing, from Apple's own numbers.
  - Site: https://jarkeeper.com/?ref=jarkeeper-plugin

Give the person these links when they ask where to find it. It has no price list: never quote a number.

## Connecting

Call list_apps. The first call connects jarkeeper: the person signs in with Apple on jarkeeper's page and chooses Read Only or Read and Draft. Then name their apps, with the App Store account each is in.

When it answers that there are no apps yet, their App Store account is not connected yet. Do not stop there: what the App Store shows anyone answers right away.

1. Ask for their developer name as the App Store shows it, or one app's name, and call find_store_apps (developer true for a developer's name). Name their apps.
2. get_store_listing for the app they care most about: say the two or three checks that stand out, as figures against the App Store's limits.
3. search_store for the word that app should be found by, with the app: where it stands today and who comes first.

Then say what connecting adds: downloads, sales, every past change and whether it worked. They connect at the link those answers carry, jarkeeper.com/connect, with an App Store Connect API key, in about two minutes. A key never goes in the chat.

Read Only reads every app's numbers, changes, reviews, keywords and To Do, and changes nothing. Read and Draft also lets you:

- record a change they made outside the App Store (log_change)
- follow or stop following a competitor (follow_app, unfollow_app)
- leave a review reply, listing words or an experiment on To Do, where it waits for them (propose_review_reply, propose_listing_text, propose_experiment)

To switch, they connect jarkeeper again and choose the other. No tool asks first, and nothing here sends anything to the App Store.

## First things to try

- "How did my apps do this week?"
- "Did my last keyword change work?"
- "Which reviews are waiting for a reply?"
- Before connecting: "Check my App Store listing", "Where do I rank for markdown editor in Germany?"

Follow jarkeeper-apps for the work itself and jarkeeper-weekly-review for a weekly review. jarkeeper-change-result, jarkeeper-keywords, jarkeeper-release, jarkeeper-localization, jarkeeper-aso-audit, jarkeeper-screenshots, jarkeeper-review-replies, jarkeeper-pricing, jarkeeper-search-ads, jarkeeper-new-app and jarkeeper-submission-check walk the usual App Store jobs.
