---
name: bloodwork-condition-tests
description: The blood tests followed for a condition, and how often a cited guideline repeats them, beside when the person last had each one. Use when the person says they have a condition such as hypothyroidism, diabetes or kidney disease and asks which blood tests to keep an eye on, whether they are due, or what their doctor may order.
---

# The tests followed for a condition

1. search_reference finds the condition's slug (a name or an ICD-10 code), then get_condition answers the tests followed for it, with a guideline's plan where one is cited.
2. When they ask about themselves, get_biomarker_history for those tests, together: when each was last measured.
3. A table: test, how often the guideline repeats it, when they last had it. Name the guideline and link the page. Where the page gives no interval, write "not given"; never fill one in.

Whether a test is due for them is their doctor's call: say when it was last measured and what the guideline says, and leave it there. Never tell someone they have a condition because of a value.

What a result means for them, and any change to a medicine, a supplement or a diet, is a question for their doctor. Nothing here is a diagnosis.

## Examples

- "I have hypothyroidism, which tests should I follow?"
- "When did I last have my kidney tests?"
- "What gets checked with prediabetes?"
