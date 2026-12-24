# HANDOFF — Shreyas-AI-Skills

State, next step and blockers only (plus a CHECKPOINT at the top). Gotchas, bugs, failed attempts and fixes go in `docs/KNOWN-ISSUES.md`.
Keep under 60 lines. Replace old content; git keeps the history.

## CHECKPOINT 2026-12-24 — Sprint 2
Built: scored clip picking with a review pass; pause and filler cuts; hook title, progress bar, number highlighting.
Please test: 1. New session, `/ai-video:clip` on a real talking video — expect a title card for 3 s, a bottom bar, and tight cuts that do not clip words.
Need from you: nothing blocking.
Next sprint (proposed): none.

## Start line (owner pastes this to run a sprint unattended)

```
/goal Every task in the current sprint of TODO.md is ticked with evidence and the sprint's Done-when checks pass in shown output, or a CHECKPOINT or BLOCKED entry for the owner is at the top of HANDOFF.md. Stop after 40 turns.
```

**Open a new session for every sprint, on Sonnet or Opus (not the top model).** A long session re-reads itself every turn and is the biggest cost.

If `/goal` is not available: type `/sprint` (this repo's own skill — works in cloud sessions too).

## State (2026-12-24)

- Sprint: 2 finished and pushed; 3 in progress (T1, T2 split screen done; T3–T5 open)
- Builds: n/a · Tests: 30 engine tests pass · Remotion render path changed but not rendered

## Next step

Sprint 3 T3: the R8 gap table, shown to the owner, then T4–T5. Push when done: the owner asked for pushes on this work.
Still untested by the owner: the CHECKPOINT test above (only a generated test video was used, with no face and made-up word times). Split screen was only run on a composite two-face still; it needs a real two-person podcast.
Parked: plugin lists in README and SKILLS-SETUP differ (`TODO.md` → Parking lot).

## Blocked / waiting on owner

- none
