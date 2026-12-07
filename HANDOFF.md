# HANDOFF — Shreyas-AI-Skills

State, next step and blockers only (plus a CHECKPOINT at the top). Gotchas, bugs, failed attempts and fixes go in `docs/KNOWN-ISSUES.md`.
Keep under 60 lines. Replace old content; git keeps the history.

## CHECKPOINT 2026-12-07 — Sprint 1
Built: KNOWN-ISSUES and sprint archive; bug discipline; context guard at 150k.
Please test: 1. Start a new session in an existing project and run `/new-project:continue` — expect `docs/KNOWN-ISSUES.md` to appear and gotchas to move out of HANDOFF.
Need from you: nothing blocking.
Next sprint (proposed): none.
Skill improvements: default worker model changed to `opencode/big-pickle` (approved and applied).

## Start line (owner pastes this to run a sprint unattended)

```
/goal Every task in the current sprint of TODO.md is ticked with evidence and the sprint's Done-when checks pass in shown output, or a CHECKPOINT or BLOCKED entry for the owner is at the top of HANDOFF.md. Stop after 40 turns.
```

**Open a new session for every sprint, on Sonnet or Opus (not the top model).** A long session re-reads itself every turn and is the biggest cost.

If `/goal` is not available: type `/sprint` (this repo's own skill — works in cloud sessions too).

## State (2026-12-07)

- Sprint: 1 finished and archived; no current sprint
- Builds: n/a · Tests: pass · Deployed: plugins on main, installed versions checked current 2026-12-07

## Next step

Nothing planned. For a change, run `/sprint <change>` from the main project folder (not an old worktree).
Still untested by the owner: the CHECKPOINT test above.
Parked: plugin lists in README and SKILLS-SETUP differ (`TODO.md` → Parking lot).

## Blocked / waiting on owner

- none
