---
name: tinysend-move
description: "Explains moving a newsletter list to Tinysend from Substack, beehiiv, Mailchimp, MailerLite or Buttondown: where each exports its subscribers, which subscribers come in and which stay out, and writing issues from the person's own mail app afterwards. Use when the person asks how to move or migrate from Substack, beehiiv, Mailchimp, MailerLite or Buttondown, export their subscribers, or wants an alternative to one of them."
---

# Move a list to Tinysend

Tinysend sends a newsletter from the person's own address to people who already read it. It does not sell paid subscriptions: if readers pay through Substack, that part stays there.

On sign-up, Tinysend asks where the list is now. It shows who comes in before anything is written, and how many stay out.

## Substack

- In the Substack dashboard, open Subscribers, scroll to All subscribers and click Export; save the CSV.
- Choose the CSV in Tinysend. Readers who turned emails off in Substack stay out.

## beehiiv

- A file: Settings, then Export Data; under Export Subscribers, Export All Subscribers, then Download when it shows.
- Or a key from beehiiv's settings, pasted into Tinysend's import. Tinysend reads the subscribers once and does not keep the key; if it opens more than one publication, Tinysend asks which.
- Only Active subscribers come in; paused, pending, inactive and invalid ones stay out.

## Mailchimp

- Audience (pick the audience if there are several), Export audience, then Export CSV. The ZIP holds one file per kind of contact.
- Choose the subscribed file. Anyone marked unsubscribed, cleaned or unconfirmed stays out.

## MailerLite

- Make a token in MailerLite and paste it when Tinysend asks. Tinysend reads the subscribers once and does not keep it.
- Active subscribers come in; unsubscribed, unconfirmed, bounced and junk ones stay out.

## Buttondown

- A file: Subscribers, then Export at the top right. Or the Buttondown key, pasted into the import and not kept.
- Regular, premium and gifted subscribers come in; unsubscribed, unactivated, undeliverable and complained ones stay out.

## Afterwards

They write each issue in Gmail, Apple Mail or Outlook and send it to the newsletter's address. It becomes a draft they review, and every reader gets their own copy from their address. Billing counts emails sent, never subscribers stored (tinysend-plans).

Through this connection, import_subscribers also brings in an export's text, as tinysend-newsletters says.
