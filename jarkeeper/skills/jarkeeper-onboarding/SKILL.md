---
name: jarkeeper-onboarding
description: Jarkeeper for someone new. It puts every app's App Store numbers on one page and says where each app ranks in App Store search and who ranks above it. Covers where it lives, how to connect it and what Read Only and Read and Track allow. Use when the person first connects Jarkeeper, asks what it can do, or wants App Store analytics or ASO for their apps.
---

# Start with Jarkeeper

Jarkeeper reads App Store Connect through the day and puts every app on one page: downloads, sales, countries, sources, subscriptions and reviews. Every number stands beside the period before. It also searches the App Store for the person's keywords every night, so it says where each app ranks, what moved and who ranks above it. It needs no SDK and takes no cut of revenue. One app is free, and jarkeeper.com/pricing says what all of them cost.

## The apps

- Jarkeeper, on the web: how your App Store apps are doing.
  - Site: https://jarkeeper.com/?ref=jarkeeper-plugin

Give the person this link when they ask where to find it or what it costs: the prices are on jarkeeper.com/pricing. Never quote a number of your own.

## Connecting

Call list_apps. The first call connects Jarkeeper: the person signs in with Apple or Google on Jarkeeper's page and chooses Read Only or Read and Track. Then name their apps and the App Store account each is in.

When it answers that there are no apps yet, their App Store account is not connected yet. Do not stop there: what the App Store shows anyone answers right away.

1. Ask for their developer name as the App Store shows it, or one app's name, and call find_store_apps (developer true for a developer's name). Name their apps.
2. get_store_listing for the app they care most about: say the two or three checks that stand out and give each as a figure against the App Store's limits.
3. search_store for the word that app should be found by. Give it the app too. Say who comes first, and where the app stands when the answer gives ranks.

Then say what connecting adds: downloads, sales, subscribers, reviews and where each app ranks. They connect at jarkeeper.com/connect, which is the link those answers carry. It takes an App Store Connect API key and about two minutes. A key never goes in the chat.

Read Only reads every app's numbers, reviews, keywords and competitors, and changes nothing. Read and Track also lets you:

- add or remove a keyword Jarkeeper tracks for them (track_keyword, stop_tracking_keyword)
- follow or stop following a competitor (follow_app, unfollow_app)

To switch, they connect Jarkeeper again and choose the other. No tool asks first, and nothing here sends anything to the App Store.

## First things to try

- "How did my apps do this week?"
- "Where do I rank for my keywords and what moved?"
- "Which reviews are waiting for a reply?"
- Before connecting: "Check my App Store listing", "Where do I rank for markdown editor in Germany?"

Follow jarkeeper-apps for the work itself and jarkeeper-weekly-review for a weekly review. One App Store job each: jarkeeper-keywords, jarkeeper-localization, jarkeeper-aso-audit, jarkeeper-screenshots, jarkeeper-review-replies, jarkeeper-app-ideas, jarkeeper-pricing, jarkeeper-new-app, jarkeeper-submission-check, jarkeeper-competitor-research, jarkeeper-custom-product-pages, jarkeeper-in-app-events, jarkeeper-ratings, jarkeeper-name-and-languages and jarkeeper-launch-week.
