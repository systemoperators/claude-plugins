# jarkeeper

jarkeeper reads App Store Connect and turns every keyword field, subtitle, screenshot set, language, price and release into a dated change. A week later it answers whether it worked: before, after, a country you did not touch as the comparison, and whether the move beats a normal week for that app.

Connect it here and ask how an app did this week, which countries and sources brought its downloads, or what changed and whether it worked. Ask which reviews wait for a reply, where you rank in App Store search and who ranks above you. Ask about your subscribers, your ads and your site on Google. Every answer is the number jarkeeper shows, with a link to the page.

Allow Read and Draft, and it can also record a change jarkeeper cannot see and follow a competitor. It can leave a review reply, listing words or an experiment on To Do, where each waits for you. It never sends anything to the App Store.

## What the plugin holds

- one MCP server, jarkeeper, at https://mcp.jarkeeper.com/mcp over streamable HTTP. Connecting opens jarkeeper's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - jarkeeper-apps: The person's App Store apps in jarkeeper: downloads, sales, countries, sources, versions, subscriptions, reviews, keywords, competitors, ads, Google search, what changed and whether it worked, and what needs them. Use when the person asks how their apps are doing, what moved and why, whether a change worked, or about their reviews, ranks, competitors or ads.
  - jarkeeper-aso-audit: An App Store listing audit with jarkeeper: the name, subtitle, keyword field, description, screenshots and ratings checked against the App Store's limits and the app's own ranks, one fix for each, the fixes jarkeeper can draft left on To Do. Use when the person asks to audit or review their App Store listing, for an ASO audit, why their page does not convert, or what to fix first on their product page.
  - jarkeeper-change-result: Whether an App Store change worked, read with jarkeeper: a release, keywords, a subtitle, screenshots, a price or a new language, the week after against the week before and a country it did not touch, whether it held at two and three weeks, and when to refuse a verdict. Use when the person asks "did my keyword change work", whether a release, new screenshots or a price change helped downloads, or about A/B results for their App Store listing.
  - jarkeeper-keywords: App Store keywords, the name and the subtitle with jarkeeper: where the app ranks and what moved in search, competitors above it, the 100-character keyword field rules, what counts as evidence for a swap, and new words left on To Do for approval. Use when the person asks for ASO help, to improve App Store keywords, rewrite a subtitle for search, why their app does not rank, or what to drop from a full keyword field.
  - jarkeeper-localization: Which App Store languages to add, from jarkeeper's numbers by country: storefronts already converting on an English page, keyword fields that one storefront also searches, the listing and the app as two halves, and translated listing words left on To Do. Use when the person asks which languages to localize their app or App Store listing into, whether a translation is worth it, or how App Store localization affects keywords.
  - jarkeeper-new-app: A new app set up in App Store Connect with jarkeeper: one bundle id for the iPhone and Mac app, a name checked against the store before the record is made, the listing fields in order, the forms Apple asks for, and jarkeeper connected before 1.0 so the first release is read. Use when the person is creating a new app, setting up App Store Connect for it, choosing its name, or preparing its first listing.
  - jarkeeper-onboarding: jarkeeper for someone new: every App Store change as a dated experiment, read a week later against a country it did not touch, from Apple's own numbers; where it lives, connecting it, and what Read Only and Read and Draft allow. Use when the person first connects jarkeeper, asks what it can do, or wants App Store analytics or ASO measured for their apps.
  - jarkeeper-pricing: App and subscription prices read with jarkeeper: what past price changes did to downloads and proceeds, by country, subscribers and trials before and after, and how to test a new price so the result can be read. Use when the person asks whether to raise or lower their price, what a price change did, how their subscriptions are doing, or whether a sale worked.
  - jarkeeper-release: An App Store release planned so jarkeeper can measure its effect: one platform at a time, the clock starting when the version goes live, what jarkeeper records by itself, what to log by hand, and when the result is due. Use when the person is about to ship an app update, submit a new version, change their listing, or asks how to measure an App Store release.
  - jarkeeper-review-replies: App Store review replies drafted with jarkeeper: the low and unanswered reviews first, a reply in the reviewer's language that answers what they raised and promises nothing uncertain, left on To Do for approval. Use when the person asks to answer their App Store reviews, reply to 1-star reviews, what people complain about, or which reviews still need a reply.
  - jarkeeper-screenshots: App Store screenshots read with jarkeeper: a new set as a dated change, its result on page views and downloads a week later against a country it did not touch, the order and count that matter, and sets left behind on old devices. Use when the person asks whether new screenshots worked, which screenshots to change, how many to upload, or why their page converts worse after a redesign.
  - jarkeeper-search-ads: Apple Search Ads planned with jarkeeper: which searches to bid on from the app's own ranks, popularity and difficulty, who comes first for each, the spend and installs of running campaigns, and each campaign kept as a dated change so organic reads stay clean. Use when the person asks which keywords to bid on in Apple Ads, whether their ads work, how much they spend, or whether ads hurt their organic numbers.
  - jarkeeper-submission-check: An App Store version checked before App Review with jarkeeper: the build, the listing in every language, screenshots still processing, review notes and a demo account, purchases in the same submission, and the forms Apple refuses a submission without. Use when the person asks whether their version is ready to submit, why App Store Connect will not let them submit, what is missing before review, or how to submit in-app purchases with a version.
  - jarkeeper-weekly-review: A weekly review of the person's apps from jarkeeper: what moved this week and why, which changes worked, what reviews and To Do ask of them, and the few things to do next. Use when the person asks for their weekly review, a summary of the week, or how their apps did this week.

## Install

In Claude, add jarkeeper from the directory. In Claude Code:

```
/plugin install jarkeeper --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.jarkeeper.com/mcp only when you ask for something jarkeeper does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://jarkeeper.com/docs/chatgpt-and-claude
- Privacy policy: https://jarkeeper.com/privacy
- Terms: https://jarkeeper.com/terms
- Support: https://jarkeeper.com/contact

By system operator (System Operator LLC). MIT license.
