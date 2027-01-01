---
name: jarkeeper-ratings
description: "App Store ratings with Jarkeeper: when to ask for a rating, the system prompt and its limit of three a year, resetting the summary with a version, and replying to reviews. Use when the person asks how to get more ratings, why their rating dropped, when to show the review prompt, or whether to reset their rating."
---

# Ratings

## Asking

- Ask only after people have done something real in the app, such as finishing a task or using it on several days. Do not ask on first launch or during onboarding. People who are asked too early leave lower ratings.
- Ask at a natural break and not in the middle of a task.
- Use the system prompt (StoreKit's RequestReviewAction). It shows at most three times a year per person, checks whether they rated already, and people can turn it off for every app. Leave a week or two between asks.

## Resetting

With a new version the summary rating can be reset so it reflects that version. It also shows fewer ratings for a while, which some people read as a young app. Reset only when an old problem is fixed and the old ratings are about it.

## Reading

list_reviews gives the reviews of the days asked with their stars, day, country and version. The newest come first. Low stars that start with one version are about that version.

## Replying

list_reviews with unanswered true and max_stars 3 gives the ones still waiting. A good answer to a low rating is read by the next buyer, and the reviewer can change their stars after it. jarkeeper-review-replies has how to write one.
