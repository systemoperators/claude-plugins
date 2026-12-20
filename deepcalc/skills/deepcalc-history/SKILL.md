---
name: deepcalc-history
description: "Explains Deepcalc's history, branches and comments: every change kept with history for every cell, branches to try an idea, a way back to any earlier version, the Changes tab, and comments with replies and Resolve that Excel reads too. Use when the person asks to see an older version of a spreadsheet, undo a change, track changes, try an idea without touching the original, review what an assistant changed, or comment on a cell."
---

# History, branches and comments in Deepcalc

## Every change kept

Deepcalc keeps every change: history for every cell, branches to try an idea, and a way back to any earlier version. The Changes tab (in the Inspector on the Mac, the panel on iPhone and iPad, and beside the grid at deepcalc.com) shows what changed.

## Branches

A branch is a copy of a workbook to try an idea on. The main workbook stays as it was until the person keeps the branch. This connection always works this way. change_cells writes on a branch of its own, and list_changes shows what that branch changes and which results move. The person keeps it or throws it away in Changes at deepcalc.com, or asks you to with merge_branch or delete_branch. Both ask first.

To look before changing anything, run_what_if tries numbers on a copy and writes nothing.

## Comments

Comments go on a cell, a range, a column or a row, with replies and Resolve. They stay in the .xlsx, so Excel reads them too. Comments are made in the apps and at deepcalc.com; this connection does not write them.
