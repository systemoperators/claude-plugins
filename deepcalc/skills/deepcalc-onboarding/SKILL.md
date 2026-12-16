---
name: deepcalc-onboarding
description: "Starts a person on Deepcalc: finds the workbooks this connection can open, offers to make or import one when there are none, and says how changes wait on a branch. Use when the person first asks about their spreadsheets in Deepcalc, or no workbook is known yet."
---

# Start using Deepcalc

On first use, call list_workbooks to see the workbooks this connection can open. Use the owner/name it returns (or the id) in every later call; never invent one.

If there are none, offer to make one with create_workbook, or to open an xlsx or csv of theirs with import_workbook. If you can pass the attached file, pass it as file; otherwise ask for a link and pass file_url. Do not make a workbook merely because the list is empty.

Say once how changes land: change_cells never writes into main. It writes on a branch of its own, and the person keeps it or throws it away in Changes at deepcalc.com, or asks you to with merge_branch. Trying numbers with run_what_if writes nothing.

Keeping or deleting a branch and publishing ask first. A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.

Explain only what the next task needs. Follow deepcalc-workbooks for reading, checking, changing and publishing.
