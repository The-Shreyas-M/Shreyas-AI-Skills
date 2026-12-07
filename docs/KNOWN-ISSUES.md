# KNOWN ISSUES — Shreyas-AI-Skills

Read every session. Gotchas, open bugs and fixes. One line each, newest first, max ~60 lines.

`date | symptom -> cause -> fix -> test that guards it`

- Open bug: fix = `OPEN`. Unknown cause: `?`. Hardware/UI: test = `manual: <steps and expected result>`. Tooling trap: fix = the workaround, test = `none`.
- Over 60 lines: delete the oldest fixed lines that an automated test guards (git keeps them). Never delete an OPEN bug or a trap that can still happen.

- 2026-12-07 | default worker model `opencode/beam-free` returns "Model unavailable" -> not in `opencode models` -> OPEN (use `opencode/big-pickle`; changing the template default needs the owner's yes) -> none
- 2026-12-07 | a pushed plugin change is not picked up by `claude plugin update` -> the marketplace may be a local directory source (the main checkout), not GitHub -> fast-forward that checkout first, check with `claude plugin marketplace list` -> manual: installed version equals the new commit
