# Basic Docs

Find the official form you need and fill it in with Claude, box by box in the agency's own words. Ask about visas, or make an invoice or a résumé.

Try asking:
• Which form do I need to register my address in Berlin?
• Help me fill out a W-9.
• What does Spain's digital nomad visa ask for?

Claude fills the form and gives you a link to check it, sign it and download the PDF on basicdocs.app. It never hands anything in, and nothing you say is kept.

Basic Docs is free and needs no account or app. Ask Claude about a form to start.

## What the plugin holds

- one MCP server, Basic Docs, at https://mcp.basicdocs.app/mcp over streamable HTTP. It needs no account and no sign-in; the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - basicdocs-digital-nomad-visa: A digital nomad visa for a remote worker, from their income: the countries that income reaches, one chosen, its documents and forms, and the order to do them in, all in the government's own words. Use when the person works remotely and wants to live in another country for a while.
  - basicdocs-documents: An invoice, a receipt, an estimate, a timesheet, a résumé or a cover letter from what the person says in the chat: a PDF made on basicdocs.app that they check and download, changed when they ask. Use when the person wants a document of their own made or changed: an invoice, receipt or quote for a client, a résumé, a cover letter.
  - basicdocs-forms: Official forms with Basic Docs (agencies in the United States, Germany and the other places it covers): the form for a task, its boxes in the agency's own help, how to hand it in, and the form filled from the chat as a link on basicdocs.app. Use when the person needs a form, asks what a form asks or where it goes, or wants help filling one.
  - basicdocs-freelancer-us: IRS forms for a freelancer or contractor paid by US clients: the W-9, the W-8BEN, the SS-4 for an employer identification number and the 1040-ES for estimated tax, what each asks, filled, and where each goes. Use when a client asks the person for a W-9 or a W-8BEN, or a freelancer asks which US tax form they need.
  - basicdocs-merge-pdf: Merging PDFs on basicdocs.app/merge-pdf: the files joined in the order the person chooses, in their browser, and never uploaded. Use when the person asks how to merge, combine or join PDFs, put several PDFs into one file, or change the order of PDFs before joining them.
  - basicdocs-moving: The first steps after moving to a country or a city, in order: registering an address, the tax number, health insurance, the residence permit and the rest, each from the agency's own page, with every official form filled. Use when the person is moving to or has just moved to a new country or city, such as Berlin.
  - basicdocs-onboarding: Basic Docs for someone new: what basicdocs.app and its tools do with official forms, visas, documents and the person's own PDFs, what is kept, what never goes through the chat, and the first things to try. Use when the person first connects Basic Docs, asks what it can do, or asks for help with an official form, a visa or a PDF.
  - basicdocs-privacy: What Basic Docs keeps and never sees: forms and PDFs filled in the browser, answers from the chat that travel in the link, a PDF from the chat deleted after 24 hours, identity numbers and signatures never taken from the chat, and how to reach support. Use when the person asks whether Basic Docs is safe or private, whether their PDF is uploaded, what happens to their Social Security number, or who makes it.
  - basicdocs-signing: Signing a PDF on Basic Docs' signing page: the person draws their signature once and it is placed on every line the PDF asks for it. Use when the person wants to sign a PDF: one Basic Docs just filled, or one they have.
  - basicdocs-visa-application: A visa or residence permit application with Basic Docs, start to finish: which one fits, the papers to gather, each official form filled, and how to hand it in, in the government's own words. Use when the person is applying for a visa or permit, or asks how to get one for a country.
  - basicdocs-visas: Visas and government procedures in the countries Basic Docs covers (a residence permit, registering an address, a tax number): who may apply, the documents, the fee and the steps with their forms in the government's own words, and digital nomad visas by the income they ask. Use when the person asks which visa lets them live, work or study in a country, what a visa or permit asks for, or where they could go on a remote income.
  - basicdocs-website: basicdocs.app in the browser, with no assistant and no account: official forms found, filled on their page and downloaded, any PDF form filled or signed, invoice, receipt, estimate, timesheet, résumé and cover letter templates, digital nomad visas compared, and the Moving to Berlin checklist. Use when the person asks to fill a PDF form online, sign a PDF without uploading it, find an invoice or résumé template, or wants to do it themselves on the site.
  - basicdocs-your-pdf: A PDF of the person's own (a lease, an application, a school or club form) filled from what they say in the chat. Use when the person wants a PDF they have filled in: a file they have on their computer or gave in the chat.

## Install

In Claude, add Basic Docs from the directory. In Claude Code:

```
/plugin install basicdocs --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.basicdocs.app/mcp only when you ask for something Basic Docs does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://basicdocs.app
- Privacy policy: https://basicdocs.app/privacy
- Terms: https://basicdocs.app/terms
- Support: mailto:basicdocs@tinysend.com

By system operator (System Operator LLC). MIT license.
