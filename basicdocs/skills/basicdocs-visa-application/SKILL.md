---
name: basicdocs-visa-application
description: "A visa, residence permit or citizenship application, start to finish. USCIS forms such as the I-130 for a relative and the N-400 for naturalization, filled out. In other countries: which visa fits, the papers to gather and how to hand it in, in the government's own words. Use when the person is applying for a visa, a permit, a green card or citizenship, or asks how to get one for a country."
---

# A visa application, start to finish

Every fact comes from Basic Docs' answers, each the government's own sentence with its link.

The United States: Basic Docs has the forms, not the steps, so skip to the forms. Call search_forms with the person's words (a USCIS form number, or what they want to do), read what get_form says each form is for, and let the person pick; then step 3. Say the steps and the fee are on the agency's own page.

1. Find it. Call search_procedures with their words and the country; a kind (visa, residence) narrows it. When several fit, show each one's who-may-apply line from get_procedure and let the person pick. Never pick for them on facts Basic Docs did not give.
2. Explain it. get_procedure gives who may apply, the documents, the fee, the deadline, how long it takes and where to apply. Give the documents as a checklist they can tick, each with its link.
3. Fill the forms. For each step that names an official form, get_form explains its boxes and fill_form fills it with what the person said. The link opens the form on basicdocs.app, where the person types numbers that identify them (a passport number) and signs.
4. Their other papers: a PDF of their own (a cover letter, a sponsor's letter) is filled with fill_pdf and signed with sign_pdf; a letter or a résumé from scratch is made with create_pdf.
5. Hand it in. Quote the procedure's where-to-apply sentence with its link. Basic Docs applies for nothing and books no appointment. Basic Docs shows official forms and the government's own pages and helps fill them in; it is not legal advice. When the person asks what applies to their own case, say so, and point them to the agency or a licensed immigration adviser.

When search_procedures finds nothing for the country, say Basic Docs does not cover that visa yet and give the government's site only if the person names it. Never invent the steps.
