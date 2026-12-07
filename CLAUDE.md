# Shreyas-AI-Skills

Public Claude Code skills: three plugins and three standalone skills, installed from this repo.

**Type:** skill / plugin library · **Stage:** in use · **Runs:** local

## Start here (every session)

1. Read `docs/WORKFLOW.md` — the build method. Follow it exactly. **Workers are free models through `opencode run` (default `opencode/big-pickle`, which has no vision); that is what "delegate" and "subagent" mean in this project. The Agent tool (Claude subagents) is blocked by a hook except for the three exceptions in WORKFLOW → Routing. Run sprints on Sonnet or Opus, one sprint per session.**
2. Read `HANDOFF.md`, `TODO.md` (current sprint only), then `docs/KNOWN-ISSUES.md`. Continue from **Next step**. Do not read `docs/sprints/` (history) unless the owner asks.
3. `docs/SPEC.md` is the source of truth for what to build. Nothing outside it gets built.

## Stack

- Markdown skills (`SKILL.md`), Claude Code plugin and marketplace manifests (JSON)
- Shell hooks in the project template; Python and Node scripts inside some skills

## Commands

| Do | Command |
|---|---|
| Validate | `claude plugin validate .` |
| Reload marketplace | `claude plugin marketplace update shreyas-skills` |
| Update a plugin | `claude plugin update <plugin>@shreyas-skills --scope user` |

## Conventions

- `plugins/<name>/` = a plugin (`new-project`, `iot-engineer`, `ai-video`); `skills/<name>/` = a standalone skill.
- `plugins/new-project/template/` is what new projects receive. The root `docs/` and `.claude/` are this repo's own copies; change the template first, then refresh the copies.
- Commits: `<plugin or skill>: <what>`. Commit and push only when asked, with the `gitcp` skill (account pinned in `.gitcp.md`).

## Confidential

PUBLIC repo, personal project: free models allowed. Repo files hold project facts only; never copy owner facts from the knowledge base in (WORKFLOW → "Public repos: project facts only"). Every push goes through the gitcp privacy check.
No secrets in the repo.

## Shared knowledge base

If `~/.claude/workspace-registry.txt` exists, look things up in the owner's knowledge base (`<that path>/knowledge/INDEX.md`) yourself with Grep (never an agent) **before asking the owner for context and before installing or setting up anything**. Ask or install only what is not found there; write new durable facts back (`shreyas-workspace-replicate:kb`).

## Toolchain log (mandatory)

- When any tool, SDK, toolchain, global package, driver, CLI, MCP server or skill is installed or first used for this project, add a row to `docs/TOOLCHAIN.md` in the same session: name, version, install command, why. Make the edit yourself (one line).
- If `~/.claude/workspace-registry.txt` exists, also record it in the workspace registry with the `shreyas-workspace-replicate:log-tool` skill, so a new machine can be set up from it. Nothing gets installed untracked.
- When the stack changes (a tool is replaced), mark the old row "replaced by <new>" instead of deleting it.

## Skills to load when relevant

- `anthropic-skills:skill-creator` when writing a new skill.
