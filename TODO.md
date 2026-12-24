# TODO — Shreyas-AI-Skills

Rules: top to bottom. Every task cites an R-id and has a check. Tick with one line of evidence.
Every task carries a tag: `[oc]` = a free model via `opencode run` writes it (the default), `[me]` = orchestrator, `[tool]` = orchestrator with its own tool (browser, image viewing). See `docs/WORKFLOW.md` → Routing.
This file holds the **current sprint only**; the rest are one-line milestones. A finished sprint moves to `docs/sprints/archived-sprints.md` (WORKFLOW → "Sprint end").

## Sprint 3 — split screen and quality across ai-video (R7, R8)

- [x] T1 [me] R7 design split screen: `clipper/reframe.py` keeps only the largest face per shot; add a `split` mode (two steady faces, top/bottom crops in `shot_filter`), caption position at the seam, no face-centred punch-in that cuts a head off — check: design note in DECISIONS — evidence: DECISIONS 2026-12-24
- [x] T2 [oc] R7 implement it with tests — check: engine tests, rendered frame shows both faces (needs real two-person footage for the final check) — evidence: 30 tests OK; cut+edit on a composite two-face video gave 2 split shots, both faces in frame
- [x] T3 [me] R8 gap table for `skills/{start,shorts,faceless,post,clip}` and `engines/{shorts-from-main-video,studio,scripts}` against R6: already has / add / not applicable — check: table shown to owner — evidence: shown 2026-12-24, gaps listed in HANDOFF
- [x] T4 [me] R8 one shared reference (hook rubric, review pass, hook title, platform copy) that the skills point to, instead of copies — check: diff review — evidence: engines/scripts/quality.md plus pointers, `claude plugin validate .` passed
- [x] T5 [me] R8 engine changes from T3, main-video Shorts first — check: tests and a test render — evidence: 4 tests OK; test render 4.5 s cut vs 6.5 s kept, numbers highlighted (free workers out of quota, so done by the orchestrator)

**Done when:** tests pass, test renders show the split screen and the main-video changes, `claude plugin validate .` passes.

## Later milestones (not planned yet)

- none

## Parking lot (ideas with no R-id — not built unless the owner adds them to SPEC)

- README / SKILLS-SETUP plugin lists differ (SKILLS-SETUP omits ai-video).
