# HANDOFF — Shreyas-AI-Skills

State, next step and blockers only (plus a CHECKPOINT at the top). Gotchas, bugs, failed attempts and fixes go in `docs/KNOWN-ISSUES.md`.
Keep under 60 lines. Replace old content; git keeps the history.

## CHECKPOINT 2026-12-07 — Sprint 1
Built: KNOWN-ISSUES and sprint archive; bug discipline; context guard at 150k.
Please test: 1. Start a new session in an existing project and run `/new-project:continue` — expect `docs/KNOWN-ISSUES.md` to appear and gotchas to move out of HANDOFF.
Need from you: nothing blocking.
Next sprint (proposed): replace the unavailable default worker model.
Skill improvements — need your OK: 1. new-project → template, skills and `references/free-models.md` → change the default from `opencode/beam-free` (not listed by `opencode models`) to a listed model such as `opencode/big-pickle` (text only, no vision).

## Start line (owner pastes this to run a sprint unattended)

```
/goal Every task in the current sprint of TODO.md is ticked with evidence and the sprint's Done-when checks pass in shown output, or a CHECKPOINT or BLOCKED entry for the owner is at the top of HANDOFF.md. Stop after 40 turns.
```

**Open a new session for every sprint, on Sonnet or Opus (not the top model).** A long session re-reads itself every turn and is the biggest cost.

If `/goal` is not available: type `/sprint` (this repo's own skill — works in cloud sessions too).

## State (2026-12-07)

- Sprint: 1 finished and archived
- Builds: n/a · Tests: pass · Deployed: pushed to main, plugin updated

## Next step

Owner answers the CHECKPOINT.

## Blocked / waiting on owner

- none
