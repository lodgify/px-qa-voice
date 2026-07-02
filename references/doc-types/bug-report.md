# Doc Type: Bug Report / Defect Write-up

A bug report exists so someone else can understand, reproduce, prioritize, and
fix a defect without coming back to ask. Optimize for that.

## Required fields (ask if missing — never invent)

- **Summary / impact** — one line: what's broken and who it hits.
- **Environment** — staging / prod, build or version, browser/device, account
  or data setup if relevant.
- **Steps to reproduce** — numbered, one action per step, imperative.
- **Expected result** — what should happen.
- **Actual result** — what happens instead.
- **Evidence** — logs, request/correlation IDs, screenshots, data state.
- **Severity & scope** — how bad, how many affected, release-blocker or not.

## Structure

```
[One-line impact statement — the finding first]

Environment: [staging/prod · build · browser/device · data]

Steps to reproduce:
1. ...
2. ...
3. ...

Expected: ...
Actual: ...

Evidence: [logs / IDs / screenshots]

Severity: [level] · Scope: [who/what] · Release blocker: [yes/no + why]
```

## Voice notes

- Tone for this type defaults to **Crisp** (Terse + Plain) — match the
  individual profile if it differs.
- Lead with impact, then the path to see it (Reproducer + Risk-Framer).
- The steps are structured content: short, parallel, imperative. That's
  correct — the scanner ignores them.
- The prose (summary, impact, severity reasoning) is where voice and the AI
  scan apply.
- Be specific about reproducibility ("consistent" vs "3 of 5 attempts").

## Don't

- Don't editorialize or blame. Describe the defect, not the developer.
- Don't pad with windups. The first line is the finding.
- Don't fabricate steps or severity to fill the template. Ask instead.
