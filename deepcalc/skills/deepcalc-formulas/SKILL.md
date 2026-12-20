---
name: deepcalc-formulas
description: "Explains spreadsheet formula errors (#DIV/0!, #N/A, #NAME?, #NULL!, #NUM!, #REF!, #VALUE!, #SPILL!, #CALC!) and how to fix each, the ideas behind formulas (absolute and relative references, A1 notation, spill ranges, array formulas, circular references, volatile functions, recalculation), Deepcalc's Excel-compatible function reference, and the grid's limits. Use when the person asks why a formula shows an error, how a function works, what $ does in a reference, or how many rows a sheet can hold."
---

# Formula help from Deepcalc's docs

Deepcalc's formulas work as in Excel and Google Sheets. Its docs at deepcalc.com/docs explain them; link the page that answers the question. When the formula is in one of the person's workbooks, read it first with read_range (lens formula), and check_workbook for the mistakes the Check tab finds.

## Error values

- `#DIV/0!`: a formula divides by zero or by an empty cell. deepcalc.com/docs/errors/div-0
- `#N/A`: a value is not available, usually a lookup that found no match. deepcalc.com/docs/errors/na
- `#NAME?`: the formula holds text the engine does not recognise, often a misspelt function. deepcalc.com/docs/errors/name
- `#NULL!`: two ranges were intersected but do not overlap. deepcalc.com/docs/errors/null
- `#NUM!`: a number is invalid or the result cannot be represented. deepcalc.com/docs/errors/num
- `#REF!`: a formula points at a cell that no longer exists. deepcalc.com/docs/errors/ref
- `#VALUE!`: an argument has the wrong type. deepcalc.com/docs/errors/value
- `#SPILL!`: a formula returns several values but cannot write them out. deepcalc.com/docs/errors/spill
- `#CALC!`: the engine cannot produce the array asked for. deepcalc.com/docs/errors/calc

Each page says what the error means, what causes it and how to fix it.

## Concepts

- Absolute and relative references: why a reference changes when a formula is copied, and how $ stops it (`$B3`, `B$3`, `$B$3`). deepcalc.com/docs/concepts/absolute-and-relative-references
- A1 notation: how cells, ranges and worksheets are addressed (`Data!B3`, `'Q3 data'!B3`). deepcalc.com/docs/concepts/a1-notation
- Structural edits: what happens to formulas when rows or columns are inserted, deleted or moved. deepcalc.com/docs/concepts/structural-edits
- Array formulas and spill ranges: formulas that return many results, and the cells they write into. deepcalc.com/docs/concepts/array-formulas, deepcalc.com/docs/concepts/spill-range
- Circular references: a formula that depends on its own result. deepcalc.com/docs/concepts/circular-references
- Volatile functions: NOW, TODAY, RAND, OFFSET and INDIRECT recalculate on every change; INDEX and direct references are the faster choice. deepcalc.com/docs/concepts/volatile-functions
- Recalculation: how a change reaches everything that depends on it. deepcalc.com/docs/concepts/recalculation

## Functions

deepcalc.com/docs/functions lists every Excel-compatible function the engine has, by category, with its signature, arguments and examples, evaluated the same way in the editor and on every published page. One function's page is deepcalc.com/docs/functions/ and its name in lower case (sum, xlookup).

## Limits

A worksheet holds up to 1,048,576 rows and 16,384 columns, as in Excel. deepcalc.com/docs/limits lists these and the caps on each request.
