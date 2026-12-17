---
name: jarkeeper-weekly-review
description: "Run the person's weekly review of their apps with jarkeeper: what moved this week and why, which changes worked, what reviews and To Do ask of them, and the few things to do next. Use when the person asks for their weekly review, a summary of the week, or how their apps did this week."
---

# Weekly review of my apps

The review reads; it drafts nothing unless the person asks.

1. list_todo: what jarkeeper already found. Keep each item's why and link.
2. get_app_numbers with days 7, compare previous, split_by app, measures first_time_downloads, sales, proceeds, page_views and deletions: the week for every app against the week before.
3. The two or three apps that moved most, up or down, by downloads or sales: get_app_summary for each, for its To Do item, its latest changes and its newest version's uptake.
4. list_changes with days 14: for each change with a change_id, get_change_result. Keep the ones with a verdict; say the rest are still measuring and when they end.
5. list_reviews with days 7, max_stars 2 and unanswered: the reviews waiting for a reply.

Then write the review, short, in this order:

- The week in one line: downloads and sales for all apps against the week before.
- What moved: each app that moved, by how much, and the reason jarkeeper gives (a change, a To Do finding). When no reason is given, say none is known; never guess one.
- What worked and what did not: each change with a verdict, in its own words.
- Waiting on them: the To Do items and the unanswered low reviews, each with its link.
- Next: at most three things to do, each tied to one of the above.

Every number is jarkeeper's, with its change against the week before. Apple's newest one to three days may still be filling in: say so when the last days look low. Offer to draft replies to the low reviews (propose_review_reply), only after the person says yes, and only when the connection allows Read and Draft.
