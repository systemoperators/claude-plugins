---
name: tinysend-domain
description: "Explains sending a Tinysend newsletter from the person's own domain (DKIM, SPF, DMARC and CNAME records, verify) and deliverability: the 30-day warm-up per mail provider, what happens over a day's limit, consent and spam rules, and dedicated IPs. Use when the person asks to use a custom domain, send from their own address, set up DKIM or SPF, why emails land in spam, about email warm-up or deliverability, or a dedicated IP."
---

# Your own domain and deliverability

By default a list sends from yourlist@tinysend.com and lives at yourlist.tinysend.com. With their own domain it sends from an address like updates@yourname.com, and the archive can live at their own address.

## Set it up

1. The newsletter's Settings, then Sender: enter the domain to send from. For the archive at their own address, the Site tab.
2. Set the sender name and the sender address.
3. Add the records Tinysend shows at their DNS provider. DKIM signs the mail and SPF lets Tinysend send for the domain. DMARC tells receivers what to do with mail that fails, and a CNAME points the archive's address at Tinysend.
4. Press Verify. DNS takes a few minutes to a few hours; Tinysend keeps checking and the status turns to Verified on its own.

Each list has one sender address; for different senders, make separate lists.

## Warm-up

A new sender builds trust with Gmail, Outlook, Yahoo and Apple one at a time. So for 30 days Tinysend raises the daily limit for each of them: 50 emails a day per provider on days 1 and 2, rising to no limit from day 26. It starts when a list is created, and a new sending domain warms up too.

- Send steadily, daily or every few days, rather than in bursts, and start with the most engaged readers.
- A send that would pass a provider's limit for the day stops, and Tinysend emails how many can still go to each provider today. A scheduled post goes out when there is room.

## Spam rules

Only people who opted in: never bought, rented or scraped lists. Every email gets an unsubscribe link; readers who sign up on the page confirm their address first. A commercial newsletter needs a postal address in the footer (Tinysend adds the one set); a personal one does not.

A dedicated IP helps only above about 300,000 emails a month; below that the shared sending pool delivers better. For one, the person writes to hi@tinysend.com.
