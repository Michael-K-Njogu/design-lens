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
