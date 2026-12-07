# TODO — Shreyas-AI-Skills

Rules: top to bottom. Every task cites an R-id and has a check. Tick with one line of evidence.
Every task carries a tag: `[oc]` = a free model via `opencode run` writes it (the default), `[me]` = orchestrator, `[tool]` = orchestrator with its own tool (browser, image viewing). See `docs/WORKFLOW.md` → Routing.
This file holds the **current sprint only**; the rest are one-line milestones. A finished sprint moves to `docs/sprints/archived-sprints.md` (WORKFLOW → "Sprint end").

## Sprint 1 — new-project uses fewer tokens and produces fewer bugs  ← current

- [x] T1 [me] (R1) KNOWN-ISSUES template, HANDOFF without gotchas — check: scaffold a throwaway project — evidence: both files present as described
- [x] T2 [me] (R2) sprint archive in WORKFLOW, `/sprint`, `continue`, adopt, flow — check: a free model follows the written sprint-end steps on a sample TODO — evidence: gotcha in KNOWN-ISSUES, sprint in archived-sprints.md, gone from TODO
- [x] T3 [me] (R2) `continue` refresh for old projects — check: run its shell block twice on an old-shape scaffold — evidence: new files created, existing content kept ; free model followed the knowledge-homes steps on that scaffold, gotchas migrated and finished sprint archived
- [x] T4 [me] (R3) bug discipline in quality guard and brief format — check: diff review — evidence: both sections updated
- [x] T5 [me] (R4) context guard at 150k — check: fake transcripts — evidence: silent at 149999, fires at 150000
- [x] T6 [me] (R5) hard rules stay; size — check: removed-line review, `wc -c` — evidence: nothing dropped; template CLAUDE.md 2903 bytes (~730 tokens)

**Done when:**
- `claude plugin validate .` passes
- Pushed with the gitcp privacy check, and the installed `new-project` plugin is at the new commit

## Later milestones (not planned yet)

- none

## Parking lot (ideas with no R-id — not built unless the owner adds them to SPEC)

- README / SKILLS-SETUP plugin lists differ (SKILLS-SETUP omits ai-video).
