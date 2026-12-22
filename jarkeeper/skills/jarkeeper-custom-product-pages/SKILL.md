---
name: jarkeeper-custom-product-pages
description: "App Store custom product pages with Jarkeeper: a page per kind of searcher, with its own screenshots, promotional text and keywords that Apple shows in search, how many to make, which keywords each takes, and how to read whether one is seen. Use when the person asks about custom product pages, a page per audience or ad group, or showing different screenshots to different searches."
---

# Custom product pages

A custom product page is another version of the product page: its own screenshots, previews and promotional text, at its own link. Since October 2025 a page can carry keywords, and Apple shows it to people who search them, so one app can meet several kinds of searcher with the screens each came for. An app can have up to 70.

## Which pages

- One page per job people search for, not per feature: the job's words are the page's keywords, and its screenshots open on that job.
- Start from the searches the app already ranks in (list_keywords) and the ones a rival leads (compare_keywords).
- A page takes only words its language's live keyword field holds. Check the field first with check_keyword_field; a word the page needs goes into the field with the next version (jarkeeper-keywords).
- Every screenshot shows what the live app does, and its words are the listing's own.

## Sending them

Pages go to App Review on their own or with a version. Pushed while that version is in review, they must be pushed again once it is out, then sent. A new language's field goes live with its approval, so a page in that language carries no keywords until then.

## Is it seen

Apple reports each page's impressions in search in App Store Connect; it does not report a page's downloads. Read the app's page views and downloads from search over the same days with get_app_numbers, split by source. No tool here creates or sends a page; the person does that in App Store Connect.
