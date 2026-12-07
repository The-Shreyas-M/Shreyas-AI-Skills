# HANDOFF — {{PROJECT_NAME}}

Keep under 60 lines. Replace old content; git keeps the history.

## Start line (owner pastes this to run a sprint unattended)

```
/goal Every task in the current sprint of TODO.md is ticked with evidence and the sprint's Done-when checks pass in shown output, or a CHECKPOINT or BLOCKED entry for the owner is at the top of HANDOFF.md. Stop after 40 turns.
```

**Open a new session for every sprint, on Sonnet or Opus (not the top model).** A long session re-reads itself every turn and is the biggest cost.

If `/goal` is not available: type `/sprint` (this repo's own skill — works in cloud sessions too).

## Goal

{{One or two lines: what this project/sprint is for and what "done" looks like. Rewrite only if the goal changes.}}

## Where things stand ({{date}})

- Sprint: 1 · Last finished task: none
- Builds: {{yes/no}} · Tests: {{pass/fail/none}} · Deployed/flashed: {{no}}
- {{One line on the overall status: working / half-built / blocked.}}

## Files involved

- {{path — what it does / why it matters this sprint}}

## What changed (this session)

- {{Tasks finished, files added or edited, decisions taken. Replace each session; git has the history.}}

## What failed and why

- {{Each failed attempt: what was tried, the error or evidence, the cause (or "cause unknown"), so the next session does not repeat it. "none" if nothing failed.}}

## Next steps

1. {{The exact next action, specific enough to start without thinking.}}
2. {{Then this.}}

## Blocked / waiting on owner

- none

## Gotchas found so far

- {{environment or tooling traps a fresh session would hit again}}
