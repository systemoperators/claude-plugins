# Jarkeeper

Ask Claude how your App Store apps are doing. It reads their downloads, sales, subscriptions and reviews and where each app ranks in App Store search. The numbers are Apple's own.

Try asking:
• How did my apps do this week?
• Which reviews are waiting for a reply?
• Where does my app rank for "markdown editor" in Germany?

With Read and Track, Claude can also track a keyword or follow a competitor. It never sends anything to the App Store.

One app is free, and jarkeeper.com/pricing says what all of them cost.

Connect Jarkeeper in Claude and sign in with Apple or Google. Then add your App Store Connect key under Add an App Store Account at jarkeeper.com. Until then it can check any public listing.

## What the plugin holds

- one MCP server, Jarkeeper, at https://mcp.jarkeeper.com/mcp over streamable HTTP. Connecting opens Jarkeeper's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - jarkeeper-app-ideas: App ideas checked against App Store search with Jarkeeper: what people search for, who comes up today, how hard they are to pass, and one idea worth building with what would rule it out. Use when the person asks what app to build, wants a niche or an app idea, or asks whether there is room in the App Store for an idea they have.
  - jarkeeper-apps: The person's App Store apps in Jarkeeper: downloads, sales, countries, sources, versions, subscriptions, reviews, keywords and competitors. Use when the person asks how their apps are doing, what moved, or about their reviews, ranks or competitors.
  - jarkeeper-aso-audit: An App Store listing audit with Jarkeeper: the name, subtitle, keyword field, description, screenshots and ratings checked against the App Store's limits and the app's own ranks. It gives one fix for each. Use when the person asks to audit or review their App Store listing, for an ASO audit, why their page does not convert, or what to fix first on their product page.
  - jarkeeper-competitor-research: App Store competitor research with Jarkeeper: who ranks above the app, which searches a rival ranks in and the app does not, and what a followed rival changes. Use when the person asks who their competitors are, how they compare to one, which keywords a rival gets that they do not, or where a rival is weak.
  - jarkeeper-custom-product-pages: App Store custom product pages with Jarkeeper: a page per kind of searcher with its own screenshots, promotional text and keywords, how many to make, which keywords each takes, and how to read whether one is seen. Use when the person asks about custom product pages, a page per audience or ad group, or showing different screenshots to different searches.
  - jarkeeper-in-app-events: App Store in-app events with Jarkeeper: a card on the product page and in search while an event runs, its limits, what to run and when, and how to read its lift. Use when the person asks about in-app events, a holiday or seasonal event, a challenge, a Major Update card, or whether an event brought anyone.
  - jarkeeper-keywords: App Store keywords, the name and the subtitle with Jarkeeper: where the app ranks and what moved in search, competitors above it, the 100-character keyword field rules, and what counts as evidence for a swap. Use when the person asks for ASO help, to improve App Store keywords, rewrite a subtitle for search, why their app does not rank, or what to drop from a full keyword field.
  - jarkeeper-launch-week: Launch week with Jarkeeper for a version or a new app: where it stands in review, what to check before it is sent, the first 48 hours, what to do outside the store, and the read a week later. Use when the person is about to release, just released, asks how a launch is going, or whether a version is out of review.
  - jarkeeper-localization: Which App Store languages to add by Jarkeeper's numbers for each country: storefronts already converting on an English page, keyword fields that one storefront also searches, and the listing and the app as two halves. Use when the person asks which languages to localize their app or App Store listing into, whether a translation is worth it, or how App Store localization affects keywords.
  - jarkeeper-name-and-languages: The App Store name, subtitle and languages with Jarkeeper: the name carries the most weight in search, then the subtitle, the 30 characters of each, what each language adds in the stores that search two, and how a name change is read. Use when the person asks what to name their app, whether to change its name or subtitle, which languages to add, or why a word in another language is wasted.
  - jarkeeper-new-app: A new app set up in App Store Connect with Jarkeeper: one bundle id for the iPhone and Mac app, a name checked against the store before the record is made, the listing fields in order, the forms Apple asks for, and Jarkeeper connected before 1.0 so the first release is read. Use when the person is creating a new app, setting up App Store Connect for it, choosing its name, or preparing its first listing.
  - jarkeeper-onboarding: Jarkeeper for someone new. It puts every app's App Store numbers on one page and says where each app ranks in App Store search and who ranks above it. Covers where it lives, how to connect it and what Read Only and Read and Track allow. Use when the person first connects Jarkeeper, asks what it can do, or wants App Store analytics or ASO for their apps.
  - jarkeeper-pricing: App and subscription prices with Jarkeeper: downloads and proceeds by country before and after a price change, subscribers and trials, and how to test a new price so the result can be read. Use when the person asks whether to raise or lower their price, what a price change did, how their subscriptions are doing, or whether a sale worked.
  - jarkeeper-ratings: App Store ratings with Jarkeeper: when to ask for a rating, the system prompt and its limit of three a year, resetting the summary with a version, and replying to reviews. Use when the person asks how to get more ratings, why their rating dropped, when to show the review prompt, or whether to reset their rating.
  - jarkeeper-review-replies: App Store review replies with Jarkeeper: the low and unanswered reviews first, what several people complain about, and a reply in each reviewer's language that promises nothing uncertain. Use when the person asks to answer their App Store reviews, reply to a 1-star review, what people complain about, or which reviews still need a reply.
  - jarkeeper-screenshots: App Store screenshots with Jarkeeper: page views and downloads before and after a new set, the order and count that matter, and sets left behind on old devices. Use when the person asks whether new screenshots worked, which screenshots to change, how many to upload, or why their page converts worse after a redesign.
  - jarkeeper-submission-check: An App Store version checked before App Review with Jarkeeper: the build, the listing in every language, screenshots still processing, review notes and a demo account, purchases in the same submission, and the forms Apple refuses a submission without. Use when the person asks whether their version is ready to submit, why App Store Connect will not let them submit, what is missing before review, or how to submit in-app purchases with a version.
  - jarkeeper-weekly-review: A weekly review of the person's apps from Jarkeeper: downloads and sales against the week before, which apps moved and where, what moved in App Store search, the low reviews with no reply, and the few things to do next. Use when the person asks for their weekly review, a summary of the week, or how their apps did this week.

## Install

In Claude, add Jarkeeper from the directory. In Claude Code:

```
/plugin install jarkeeper --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.jarkeeper.com/mcp only when you ask for something Jarkeeper does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://jarkeeper.com/docs/tools
- Privacy policy: https://jarkeeper.com/privacy
- Terms: https://jarkeeper.com/terms
- Support: https://jarkeeper.com/contact

By system operator (System Operator LLC). MIT license.
