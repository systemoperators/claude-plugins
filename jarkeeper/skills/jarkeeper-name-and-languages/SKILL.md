---
name: jarkeeper-name-and-languages
description: "The App Store name, subtitle and languages with Jarkeeper: the name carries the most weight in search, then the subtitle, the 30 characters of each, what each language adds in the stores that search two, and how a name change is read. Use when the person asks what to name their app, whether to change its name or subtitle, which languages to add, or why a word in another language is wasted."
---

# Name, subtitle and languages

## The name and subtitle

- The name carries the most weight in App Store search, then the subtitle, then the keyword field. Each is 30 characters.
- An app whose name and subtitle hold words nobody types ranks on nothing, however good its field is. Put the job people search for in the name beside the brand ("Exporter: Notes to Markdown").
- A word in the name or subtitle is searched already; the field should not repeat it (check_keyword_field says where it does).
- A name or subtitle changes only with a new version; the read starts on the day it goes live.

## Which words

list_keywords gives the app's searches with their popularity and difficulty. Before building a name around a word, search_store shows which apps come up for it: a popular word whose results are apps of another kind is not the person's volume.

## Languages

Some stores search two or more of an app's languages. The US searches English (U.S.) and Spanish (Mexico). Mexico and Latin America search Spanish (Mexico) and English (U.K.), Spain searches Spanish, Catalan and English (U.K.), and Canada English and French (Canada). So:

- An app with an English (U.S.) listing gains a second field in the US when it adds Spanish (Mexico). Write that field in Spanish words people search.
- A word another of those languages already carries in that store is spent twice. list_localizations lists every language with its fields and says where a word is carried twice.

## Writing it

The person changes the name, subtitle and keywords in App Store Connect. Check the finished words for each language with check_keyword_field and give them over.
