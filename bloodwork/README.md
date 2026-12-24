# Bloodwork

Ask Claude about your blood test reports: what your lab flagged, how a value changed over time, and what a marker measures.

Try asking:
• Go through my latest blood test.
• How has my ferritin changed?
• What changed since last time?

Claude reads your results with your lab's own ranges, and can save a report you attach once you have checked every value, or give you a private link for your lab's PDF. It never changes or deletes one, and gives no medical advice.

Your first 3 reports are free. More come in packs in the Bloodwork iPhone app, and reading your results stays free.

You need a Bloodwork account; connecting opens its sign-in. Then ask Claude to add a report and choose your lab's PDF on the page it opens.

## What the plugin holds

- one MCP server, Bloodwork, at https://mcp.bloodwork.md/mcp over streamable HTTP. Connecting opens Bloodwork's own sign-in page (OAuth 2.1, Sign in with Apple or an email code); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools and what the Bloodwork app does:
  - bloodwork-add-a-report: Adding a blood test report to Bloodwork from here: a private link where the person drops the PDF their lab gave them or photos of a paper report, then their values read back; which labs, languages and files work, and scanning a paper report with the iPhone. Use when the person wants to add, upload or import a blood test or lab results, attaches a lab PDF, or asks whether their lab works.
  - bloodwork-apple-health: Bloodwork with Apple Health on the iPhone: read only, chosen per kind (off, on this iPhone, or also in the account), date of birth and sex, and weight, resting heart rate, VO2 max, sleep and steps drawn next to a blood marker. Use when the person asks whether Bloodwork works with Apple Health, how to see lab results beside Health data, or what Bloodwork reads from Health.
  - bloodwork-biological-age: Biological age in Bloodwork: Levine PhenoAge, worked out from nine blood markers and the person's age, shown as a line across their draws once a report holds the full panel. Use when the person asks how to calculate their biological age or PhenoAge from a blood test, which markers it needs, or why Bloodwork shows no biological age for a report.
  - bloodwork-blood-count: Blood count (CBC) in Bloodwork: hemoglobin, hematocrit, red cells, white cells, platelets, MCV, RDW, neutrophils and lymphocytes, from the person's own reports over time with their lab's ranges, and what each test measures. Use when the person asks about their complete blood count, CBC, hemoglobin, white or red blood cells, platelets, MCV or RDW.
  - bloodwork-blood-sugar: Blood sugar in Bloodwork: glucose, HbA1c, insulin and C-peptide, from the person's own reports over time with their lab's ranges, and what each test measures. Use when the person asks about their blood sugar, glucose, HbA1c or A1C or insulin, or which tests are followed for diabetes or prediabetes.
  - bloodwork-cholesterol: Cholesterol and lipids in Bloodwork: LDL, HDL, triglycerides, total and non-HDL cholesterol, ApoB and lipoprotein(a), from the person's own reports over time with their lab's ranges, and what each test measures. Use when the person asks about their cholesterol, LDL, HDL, triglycerides, ApoB or Lp(a), or what is in a lipid panel.
  - bloodwork-compare-reports: Two blood test reports in Bloodwork side by side: every test both hold, what went up or down, what the lab flagged in one and not the other, and what only one report has. Use when the person asks to compare blood tests, what changed since last time, or for before and after a diet, a medicine or a training block.
  - bloodwork-condition-tests: The blood tests followed for a condition, and how often a cited guideline repeats them, beside when the person last had each one. Use when the person says they have a condition such as hypothyroidism, diabetes or kidney disease and asks which blood tests to keep an eye on, whether they are due, or what their doctor may order.
  - bloodwork-doctor-visit: A one-page summary of the person's blood tests to take to a doctor: what the lab flagged, how those values moved, what has not been measured in a while, and questions to ask. Use when the person has an appointment coming, asks what to ask their doctor about their results, or wants their blood tests summed up to print or send.
  - bloodwork-free-and-packs: Bloodwork's free reports and its packs: how many are free, what a long report counts as, where packs are bought and where they work. Use when the person asks what Bloodwork costs, whether it is free or a subscription, how many reports they have left, or how to add more.
  - bloodwork-hormones: Hormones in Bloodwork: testosterone, estradiol, progesterone, FSH, LH, prolactin, SHBG, cortisol and DHEA-S, from the person's own reports over time with their lab's ranges, and what each test measures. Use when the person asks about their hormones, testosterone, estradiol, progesterone, FSH, LH, prolactin, cortisol or DHEA-S, or which tests are followed in menopause.
  - bloodwork-inflammation: Inflammation markers in Bloodwork: C-reactive protein, the sedimentation rate, fibrinogen and homocysteine, from the person's own reports over time with their lab's ranges, and what each test measures. Use when the person asks about their CRP, ESR or sedimentation rate, fibrinogen or homocysteine, or which inflammation tests they have had.
  - bloodwork-iron: Iron and ferritin in Bloodwork: ferritin, iron, iron-binding capacity, iron saturation and transferrin, with the hemoglobin beside them, from the person's own reports over time with their lab's ranges, and what each test measures. Use when the person asks about their iron, ferritin, transferrin or iron saturation, or which blood tests are followed for anemia.
  - bloodwork-kidney: Kidney tests and electrolytes in Bloodwork: creatinine, eGFR, BUN, cystatin C, the albumin to creatinine ratio, sodium and potassium, from the person's own reports over time with their lab's ranges, and what each test measures. Use when the person asks about their kidney tests, creatinine, eGFR, BUN, sodium or potassium, or what is in a metabolic panel.
  - bloodwork-lab-panels: Lab panels in plain words: which tests a CBC, a metabolic, lipid, liver, kidney or iron panel holds, and which of them the person has already had. Use when the person asks what is in a blood panel, what a panel their doctor ordered covers, or whether two panels overlap.
  - bloodwork-latest-report: The person's latest blood test, gone through in plain words: what the lab flagged first, then the rest by group, what changed since the time before, and what each flagged test measures. Use when the person asks to go through, explain or summarize a blood test report, or says new results are in.
  - bloodwork-liver: Liver tests in Bloodwork: ALT, AST, GGT, bilirubin, alkaline phosphatase and albumin, from the person's own reports over time with their lab's ranges, and what each test measures. Use when the person asks about their liver tests, ALT, AST, GGT, bilirubin or alkaline phosphatase, or what is in a liver panel.
  - bloodwork-marker-trend: One blood marker over the years in Bloodwork: every measurement with its date, lab and range, the highest and the lowest, and when the lab's flag came or went. Use when the person asks how a blood value changed over time, for its history or a chart of it, or what it was on a date.
  - bloodwork-onboarding: Bloodwork for someone new: their first blood test report added and read here, what Bloodwork does with it (every value beside the lab's own range, trends, biological age), the iPhone app, and the first things to ask. Use when the person first connects Bloodwork, asks what it can do or where to get it, wants their blood tests read or tracked, or has no reports in it yet.
  - bloodwork-own-results: The person's own blood test results in Bloodwork: their reports, one marker over time, and what the lab flagged high or low. Use when the person asks about their own blood tests: what was out of range, how one of their values changed, or which reports they have added.
  - bloodwork-privacy: Bloodwork's privacy: reports and values kept in the EU, the PDF read by Anthropic and deleted after, test names matched without the person's name, no ads or trackers, nothing sold or trained on, and how to download or delete everything. Use when the person asks whether Bloodwork is private or safe for their health data, who reads their lab report, where it is stored, or how to delete their data.
  - bloodwork-reference: The Bloodwork reference for blood tests: what a marker measures, its published reference ranges, the tests in a panel and the tests followed for a condition. Use when the person asks what a blood test or marker measures, its usual ranges or LOINC code, which tests a lab panel holds, or which tests are followed for a condition.
  - bloodwork-reference-ranges: Reference ranges in Bloodwork: the range a lab printed beside a value, the ranges named labs publish (Mayo, ARUP, LabCorp, ABIM), why two labs give different ranges and flags for the same test, and why Bloodwork never averages them or calls a result normal. Use when the person asks why their lab's range differs from another lab's, what a reference range is, why a result is flagged at one lab and not another, or what normal is for a test.
  - bloodwork-report-not-read: A blood test report that Bloodwork did not read or read only in part: a blurred photo, a locked or very long PDF, two people in one file, a value marked Please Check, or a report that is still being read. Use when the person says an upload failed, a report is missing or stuck, a value is wrong or missing, or asks what Please Check means.
  - bloodwork-results-table: The person's blood test results as a table or a CSV: one report, or chosen markers across every report, with dates, units, the lab's ranges and flags. Use when the person wants their lab results in a spreadsheet, as a table, as CSV, or copied somewhere else.
  - bloodwork-thyroid: Thyroid tests in Bloodwork: TSH, free T4, free T3 and thyroid peroxidase antibodies, from the person's own reports over time with their lab's ranges, and what each test measures. Use when the person asks about their thyroid, TSH, free T4, free T3 or thyroid antibodies, or how often thyroid tests are repeated.
  - bloodwork-units: Units on blood tests: mg/dL beside mmol/L, ng/mL beside nmol/L, percent beside a count, and why the same test looks different at another lab or in another country. Use when the person asks what a unit on a lab report means, how to compare results in two units, or why a number is much bigger or smaller than before.
  - bloodwork-vitamins: Vitamins and minerals in Bloodwork: vitamin D, vitamin B12, folate, magnesium, zinc and calcium, from the person's own reports over time with their lab's ranges, and what each test measures. Use when the person asks about their vitamin D, B12, folate, magnesium, zinc or calcium, or whether a vitamin level changed.

## Install

In Claude, add Bloodwork from the directory. In Claude Code:

```
/plugin install bloodwork --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.bloodwork.md/mcp only when you ask for something Bloodwork does, and the call carries only what that tool needs. It reads only the signed-in person's own reports, and adds one only when you choose the file yourself. Data handling is in the privacy policy below.

## Links

- Documentation: https://bloodwork.md/agents
- Privacy policy: https://bloodwork.md/privacy
- Terms: https://bloodwork.md/terms
- Support: https://bloodwork.md/contact
