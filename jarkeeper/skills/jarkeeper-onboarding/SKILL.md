---
name: jarkeeper-onboarding
description: "Start with jarkeeper: connect it, check it has the person's apps, and say what Read Only and Read and Draft allow. Use when the person first connects jarkeeper or asks what it can do."
---

# Start with jarkeeper

Call list_apps. The first call connects jarkeeper: the person signs in with Apple on jarkeeper's page and chooses Read Only or Read and Draft. Then name their apps, with the App Store account each is in.

When it answers that there are no apps yet, their App Store account is not connected. Tell them to open jarkeeper.com/connect and connect it there with an App Store Connect API key. A key never goes in the chat.

Read Only reads every app's numbers, changes, reviews, keywords and To Do, and changes nothing. Read and Draft also lets you:

- record a change they made outside the App Store (log_change)
- follow or stop following a competitor (follow_app, unfollow_app)
- leave a review reply, listing words or an experiment on To Do, where it waits for them (propose_review_reply, propose_listing_text, propose_experiment)

To switch, they connect jarkeeper again and choose the other. No tool asks first, and nothing here sends anything to the App Store.

Follow jarkeeper-apps for the work itself, and jarkeeper-weekly-review for a weekly review.
