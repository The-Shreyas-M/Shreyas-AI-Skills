# KNOWN ISSUES — Shreyas-AI-Skills

Read every session. Gotchas, open bugs, failed attempts and fixes. One line each, newest first, max ~60 lines.

`date | symptom -> cause -> fix -> test that guards it`

- Open bug: fix = `OPEN`. Unknown cause: `?`. Hardware/UI: test = `manual: <steps and expected result>`. Tooling trap: fix = the workaround, test = `none`.
- Over 60 lines: delete the oldest fixed lines that an automated test guards (git keeps them). Never delete an OPEN bug or a trap that can still happen.

- 2026-12-24 | hook or title text hidden behind app buttons -> split-screen hook at y=120 and Shorts title at y=70 sat in the top 220 px -> both at y=230 -> clip-video tests/test_split_plan.py (hook); Shorts title: manual: render a Short, the title starts below 220 px
- 2026-12-24 | every free `opencode/*` model answers "Free usage limit reached" and omniroute free models "Model is unavailable" -> one shared free quota -> wait for the reset, or do a small task yourself -> none
- 2026-12-24 | `python run.py` in the repo's engine folder stops at 'First run setup' -> engines run only from the installed copy (it holds `.venv`) -> run `install_engines.py`, then run from `~/.claude/tools/video/clip-video`; unit tests run in the repo with that `.venv` python -> none
- 2026-12-07 | default worker model `opencode/beam-free` returned "Model unavailable" -> no longer listed by `opencode models` -> default is `opencode/big-pickle` (no vision) -> manual: `opencode models` lists the default named in the template WORKFLOW
- 2026-12-07 | a plugin change is not picked up, or unpushed edits are already live -> if the marketplace is added from a local directory, plugins load from that folder's working tree -> check `claude plugin marketplace list`; keep that folder clean and fast-forward it after a push -> manual: installed version equals the new commit
