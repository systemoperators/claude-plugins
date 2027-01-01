---
name: jarkeeper-weekly-review
description: "A weekly review of the person's apps from Jarkeeper: downloads and sales against the week before, which apps moved and where, what moved in App Store search, the low reviews with no reply, and the few things to do next. Use when the person asks for their weekly review, a summary of the week, or how their apps did this week."
---

# Weekly review of my apps

The review reads; it changes nothing.

1. get_app_numbers with days 7, compare previous, split_by app, measures first_time_downloads, sales, proceeds, page_views and deletions gives the week for every app against the week before.
2. Take the two or three apps whose downloads or sales moved most in either direction. For each, get_app_numbers with split_by source and then country says where the move came from. get_app_summary says how fast its newest version is taken.
3. list_keywords with days 7 and most_moved gives the searches that moved most in either direction.
4. list_reviews with days 7, max_stars 2 and unanswered gives the reviews waiting for a reply.

Then write a short review in this order:

- The week in one line: downloads and sales for all apps against the week before.
- What moved: each app that moved, by how much, and the source or country it came from. When the numbers do not say why, say that no reason is known. Never guess one.
- In search: the ranks that rose or fell most.
- Waiting on them: the low reviews with no reply and the link to them.
- Next: at most three things to do. Tie each to one of the above.

Every number is Jarkeeper's and comes with its change against the week before. The week ends on the newest day Apple has reported in full. Offer to write replies to the low reviews. Each review's link opens it in Jarkeeper, where the person pastes the reply and presses Send Reply.
