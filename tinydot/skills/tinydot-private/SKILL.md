---
name: tinydot-private
description: "Explains private tinydot sites: Login Required in site settings, allowing people by email or a whole company domain, visitors signing in with Google, access for 30 days, switching back to public, and that a private site needs tinydot Pro. Use when the person asks how to make a website private, password-protect a site, share docs only with their team or company, or restrict who can read a tinydot site."
---

# A private tinydot site

Sites are public by default. A private site opens only for people the person allows. It needs tinydot Pro (tinydot-pro).

## Setup

1. Site settings on tinydot.com, then Access Control.
2. Set Access Mode to Login Required.
3. Add allowed emails (`alice@example.com`) or whole domains (`@example.com`, anyone with a Google Workspace account there), as many as needed.

Through this connection, change_site_access makes a site public or private and asks first.

## What visitors see

A Sign in with Google page. If their email matches a rule they get in for 30 days; otherwise they see Access denied. It works on tinydot.com addresses and on their own domain.

Setting Access Mode back to Public opens the site to everyone at once, and the rules are kept for later. A private site keeps its pages; it is not the same as a draft or a file that is never published (tinydot-not-published).
