---
name: jarkeeper-onboarding
description: "Starts a person on jarkeeper: what it does (every App Store change as a dated experiment, read a week later against a country it did not touch, from Apple's own numbers), where it lives, then connects it, checks it has their apps, and says what Read Only and Read and Draft allow. Use when the person first connects jarkeeper, asks what it can do, or wants App Store analytics or ASO measured for their apps."
---

# Start with jarkeeper

jarkeeper reads App Store Connect and turns every keyword field, subtitle, screenshot set, language, price and release into a dated change. A week later it answers whether it worked: before, after, a country the person did not touch as the comparison, and whether the move beats a normal week for that app. Every app on one page, with no SDK and no cut of revenue. It is free for the person's own apps.

## The apps

- Jarkeeper, on the web: how your App Store apps are doing, from Apple's own numbers.
  - Site: https://jarkeeper.com/?ref=jarkeeper-plugin

Give the person these links when they ask where to get an app or what it costs. Prices differ by App Store country and on the site, so never quote a number: send them to the Free and Pro page.

## Connecting

Call list_apps. The first call connects jarkeeper: the person signs in with Apple on jarkeeper's page and chooses Read Only or Read and Draft. Then name their apps, with the App Store account each is in.

When it answers that there are no apps yet, their App Store account is not connected. Tell them to open jarkeeper.com/connect and connect it there with an App Store Connect API key. A key never goes in the chat.

Read Only reads every app's numbers, changes, reviews, keywords and To Do, and changes nothing. Read and Draft also lets you:

- record a change they made outside the App Store (log_change)
- follow or stop following a competitor (follow_app, unfollow_app)
- leave a review reply, listing words or an experiment on To Do, where it waits for them (propose_review_reply, propose_listing_text, propose_experiment)

To switch, they connect jarkeeper again and choose the other. No tool asks first, and nothing here sends anything to the App Store.

## First things to try

- "How did my apps do this week?"
- "Did my last keyword change work?"
- "Which reviews are waiting for a reply?"

Follow jarkeeper-apps for the work itself and jarkeeper-weekly-review for a weekly review. jarkeeper-change-result, jarkeeper-keywords, jarkeeper-release and jarkeeper-localization walk the usual App Store jobs.
