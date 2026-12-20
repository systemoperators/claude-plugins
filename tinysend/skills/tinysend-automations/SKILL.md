---
name: tinysend-automations
description: "Explains Tinysend automations: the quality check before a newsletter goes out, triage, one-time code capture and data extraction on mailboxes, an engagement digest, and the domain health monitor; where each is turned on, scheduled and where its results show. Use when the person asks to check a newsletter for broken links and typos before sending, get a newsletter stats digest, sort incoming email with AI, or be told when DKIM breaks."
---

# Tinysend automations

Helpers that run on a list, a mailbox, or the whole project in the background. The person turns on the ones they want.

- Quality check (lists): broken links, typos, grammar and compliance before a newsletter goes out. On for new lists; issues show on the post page and in the preview email.
- Triage (mailboxes): category, priority, tags and a one-line summary for each incoming email.
- One-time codes (mailboxes): finds verification codes in incoming email.
- Extractor (mailboxes): dates, amounts, order numbers and action items from emails.
- Digest (a list or the project): an emailed summary of open rates, subscriber growth and top posts, compared with the last period. Weekly on Monday at 9 by default.
- Domain health (project): checks sender domains daily and emails only when DKIM or verification breaks.

## Turning one on

- A newsletter: open it, then Settings › Automations. A mailbox: the same in the mailbox.
- The digest and domain health: the Automations page in the main navigation.

Each has a configure page. There they rename it, set the schedule (daily, weekdays, weekly or custom, with time and timezone) and add instructions ("we use British English, don't flag it"). Run now tests it, and its run history shows there.

Automations are free on every plan (tinysend-plans).
