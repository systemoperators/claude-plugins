---
name: deepcalc-onboarding
description: "Starts a person on Deepcalc: what the Mac, iPhone and iPad app and deepcalc.com do and where to get them, then the workbooks this connection can open, making or importing one when there are none, and how changes wait on a branch. Use when the person first asks about Deepcalc, a spreadsheet app for Excel and csv files, or their spreadsheets, or when no workbook is known yet."
---

# Start using Deepcalc

Deepcalc is a spreadsheet for the Mac, iPhone and iPad, and on the web at deepcalc.com. It opens Excel (.xlsx) and csv files as they are, outlines their tables, checks their formulas and keeps every change. The apps work with no account: files stay on the device. Signed in, the spreadsheets moved to Deepcalc stay the same on the Mac, iPhone, iPad and deepcalc.com, and this connection can open them.

## The apps

- Deepcalc, on Mac and iPhone: spreadsheet, budget planner and finance model.
  - Mac: the Mac App Store, https://apps.apple.com/app/id6822376022?platform=mac&pt=128232389&ct=deepcalc-plugin
  - iPhone: the App Store, https://apps.apple.com/app/id6822376022?pt=128232389&ct=deepcalc-plugin
  - Site: https://deepcalc.com/?ref=deepcalc-plugin
  - Free and Pro: https://deepcalc.com/pricing

Give the person these links when they ask where to get an app or what it costs. Prices differ by App Store country and on the site, so never quote a number: send them to the Free and Pro page.

## What this connection sees

This connection opens the workbooks in the person's Deepcalc account, and the public datasets with no sign-in. A file that is only on their Mac or iPhone is not here until they move it to Deepcalc in the app (deepcalc-apps says how), or attach it here to import.

On first use, call list_workbooks to see the workbooks this connection can open. Use the owner/name it returns (or the id) in every later call; never invent one.

If there are none, offer to make one with create_workbook, or to open an xlsx or csv of theirs with import_workbook. If you can pass the attached file, pass it as file; otherwise ask for a link and pass file_url. Do not make a workbook merely because the list is empty.

Say once how changes land: change_cells never writes into main. It writes on a branch of its own, and the person keeps it or throws it away in Changes at deepcalc.com, or asks you to with merge_branch. Trying numbers with run_what_if writes nothing.

Keeping or deleting a branch and publishing ask first. A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.

## First things to try

- "Check my budget spreadsheet for mistakes" runs the same checks as the Check tab.
- "Open this xlsx and tell me what it assumes" imports it as a private workbook and reads it.
- "What is the GDP of Poland?" answers from the public datasets, with no sign-in.

Explain only what the next task needs. Follow deepcalc-workbooks for reading, checking, changing and publishing, and deepcalc-public-data for the datasets; deepcalc-apps, deepcalc-history, deepcalc-formulas and deepcalc-pricing answer questions about the apps.
