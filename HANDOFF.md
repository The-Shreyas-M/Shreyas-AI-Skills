# HANDOFF — Shreyas-AI-Skills

State, next step and blockers only (plus a CHECKPOINT at the top). Gotchas, bugs, failed attempts and fixes go in `docs/KNOWN-ISSUES.md`.
Keep under 60 lines. Replace old content; git keeps the history.

## CHECKPOINT 2026-12-24 — Sprints 2 and 3
Built: scored clip picking, pause/filler cuts, hook title, progress bar; split screen for two people; one quality guide for every ai-video route; the main-video Shorts now cut pauses and highlight numbers.
Please test, in a new session: 1. `/ai-video:clip` on a real two-person podcast: both faces in the two halves, no cut-off heads. 2. `/ai-video:shorts` on a real talking video: tight cuts that do not clip words, title below the app buttons.
Need from you: the results. Then Sprint 3 is archived.
Next sprint (proposed): none.

## Start line (owner pastes this to run a sprint unattended)

```
/goal Every task in the current sprint of TODO.md is ticked with evidence and the sprint's Done-when checks pass in shown output, or a CHECKPOINT or BLOCKED entry for the owner is at the top of HANDOFF.md. Stop after 40 turns.
```

**Open a new session for every sprint, on Sonnet or Opus (not the top model).** A long session re-reads itself every turn and is the biggest cost.

If `/goal` is not available: type `/sprint` (this repo's own skill — works in cloud sessions too).

## State (2026-12-24)

- Sprint: 3 all tasks ticked, waiting for the owner's real-footage test before archiving
- Builds: n/a · Tests: clip engine 30 pass, Shorts engine 4 pass · Remotion render path changed but not rendered

## Next step

After the owner answers the CHECKPOINT: fix what they report, then run the sprint-end steps (archive Sprint 3).
Parked: plugin lists in README and SKILLS-SETUP differ (`TODO.md` → Parking lot).

## Blocked / waiting on owner

- none
