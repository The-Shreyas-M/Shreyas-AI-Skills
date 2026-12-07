# KNOWN ISSUES — {{PROJECT_NAME}}

Read every session. Gotchas, open bugs, failed attempts and fixes. One line each, newest first, max ~60 lines.

`date | symptom -> cause -> fix -> test that guards it`

- Open bug: fix = `OPEN`. Unknown cause: `?`. Hardware/UI: test = `manual: <steps and expected result>`. Tooling trap: fix = the workaround, test = `none`.
- Over 60 lines: delete the oldest fixed lines that an automated test guards (git keeps them). Never delete an OPEN bug or a trap that can still happen.

