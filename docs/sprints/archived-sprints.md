# Archived sprints — Shreyas-AI-Skills

History only: **never read this by default.** Newest first. Anything still useful was copied to `docs/KNOWN-ISSUES.md` or `docs/DECISIONS.md` before archiving.

## Sprint 2 — clip quality (R6)

- [x] T1 [oc] R6 pause and filler removal (`tighten.py`, `cut.py`) — 14 engine tests OK; test cut removed 2.4 s
- [x] T2 [oc] R6 hook title, progress bar, number highlight (`plan.py`, `edit.py`, `Clip.tsx`) — test render frames show card and bar; Remotion not rendered
- [x] T3 [me] R6 picking rubric, review pass, skill docs — diff reviewed

**Done when:** engine tests pass, a test render shows title and bar, `claude plugin validate .` passes.

Archived 2026-12-24.

## Sprint 1 — new-project uses fewer tokens and produces fewer bugs — 2026-12-07

- [x] T1 [me] (R1) KNOWN-ISSUES template, HANDOFF without gotchas — check: scaffold a throwaway project — evidence: both files present as described
- [x] T2 [me] (R2) sprint archive in WORKFLOW, `/sprint`, `continue`, adopt, flow — check: a free model follows the written sprint-end steps on a sample TODO — evidence: gotcha in KNOWN-ISSUES, sprint in archived-sprints.md, gone from TODO
- [x] T3 [me] (R2) `continue` refresh for old projects — check: run its shell block twice on an old-shape scaffold — evidence: new files created, existing content kept ; free model followed the knowledge-homes steps on that scaffold, gotchas migrated and finished sprint archived
- [x] T4 [me] (R3) bug discipline in quality guard and brief format — check: diff review — evidence: both sections updated
- [x] T5 [me] (R4) context guard at 150k — check: fake transcripts — evidence: silent at 149999, fires at 150000
- [x] T6 [me] (R5) hard rules stay; size — check: removed-line review, `wc -c` — evidence: nothing dropped; template CLAUDE.md 2903 bytes (~730 tokens)

**Done when:**
- `claude plugin validate .` passes — passed (version/author warnings only)
- Pushed with the gitcp privacy check, and the installed `new-project` plugin is at the new commit — pushed to main; installed version updated and its context guard reads 150000
