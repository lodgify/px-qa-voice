# Doc Type: Test Plan / Test Strategy

A test plan tells the team what will and won't be tested, why, and how the
decision to ship will be made. It's a thinking document, so it carries more
prose than a bug report.

## Required fields (ask if missing — never invent)

- **What's being tested** — the feature / change / release under test.
- **Scope and out-of-scope** — explicit boundaries. Out-of-scope is as
  important as in-scope.
- **Risk-based priorities** — what's most exposed by this change and why.
- **Approach** — manual / automated, levels (unit/integration/e2e), exploratory.
- **Coverage** — the paths, edge cases, and equivalence classes targeted.
- **Entry / exit criteria** — when testing starts and when it's "done".
- **Environments & data** — where it runs, what data is needed.
- **Risks & assumptions** — what could undermine the plan.

## Structure

```
## Scope
In scope: ...
Out of scope: ...

## Risk-based priorities
[what's most exposed by this change, ranked, with reasoning]

## Approach
[manual/automated mix, levels, exploratory charters]

## Coverage
[table or list: paths / edge cases / equivalence classes targeted]

## Entry & exit criteria
Entry: ...
Exit: ...

## Environments & data
...

## Risks & assumptions
...
```

## Voice notes

- Tone defaults to **Documentary** (Expansive + Formal) — thorough and precise,
  but still plain. Match the individual profile.
- Leans **Systematizer** (coverage, structure) often with **Risk-Framer**
  (why these priorities).
- Coverage tables and criteria lists are structured content — keep them tight.
- The prose (priorities, approach rationale, risks) carries the voice and the
  AI scan.
- If the person has a named coverage model or risk rubric in their profile, use
  it — that's their toolkit.

## Don't

- Don't make coverage sound exhaustive when it's risk-based. Say what's NOT
  covered and why.
- Don't reach for "robust", "seamless", "comprehensive framework". Plain words.
- Don't invent risk levels or criteria to fill sections. Ask.
