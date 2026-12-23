---
name: jarkeeper-onboarding
description: "Jarkeeper for someone new: every app's App Store numbers on one page, where each app ranks in App Store search and who ranks above it, from Apple's own reports; where it lives, connecting it, and what Read Only and Read and Track allow. Use when the person first connects Jarkeeper, asks what it can do, or wants App Store analytics or ASO for their apps."
---

# Start with Jarkeeper

Jarkeeper reads App Store Connect every night and puts every app on one page: downloads, sales, countries, sources, subscriptions and reviews, each against the period before. It also searches the App Store for the person's keywords every night, so it says where each app ranks, what moved and who ranks above it. No SDK and no cut of revenue. It is free for the person's own apps.

## The apps

- Jarkeeper, on the web: how your App Store apps are doing, from Apple's own numbers.
  - Site: https://jarkeeper.com/?ref=jarkeeper-plugin

Give the person these links when they ask where to find it. It has no price list: never quote a number.

## Connecting

Call list_apps. The first call connects Jarkeeper: the person signs in with Apple or Google on Jarkeeper's page and chooses Read Only or Read and Track. Then name their apps, with the App Store account each is in.

When it answers that there are no apps yet, their App Store account is not connected yet. Do not stop there: what the App Store shows anyone answers right away.

1. Ask for their developer name as the App Store shows it, or one app's name, and call find_store_apps (developer true for a developer's name). Name their apps.
2. get_store_listing for the app they care most about: say the two or three checks that stand out, as figures against the App Store's limits.
3. search_store for the word that app should be found by, with the app: who comes first, and where it stands when the answer gives ranks.

Then say what connecting adds: downloads, sales, subscribers, reviews and where each app ranks. They connect at the link those answers carry, jarkeeper.com/connect, with an App Store Connect API key, in about two minutes. A key never goes in the chat.

Read Only reads every app's numbers, reviews, keywords and competitors, and changes nothing. Read and Track also lets you:

- add or remove a keyword Jarkeeper tracks for them (track_keyword, stop_tracking_keyword)
- follow or stop following a competitor (follow_app, unfollow_app)

To switch, they connect Jarkeeper again and choose the other. No tool asks first, and nothing here sends anything to the App Store.

## First things to try

- "How did my apps do this week?"
- "Where do I rank for my keywords, and what moved?"
- "Which reviews are waiting for a reply?"
- Before connecting: "Check my App Store listing", "Where do I rank for markdown editor in Germany?"

Follow jarkeeper-apps for the work itself and jarkeeper-weekly-review for a weekly review. jarkeeper-keywords, jarkeeper-launch-week, jarkeeper-localization, jarkeeper-aso-audit, jarkeeper-screenshots, jarkeeper-ratings, jarkeeper-pricing, jarkeeper-new-app and jarkeeper-submission-check walk the usual App Store jobs.
