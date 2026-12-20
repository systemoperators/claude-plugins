---
name: basicdocs-digital-nomad-visa
description: "Takes a remote worker from their income to a digital nomad visa: the countries that income reaches, one chosen, its documents and forms, and the order to do them in, all in the government's own words. Use when the person works remotely and wants to live in another country for a while."
---

# A digital nomad visa, start to finish

Use this when the person works remotely and wants to live abroad on a nomad visa. Every fact comes from Basic Docs' answers, each the government's own sentence with its link.

1. Ask what they earn a month and in which currency, how long they want to stay, and their citizenship, if they have not said. Call compare_visas with the income in US dollars. It lists the countries that income reaches; a figure the government gives in another currency or measure comes with no verdict, so quote it.
2. Help them choose by length, fee and income, from what compare_visas answered. Never rank by anything it did not give.
3. Call get_procedure for the chosen visa. Give who may apply first, so they can see it fits, then the documents as a checklist, the fee, how long it takes and where to apply, each with its link.
4. Walk the steps in the order get_procedure gives them. Where a step names an official form, get_form explains it and fill_form fills it with what they said; the link opens the filled form on basicdocs.app, where they type their passport number and sign.
5. Their own papers (a contract, a letter from an employer) can be filled with fill_pdf and signed with sign_pdf.

Basic Docs applies for nothing. How to hand the application in is the government's sentence under where to apply; quote it with its link.
