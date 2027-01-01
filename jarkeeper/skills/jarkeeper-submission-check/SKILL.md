---
name: jarkeeper-submission-check
description: "An App Store version checked before App Review with Jarkeeper: the build, the listing in every language, screenshots still processing, review notes and a demo account, purchases in the same submission, and the forms Apple refuses a submission without. Use when the person asks whether their version is ready to submit, why App Store Connect will not let them submit, what is missing before review, or how to submit in-app purchases with a version."
---

# Is the version ready for review?

Most refusals are a missing field Apple names only at the last click. Walk the list with the person before they send it.

## The build

- The build is uploaded, processed and attached to the version, and its export compliance is answered.
- The version string in the review notes is this version.

## The listing in every language

- Name, subtitle, description and keywords within Apple's limits: list_localizations says which are over in each language, on the version being prepared, and check_keyword_field reads one language's keywords.
- What's new in every language. On an app's first version Apple refuses it.
- Screenshots for the main device in every language. Each must have finished processing: a set uploaded minutes ago can still block the submission.
- A support link and a privacy policy link.

## What App Review needs

- Notes that say in a few lines what the app does, the steps from first launch to the result, and what the reviewer needs to test it.
- A demo account when the app needs a sign-in. It goes into App Review Information and not into the notes.
- In-app purchases and subscriptions go in the same submission as the version. A purchase sent alone can be approved while no build sells it.

## Forms Apple refuses without

- App Privacy answers, the content rights question and every age rating question with the newer ones.
- On some apps, the China mainland compliance questions in App Store Connect, or China mainland left out of availability.

## After it is sent

get_version_status says where it stands. Once it is live, jarkeeper-launch-week covers the first days and the read a week later.
