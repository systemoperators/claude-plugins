# Tinysend

Read how your newsletter issues did, who subscribed and who opened. Turn notes into a draft, change it, and send it when you ask: tinysend asks before every send, every new subscriber and every removal, and a sent email cannot be taken back.

## What the plugin holds

- one MCP server, Tinysend, at https://mcp.tinysend.com/mcp over streamable HTTP. Connecting opens Tinysend's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - tinysend-automations: Explains Tinysend automations: the quality check before a newsletter goes out, triage, one-time code capture and data extraction on mailboxes, an engagement digest, and the domain health monitor; where each is turned on, scheduled and where its results show. Use when the person asks to check a newsletter for broken links and typos before sending, get a newsletter stats digest, sort incoming email with AI, or be told when DKIM breaks.
  - tinysend-domain: Explains sending a Tinysend newsletter from the person's own domain (DKIM, SPF, DMARC and CNAME records, verify) and deliverability: the 30-day warm-up per mail provider, what happens over a day's limit, consent and spam rules, and dedicated IPs. Use when the person asks to use a custom domain, send from their own address, set up DKIM or SPF, why emails land in spam, about email warm-up or deliverability, or a dedicated IP.
  - tinysend-ghost: Explains sending a self-hosted Ghost site's newsletter through Tinysend instead of Mailgun: paste a Staff access token, Tinysend changes Ghost's Mailgun setting, add DKIM and bounce records, send a test; the config-file lines for Docker or Ghost-CLI, the errors and going back. Use when the person asks about Ghost newsletters, Ghost email without Mailgun, a Mailgun alternative for Ghost, or Ghost newsletter delivery.
  - tinysend-groups: Explains a newsletter for a club, church, school class, lodge or family with Tinysend, and moving off a Gmail BCC list: Gmail's sending limits, an address to write to, approval before anything goes out, members' own copies with an unsubscribe link, and keeping updates out of the public archive. Use when the person asks how to email a group or club newsletter, send a newsletter from Gmail, stop using BCC, replace TinyLetter, or keep members' addresses private.
  - tinysend-iphone: Explains the Tinysend iPhone app: write and send a newsletter from the phone, approve, edit or reject a draft that arrived by email or from an agent, opens and clicks, subscribers and replies, adding people from Contacts, widgets, Siri, notifications and plans bought in the app. Use when the person asks about the Tinysend iPhone app, approving a newsletter draft on their phone, or getting a notification when someone subscribes or replies.
  - tinysend-mailboxes: Explains Tinysend mailboxes: receive email at the person's own domain or a tinysend.com address, and route it to a webhook, a web dashboard to read and reply, or an agent. Use when the person asks to receive email at their domain, a support inbox, forward incoming email to a webhook, or let an AI agent read and answer email.
  - tinysend-move: Explains moving a newsletter list to Tinysend from Substack, beehiiv, Mailchimp, MailerLite or Buttondown: where each exports its subscribers, which subscribers come in and which stay out, and writing issues from the person's own mail app afterwards. Use when the person asks how to move or migrate from Substack, beehiiv, Mailchimp, MailerLite or Buttondown, export their subscribers, or wants an alternative to one of them.
  - tinysend-newsletters: Read how tinysend newsletters and issues did, start a newsletter, write and edit drafts, send an issue, and add, import or remove subscribers. Use when the person asks about their newsletters, their issues or their subscribers, or asks to start a newsletter, write, change or send an issue, or bring in a list of subscribers.
  - tinysend-onboarding: Starts a person on Tinysend: what it is (newsletters written in their own mail app and sent from their own address, mailboxes, an iPhone app), where to get it, what to try first, then the newsletters this connection may use and what sending does. Use when the person first connects Tinysend, asks what it can do, wants to start an email newsletter, or has no newsletter yet.
  - tinysend-plans: Explains what Tinysend costs in words: free to start with a fixed number of emails, paid plans (Mini, Light, Plus, Max) that send more each month, billing by emails sent and never by subscribers stored, usage past a plan only when switched on, and what this connection answers when a send is over the plan. Use when the person asks what Tinysend costs, whether it is free, about plans or billing, or why a send was refused.

## Install

In Claude, add Tinysend from the directory. In Claude Code:

```
/plugin install tinysend --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.tinysend.com/mcp only when you ask for something Tinysend does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://tinysend.com
- Privacy policy: https://tinysend.com/privacy
- Terms: https://tinysend.com/terms
- Support: https://tinysend.com/contact

By system operator (System Operator LLC). MIT license.
