---
name: basicdocs-forms
description: "Government forms filled out from the chat: the W-9, the I-9, USCIS forms (I-130, N-400), the U.S. passport application (DS-11), and forms of Germany and other countries. Finds the form for a task, gives its boxes in the agency's own help and how to hand it in, and answers the filled form as a link on basicdocs.app. Use when the person needs an official form, asks what a form asks or where it goes, or wants help filling one."
---

# Official forms with Basic Docs

Use Basic Docs for an official form. General questions and writing do not need Basic Docs.

## Find the form

search_forms takes the person's words, a form number ("W-9") or its name ("Anmeldung"). Give a place when the person named one. Each result has the form's id and its page on basicdocs.app.

## Explain it

get_form gives the form's boxes in its own words with the agency's help quoted from its instructions, and how to hand it in, quoted from the agency with its link. Say these are the agency's words; never add a fee, a deadline or an address the answer does not give.

## Fill it

Ask the person for what the boxes need, then call fill_form with the box ids from get_form. It answers a link to the form on basicdocs.app with those boxes filled. The person checks them there, types the numbers that identify them, signs and downloads the PDF. Never ask for a social security number, a passport number or a signature in the chat: those boxes are refused and filled on the page. Give the boxes it lists as not filled back to the person.

The answers travel in the link and Basic Docs keeps none of them; it sends nothing to an agency. Basic Docs shows official forms and the government's own pages and helps fill them in; it is not legal advice. When the person asks what applies to their own case, say so, and point them to the agency or a licensed immigration adviser.

## Available tools

| Read tool | Returns |
|---|---|
| search_forms | official forms from government agencies in the United States, Germany and the other places Basic Docs covers, best match first, each with its id, number, title, agency, place and page link |
| get_form | one official form: what it is for, its edition, how to hand it in in the agency's own words with their links, and every box a person fills with its words from the form, its choices and the agency's help quoted from the instructions with the page |
| fill_form | a link to the form's page on basicdocs.app with the values filled in, which boxes got a value and which are left for the person, and why any value could not go in |
| search_procedures | visas and other government procedures (residence permits, registering an address, ID documents, tax, benefits), each with its id, kind, country, page link and, for a visa, the income it asks, how long it lasts and its fee in plain words |
| get_procedure | one visa or procedure in the government's own words, each sentence with its link: who may apply, the steps in order with the official forms each takes, the documents, the fee, the deadline, how long it takes, where to apply, how long a visa lasts and the income it asks, and the day it was checked |
| compare_visas | every digital nomad visa Basic Docs has, one row a country: the income it asks, how long it lasts and its fee in plain words resting on the government's sentence, the income in US dollars a month where the government states it so, and, given the person's income, whether it reaches that |
| list_templates | the templates Basic Docs makes a PDF from (invoices, receipts, estimates, timesheets, résumés, cover letters), each with its id, name, what it is, its page and every field it takes: a field's key, its words, whether it is text, a number, a choice with its options or a list of rows with their columns |
| create_pdf | a link to the template's page on basicdocs.app with the entries in place, where the PDF is made in the person's browser to check and download; which fields got a value, which are left, and why any entry could not go in |
| update_pdf | a new link to the same template with the earlier entries and these changes in place, which fields changed, and why any change could not go in |
| fill_pdf | what the PDF is (its own boxes, or a flat PDF whose boxes were found by their lines), the form it is when Basic Docs knows it, every box to fill with its id, its words, its type and its choices; once values are given, a link to the filled PDF (kept 24 hours, then deleted), which boxes were filled, which are left, the boxes the person types or signs themselves, and why any value could not go in |
| get_upload_link | a link to basicdocs.app's fill-pdf page, with the values in place, where the person drops their PDF; it is read and filled on their device, never sent to Basic Docs |
| sign_pdf | a link to basicdocs.app's signing page with the PDF open, where the person draws their signature once and it is placed on every line the PDF asks for it; how many places the PDF asks for a signature; the signed PDF is made and downloaded in the person's browser, and the signature is never sent to Basic Docs |
