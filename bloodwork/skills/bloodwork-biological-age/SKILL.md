---
name: bloodwork-biological-age
description: "Biological age in Bloodwork: Levine PhenoAge, worked out from nine blood markers and the person's age, shown as a line across their draws once a report holds the full panel. Use when the person asks how to calculate their biological age or PhenoAge from a blood test, which markers it needs, or why Bloodwork shows no biological age for a report."
---

# Biological age in Bloodwork

Bloodwork shows a biological age, Levine PhenoAge (Levine and others, 2018), from a full panel, as a line across the person's draws.

## What it needs

Nine blood markers and their age (date of birth in About You, or from Apple Health):

- albumin, creatinine, glucose and C-reactive protein (CRP)
- lymphocytes (%), mean cell volume (MCV), red cell distribution width (RDW)
- alkaline phosphatase (ALP) and white blood cells (WBC)

Bloodwork converts each value to the unit the formula takes, whatever unit the lab printed. The formula is the same for men and women.

## When it is missing

A report without all nine markers gives no biological age for that draw. bloodwork-reference says what each marker measures.

## Through Bloodwork's tools

Bloodwork's tools read the values themselves (get_report, get_biomarker_history); the biological age is shown in the app and on bloodwork.md. It is a number from a published study, not a diagnosis.
