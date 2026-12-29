# Learning Log

## Exercise 001.1 · Step 3 of 7 — What is a Python interpreter?
- The Python interpreter is the program that reads Python code and carries out its instructions. If your code asks Python to add two numbers, the interpreter performs the addition.

## Saving and running
Python reads the saved file on disk, so remember to save your file before re-running a command.

## Exercise 001.2

## Exercise 001.5 · Add an item to a list

- `.append('Link text')` adds one string to the end of the existing `audit_checks` list.
- The slice `audit_checks[1:]` included the new last item and displayed `['Image alt text', 'Heading order', 'Link text']` when printed.

## Exercise 001.6 · Save a slice before appending

- `selected_checks = audit_checks[1:]` creates a separate list containing `['Image alt text', 'Heading order']`.
- Calling `audit_checks.append('Link text')` afterward changes `audit_checks`. The saved `selected_checks` list keeps its two items.

## Exercise 001.7 · Build a message from a list item

- `next_check = audit_checks[1]` retrieves the second item and stores it in `next_check`. Using index `2` retrieves the third item.
- The f-string inserts the value of `next_check` into the message. The two runs displayed `Next check: Image alt text` and `Next check: Heading order`.

## Exercise 001.8 · Debug a list index

- `audit_checks[3]` raised `IndexError: list index out of range` because the three-item list has indexes `0`, `1`, and `2`.
- The traceback pointed to `main.py`, line 20. Changing the index to `2` and rerunning the script displayed `Heading order`.

## Exercise 001.9 · Draft an audit summary

- Goal — Show a reviewer which page to review and what to check in one line.
- Approach — Store the page name in `current_page` and use an f-string to combine it with `audit_checks[1]`, the second check in the list.
- Verified output — `Review Home page - check Image alt text`.
- Case-study artefact (pending) — Capture the two lines of Python alongside the final terminal line to show how a page name and a checklist item become a readable review instruction.

## Exercise 001.10 · Turn text into a checklist

- Goal — Turn a single line of comma-separated text into a list of audit checks.
- Debugging — The text used commas without spaces. `.split(', ')` found no matching separator and returned a list with one string. `.split(',')` matched both commas and returned three strings, preserving the spaces within each check name.
- Verified output — The list displayed `['Page title', 'Image alt text', 'Heading order']`. The summary still displayed `Review Home page - check Image alt text`.
- Case-study artefact (pending) — Capture the two separators alongside their terminal outputs to show how checking the exact characters explained the difference.

## Exercise 001.11 · Count the audit checks

- Goal — Give reviewers a quick count of the checks on their list.
- Approach — Use `len(audit_checks)` to count list items, store the integer in `check_count`, and insert it into the summary with an f-string. `Image alt text` counts as one item because it is one string in the list.
- Verified output — `Checks to review: 3`.

## Exercise 001.12 · Remove a completed check

- Goal — Show which check was completed and how many remain.
- Approach — `audit_checks.pop()` removes the last item and returns its name. The script stores that name in `finished_check` and uses `len(audit_checks)` to count the remaining items.
- Predicted output — `Heading order has been completed. 2 audit checks remain.`
- Case-study artefact (pending) — Capture the initial count and the completion message in the same terminal view to show how the checklist responds when a check is completed.

## Exercise 001.13 · Complete a specific check

- Goal — Let a reviewer complete a check out of order while keeping the other checks in their original order.
- Approach — Use `audit_checks.pop(1)` to remove the second item. The method returns the removed string, which goes into `finished_check`. The remaining items stay in `audit_checks`.
- Verified output — `Image alt text has been completed. 2 audit checks remain.` The remaining list was `['Page title', 'Heading order']`.
- Case-study artefact (pending) — Capture the original checklist and both final terminal lines in one view to show how completing the middle item updates the checklist.

## Exercise 001.14 · Sort the remaining checks

- Goal — Present the remaining checks in alphabetical order.
- Approach — Call `audit_checks.sort()` before printing. The method rearranges the items in the existing list.
- Verified output — The list changed from `['Page title', 'Heading order']` to `['Heading order', 'Page title']`, matching the prediction.

## Exercise 001.15 · Inspect the return value of `.sort()`

- Goal — Explain where the sorted checklist is stored after calling `.sort()`.
- Approach — Assign the return value of `audit_checks.sort()` to `sorted_checks` and print both variables to inspect them.
- Verified output — `print(sorted_checks)` displayed `None`. `print(audit_checks)` displayed `['Heading order', 'Page title']`. The method rearranges the existing list and returns `None`.
- Case-study artefact (pending) — Capture both print statements and their outputs to show how inspecting each value distinguishes a method's return value from its effect on the checklist.

## Exercise 001.16 · Sort a copy of the checklist

- Goal — Show an alphabetical view of the remaining checks while preserving the original review order.
- Approach — Copy the whole list with `audit_checks[:]`, store it in `alphabetical_checks`, and call `.sort()` on the copy.
- Verified output — The original displayed `['Page title', 'Heading order']`, and the copy displayed `['Heading order', 'Page title']`.
- Case-study artefact (pending) — Capture the slice and sort lines alongside both terminal outputs to show how one checklist can support two views.

## Exercise 001.17 · Calculate audit progress

- Goal — Show reviewers what percentage of the checklist they have completed.
- Approach — Subtract the remaining count, `len(audit_checks)`, from the starting count, `check_count`. Compute `completed_count / check_count * 100`.
- Debugging — `len(finished_check)` counts characters in the check name. Using the remaining count as the numerator gives the percentage remaining. Writing down the counts first clarified which value belongs in the formula.
- Verified output — With one of three checks complete, the terminal displayed `33.33333333333333`.

## Exercise 001.18 · Format the audit percentage

- Goal — Make the audit progress message easier for a reviewer to scan.
- Approach — Use `'Audit progress: {:1.1f}%'.format(completion_percentage)`. The `.1f` displays the number rounded to one decimal place, and the `%` adds the percent sign to the message.
- Verified output — `Audit progress: 33.3%`.
- Case-study artefact (pending) — Pair the original terminal output, `33.33333333333333`, with the formatted message to show how a small presentation decision made the calculated result easier to read.

## Exercise 001.19 · Build a two-line progress summary

- Goal — Let a reviewer see the completion percentage and the number of remaining checks together.
- Approach — Use `\n` to start a new line in the message. Pass `completion_percentage` and `len(audit_checks)` to `.format()` in the order of their placeholders.
- Verified output — The first line displayed `Audit progress: 33.3%`. The second displayed `Checks remaining: 2`.

## Exercise 001.20 · Test the summary after a second completion

- Goal — Verify that the progress summary updates when another check is completed.
- Approach — Add `audit_checks.pop()` before calculating `completed_count`. The method removes `Heading order`, the last remaining check in the list at that point. The original starting count stays at three.
- Verified output — `Audit progress: 66.7%` and `Checks remaining: 1`.
- Case-study artefact (pending) — Pair the output from one completion with the output from two completions to show the summary updating as a reviewer works through the checklist.

## Exercise 001.21 · Keep a record of completed checks

- Goal — Show reviewers which checks they completed, in completion order, and which checks remain.
- Approach — Create an empty `completed_checks` list. After each `.pop()` removes a check from `audit_checks`, save the returned name and append it to `completed_checks`.
- Verified after the first move — `completed_checks` contained `['Image alt text']`, and `audit_checks` contained `['Page title', 'Heading order']`.
- Verified after the second move — `completed_checks` contained `['Image alt text', 'Heading order']`, and `audit_checks` contained `['Page title']`.
- Case-study artefact (pending) — Capture both sets of printed lists to show how each completed check moves from the remaining list to the completion record.

## Exercise 001.22 · Display completed checks as readable text

- Goal — Show the names of completed checks in one line a reviewer can scan.
- Approach — Use `', '.join(completed_checks)` to turn the list of names into one string in completion order, then add a label with an f-string.
- Verified output — `Completed checks: Image alt text, Heading order`.
- Case-study artefact (pending) — Pair the Python list output with the labelled summary to show how the same data becomes easier to read.

## Exercise 001.23 · Show which checks remain

- Goal — Show reviewers which check to review next alongside the remaining count.
- Approach — Use `', '.join(audit_checks)` to build `remaining_text`, then display it with a label in an f-string. The separator appears only between items, so a single item displays by itself.
- Verified output — `Remaining checks: Page title`.

## Exercise 001.24 · Verify the summary when all checks are complete

- Goal — Check what a reviewer sees after completing the last audit check.
- Approach — Move `Page title` from `audit_checks` to `completed_checks` before building the summary.
- Verified output — `Completed checks: Image alt text, Heading order, Page title`, `Audit progress: 100.0%`, and `Checks remaining: 0`. The `Remaining checks:` label had no text after it because joining an empty list returns an empty string.
- Case-study artefact (pending) — Capture the full terminal summary to show how testing the final completion revealed a place for a clearer message.

## Exercise 001.25 · Show a clear completion message

- Goal — Tell reviewers when all audit checks are complete and show the remaining names while work is still in progress.
- Approach — Use `if len(audit_checks) == 0:` to choose the completion message and `else` to display the remaining names. Keep the progress percentage and count outside the conditional so both are always displayed.
- Verified with zero checks remaining — `Audit progress: 100.0%`, `Checks remaining: 0`, and `All audit checks are complete`.
- Verified with one check remaining — Temporarily comment out the last completion. The output displayed `Audit progress: 66.7%`, `Checks remaining: 1`, and `Remaining checks: Page title`.
- Case-study artefact (pending) — Pair the blank `Remaining checks:` label from Exercise 001.24 with the new completion message, and include the one-check run to show that the checklist still identifies what's left.

## Exercise 001.26 · Read the checklist from a text file

- Goal — Let a reviewer edit the checklist in `audit_checks.txt` without editing Python code.
- Approach — Open the file in read-only mode with `with open(...)`. Save the string returned by `.read()` as `check_text`, then split that saved string on commas after the file closes.
- Learning — The open file, its text, and the list of check names are different values. `.split(',')` acts on the saved text.
- Verified output — The terminal displayed `['Page title', 'Image alt text', 'Heading order']`.
- Case-study artefact (pending) — Capture `audit_checks.txt` beside the terminal output to show how editable checklist text becomes a list Python can use.

## Exercise 001.27 · Verify the checklist follows the text file

- Goal — Verify that a reviewer can rename a check by editing `audit_checks.txt` while keeping the Python code the same.
- Approach — Replace `Page title` with `Page title and description` and leave the two commas and other names in place.
- Verified output — The terminal displayed `['Page title and description', 'Image alt text', 'Heading order']`. The first name changed and the printed list still contained three items.
- Case-study artefact (pending) — Put the before-and-after terminal lists alongside the text-file diff to show what changed when the checklist was edited.

## Exercise 001.28 · Test a longer checklist

- Goal — Verify that the progress summary uses the starting count from the file when a check is added.
- Approach — Append `Colour contrast` to `audit_checks.txt` and rerun the same Python code. `.pop(1)` still removes `Image alt text`, and the later `.pop()` now removes `Colour contrast` because it is the last item.
- Verified output — `Completed checks: Image alt text, Colour contrast`, `Audit progress: 50.0%`, `Checks remaining: 2`, and `Remaining checks: Page title and description, Heading order`.
- Case-study artefact (pending) — Show the single-line change in `audit_checks.txt` beside the terminal summary to demonstrate that adding a check updates the progress calculation and changes which item the last-item removal selects.

## Exercise 001.29 · Handle a one-check checklist

- Goal — Let the script process a one-check file and preserve the behaviour verified with four checks.
- Debugging — The one-check run raised `IndexError: pop index out of range` at `audit_checks.pop(1)`. The only item was at index `0`.
- Approach — Use `if len(audit_checks) > 1:` before removing the second item. Keep the operations that use `finished_check` inside that block. The later `.pop()` can then handle the single available check.
- Verified with one check — `Page title and description` was completed, progress reached `100.0%`, and zero checks remained.
- Verified with four checks — `Image alt text` and `Colour contrast` were completed, progress was `50.0%`, and `Page title and description` and `Heading order` remained.
- Case-study artefact (pending) — Pair the original traceback with the successful one-check rerun to show how testing a shorter input led to a fix.

## Exercise 001.30 · Test an empty checklist file

- Goal — Check what the reviewer sees when the checklist file starts empty.
- Verified output — The parsed list was `['']`. The summary displayed a blank `Completed checks:` line, `Audit progress: 100.0%`, `Checks remaining: 0`, and `All audit checks are complete`.
- Cause — Splitting an empty string with `.split(',')` returns a one-item list containing an empty string. The later `.pop()` removes that item, so the script treats it as a completed check.
- Case-study artefact (pending) — Capture the empty file and the `100.0%` summary together to show how an edge-case test exposed a misleading result.

## Exercise 001.31 · Handle an empty checklist file

- Goal — Give the reviewer a clear message when the checklist file is empty.
- Approach — Compare `check_text` with `''` before splitting. Display `No audit checks found` for an empty file and run the checklist processing inside `else` when the file contains text.
- Debugging — The first run printed the message, then raised `NameError` at `check_count = len(audit_checks)`. Python reached that line even though it had skipped the assignment to `audit_checks`. Moving the dependent lines inside `else` fixed the error.
- Verified output — The empty file displayed `No audit checks found` and skipped the progress summary. The restored four-check file displayed `Audit progress: 50.0%` and `Checks remaining: 2`.
- Case-study artefact (pending) — Pair the misleading `100.0%` summary from Exercise 001.30 with the corrected empty-file message to show how testing changed what reviewers see.

## Exercise 001.32 · Test a whitespace-only checklist file

- Goal — Check what the reviewer sees when the file looks blank but contains three spaces.
- Approach — Replace the checklist with exactly three spaces and rerun the existing script.
- Verified output — The parsed list was `['   ']`. The script displayed a blank-looking `Completed checks:` line, `Audit progress: 100.0%`, `Checks remaining: 0`, and `All audit checks are complete`.
- Cause — Three spaces make `check_text == ''` false. Splitting on commas preserves the spaces as one item, which the later `.pop()` treats as a check.
- Case-study artefact (pending) — Capture the printed list and the `100.0%` summary together to show why testing a completely empty file missed this case.

## Exercise 001.33 · Trim whitespace before parsing the checklist

- Goal — Treat a spaces-only file as empty and preserve valid check names.
- Approach — Store `check_text.strip()` in `clean_text`. Use the trimmed string for the empty-file comparison and for `.split(',')`. `.strip()` removes whitespace at the edges of the file text and keeps spaces inside check names.
- Verified with three spaces — The script displayed `No audit checks found`.
- Verified with leading spaces and four checks — The summary displayed `Audit progress: 50.0%`, `Checks remaining: 2`, and `Remaining checks: Page title and description, Heading order`.
- Case-study artefact (pending) — Pair the false `100.0%` result from Exercise 001.32 with the corrected spaces-only run to show what trimming changed.

## Exercise 001.34 · Save the progress summary to a text file

- Goal — Give reviewers a progress summary they can keep or share after the terminal session.
- Approach — Store the formatted two-line string in `progress_summary`, print it, then write the same string to `audit_progress.txt` using `with open(..., mode='w')` and `.write(progress_summary)`.
- Learning — `.write()` returns the number of characters written. The summary itself stays in `progress_summary`.
- Verified output — `audit_progress.txt` contained `Audit progress: 50.0%` and `Checks remaining: 2`, matching the terminal summary.
- Case-study artefact (pending) — Show `audit_progress.txt` alongside the matching terminal output to demonstrate how the script produces a report a reviewer can keep.

## Exercise 001.35 · Add completed checks to the saved report

- Goal — Let a reviewer see which checks were completed alongside the progress percentage and remaining count.
- Approach — Use an f-string to combine `progress_summary`, a line break, and the labelled `completed_text` into `report_summary`. Pass that full string to `.write()`.
- Verified output — `audit_progress.txt` contained `Audit progress: 50.0%`, `Checks remaining: 2`, and `Completed checks: Image alt text, Colour contrast`, on separate lines.
- Case-study artefact (pending) — Pair the two-line report from Exercise 001.34 with the three-line report to show how the saved output gained detail useful to a reviewer.

## Exercise 001.36 · Share the remaining-checks message

- Goal — Give reviewers the same status message in the terminal and the saved report.
- Approach — Assign `remaining_summary` in both branches of the checklist conditional. Print it after the conditional and include it in `report_summary` before writing the file.
- Learning — `len(audit_checks)` supplies the count for the condition. `remaining_text` supplies the names for the in-progress message.
- Verified output — With the four-check file, the report ended with `Remaining checks: Page title and description, Heading order`. With the one-check file, it ended with `All audit checks are complete`.
- Case-study artefact (pending) — Show the two saved reports side by side to illustrate how the same report communicates what is left or confirms completion.

## Exercise 001.37 · Test whether an empty run updates the saved report

- Goal — Check that the saved report reflects the latest run when the checklist file is empty.
- Approach — Start with a saved report from the completed one-check run. Empty `audit_checks.txt`, rerun the script, and compare the terminal with the saved report.
- Verified output — The terminal displayed `No audit checks found`. The saved report still ended with `All audit checks are complete`.
- Cause — The empty-file branch prints a message and skips the write block in `else`, so the report still describes the earlier run.
- Case-study artefact (pending) — Capture the terminal message and the last line of the saved report side by side to show how testing exposed an out-of-date report.

## Exercise 001.38 · Save a fresh report for either checklist state

- Goal — Make `audit_progress.txt` reflect the latest run, even when the checklist is empty.
- Debugging — The first attempt put the empty-file message inside the check for a completed audit and left the write inside the non-empty branch. An empty run still skipped the write and left the old report on disk.
- Approach — Assign `report_summary` in both branches of the outer `if`/`else`. Align `with open(..., mode='w')` with the outer `if` so both paths reach the same write. Keep `.write(report_summary)` indented inside `with`.
- Verified output — The empty file replaced the previous report with `No audit checks found`. Restoring four checks produced a detailed report with `Audit progress: 50.0%` and `Checks remaining: 2`.
- Case-study artefact (pending) — Pair the stale report from Exercise 001.37 with the corrected empty-file report to show how moving the write made the saved output reflect the latest run.

## Exercise 001.39 · Ask the reviewer whether to complete a check

- Goal — Let the reviewer decide whether the script marks `Image alt text` complete in the four-check example.
- Approach — Use `input()` to store the typed answer as a string. After confirming that typing `no` stored `'no'`, use `if reviewer_answer == 'yes':` to control the removal and completion record. The later removal of `Colour contrast` still runs automatically.
- Verified output — Answering `no` recorded `Colour contrast` as completed. Answering `yes` produced `Completed checks: Image alt text, Colour contrast`.
- Case-study artefact (pending) — Capture each terminal answer and the corresponding completed-check line. Save the first capture before the next run overwrites the report.

## Exercise 001.40 · Ask before completing the last check

- Goal — Let the reviewer decide whether to complete the last available check, including when the file starts with only one check.
- Approach — Use `audit_checks[-1]` to name the last check in the prompt. Run `.pop()` and record its return value only when the answer is `'yes'`.
- Debugging — With one check, `check_count > 1` was false, so the last-check prompt was skipped. Moving that block outside the first guard and keeping it inside the non-empty-file branch made the prompt reachable.
- Verified output — Answering `no` twice with four checks produced `0.0%` progress and four remaining checks. After the indentation fix, the one-check prompt named `Page title and description`. Answering `yes` recorded it as completed and produced `100.0%` progress with zero remaining checks.
- Case-study artefact (pending) — Capture the one-check prompt beside its saved report to show how the reviewer’s answer drives the completion result.

## Exercise 001.41 · Visit every check with a `for` loop

- Goal — Visit every check in the file in order without writing a separate line for each one.
- Approach — Add `for check_name in audit_checks:` after parsing, with `print(check_name)` inside the loop. On each pass, Python assigns the current check name to `check_name` before printing it.
- Verified output — The loop printed four lines before the first prompt: `Page title and description`, `Image alt text`, `Heading order`, and `Colour contrast`.
- Case-study artefact (pending) — Capture the four printed names alongside the two-line loop to show the first step toward prompting for every check.

## Exercise 001.42 · Ask about every check

- Goal — Give every checklist item a completion prompt in file order.
- Approach — Replace `print(check_name)` in the `for` loop with an `input()` call. The f-string inserts the current check name, and `reviewer_answer` stores the typed response for that pass.
- Verified output — The loop showed four prompts. The first two named `Page title and description` and `Image alt text`.
- Current behaviour — The loop collects answers. The earlier position-based prompts still handle updates to the report.

## Exercise 001.43 · Record each answer and update the report

- Goal — Use the answer to each prompt to decide which checks the report lists as completed or remaining.
- Approach — Keep `audit_checks` intact as the list the loop visits. Append the current `check_name` to `completed_checks` for `'yes'` and to `remaining_checks` otherwise. Use the two result lists to build the report and keep `check_count` as the starting total.
- Debugging — Calling `.pop()` in the loop removed the last check instead of recording the check named in the prompt, and changing the list mid-loop could skip checks. The old `check_count > 1` guard also prevented the loop from asking about a single check. Appending `check_name` and removing the old guard resolved those issues.
- Verified with four checks — Answers `yes`, `no`, `yes`, `no` produced `50.0%` progress. `Page title and description` and `Heading order` were completed. `Image alt text` and `Colour contrast` remained.
- Verified with one check — Answering `no` for `Page title and description` produced `0.0%` progress and one remaining check, named in the report.
- Case-study artefact (pending) — Pair the four terminal prompts and answers with the saved report to show how every answer is reflected in the completed and remaining lists.

## Exercise 001.44 · Accept uppercase answers and extra spaces

- Goal — Accept a reviewer’s yes even when they type uppercase letters or add surrounding spaces.
- Approach — Use `reviewer_answer.strip().lower()` to remove surrounding whitespace and convert the letters to lowercase. Compare the resulting `clean_answer` with `'yes'`.
- Verified output — Typing ` YES ` for `Page title and description` produced `100.0%` progress, zero remaining checks, and `Completed checks: Page title and description`.
- Case-study artefact (pending) — Show the answer as entered and its saved completion result. Annotate the surrounding spaces if they are hard to see in the terminal capture.

## Exercise 001.45 · Distinguish `no` from an unrecognized answer

- Goal — Give reviewers different feedback for intentionally skipping a check and entering an unrecognized answer.
- Approach — Use `if` for `'yes'`, `elif` for `'no'`, and `else` for any other answer. Put the check in `remaining_checks` on both the `'no'` and unrecognized-answer paths so it stays in the report.
- Verified with `maybe` — The terminal displayed `Please answer 'yes' or 'no'. Page title and description remains open.` The saved report listed `Page title and description` under `Remaining checks`.
- Verified with `no` — The terminal displayed `Page title and description skipped`.
- Case-study artefact (pending) — Pair the `maybe` and `no` terminal runs to show how the prompt distinguishes a typo from a deliberate skip.

## Exercise 001.46 · Retry a blank answer with a `while` loop

- Goal — Let a reviewer correct a blank answer before moving on to the next check.
- Approach — Use `while clean_answer == '':` to retry. Read and clean the new answer inside the loop before Python checks the condition again.
- Debugging — The first attempt updated `reviewer_answer` but left `clean_answer` empty. This kept the retry condition true. Updating `clean_answer` inside the loop let it exit after a nonblank answer.
- Verified output — Pressing Enter at the first prompt triggered one retry. Entering `YES` at the retry completed the only check, and the saved report confirmed that all audit checks were complete.
- Case-study artefact (pending) — Capture the blank submission, the single retry, and the resulting report to show how the reviewer can recover without losing their place.

## Exercise 001.47 · Retry unrecognized answers

- Goal — Let the reviewer correct an unrecognized answer while staying on the same check.
- Approach — Use `while clean_answer != 'yes' and clean_answer != 'no':` to retry when both comparisons are true. Either accepted answer makes the condition false and ends the loop.
- Verified output — Entering `maybe` triggered one retry. Entering `no` at that retry ended the loop, and the saved report showed one check remaining.
- Case-study artefact (pending) — Capture the `maybe` and `no` inputs in the same terminal run beside the saved remaining count to show how the reviewer corrected the answer without losing their place.

## Exercise 001.48 · Simplify the decision after validation

- Goal — Record the reviewer’s answer using the two outcomes that can reach the code after the retry loop.
- Approach — Keep the retry loop for unrecognized answers. Once it ends, use `if clean_answer == 'yes':` to record completion and `else` to record a skip, since only `'yes'` and `'no'` can get past validation.
- Verified with one check — Answering `yes` produced 100% progress and zero remaining checks. Answering `maybe` followed by `no` produced `0.0%` progress and one remaining check.

## Exercise 001.49 · Test a missing local checklist

- Goal — Find out what a reviewer sees if they run DesignLens before creating their local checklist from the tracked example.
- Approach — Temporarily point `open()` at `audit_checks_missing_test.txt` to simulate a missing file without editing the local checklist.
- Verified output — The traceback pointed to the `open()` call on line 10 and ended with `FileNotFoundError: [Errno 2] No such file or directory: 'audit_checks_missing_test.txt'`.
- Learning — A missing file fails at `open()`, before `.read()` and before the empty-text check. An existing empty file opens successfully and `.read()` returns `''`.
- Case-study artefact (pending) — Capture this traceback as the before example for a setup message that tells a reviewer how to create their local checklist.

## Exercise 001.50 · Handle a missing checklist file

- Goal — Tell the reviewer how to restore the default checklist if it is missing and keep the saved report current.
- Approach — Read the checklist inside `try`, assign the recovery message to `report_summary` inside `except FileNotFoundError`, and process the checklist in `else` after a successful read. Write the report outside the conditional so either outcome reaches it.
- Debugging — The first missing-file run printed the message but left the previous report on disk because the write was still inside `else`. Moving the write and assigning the message in `except` fixed the mismatch.
- Verified output — With a missing input, the saved report said `Checklist file is missing. Please restore audit_checks.txt in the project folder.` Restoring the real input and answering `yes` to every prompt replaced that message with `100.0%` progress and zero remaining checks.
- Case-study artefact (pending) — Pair the original traceback from Exercise 001.49 with the new recovery message in the terminal and saved report.

## Exercise 001.51 · Spot an empty checklist entry

- Goal — Check how DesignLens handles a space after a comma and a trailing comma in the checklist file.
- Approach — Save `Page title, Image alt text,` and answer `no` to each prompt. Splitting at commas preserves the leading space on the second name and produces an empty string after the last comma.
- Verified output — The third prompt displayed `<>` where the check name should be. The saved report displayed `Checks remaining: 3` for a file with two named checks.
- Case-study artefact (pending) — Capture the checklist line, the empty prompt, and the remaining count as the before example for cleaning individual entries.

## Exercise 001.52 · Trim check names and skip empty entries

- Goal — Show one prompt per named check, even when the checklist line contains extra spaces or a trailing comma.
- Approach — Split the text into `raw_checks`, then loop over those strings. Trim each one with `.strip()` and append it to `audit_checks` only when it differs from `''`. Count the cleaned list after the loop.
- Verified output — `Page title, Image alt text,` produced two prompts, `Page title` and `Image alt text`. After answering `no` to both, the saved report showed `Checks remaining: 2`.
- Case-study artefact (pending) — Pair this run with Exercise 001.51 to show how the same input went from three prompts, including an empty one, to two named checks.

## Exercise 001.53 · Test a checklist with separators and no names

- Goal — Find out what happens when a file contains commas and spaces but no named checks.
- Approach — Use `, ,` as the checklist and trace the parsing before running the script. Splitting produces `['', ' ', '']`, and trimming and filtering leaves `audit_checks` as `[]`.
- Verified output — Python raised `ZeroDivisionError: division by zero` at the progress calculation because the cleaned checklist had zero checks.
- Case-study artefact (pending) — Capture the input and traceback to show how a file can contain text while yielding no valid checks.

## Exercise 001.54 · Check for valid names after cleaning

- Goal — Show `No audit checks found` when cleaning leaves zero named checks, even if the file contains commas.
- Approach — Finish building `audit_checks` before testing its length. Keep the review loop and progress calculation under `else` so they only run when there are checks to review.
- Debugging — The first edit left the progress calculation in the zero-check branch. Adding the matching `else` separated that calculation from the empty-list message.
- Verified with `, ,` — The saved report contained only `No audit checks found`.
- Verified with `Page title, Image alt text,` — The script showed exactly two prompts. Answering `yes` and then `no` produced `50.0%` progress and one remaining check.
- Case-study artefact (pending) — Pair the division-by-zero traceback with the corrected report for the same input to show the effect of checking the cleaned list.

## Exercise 001.55 · Ask for an optional audit note

- Goal — Give reviewers a chance to record an observation after completing a check.
- Approach — Place an `input()` prompt inside the `'yes'` branch. Use an f-string to name the current check and tell the reviewer they can press Enter to skip the note.
- Verified output — Answering `yes` showed the note prompt. Pressing Enter without typing still completed the check. Answering `no` moved on without showing a note prompt.
- Next step — Keep nonempty notes with their check names and include them in the saved report.

## Exercise 001.56 · Keep notes with their check names

- Goal — Keep each reviewer note attached to its check and skip notes that contain only whitespace.
- Approach — Create `findings` before the review loop. Trim each note with `.strip()`, check that it differs from `''`, and append a formatted string containing the check name and note.
- Verified with two notes — The printed list showed separate notes for `Page title and description` and `Image alt text`, in review order.
- Verified with a spaces-only note — The printed list contained only `Image alt text: Image alt text is vague and not descriptive`.
- Case-study artefact (pending) — Capture the note prompts and the printed list from the spaces-only test to show that the notes are optional and still attached to the right check.

## Exercise 001.57 · Include findings in the saved report

- Goal — Save reviewer notes alongside progress so the report preserves what the reviewer observed.
- Approach — Join the notes with `\n`. When the joined string contains text, use an f-string to keep the existing report and add a `Findings:` heading with one note per line.
- Verified with two notes — The saved report showed the notes for `Page title and description` and `Image alt text` on separate lines, in review order.
- Verified with no notes — The saved report showed `100.0%` progress, zero remaining checks, both completed names, and the completion message. It omitted the `Findings:` heading.
- Case-study artefact (pending) — Pair the two reports to show how observations are preserved when entered and how the report reads when both notes are skipped.

## Exercise 001.58 · Ask where a finding occurs

- Goal — Give reviewers a way to say where they observed a finding so someone else can locate it.
- Approach — Place the optional location `input()` inside `if finding_note != '':`. The prompt appears only after the reviewer enters a finding note.
- Verified output — Skipping the first note produced no location prompt. Entering a note for `Image alt text` triggered the location prompt for that check.
- Next step — Include the entered location alongside its finding in the saved report.

## Exercise 001.59 · Include optional locations in the report

- Goal — Help someone locate an issue while letting the reviewer skip the location when it adds little detail.
- Approach — Build `finding_line` from the check name and note. Trim the location and extend the line only when that location contains text. Append the finished line once.
- Verified without a location — `Page title and description: Page description is absent`.
- Verified with a location — `Image alt text: Image alt text is absent (Location: Home page, hero image)`.
- Case-study artefact (pending) — Capture both finding lines in the same report to show how a location makes a finding easier to follow up on and how a finding reads when the location is skipped.

## Exercise 001.60 · Save an optional suggested follow-up

- Goal — Give reviewers a way to suggest a next action for a finding, with or without a location.
- Approach — Ask for the follow-up after the location block. Trim the response and add a `Follow-up:` line only when it contains text. Append the completed finding once.
- Verified output — The page-description finding included `Location: Homepage` and had no follow-up. The image finding had no location and showed `Follow-up: Add image alt text to the hero image` on the next line.
- Case-study artefact (pending) — Capture the two findings in one report to show how the optional fields help someone locate an issue or act on it.

## Exercise 001.61 · Define the missing-alt check and read sample HTML

- Goal — Define a rule that flags image tags with a missing `alt` attribute and prepare a local test input.
- Approach — Create `sample_page.html` with a filled `alt`, an empty `alt`, and a missing `alt`. Read it as one string in `inspect_html.py` using `with open(...)` and `.read()`.
- Verified output — The terminal printed all three tags and preserved `alt=""` on `divider.png`. The expected finding for the future detector is `team.jpg`, the only tag without the attribute.
- Case-study artefact (pending) — Pair the three sample tags with the detector output once detection is implemented to show which case the rule flags.

## Exercise 001.62 · Import the HTML parser

- Goal — Make Python’s HTML parser available in `inspect_html.py`.
- Approach — Add `from html.parser import HTMLParser` above the existing file-reading code. The import brings the `HTMLParser` name into the script for later use.
- Verified output — Running `python3 inspect_html.py` still printed the same three image tags, confirming that the import succeeded and the file-reading code still ran.

## Exercise 001.63 · Recognise image tags with the HTML parser

- Goal — Verify that Python can recognise individual tags in the sample HTML.
- Approach — Define `TagPrinter` using `HTMLParser`. Give it a `handle_starttag` method that prints the tag name, then create a parser and feed it the file contents.
- Learning — Defining the class prepares the handler. Feeding the parser HTML causes it to call the handler for each opening tag.
- Verified output — Running `python3 inspect_html.py` printed `img` three times, matching the three sample images.

## Exercise 001.64 · Inspect parsed image attributes

- Goal — See how the parser represents a present but empty `alt` attribute and a missing one.
- Approach — In `handle_starttag`, print `attrs` only when `tag == 'img'`. Each entry in the list is a tuple containing an attribute name and its value.
- Verified output — `divider.png` produced `[('src', 'divider.png'), ('alt', '')]`. `team.jpg` produced `[('src', 'team.jpg')]`.
- Learning — An empty `alt` has a tuple with an empty string as its value. A missing `alt` has no tuple named `'alt'`.

## Exercise 001.65 · Collect image attribute names

- Goal — Build a list containing just the attribute names for each image.
- Approach — Start a fresh `attribute_names` list for each image. Loop over `attrs` and use `attribute[0]` to retrieve the name from each tuple, then append it.
- Verified output — `divider.png` produced `['src', 'alt']`, and `team.jpg` produced `['src']`.

## Exercise 001.66 · Warn when an image is missing `alt`

- Goal — Flag image tags without an `alt` attribute while allowing an attribute with an empty value.
- Approach — Check `if 'alt' not in attribute_names:` after collecting the names for the current image. Checking the whole list avoids depending on the order or number of attributes.
- Verified output — The three-image sample printed one warning. `team.jpg` was the only image without `alt`; the warning text did not yet include its filename.
- Case-study artefact (pending) — Pair the three sample tags with the warning to show that a missing attribute triggers the rule and an empty attribute does not.

## Exercise 001.67 · Identify the image in a missing-alt warning

- Goal — Help a reviewer identify the image named by a warning, even when its `src` attribute is absent.
- Approach — Start each image with `image_source = 'unknown source'`. When the attribute name is `'src'`, take its value from index `1` of the tuple. Insert the result into the warning with an f-string.
- Verified output — The sample warning named `'team.jpg'`. A temporary bare `<img>` after it produced a separate warning for `'unknown source'`, confirming the previous source did not carry over.
- Case-study artefact (pending) — Pair the sample tag for `team.jpg` with the warning that names it to show how the automated finding points to a specific image.

## Exercise 001.68 · Collect parser warnings in a list

- Goal — Keep automated warnings available after parsing so they can be included in a report.
- Approach — Define `__init__()` to run the base parser setup with `super().__init__()` and create `self.warnings`. Append each warning inside `handle_starttag`.
- Debugging — `_init_` used one underscore on each side, so it never ran automatically and `parser.warnings` raised `AttributeError`. Renaming it to `__init__` ran the intended setup.
- Verified output — `parser.warnings` was `[]` before `.feed()`. After parsing it contained two warning strings, one for `team.jpg` and one for `unknown source`.

## Exercise 001.69 · Unpack image attribute tuples

- Goal — Make the attribute loop easier to read by naming the two parts of each pair.
- Approach — Assign `attribute_name, attribute_value = attribute` inside the loop and use those names to collect attribute names and pick out the image source.
- Verified output — The warning list still contained `The image 'team.jpg' is missing an alt attribute` and `The image 'unknown source' is missing an alt attribute`.

## Exercise 001.70 · Format automated warnings as text

- Goal — Prepare the collected warnings for a readable report section.
- Approach — After parsing, join `parser.warnings` with `\n` and store the returned string in `warnings_text`.
- Verified output — The warnings for `team.jpg` and `unknown source` appeared on separate lines.
- Learning — When the warning list is empty, joining it returns `''`.

## Exercise 001.71 · Label automated results

- Goal — Make automated results easy to identify and show an explicit message when the missing-`alt` check finds no warnings.
- Approach — Build `automated_summary` with an `Automated checks:` heading. Use `if warnings_text == '':` to choose between the no-warning message and the collected warnings.
- Verified output — The heading appeared above the warnings for `team.jpg` and `unknown source`. With only the images that had `alt` attributes, the script displayed `No missing alt attribute found.` under the heading.
- Case-study artefact (pending) — Pair the two terminal outputs to show how the automated check communicates both outcomes.

## Exercise 001.72 · Return the automated summary from a function

- Goal — Make the automated summary available as a string the audit report can use later.
- Approach — Pass `warnings_text` to `build_automated_summary()`. Both branches assign `automated_summary`, and one `return` after the branches hands the string back to the caller. The caller stores it in `summary` and displays it with `print(summary)`.
- Verified output — The warning run displayed the heading and warnings for `team.jpg` and `unknown source`. The no-warning run displayed `Automated checks:` followed by `No missing alt attribute found.`

## Exercise 001.73 · Return the HTML scan result

- Goal — Give the caller a summary string it can print or use in an audit report.
- Approach — Pass the HTML string into `inspect_html(html_text)`. The function creates a parser, feeds it the HTML, joins the warnings, and returns the result of `build_automated_summary()`.
- Debugging — Accessing `parser` outside the function raised `NameError`. Moving the warning join and summary call inside the function kept them where the parser was available. Adding `print(summary)` after the call displayed the returned text.
- Verified output — `Automated checks:` appeared above the warnings for `team.jpg` and `unknown source`.

## Exercise 001.74 · Keep the sample run behind a main guard

- Goal — Let another script import the HTML inspection function without launching the sample run.
- Approach — Put the sample file read, function call, and print inside `if __name__ == '__main__':`.
- Verified output — The import produced no terminal output. Running the script directly displayed the warnings for `team.jpg` and `unknown source`.
- Observation — Importing the module created `__pycache__/inspect_html.cpython-314.pyc`.

## Exercise 001.75 · Call the HTML inspection from the main script

- Goal — Verify that `main.py` can reuse the HTML inspection function before including its output in the saved report.
- Approach — Import `inspect_html`, read `sample_page.html`, and pass the HTML string to the function. Store the returned string in `automated_summary` and print it before the manual prompts.
- Verified output — `Automated checks:` appeared above the missing-`alt` warnings for `team.jpg` and `unknown source`.

## Exercise 001.76 · Save automated results alongside manual findings

- Goal — Include the missing-`alt` results in `audit_progress.txt` whether or not the reviewer enters a finding note.
- Debugging — Adding the automated summary inside the optional findings block omitted it when notes were skipped. Keeping that assignment and also adding the summary after the block duplicated it when a note was present.
- Approach — Keep the manual findings assignment inside its `if` block and append `automated_summary` once after that block, before writing the file.
- Verified output — The no-note run saved both warnings. The final run with a manual note, location, and follow-up showed one `Automated checks:` heading below `Findings:`, with warnings for `team.jpg` and `unknown source`.
- Case-study artefact (pending) — Capture the final saved report to show a reviewer’s observation and follow-up alongside the two automated warnings.

## Exercise 001.77 · Choose a local HTML file

- Goal — Let reviewers scan their own HTML file and keep the sample available for a quick test.
- Approach — Trim the entered path and use `sample_page.html` when the result is empty. Pass the selected path to `open()`.
- Verified output — Pressing Enter produced the sample warnings for `team.jpg` and `unknown source`. Entering `custom_test.html` saved the missing-`alt` warning for `banner.jpg`.

## Exercise 001.78 · Continue the manual review when HTML is missing

- Goal — Explain why the automated scan was skipped and let the reviewer finish the manual checklist.
- Approach — Catch `FileNotFoundError` from `open()` and assign a message naming the selected file to `automated_summary`. Run the scan in `else` after a successful read.
- Verified output — Entering `missing_page.html` displayed the skipped-scan message and continued to the checklist prompts. The saved report included `Could not find missing_page.html. Automated scan skipped.` alongside the manual results.

## Exercise 001.79 · Name the scanned HTML file in the report

- Goal — Help readers identify which local HTML file produced the automated results.
- Approach — Build `selected_file` from `html_path`. Use an f-string to put that label above the summary returned by `inspect_html(html_text)`.
- Verified output — The saved report showed `HTML file: custom_test.html`, followed by `Automated checks:` and `The image 'banner.jpg' is missing an alt attribute`.
- Case-study artefact (pending) — Capture those three lines together to show how the report connects a warning to its source file.

## Exercise 001.80 · Count automated warnings

- Goal — Show how many automated warnings a reviewer should expect in the report.
- Approach — Count `parser.warnings` with `len()` after `.feed()`. Use an f-string to put the count above the automated results before returning the summary.
- Verified output — The saved report showed `Warnings found: 1` with the warning for `banner.jpg`. With all image tags carrying an `alt` attribute, it showed `Warnings found: 0` and `No missing alt attribute found.`

## Exercise 001.81 · Count the images scanned

- Goal — Count the images inspected so a report can distinguish a page with no images from a page with images and no warnings.
- Approach — Initialise `self.image_count` to `0` in `__init__()` and increment it inside `if tag == 'img':`. Print the count after `.feed()` to verify it.
- Verified output — The sample printed `4`, including the bare `<img>` tag. HTML containing only a paragraph printed `0`.

## Exercise 001.82 · Save the image count in the audit report

- Goal — Show how many image tags the automated scan inspected alongside the warning count.
- Approach — Format `parser.image_count` as `image_count_line` after `.feed()`, then include it above `count_line` in the returned summary.
- Verified output — The sample report showed `Images scanned: 4` and `Warnings found: 2`. The paragraph-only file showed `Images scanned: 0` and `Warnings found: 0`.

## Exercise 001.83 · Explain the zero-image result

- Goal — Tell readers when the HTML scan found no images to inspect.
- Approach — Check `parser.image_count == 0` to choose the no-images message. Use `build_automated_summary(warnings_text)` for pages with images and add both counts after the conditional.
- Verified output — The paragraph-only file showed `No images found in the HTML file.` The sample with three images and zero warnings showed `No missing alt attribute found.`
- Case-study artefact (pending) — Pair the two reports to show why a warning count of zero needs the image count and a clear status message.

## Exercise 001.84 · Keep the fallback for an empty image source

- Goal — Give missing-`alt` warnings a readable source label when `src` is empty.
- Approach — Use `and` to check that the attribute name is `'src'` and its value differs from `''` before replacing `'unknown source'`.
- Verified output — The report contained missing-`alt` warnings for `banner.jpg` and `unknown source`.

## Exercise 001.85 · Test repeated image sources

- Goal — Check whether reviewers can locate individual warnings when two image tags share a source.
- Approach — Scan `duplicate_images.html` with two `<img src="banner.jpg">` tags on separate lines.
- Verified output — The report showed `Images scanned: 2` and `Warnings found: 2`. Both warnings named `banner.jpg` and had identical text.
- Case-study artefact (pending) — Capture the two tags and their identical warnings as the before example for adding line numbers.

## Exercise 001.86 · Add line numbers to missing-alt warnings

- Goal — Help reviewers locate individual image tags that share a source.
- Approach — Unpack `self.getpos()` into `line_number` and `offset`. Include `line_number` in the warning. The offset is zero when a tag starts at the beginning of its line.
- Verified output — The two warnings for `banner.jpg` reported lines 12 and 13.
- Case-study artefact (pending) — Pair the identical warnings from Exercise 001.85 with the line-numbered warnings to show how the reviewer can locate each tag.

## Exercise 001.87 · Add columns to missing-alt warnings

- Goal — Help reviewers locate individual image tags that share a source and a line.
- Approach — Use `column_number = offset + 1` to convert the parser’s zero-based offset to a column that starts at one. Include the column alongside the line in the warning.
- Verified output — Two `banner.jpg` tags on line 12 produced separate warnings at columns 5 and 27.

## Exercise 001.88 · Track whether the HTML contains a title tag

- Goal — Detect whether a `<title>` tag is present before adding a missing-title warning.
- Approach — Set `self.title_found = False` when creating the parser. In `handle_starttag()`, set it to `True` when `tag == 'title'`. Test for titles at the same indentation as the image check.
- Verified output — The parser printed `True` with the title tag present and `False` with it absent.

## Exercise 001.89 · Report a missing title tag

- Goal — Report a missing `<title>` tag whether or not the page contains images.
- Approach — After parsing, append a warning when `parser.title_found` is `False`, before counting or joining warnings. Show the no-images message only when both the image and warning counts are zero.
- Verified output — A page with two images carrying `alt` attributes and no title produced one warning. A paragraph-only file showed `Images scanned: 0`, `Warnings found: 1`, and `The HTML file is missing a title tag.`

## Exercise 001.90 · Update the zero-warning message

- Goal — Make the zero-warning message apply to both the title and image checks.
- Approach — Update the empty `warnings_text` branch in `build_automated_summary()` to display `No automated warnings found on this page.`
- Verification — The first test reached the no-images branch. A second test with a title and one image carrying `alt` showed `Images scanned: 1`, `Warnings found: 0`, and the updated message.

## Exercise 001.91 · Verify both automated rules together

- Goal — Confirm that a single scan records and counts both warning types.
- Approach — Scan a local file containing only `<img src="banner.jpg">` at the start of line 1.
- Verified output — The report showed `Images scanned: 1` and `Warnings found: 2`. The missing-`alt` warning at line 1, column 1 appeared before the missing-title warning.
- Case-study artefact (pending) — Capture the single-tag file beside the saved report to show both rules running in one scan.

## Exercise 001.92 · Test a spaces-only title

- Goal — Check whether the current title rule detects a title that contains only spaces.
- Approach — Scan a local file with `<title>   </title>` and one image with an `alt` attribute.
- Verified output — The report showed `Warnings found: 0` and `No automated warnings found on this page.` The opening tag sets `title_found` to `True`, so the presence check passes.
- Case-study artefact (pending) — Capture the spaces-only title and the zero-warning report as a baseline for checking title text.

## Exercise 001.93 · Collect title text

- Goal — Capture the text between `<title>` and `</title>` for the blank-title check.
- Approach — Set `inside_title` when the opening tag appears and clear it on the closing tag. In `handle_data()`, append text to `title_text` while `inside_title` is true.
- Verified output — The paragraph text `Welcome` stayed out of the collected title. A title containing three spaces printed as `'   '` with `repr()`.

## Exercise 001.94 · Warn when the title text is blank

- Goal — Give reviewers a specific warning for a blank title and a separate warning for a missing title tag.
- Approach — Trim `parser.title_text` with `.strip()`. Keep the missing-title `if` first, then use `elif clean_title == '':` to append a blank-title warning when the tag exists.
- Verified output — Both runs showed one image scanned and one warning. The spaces-only title showed `The HTML title is blank`. Removing the title tag showed `The HTML file is missing a title tag.`
- Case-study artefact (pending) — Pair the spaces-only input with its original zero-warning report and the corrected blank-title warning.

## Exercise 001.95 · Show the page title in the report

- Goal — Let reviewers see the title text that DesignLens collected.
- Approach — Use `if clean_title != '':` to place a labelled title line above the scan counts when the trimmed text contains characters.
- Verified output — A padded title displayed as `Page title: About our team`. A spaces-only title omitted the title line and retained the blank-title warning.

## Exercise 001.96 · Test duplicate title tags

- Goal — Check how the report handles a file with more than one `<title>` tag.
- Approach — Scan a file containing `<title>About us</title>` and `<title>Contact</title>`.
- Verified output — The report displayed `Page title: About usContact` and omitted a duplicate-title warning. Both titles contributed text to the same string.
- Case-study artefact (pending) — Capture the two title tags and the combined report line as a baseline for handling duplicate titles.

## Exercise 001.97 · Count and report duplicate title tags

- Goal — Warn when the parser finds more than one `<title>` tag.
- Approach — Initialise `self.title_count` to `0` and increment it for each opening title tag. After parsing, append the duplicate-title warning when the count exceeds one.
- Verified output — Two title tags produced `Warnings found: 1` and `The HTML file contains multiple title tags`. One title produced `Page title: About us` and `Warnings found: 0`.
- Next step — Keep text from separate title tags from merging in the report.

## Exercise 001.98 · Collect text from the first title only

- Goal — Keep the displayed title readable while still reporting duplicate title tags.
- Approach — Count every opening `<title>` tag, but enable title text collection only when the count reaches `1`.
- Verified output — The two-title file showed `Page title: About us`, `Warnings found: 1`, and `The HTML file contains multiple title tags`.
- Case-study artefact (pending) — Pair the earlier `About usContact` output with the corrected title and duplicate warning.

## Exercise 001.99 · Use the title count to detect a missing title

- Goal — Use one count to detect missing and duplicate title tags.
- Approach — Check `parser.title_count == 0` for a missing title. Keep the blank-title `elif` for cases where a tag exists but its trimmed text is empty. Remove the unused `title_found` flag after verifying both cases.
- Verified output — `<title></title>` produced the blank-title warning. Removing the tag produced `The HTML file is missing a title tag.` The missing-title warning still appeared after removing the flag.

## Exercise 001.100 · Test a blank first title and a valid second title

- Goal — Verify that a later title does not hide a blank first title or prevent the duplicate-title warning.
- Approach — Scan HTML with a spaces-only first title and `Contact` as the second title.
- Verified output — The report showed `Warnings found: 2`, followed by the blank-title warning and the multiple-title warning.

## Exercise 001.101 · Identify the meta description tag

- Goal — Recognise the description among the page's `<meta>` tags.
- Approach — Check that `tag == 'meta'` and that the tuple `('name', 'description')` is in `attrs`.
- Verified output — With a charset tag and a description tag, the terminal printed `Meta description tag found.` once.

## Exercise 001.102 · Track whether a meta description was found

- Goal — Keep the result of the meta description check available after the scan.
- Approach — Initialise `self.description_found` to `False` and set it to `True` when the parser finds the description tag.
- Verified output — Printing the flag after `.feed()` showed `True` with both meta tags and `False` with just the charset tag.

## Exercise 001.103 · Warn when a meta description is missing

- Goal — Tell reviewers when the scanned HTML has no meta description tag.
- Approach — After parsing, append a warning when `parser.description_found == False`, before counting the warnings.
- Verified output — With only the charset meta tag, the report showed `Warnings found: 1` and `The HTML file is missing a meta description tag`. Adding the description tag reduced the count to zero and displayed `No automated warnings found on this page.`
- Case-study artefact (pending) — Pair the two reports to show how adding the description tag changes the scan result.

## Exercise 001.104 · Capture meta description text

- Goal — Store the description text so a later check can detect blank content.
- Approach — Initialise `self.description_text` to `''`. Inside the matching meta description block, unpack each attribute pair and store the value whose name is `'content'`.
- Verified output — `repr(parser.description_text)` displayed `'Meet the DesignLens team.'` for the sample description and `'  '` for the whitespace-only test. The spaces were preserved in the stored string.

## Exercise 001.105 · Warn when a meta description is blank

- Goal — Give reviewers distinct messages for a missing meta description tag and a tag with blank content.
- Approach — Trim `parser.description_text` with `.strip()`. Keep the missing-tag check first and use `elif clean_description == '':` to detect blank content before counting warnings.
- Verified output — A spaces-only description produced `Warnings found: 1` and `The HTML meta description is blank`. Removing the tag also produced one warning, `The HTML file is missing a meta description tag`.
- Case-study artefact (pending) — Pair the two HTML inputs with their report messages to show how the reviewer can tell whether to add a tag or fill in its content.

## Exercise 001.106 · Show the meta description in the report

- Goal — Show the collected description so reviewers can assess how well it describes the page.
- Approach — Add a `Meta description:` line when `clean_description` contains text. Prepend it before the title block prepends `Page title:` so the title appears first.
- Verified output — The saved report displayed `Meta description: Meet the DesignLens team.` below `Page title: About Us`. A direct scan with whitespace-only content omitted the description line and returned the blank-description warning.

## Exercise 001.107 · Test duplicate meta description tags

- Goal — See which description appears in the report when the HTML contains two description tags.
- Approach — Scan a file with `Meet the team.` as the first description and `Get in touch.` as the second. Trace how `=` updates `self.description_text` for each matching tag.
- Verified output — The saved report displayed `Meta description: Get in touch.` and `Warnings found: 0`.
- Case-study artefact (pending) — Capture the two tags alongside the report as a baseline for duplicate-description handling.

## Exercise 001.108 · Count and report duplicate meta descriptions

- Goal — Warn when the scanned HTML contains more than one meta description tag.
- Approach — Initialise `self.description_count` to `0`, increment it for each matching tag, and append a warning after parsing if the count exceeds `1`.
- Verified output — Two description tags produced `Warnings found: 1` and `The HTML file contains multiple meta description tags`. With one tag, the report showed `Meta description: Meet the team.` and `Warnings found: 0`.

## Exercise 001.109 · Keep the first meta description

- Goal — Display the first description while continuing to report duplicate tags.
- Approach — Increment `self.description_count` for every matching tag. Read the tag's `content` only when the count is `1`.
- Verified output — The two-description run displayed `Meta description: Meet the DesignLens team.` and one warning, `The HTML file contains multiple meta description tags`.

## Exercise 001.110 · Use the description count to detect a missing tag

- Goal — Use the description count for both missing-tag and duplicate-tag checks.
- Approach — Replace the missing-description condition with `parser.description_count == 0`. Keep the blank-description `elif` and remove the unused `description_found` assignments after testing.
- Verified output — An empty `content` value produced one blank-description warning. Removing the tag produced one missing-description warning, which still appeared after the old flag was removed.

## Exercise 001.111 · Handle a valueless meta description attribute

- Goal — Report a blank description when a tag includes `content` without a value.
- Debugging — The parser supplied `None` for bare `content`. The previous comparison accepted `None`, and calling `.strip()` on it raised `AttributeError`.
- Approach — Check `attribute_value is not None` before storing the content. For a valueless attribute, the initial empty string remains available for `.strip()`.
- Verified output — Scanning `<meta name="description" content>` displayed `The HTML meta description is blank` under `Automated checks:`.
- Case-study artefact (pending) — Pair the `AttributeError` with the successful warning from the same input.

## Exercise 001.112 · Handle a valueless image source

- Goal — Keep image warnings readable when `src` appears without a value.
- Approach — Assign `image_source` only when the attribute name is `'src'` and its value differs from both `''` and `None`. Otherwise, keep the initial `unknown source` label.
- Verified output — `<img src>`, `<img src="">`, and `<img src="banner.jpg">` produced source labels `unknown source`, `unknown source`, and `banner.jpg`, in that order.

## Exercise 001.113 · Handle a whitespace-only image source

- Goal — Show `unknown source` when `src` contains only whitespace.
- Approach — Check `attribute_value is not None` before calling `.strip()`. Use the trimmed value to test for text and keep the original value for the warning when it contains text.
- Verified output — The refreshed report labelled the bare `src` on line 14 and the whitespace-only `src` on line 15 as `unknown source`. It named `banner.jpg` on line 16.

## Exercise 001.114 · Recognize mixed-case meta description names

- Goal — Recognize `name="Description"` as a meta description and preserve the original `content` text.
- Approach — For each meta tag, check its attributes and set `is_description` when the lowercase `name` value matches `description`. After that loop, count a matching tag once and read the first description's content.
- Debugging — Checking the flag before scanning the attributes skipped the block because the flag still held `False`. Moving the flag check after the loop made the count and content capture reachable.
- Verified output — The saved report showed `Meta description: Meet the team` and only the three image warnings. A direct parser check counted zero descriptions for a charset-only tag and one for a charset tag followed by a mixed-case description tag.

## Exercise 001.115 · Detect the page language attribute

- Goal — Track whether an opening `<html>` tag has a `lang` attribute.
- Approach — Initialise `self.lang_found` to `False`. For an `html` tag, loop over the attribute pairs and assign `True` when the attribute name is `lang`.
- Debugging — `self.lang_found == True` compared values without updating the flag. Changing `==` to `=` stored the new value.
- Verified output — `<html lang="en">` printed `True`. Plain `<html>` printed `False`.

## Exercise 001.116 · Warn when the page language attribute is missing

- Goal — Tell reviewers when the scan finds no `lang` attribute on an opening `<html>` tag.
- Approach — After parsing, append a warning when `parser.lang_found == False`. Do this before counting the warnings.
- Verified output — Plain `<html>` produced `No lang attribute found on the HTML tag.` Adding `lang="en"` cleared the warning and reduced the total by one.

## Exercise 001.117 · Capture the page language value

- Goal — Store the `lang` value so the scanner can check whether it is blank.
- Approach — Initialise `self.lang_value` to `''`. Mark `lang` as present when its attribute name matches, and store its value only when it is not `None`.
- Verified output — `<html lang="en-Gb">` printed `'en-Gb'`. Bare `<html lang>` printed `True` for presence and `''` for the stored value.

## Exercise 001.118 · Warn when the page language value is blank

- Goal — Give reviewers distinct warnings for an absent `lang` attribute and a blank value.
- Approach — Trim `parser.lang_value` with `.strip()` and check for an empty string in `elif`, after checking whether the attribute is missing.
- Verified output — A direct scan of `<html lang="   ">` reported `The lang attribute value is empty`. A direct scan of plain `<html>` reported `The HTML tag is missing a lang attribute`.

## Exercise 001.119 · Show the declared page language

- Goal — Show reviewers the language value declared in the HTML.
- Approach — When `clean_lang` contains text, prepend a `Page language:` line above the scan counts, before adding the title and description lines.
- Verified output — The report showed `Page language: en-Gb`. A spaces-only value omitted the language line and kept the blank-language warning.

## Exercise 001.120 · Distinguish a missing HTML tag from a missing language attribute

- Goal — Give reviewers a warning that matches whether the opening `<html>` tag is absent or has no `lang` attribute.
- Approach — Set `self.html_tag_found` before looping over attributes so plain `<html>` counts as present. Check for a missing tag first, then use `elif` for the missing and blank language cases.
- Verified output — With no opening tag, the report showed `No opening <html> tag found`. Adding plain `<html>` changed that warning to `The HTML tag is missing a lang attribute`. Both runs also reported the missing title and meta description.

## Exercise 001.121 · Count top-level headings

- Goal — Count opening `<h1>` tags as a foundation for a missing-heading warning.
- Approach — Initialise `self.h1_count` to `0` and increment it only when `handle_starttag()` receives `'h1'`.
- Verified output — One `<h1>` and two `<h2>` tags printed `1`. Three `<h2>` tags printed `0`.

## Exercise 001.122 · Warn when there is no H1 heading

- Goal — Tell reviewers when the scan finds no `<h1>` tag.
- Approach — After parsing, append `No <h1> heading found in the HTML file.` when `parser.h1_count == 0`, before counting warnings.
- Verified output — With one `<h1>` and two `<h2>` tags, the report showed one warning and omitted the missing-heading message. Changing the `<h1>` to `<h2>` added the missing-heading message and raised the total to two.

## Exercise 001.123 · Collect H1 text

- Goal — Capture heading text for a future blank-heading check.
- Approach — Initialise `inside_h1` to `False` and `h1_text` to `''`. Set the flag on `<h1>`, clear it on `</h1>`, and append `data` while the flag is true.
- Debugging — The opening heading had set `inside_title` to `True`. Setting `inside_h1` there enabled heading text collection.
- Verified output — The debug print displayed `'About Our Company'` and excluded the following paragraph text, `Welcome`.

## Exercise 001.124 · Warn when the only H1 is blank

- Goal — Tell reviewers when a page's only `<h1>` contains no text after trimming.
- Approach — Store `parser.h1_text.strip()` in `clean_h1`. After the missing-heading branch, check that the page has exactly one `<h1>` and that `clean_h1 == ''` before appending the blank-heading warning.
- Verified output — A spaces-only `<h1>` triggered the warning. Replacing the spaces with `About us` cleared it and reduced the warning count by one.

## Exercise 001.125 · Store each H1 separately

- Goal — Keep each heading's text available for an individual blank-heading check.
- Approach — Initialise `self.h1_headings` as an empty list, reset `self.h1_text` at each opening `<h1>`, and append it when the closing tag appears.
- Verified output — The two-heading sample first printed `['About Us  ', 'Welcome']`. Replacing the first heading's text with three spaces printed `['   ', 'Welcome']`.

## Exercise 001.126 · Check each H1 for blank text

- Goal — Detect blank headings individually, including on pages with multiple `<h1>` tags.
- Approach — Loop over `parser.h1_headings`, trim each heading, and append a warning when its trimmed text is empty. The loop replaces the single-heading blank check.
- Verified output — A spaces-only heading followed by `Welcome` produced one blank-heading warning. Replacing `Welcome` with spaces produced two blank-heading warnings.

## Exercise 001.127 · Locate blank H1 headings

- Goal — Help reviewers locate each blank heading, including when two share a line.
- Approach — Save `self.getpos()` when `<h1>` opens. When it closes, store the text and opening position together. Unpack the position and add one to its offset for the warning's column.
- Verified output — Two blank headings on line 13 produced warnings at columns 1 and 13.

## Exercise 001.128 · Handle an unmatched closing H1 tag

- Goal — Let the scan continue when it encounters `</h1>` without an open heading.
- Approach — In `handle_endtag()`, save the heading only when `tag == 'h1' and self.inside_h1` is true. This ensures the opening position was set before it is used.
- Verified output — A stray closing tag alone left the heading count at zero and produced the missing-H1 warning. Adding one blank heading produced one blank-heading warning at line 2, column 1.
