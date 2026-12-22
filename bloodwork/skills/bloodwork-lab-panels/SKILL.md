---
name: bloodwork-lab-panels
description: "Lab panels in plain words: which tests a CBC, a metabolic, lipid, liver, kidney or iron panel holds, and which of them the person has already had. Use when the person asks what is in a blood panel, what a panel their doctor ordered covers, or whether two panels overlap."
---

# What a lab panel holds

1. search_reference finds the panel (metabolic panel, lipid panel, CBC), then get_panel answers its tests with their published adult ranges. Known slugs: `cbc-panel`, `basic-metabolic-panel`, `comprehensive-metabolic-panel`, `lipid-panel`, `hepatic-function-panel`, `renal-function-panel`, `iron-and-iron-binding-capacity-panel`.
2. For two panels, read both and list what is in both and what is only in one.
3. When they ask what they have had already, get_report answers their newest report: mark the panel's tests it holds, by biomarker_slug.

Labs name and fill panels a little differently, so the lab's own order form decides. Bloodwork cannot order a test or book one.

What a result means for them, and any change to a medicine, a supplement or a diet, is a question for their doctor. Nothing here is a diagnosis.

## Examples

- "What is in a comprehensive metabolic panel?"
- "My doctor ordered a CBC and a lipid panel, what is that?"
- "Does a basic panel include liver tests?"
