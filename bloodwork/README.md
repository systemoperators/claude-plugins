# Bloodwork

Bloodwork keeps the blood test reports you add, each value with the range and flag your lab printed on that report. With this plugin, Claude can tell you how one of your values changed, what was out of range in your last test, and which tests you have added. It can also look up any marker: what it measures, the ranges named labs publish for it by sex and age, the tests in a panel, and the tests followed for a condition. It only reads. Bloodwork is not a medical device and gives no medical advice.

## What the plugin holds

- one MCP server, Bloodwork, at https://mcp.bloodwork.md/mcp over streamable HTTP. Connecting opens Bloodwork's own sign-in page (OAuth 2.1, Sign in with Apple or an email code); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools and what the Bloodwork app does:
  - bloodwork-add-a-report: Explains how to add a blood test report to Bloodwork (a lab PDF on bloodwork.md or the iPhone, or a paper report scanned with the camera), which labs and languages work, what happens to a value that looked doubtful, and what is free and what needs a credit pack. Use when the person asks how to upload or scan lab results, whether their lab works, whether Bloodwork is free, or what a report costs.
  - bloodwork-apple-health: Explains Bloodwork with Apple Health on the iPhone: read only, chosen per kind (off, on this iPhone, or also in the account), date of birth and sex, and weight, resting heart rate, VO2 max, sleep and steps drawn next to a blood marker; nothing written back. Use when the person asks whether Bloodwork works with Apple Health, how to see lab results beside Health data, or what Bloodwork reads from Health.
  - bloodwork-biological-age: Explains biological age in Bloodwork: Levine PhenoAge, worked out from nine blood markers and the person's age, shown as a line across their draws once a report holds the full panel. Use when the person asks how to calculate their biological age or PhenoAge from a blood test, which markers it needs, or why Bloodwork shows no biological age for a report.
  - bloodwork-onboarding: Starts a person on Bloodwork: what the iPhone app and bloodwork.md do with a lab report (every value against its reference range, trends, biological age, Apple Health), where to get them, what this connection can read, and the first things to ask. Use when the person first asks about Bloodwork, wants an app to read or track their blood test results, or asks where to get it.
  - bloodwork-own-results: Read the person's own blood test results in Bloodwork: their reports, one marker over time, and what the lab flagged high or low. Use when the person asks about their own blood tests: what was out of range, how one of their values changed, or which reports they have added.
  - bloodwork-privacy: Explains what Bloodwork keeps and who sees it: reports and values kept in the EU, the PDF read by Anthropic and deleted after, test names matched without the person's name, no ads, no trackers, nothing sold, no model trained on it, and how to download or delete everything. Use when the person asks whether Bloodwork is private or safe for their health data, who reads their lab report, where it is stored, or how to delete their data.
  - bloodwork-reference-ranges: Explains reference ranges in Bloodwork: the range a lab printed beside a value, the ranges named labs publish (Mayo, ARUP, LabCorp, ABIM), why two labs give different ranges and flags for the same test, and why Bloodwork never averages them or calls a result normal. Use when the person asks why their lab's range differs from another lab's, what a reference range is, why a result is flagged at one lab and not another, or what normal is for a test.
  - bloodwork-reference: Look up blood tests in the Bloodwork reference: what a marker measures, its published reference ranges, the tests in a panel and the tests followed for a condition. Use when the person asks what a blood test or marker measures, its usual ranges or LOINC code, which tests a lab panel holds, or which tests are followed for a condition.

## Install

In Claude, add Bloodwork from the directory. In Claude Code:

```
/plugin install bloodwork --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.bloodwork.md/mcp only when you ask for something Bloodwork does, and the call carries only what that tool needs. It reads only the signed-in person's own reports. Data handling is in the privacy policy below.

## Links

- Documentation: https://bloodwork.md/agents
- Privacy policy: https://bloodwork.md/privacy
- Terms: https://bloodwork.md/terms
- Support: https://bloodwork.md/contact
