---
name: deepcalc-compare-spreadsheets
description: "Spreadsheet compare: the difference between two versions of an Excel or CSV file, cell by cell, with rows added, rows removed, changed numbers and changed formulas, with no account. Use when the person has two spreadsheets and asks what changed, for a diff, which version is newer or right, or to reconcile two lists."
---

# Compare two spreadsheets

The script is `scripts/compare_spreadsheets.py` in this skill's folder. It needs Python 3 and nothing else, reads the file where it is, and sends nothing anywhere, so it needs no Deepcalc account.

```sh
python3 scripts/compare_spreadsheets.py OLD.xlsx NEW.xlsx
python3 scripts/compare_spreadsheets.py OLD.csv NEW.csv --key "Order ID"
python3 scripts/compare_spreadsheets.py OLD.xlsx NEW.xlsx --json
```

- Rows are matched by what they hold, so a row put in at the top is one added row, not a change in every row below.
- `--key` matches rows by one column's value whatever their order: use it for lists with an id, an email or an order number, and to reconcile two exports.
- A formula that only moved with its row is not a change.

## Answer with it

1. If it is not plain which file is the older one, ask, or say which you took as the older.
2. Run it, then say what changed in the person's terms: what moved in the results first (a total, a price), then the inputs behind it, then rows added and removed. Name the cells.
3. Point out a formula that became a typed number: it no longer follows its inputs.
4. When there are many changes, group them ("all 40 prices went up 5%") and offer the full list as a file.

In a Deepcalc workbook every version is already kept: list_changes shows what a branch changes, and deepcalc-history says how to see an earlier one.
