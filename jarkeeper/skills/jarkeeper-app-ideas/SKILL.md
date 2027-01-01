---
name: jarkeeper-app-ideas
description: "App ideas checked against App Store search with Jarkeeper: what people search for, who comes up today, how hard they are to pass, and one idea worth building with what would rule it out. Use when the person asks what app to build, wants a niche or an app idea, or asks whether there is room in the App Store for an idea they have."
---

# Find an app idea or check one

App Store search shows what people already look for and what they get. An idea is worth building when many look and what they get is poor. No App Store Connect key is needed.

## Start from the person

Ask what they know well, which country they sell in first, and whether they want something small. When they already have an idea, start with its words at Look at what people get.

## Find what people look for

1. find_keywords in that country on five or six plain words from what they know.
2. list_app_searches on an app they admire there gives the words it comes up in and which it is weak in.
3. Keep words that name a job ("split bills" is one). Leave brands and words that mean several things.

A popularity marked worldwide is not that country's own, and a low one never means nobody searches there. A missing difficulty means that nobody looked yet. It does not mean easy.

## Look at what people get

search_store for each word kept. Read the top ten:

- Do they do that job, or does the store have nothing better to show?
- How many ratings do the first five have, and how good? Thousands of ratings at 4.7 is a wall. A few hundred at 3.8 is a door.
- Is it one strong app and nine weak ones, or ten strong ones?

Then get_store_listing for the first two or three: when they were last updated, what they cost, which languages they speak. Low ratings alone are not an opening: sometimes nobody wants the thing.

## Ask for more than one word

One word is not an app. An idea needs a main search and at least two more that the same person would type. The same kind of app should come up in each. find_keywords says how many of a word's top ten apps also come up for the first word: many in common means the same people.

## Decide

Give one idea and not a list of words:

- one sentence on who it is for and the job it does
- the searches it would live on: popularity and whose it is, difficulty, who comes first now
- the three to five things the first version does
- what the apps there do badly as their listing and ratings show
- what would rule it out (Apple building it in, rules on health or money, or a rival's update)
- two other ideas in a line each and what was turned down and why

These figures say that people look. They do not say how many would pay. No tool here knows another app's downloads or sales, so never give a number for them. Before they build, suggest the cheapest test: a page, a post where those people are, or a small first version.

## If they go ahead

find_store_apps shows whether the name is taken, and jarkeeper-new-app sets the app up. A competitor can be followed with follow_app once their App Store account is connected.
