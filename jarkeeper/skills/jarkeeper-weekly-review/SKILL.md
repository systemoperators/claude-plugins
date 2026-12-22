---
name: jarkeeper-weekly-review
description: "A weekly review of the person's apps from Jarkeeper: downloads and sales against the week before, which apps moved and where, what moved in App Store search, the low reviews with no reply, and the few things to do next. Use when the person asks for their weekly review, a summary of the week, or how their apps did this week."
---

# Weekly review of my apps

The review reads; it changes nothing.

1. get_app_numbers with days 7, compare previous, split_by app, measures first_time_downloads, sales, proceeds, page_views and deletions: the week for every app against the week before.
2. The two or three apps that moved most, up or down, by downloads or sales: get_app_numbers for each, split_by source and then country, to say where the move came from. get_app_summary says how fast its newest version is taken.
3. list_keywords with days 7: the searches that moved most, either way.
4. list_reviews with days 7, max_stars 2 and unanswered: the reviews waiting for a reply.

Then write the review, short, in this order:

- The week in one line: downloads and sales for all apps against the week before.
- What moved: each app that moved, by how much, and the source or country it came from. When the numbers do not say why, say none is known; never guess one.
- In search: the ranks that rose or fell most.
- Waiting on them: the low reviews with no reply, with the link.
- Next: at most three things to do, each tied to one of the above.

Every number is Jarkeeper's, with its change against the week before. Apple's newest one to three days may still be filling in: say so when the last days look low. Offer to write replies to the low reviews; the person posts them in App Store Connect.
