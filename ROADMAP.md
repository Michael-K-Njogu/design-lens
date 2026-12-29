# DesignLens Roadmap

This roadmap tracks product tasks and their progress. See the [README](README.md) for the project overview and the [learning log](LEARNING_LOG.md) for exercise results, debugging notes, and case-study evidence.

## Python foundations · Complete

- [x] Verify that the terminal and VS Code use the same Python interpreter and run the first script.
- [x] Build a checklist with variables, strings, and lists. Practise indexing, slicing, and updating it.
- [x] Calculate and format a progress summary from the completed and remaining counts.

## Manual checklist and progress report · Complete

- [x] Load check names from the tracked `audit_checks.txt` so reviewers can edit the checklist without changing Python code.
- [x] Prompt for every check in file order and record the reviewer's answer in the completed or remaining list.
- [x] Save the progress percentage, remaining count, and check names in `audit_progress.txt`.
- [x] Display a clear completion message when every check has been reviewed.
- [x] Verify the report with one check and with a mix of completed and remaining checks.

## Input and file handling · Complete for the current checklist format

- [x] Accept `yes` and `no` with different capitalisation or surrounding spaces.
- [x] Retry blank and unrecognised answers on the same check.
- [x] Trim check names and skip blank entries from extra or trailing commas.
- [x] Detect when cleaning leaves no valid checks and save `No audit checks found`.
- [x] Show and save a recovery message when `audit_checks.txt` is missing.
- [x] Verify that an empty or missing checklist replaces the previous report with the current run's message.

## Findings and evidence · Complete

- [x] Prompt for an optional note when a reviewer marks a check complete.
- [x] Attach each nonempty note to its check name and skip spaces-only notes.
- [x] Verify that notes are collected in review order.
- [x] Include findings in the saved report.
- [x] Verify the saved report with multiple notes and with no notes.
- [x] Ask for an optional location when the reviewer enters a finding note.
- [x] Include the location alongside its finding in the saved report.
- [x] Include an optional suggested follow-up in the saved report, even when the location is skipped.

## Learning case study · In progress

- [x] Record milestone goals, debugging decisions, and verified outcomes in `LEARNING_LOG.md`.
- [x] Document the project's purpose, setup, and current behaviour in `README.md`.
- [ ] Collect and link selected artefacts, such as the empty-check error and corrected report or the interactive prompts and saved results.
- [ ] Draft the case study around the learning decisions and the reviewer workflow they made possible.

## Automated page checks · In progress

- [x] Define the missing-`alt` rule and verify that Python can read a sample HTML file with a filled, empty, and missing `alt` attribute.
- [x] Import the standard-library `HTMLParser` and verify that the HTML reading script still runs.
- [x] Pass the sample HTML to the parser and verify that it identifies all three image tags.
- [x] Inspect parsed image attributes and verify how empty and missing `alt` values differ.
- [x] Collect attribute names for each image so the missing-`alt` rule can check for the name.
- [x] Detect a missing `alt` attribute and verify that the three-image sample produces exactly one warning.
- [x] Identify the image source in each missing-`alt` warning and show `unknown source` when `src` is absent.
- [x] Collect automated warnings in a list that can be used after parsing.
- [x] Format collected warnings as text with one warning per line.
- [x] Label automated output and show a clear message when no missing `alt` attributes are found.
- [x] Return the formatted automated summary from a function and verify both warning outcomes.
- [x] Wrap the HTML scan in a function that takes HTML text and returns the automated summary.
- [x] Verify that importing the HTML inspection function skips the sample run and running the script directly still shows the sample warnings.
- [x] Call the HTML inspection from the main script and verify the warning output before the manual checklist prompts.
- [x] Save automated results alongside the manual review and verify that the automated section appears once with or without manual notes.
- [x] Let reviewers select a local HTML file and verify that a blank path uses the sample.
- [x] Let reviewers finish the manual checklist when the selected HTML file is missing and record why the scan was skipped.
- [x] Name the successfully scanned HTML file above its automated results in the saved report.
- [x] Show the automated warning count and verify the saved report with one warning and with zero warnings.
- [x] Count image tags during parsing and verify the count with four images and with no images.
- [x] Include the image count in the saved report and verify it alongside the warning count.
- [x] Show a clear no-images message and verify the message for images with zero missing-`alt` warnings.
- [x] Use `unknown source` in missing-`alt` warnings when the `src` value is an empty string.
- [x] Verify how the report handles missing-`alt` warnings for repeated image sources.
- [x] Include HTML line numbers in missing-`alt` warnings and verify that repeated sources can be distinguished.
- [x] Include columns in missing-`alt` warnings and verify that two tags on the same line can be distinguished.
- [x] Track whether the parser sees a `<title>` tag and verify the flag with the tag present and absent.
- [x] Save a missing-title warning and verify that it appears with or without images on the page.
- [x] Verify the general zero-warning message on a page with a title and an image carrying `alt`.
- [x] Verify that a single scan reports and counts both missing-`alt` and missing-title warnings.
- [x] Verify that the title presence check accepts a spaces-only title.
- [x] Collect title text and verify that surrounding page text is excluded and title whitespace is preserved.
- [x] Detect a title whose text is empty or contains only whitespace.
- [x] Show the trimmed page title in the report when it contains text.
- [x] Verify how the report handles two title tags.
- [x] Count title tags and verify that two trigger a duplicate-title warning and one does not.
- [x] Display the first title's text and retain the duplicate-title warning.
- [x] Use the title count for the missing-title check and verify that blank and missing titles still get distinct warnings.
- [x] Verify that a blank first title and a nonblank second title produce both title warnings.
- [x] Identify a meta description among other `<meta>` tags and verify one match in the sample.
- [x] Track whether the parser found a meta description and verify the flag with the tag present and absent.
- [x] Report when the HTML file has no meta description tag and verify that adding one clears the warning.
- [x] Capture meta description content and verify that whitespace is preserved.
- [x] Report a whitespace-only meta description and verify that a missing tag still gets its own warning.
- [x] Show the trimmed meta description below the page title when it contains text.
- [x] Verify how the report handles two meta description tags.
- [x] Warn when the HTML contains multiple meta description tags and verify that one tag clears the warning.
- [x] Display the first meta description and retain the duplicate-description warning.
- [x] Use the description count for the missing-tag check and verify distinct warnings for blank content and a missing tag.
- [x] Handle a valueless `content` attribute and verify that it produces the blank-description warning.
- [x] Use `unknown source` for a valueless `src` and verify that empty and populated values still display as expected.
- [x] Use `unknown source` for whitespace-only image sources and verify that named sources still appear.
- [x] Recognize meta description names regardless of capitalization and verify that a charset-only tag is skipped.
- [x] Detect the `lang` attribute on `<html>` and verify the flag with the attribute present and absent.
- [x] Report when the opening `<html>` tag has no `lang` attribute and verify that adding `lang="en"` clears the warning.
- [x] Capture the page language value and verify that a bare `lang` attribute counts as present with an empty stored value.
- [x] Report a blank page language value separately from a missing `lang` attribute and verify both messages.
- [x] Show the trimmed page language in the report when present and keep the warning for blank values.
- [x] Distinguish a missing opening `<html>` tag from a present tag with a missing `lang` attribute.
- [x] Count opening `<h1>` tags and verify that `<h2>` tags leave the count unchanged.
- [x] Report when the HTML contains no `<h1>` tag and verify the warning by changing the only `<h1>` to `<h2>`.
- [x] Collect `<h1>` text and verify that the following paragraph is excluded.
- [x] Detect a blank `<h1>` on a page with a single top-level heading and verify that adding heading text clears the warning.
- [x] Store each completed `<h1>` in its own list entry and verify that spaces are preserved.
- [x] Check each collected `<h1>` for blank text and verify the warning counts for one and two blank headings.
- [x] Include the opening tag's line and column in blank `<h1>` warnings and verify two headings on the same line.
- [x] Handle stray `</h1>` tags and verify that a subsequent blank heading is reported once at its opening position.
