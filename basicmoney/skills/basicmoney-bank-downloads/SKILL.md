---
name: basicmoney-bank-downloads
description: "Explains how to download statement PDFs from a bank, card issuer or broker, step by step from the bank's own help pages: on its website and in its app, how far back statements go and how to get older ones. Use when the person asks how to download bank statements, get statements from Chase, Bank of America, Wells Fargo or another bank, find old statements, or export statements from a broker."
---

# Download statements from a bank

Basic Money keeps each bank's own steps for downloading statements, read from the bank's help pages. A guide gives the steps on the website and in the app where the bank gives both, in the bank's own menu words. It also says how far back statements go, the formats and how to ask for older ones, and carries the date it was read.

- Call get_statement_guide with the bank's name. Give the steps as the bank's words as of that date, since menus change, and link the bank's own help page it gives.
- If there is no guide for that bank, say so. Any bank's PDF statement still converts the same way.
- Each guide is also a page on basicmoney.app, How to download your statements, with a drop to convert what was downloaded.

Once the PDFs are downloaded, convert_bank_statement reads them (basicmoney-statements). A PDF the bank's website gives, with its text, reads best; a photo or a scan does not read yet.
