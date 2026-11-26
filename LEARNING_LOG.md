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
