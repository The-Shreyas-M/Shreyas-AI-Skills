# DECISIONS — Shreyas-AI-Skills

One line each, newest first: `date — decision or change — why`. Change requests from the owner go here too.

- 2026-12-24 — Quality rules live in `engines/scripts/quality.md` (installed with the engines); skills point to it instead of copying. The Shorts engine carries its own copy of `tighten.py` because engines install separately.
- 2026-12-24 — Owner asked for split screen on two-person podcasts, and the same quality and virality methods across all `ai-video` skills (R7, R8).
- 2026-12-24 — Clip engine adopts ideas from the MIT project Clipmint (rubric, review pass, hook title, pause and filler cuts, progress bar) — owner asked for the best parts; our reframing, transcription, loudness and caption style stay.
- 2026-12-07 — Default worker model is `opencode/big-pickle` (text only, no vision) — `beam-free` is no longer available.
- 2026-12-07 — HANDOFF template stays slim (state, next step, blockers); failed attempts go to KNOWN-ISSUES — chosen by the owner over a six-section handoff.
- 2026-12-07 — Skill rule wording is written by the orchestrator, not a free-model worker — the wording is the design, and a brief would have to contain it verbatim.
- 2026-12-07 — `TODO.md` holds only the current sprint; the next one is proposed in the checkpoint — smaller file read every session.
- 2026-12-07 — Sprint archive is one file, `docs/sprints/archived-sprints.md`, never read by default.
- 2026-12-07 — Repo brought under the new-project workflow.
- 2026-12-24 — ai-video split screen: a shot with two steady faces too far apart for one 9:16 crop renders as top/bottom 9:8 panels (left speaker on top), no camera zoom, captions at the seam (y=960), hook title at y=230 (below the 220 px app zone; top face sits lower to clear it); faces that fit one crop are framed together; opt out with --no-split or "split": false.
