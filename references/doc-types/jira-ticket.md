# Doc Type: Jira Ticket Description

A ticket description is the smallest, tightest QA doc — it has to give an
assignee everything they need with zero fluff. Often a bug or a QA task.

## Required fields (ask if missing — never invent)

- **Summary** — the title line: clear, specific, searchable.
- **Context** — one or two lines: what and why.
- **Acceptance criteria** OR **repro** — depending on whether it's a task or a
  bug:
  - Task → acceptance criteria (Given/When/Then or a checklist).
  - Bug → repro steps + expected + actual (see bug-report guide, compressed).
- **Links** — related tickets, PRs, docs, dashboards.
- **Labels / severity / component** — if the team uses them.

## Structure

For a **task**:
```
[Summary line]

Context: [what + why, 1-2 lines]

Acceptance criteria:
- [ ] ...
- [ ] ...

Links: ...
```

For a **bug**:
```
[Summary line — what's broken, where]

Env: [staging/prod · build]
Repro:
1. ...
2. ...
Expected: ...
Actual: ...

Severity: [...] · Links: ...
```

## Voice notes

- Tone defaults to **Crisp, even tighter than a bug report** (Feel 8,
  Register 3). Match the individual profile.
- Every word load-bearing. No prose padding.
- The summary line is the highest-leverage text — make it specific and
  searchable, in the person's phrasing.
- Acceptance criteria and repro steps are structured content — keep them tight;
  the scanner ignores them.

## Don't

- Don't write a paragraph where a checklist works.
- Don't bury the actual ask under context.
- Don't fabricate acceptance criteria or repro steps. Ask for the missing facts.
