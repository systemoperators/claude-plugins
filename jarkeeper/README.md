# jarkeeper

jarkeeper reads App Store Connect and turns every keyword field, subtitle, screenshot set, language, price and release into a dated change. A week later it answers whether it worked: before, after, a country you did not touch as the comparison, and whether the move beats a normal week for that app.

Connect it here and ask how an app did this week, which countries and sources brought its downloads, or what changed and whether it worked. Ask which reviews wait for a reply, where you rank in App Store search and who ranks above you. Ask about your subscribers, your ads and your site on Google. Every answer is the number jarkeeper shows, with a link to the page.

Allow Read and Draft, and it can also record a change jarkeeper cannot see and follow a competitor. It can leave a review reply, listing words or an experiment on To Do, where each waits for you. It never sends anything to the App Store.

## What the plugin holds

- one MCP server, jarkeeper, at https://mcp.jarkeeper.com/mcp over streamable HTTP. Connecting opens jarkeeper's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - jarkeeper-apps: Answer questions about the person's App Store apps from jarkeeper: downloads, sales, countries, sources, versions, subscriptions, reviews, keywords, competitors, ads, Google search, what changed and whether it worked, and what needs them. Use when the person asks how their apps are doing, what moved and why, whether a change worked, or about their reviews, ranks, competitors or ads.
  - jarkeeper-onboarding: Start with jarkeeper: connect it, check it has the person's apps, and say what Read Only and Read and Draft allow. Use when the person first connects jarkeeper or asks what it can do.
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
