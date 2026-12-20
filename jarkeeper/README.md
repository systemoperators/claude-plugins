# jarkeeper

jarkeeper reads App Store Connect and turns every keyword field, subtitle, screenshot set, language, price and release into a dated change. A week later it answers whether it worked: before, after, a country you did not touch as the comparison, and whether the move beats a normal week for that app.

Connect it here and ask how an app did this week, which countries and sources brought its downloads, or what changed and whether it worked. Ask which reviews wait for a reply, where you rank in App Store search and who ranks above you. Ask about your subscribers, your ads and your site on Google. Every answer is the number jarkeeper shows, with a link to the page.

Allow Read and Draft, and it can also record a change jarkeeper cannot see and follow a competitor. It can leave a review reply, listing words or an experiment on To Do, where each waits for you. It never sends anything to the App Store.

## What the plugin holds

- one MCP server, jarkeeper, at https://mcp.jarkeeper.com/mcp over streamable HTTP. Connecting opens jarkeeper's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - jarkeeper-apps: Answer questions about the person's App Store apps from jarkeeper: downloads, sales, countries, sources, versions, subscriptions, reviews, keywords, competitors, ads, Google search, what changed and whether it worked, and what needs them. Use when the person asks how their apps are doing, what moved and why, whether a change worked, or about their reviews, ranks, competitors or ads.
  - jarkeeper-change-result: Reads whether an App Store change worked with jarkeeper: a release, keywords, a subtitle, screenshots, a price or a new language, the week after against the week before and a country it did not touch, whether it held at two and three weeks, and when to refuse a verdict. Use when the person asks "did my keyword change work", whether a release, new screenshots or a price change helped downloads, or about A/B results for their App Store listing.
  - jarkeeper-keywords: Helps choose App Store keywords, the name and subtitle with jarkeeper: where the app ranks and what moved in search, competitors above it, the 100-character keyword field rules, what counts as evidence for a swap, and new words left on To Do for approval. Use when the person asks for ASO help, to improve App Store keywords, rewrite a subtitle for search, why their app does not rank, or what to drop from a full keyword field.
  - jarkeeper-localization: Helps decide which App Store languages to add, with jarkeeper's numbers by country: storefronts already converting on an English page, keyword fields that one storefront also searches, the listing and the app as two halves, and translated listing words left on To Do. Use when the person asks which languages to localize their app or App Store listing into, whether a translation is worth it, or how App Store localization affects keywords.
  - jarkeeper-onboarding: Starts a person on jarkeeper: what it does (every App Store change as a dated experiment, read a week later against a country it did not touch, from Apple's own numbers), where it lives, then connects it, checks it has their apps, and says what Read Only and Read and Draft allow. Use when the person first connects jarkeeper, asks what it can do, or wants App Store analytics or ASO measured for their apps.
  - jarkeeper-release: Plans an App Store release so its effect can be measured with jarkeeper: one platform at a time, the clock starting when the version goes live, what jarkeeper records by itself, what to log by hand, and when the result is due. Use when the person is about to ship an app update, submit a new version, change their listing, or asks how to measure an App Store release.
  - jarkeeper-weekly-review: Run the person's weekly review of their apps with jarkeeper: what moved this week and why, which changes worked, what reviews and To Do ask of them, and the few things to do next. Use when the person asks for their weekly review, a summary of the week, or how their apps did this week.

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
