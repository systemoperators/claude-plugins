---
name: tinysend-ghost
description: "Explains sending a self-hosted Ghost site's newsletter through Tinysend instead of Mailgun: paste a Staff access token, Tinysend changes Ghost's Mailgun setting, add DKIM and bounce records, send a test; the config-file lines for Docker or Ghost-CLI, the errors and going back. Use when the person asks about Ghost newsletters, Ghost email without Mailgun, a Mailgun alternative for Ghost, or Ghost newsletter delivery."
---

# Ghost's newsletter through Tinysend

Ghost sends newsletters only through Mailgun, but the address it sends to is a setting. Members, the editor and stats stay in Ghost.

## Needs

A Ghost site they run themselves, Ghost 6 or later (Ghost(Pro) sends its own email), owner or administrator rights, a Tinysend account, and access to the domain's DNS.

## Steps

1. In Ghost: Settings, Staff, their name; copy the Staff access token at the bottom of the profile.
2. In Tinysend: New Newsletter, then Send From Ghost. Type the blog's address and paste the token. Tinysend points Ghost's Mailgun setting at Tinysend with their domain and a Tinysend key, and does not keep the token. It sets the newsletter's sender email to an address at their domain if it was empty or elsewhere.
3. Add the records Tinysend shows: DKIM, and pm-bounces so Ghost hears of bounced emails.
4. In Ghost, Preview a post and Send a test email. Tinysend's page for the newsletter turns green when it arrives; from then on Ghost's Publish and email goes through Tinysend.

Ghost's Mailgun form then shows their domain and an empty region menu; that is expected.

## Config file lines

Mailgun lines in Ghost's config file win over its settings. Tinysend sees them when connecting and shows the lines to put there instead: three `bulkEmail__mailgun__` lines in the `.env` beside `compose.yml` for Docker (then `docker compose up -d`), or a `bulkEmail` block in `config.production.json` for Ghost-CLI (then `ghost restart`).

## When an email fails

Tinysend's page for the newsletter says why, and Ghost's error log has the same words:

- "Tinysend cannot send as …": the sender email is not at the verified domain; change it in Ghost.
- "Domain not found": the domain Ghost sends for is not the one verified; connect again with the token.
- "Forbidden": the key is wrong or was revoked; connect again.

## Good to know

- Deliveries, opens, bounces and complaints show in Ghost as with Mailgun, and in Tinysend. Sign-in links and receipts keep Ghost's own mail settings.
- Going back: in Ghost, Settings, Newsletters, Mailgun, Edit, pick US or EU and paste the Mailgun key.
- Ghost's emails count like any other; the free plan covers a first test and a list needs a paid plan (tinysend-plans).
