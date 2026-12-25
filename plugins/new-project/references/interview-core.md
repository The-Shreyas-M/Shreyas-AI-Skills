# Interview question bank

Ask the **Core** set for every project, then the set for the project type.
Group into rounds of 3–4. Offer a recommended default for each choice. Skip
anything already known. If the owner says "you decide", decide, and record it
under Assumptions in SPEC.

## Core (all projects)

**Purpose**
- Who uses it, and what are they doing today instead?
- What is the one thing it must do well? What does "it works" look like in a 2-minute demo?
- Is this for you, a client/company, college, or a product to sell? (Decides polish, licensing, which GitHub account, and whether code may be sent to free models.)

**Scope**
- List every feature you imagine. For each: Must for v1 / Should / Later.
- What is explicitly NOT part of this? (Write at least three non-goals.)
- Is there an existing project, repo or product to copy the behaviour or look of?

**Constraints**
- Deadline or demo date? Hours per week you can give to checkpoints?
- Budget: any paid services allowed, or free tiers only?
- Anything already decided and not open for debate (stack, hosting, parts, libraries)?
- Secrets/accounts needed (API keys, cloud accounts)? Who creates them?

**Quality bar**
- Prototype, demo-ready, or production? Who maintains it after you?
- Tests: none / smoke checks / real test suite?
- Any security or privacy sensitivity (logins, personal data, payments)?

**Working style**
- When should I stop and ask you: end of each sprint (default), or only at version milestones?
- Commit policy: commit per task and push at each checkpoint (default), or no push until you say?
- **Project browser:** want a persistent Chrome profile inside this repo (`.chrome-profile/`, gitignored) that Playwright attaches to, so this project has its own logins and cookies? Recommend yes for anything that signs in to sites, fills forms or scrapes; no for pure firmware or offline tools. (Default: ask; never assume.)
- Will the code be handed to someone else (company, teammate)? If yes, what docs do they need?


## Closing round (always)

- "Anything you are worried about or that went wrong on a similar project?"
- Read back v1 in five bullets plus the non-goals. Ask what is wrong or missing.
