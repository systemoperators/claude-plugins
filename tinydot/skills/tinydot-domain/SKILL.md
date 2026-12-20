---
name: tinydot-domain
description: "Explains putting the person's own domain on a tinydot site: enter it in site settings, point it at sites.tinydot.com with a CNAME or ALIAS record (Cloudflare, Namecheap and others), HTTPS issued on its own, troubleshooting, and that a domain needs tinydot Pro. Use when the person asks how to use a custom domain with tinydot, connect a domain, set up DNS, or why their domain is not working."
---

# A custom domain on tinydot

A site can live at their own domain, like yourname.com, instead of username.tinydot.com, with HTTPS issued on its own. It needs tinydot Pro (tinydot-pro).

## Setup

1. In the site's settings on tinydot.com, enter the domain and save. Through this connection, add_domain does this and answers the records to add.
2. Add a record at the registrar pointing at `sites.tinydot.com`: a CNAME for `@` where the provider allows it (Cloudflare), or an ALIAS (Namecheap, DNSimple, Route53 and others). A CNAME for `www` is optional.
3. Wait for the DNS and SSL badges to turn green; they are checked every minute. check_domain says what is still missing.

On Namecheap: Domain List, Manage, Advanced DNS; remove any A record for `@`, then add the ALIAS. A provider with neither CNAME nor ALIAS at the root can move DNS to Cloudflare, which is free, or use `www` only.

## When it does not work

- Pending: DNS can take up to an hour.
- Not pointing to tinydot: the record now points elsewhere, and the page says where. Put the CNAME back.
- A CNAME at the root fails: try ALIAS.
- SSL pending a long time: look for conflicting DNS records.
- "Duplicate custom hostname": write to hi@tinydot.com.

Taking the domain off (remove_domain) asks first; the site stays at its tinydot address.
