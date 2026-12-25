# DesignLens

DesignLens is a learning-driven Python project that aims to help reviewers run UX and accessibility audits and document what they find. The goal is to give reviewers a consistent starting checklist and a shareable record of what they reviewed, what they found, and what still needs attention.

The current prototype is a **terminal-based manual checklist**. Reviewers inspect the page themselves, decide whether each check passes, and use DesignLens to record which checks they’ve completed.

## Quick start

You’ll need Python 3. The prototype uses the standard library and requires no additional packages.

1. Open a terminal in the project folder, where `main.py` and `audit_checks.txt` are located.
2. Run `python3 main.py`. `python3` starts the interpreter and `main.py` tells it which script to run.
3. Answer `yes` to mark a check complete or `no` to leave it open. The script prompts again if it doesn’t recognise the answer.
4. Open `audit_progress.txt` in the project folder to see the result. Each run replaces the previous report.

Edit [`audit_checks.txt`](audit_checks.txt) to customise the checklist. Separate check names with commas. The script trims surrounding whitespace and skips blank entries. If the file is missing or contains no named checks, the report explains the issue.

### Example report

This report comes from answering `yes` for `Page title and description` and `no` for `Image alt text`.

```text
Audit progress: 50.0%
Checks remaining: 1
Completed checks: Page title and description
Remaining checks: Image alt text
```

## Roadmap

See [ROADMAP.md](ROADMAP.md) for individual tasks and their progress.

| Milestone | Progress | Outcome |
| --- | --- | --- |
| Python foundations | Complete | Set up the project and used strings, lists, conditionals, and loops to build the first checklist. |
| Manual checklist and progress report | Complete | Load check names from a text file, ask about each check, and save completed and remaining items with a progress count. |
| Input and file handling | Complete for the current checklist format | Retry unrecognised answers, handle missing files, and exclude blank entries before calculating progress. |
| Learning case study | In progress | Document decisions, debugging, and verified outputs in the learning log. Collect selected screenshots and before-and-after examples for the case study. |
| Findings and evidence | Complete | Save reviewer notes with their check names and include locations and suggested follow-ups when provided. |
| Automated page checks | In progress | Scan a reviewer-selected local HTML file for missing `alt` attributes and save the warnings alongside the manual review. Press Enter at the path prompt to use the included sample. |

## Learning and case study

DesignLens is also a record of learning Python through product development. The [learning log](LEARNING_LOG.md) traces the work from running the first script to building an interactive checklist. It records what was tried, how bugs were diagnosed, and which outputs were verified.
