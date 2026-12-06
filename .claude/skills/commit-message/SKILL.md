---
name: commit-message
description: How to write git commit messages in this repository. Use whenever creating a git commit.
---

# Commit message format

- A single line, no body
- Imperative mood ("Add", "Fix", "Remove", not "Added" or "Fixes")
- First letter capitalized
- No trailing period
- Normal English sentence, not telegraph style: keep articles and prepositions

## Examples

Good:

- `Fix sending emails with Celery`
- `Add screenshots to the README`
- `Do not save the Google callback to browser history`

Bad:

- `fixed email sending.` (past tense, lowercase, trailing period)
- `Fix celery emails` (telegraph style)
- `Add README screenshots, update deps` (telegraph style, unrelated changes in one line)
