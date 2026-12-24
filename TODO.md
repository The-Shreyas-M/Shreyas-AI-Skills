# TODO — Shreyas-AI-Skills

Rules: top to bottom. Every task cites an R-id and has a check. Tick with one line of evidence.
Every task carries a tag: `[oc]` = a free model via `opencode run` writes it (the default), `[me]` = orchestrator, `[tool]` = orchestrator with its own tool (browser, image viewing). See `docs/WORKFLOW.md` → Routing.
This file holds the **current sprint only**; the rest are one-line milestones. A finished sprint moves to `docs/sprints/archived-sprints.md` (WORKFLOW → "Sprint end").

## Sprint 2 — clip quality (R6)

- [ ] T1 [oc] R6 pause and filler removal (`tighten.py`, `cut.py`) — check: engine tests
- [ ] T2 [oc] R6 hook title, progress bar, number highlight (`plan.py`, `edit.py`, `Clip.tsx`) — check: engine tests, test render
- [ ] T3 [me] R6 picking rubric, review pass, skill docs — check: diff review

**Done when:** engine tests pass, a test render shows title and bar, `claude plugin validate .` passes.

## Later milestones (not planned yet)

- none

## Parking lot (ideas with no R-id — not built unless the owner adds them to SPEC)

- README / SKILLS-SETUP plugin lists differ (SKILLS-SETUP omits ai-video).
