---
name: bloodwork-units
description: "Units on blood tests: mg/dL beside mmol/L, ng/mL beside nmol/L, percent beside a count, and why the same test looks different at another lab or in another country. Use when the person asks what a unit on a lab report means, how to compare results in two units, or why a number is much bigger or smaller than before."
---

# Units on a blood test

- A mass unit (mg/dL, ng/mL) weighs a substance and a molar unit (mmol/L, nmol/L) counts its molecules. Labs in the US mostly print the first and many labs elsewhere the second.
- Between the two, the factor is different for every substance, since it depends on the weight of its molecule. A factor for glucose is wrong for cholesterol.
- Some tests come as a percentage and as a count, such as lymphocytes. Those are two different numbers and neither turns into the other without the total.

## Comparing

1. get_biomarker_history answers each value with the unit and the range its own report printed.
2. Same unit: compare. Different units: show both as printed, each against its own range.
3. When they ask for a conversion, do it with that substance's own factor, show the factor, and mark the result as converted. The lab's printed value stays the one to rely on.

A value ten or a thousand times off the others is more often a unit than a change in the blood. When Bloodwork doubted the unit, get_report marks it please_check: ask them to compare it with the PDF.

What a result means for them, and any change to a medicine, a supplement or a diet, is a question for their doctor. Nothing here is a diagnosis.

## Examples

- "My glucose is 5.4, is that the same as 97?"
- "Why is my vitamin D 75 here and 30 there?"
- "What does mmol/L mean?"
