---
name: jarkeeper-new-app
description: "A new app set up in App Store Connect with Jarkeeper: one bundle id for the iPhone and Mac app, a name checked against the store before the record is made, the listing fields in order, the forms Apple asks for, and Jarkeeper connected before 1.0 so the first release is read. Use when the person is creating a new app, setting up App Store Connect for it, choosing its name, or preparing its first listing."
---

# Set up a new app

Some choices here cannot be undone, so they come first.

## Before the record

- Use one bundle id and one record for the iPhone and the Mac app, so that a purchase on one counts on the other. Extensions take it as a prefix.
- The name: find_store_apps with the words shows apps already called that, and search_store shows who comes first for the word it should be found by. A name another app holds is refused when the record is made.
- A record that has been through review stays in the account: it can be renamed or taken off sale and cannot be deleted. So the names are checked before it is made.

## The listing in order

1. Name (30 characters) and subtitle (30): they carry the most weight in search.
2. Keyword field (100 characters): single words that are not in the name or subtitle yet (jarkeeper-keywords).
3. Category, price and availability.
4. Description, promotional text, screenshots for the main device in every language, support and privacy policy links.
5. App Privacy answers, the age rating questions and the content rights question. Apple refuses the submission while one is missing.

## Before 1.0 ships

Connect Jarkeeper at jarkeeper.com/connect with an App Store Connect API key, so its numbers and its ranks are kept from day one. Then jarkeeper-submission-check before sending it to review, and jarkeeper-launch-week for the release itself.
