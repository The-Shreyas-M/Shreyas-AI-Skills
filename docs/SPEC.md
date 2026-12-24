# SPEC — Shreyas-AI-Skills

Living document. Always the current truth; history is in `DECISIONS.md` and git.

## 1. Summary
A public library of Claude Code skills. Plugins `new-project`, `iot-engineer`, `ai-video`; standalone skills `gitcp`, `one-file-launch-guide`, `scrollytelling-portfolio-builder`.

## 2. The 2-minute demo
Add the marketplace, install a plugin, run its slash command (see `README.md`).

## 3. Requirements

| Id | Requirement (testable) | Priority | Done when |
|---|---|---|---|
| R0 | The existing plugins and skills install and run (exists) | Must | done |
| R1 | Template has `docs/KNOWN-ISSUES.md` (max ~60 lines, newest first, read every session); HANDOFF holds only state, next step, blockers | Must | scaffold shows both |
| R2 | TODO holds only the current sprint; at sprint end knowledge is copied out, then the sprint is archived, in WORKFLOW, `/sprint` and `continue` | Must | sample sprint-end run |
| R3 | Every bug fixed gets a regression test or written manual check and a KNOWN-ISSUES line; a task is done only when its check passes in shown output | Must | in WORKFLOW quality guard and brief format |
| R4 | Context guard warns at 150k | Must | fires at 150000, silent at 149999 |
| R5 | No hard rule leaves the always-read files; template `CLAUDE.md` under 1k tokens | Must | diff review, size check |
| R6 | `ai-video` clips: scored picking rubric with a second review pass and per-platform copy; pauses and filler words cut; on-screen hook title; progress bar; numbers highlighted | Must | engine tests pass; a test render shows the title and bar |
| R7 | `ai-video:clip`: two-person podcast shots render as a split screen, one speaker per half | Must | test render of a two-face shot shows both faces |
| R8 | The R6 quality methods (scored hooks, review pass, hook title, dead-air cuts, platform copy) applied across the other `ai-video` skills where they fit | Must | per-skill table of applied / not applicable; checks pass |

## 4. Non-goals
- No new dependencies or build system.
- No weakening of delegation, approval, privacy or one-sprint-per-session rules.
- No personal or knowledge-base content in this repo.

## 9. Constraints
Public repo. Plugins must keep working on Windows (Git Bash) for the shell hooks.

## 12. Open questions
- none
