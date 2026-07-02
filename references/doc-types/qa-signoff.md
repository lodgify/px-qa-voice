# Doc Type: QA Sign-off / Release Notes

A sign-off is a go / no-go decision backed by what was tested and what's still
open. It has to be honest and defensible — someone may read it after an
incident.

## Required fields (ask if missing — never invent)

- **Release / scope** — what's shipping, version/build.
- **What was tested** — areas covered, with the depth (smoke / full / regression).
- **Results** — pass/fail summary; what passed, what failed and was fixed.
- **Known issues** — open defects shipping with the release, each with severity
  and a reason it's acceptable (or a linked ticket).
- **Coverage gaps** — what was NOT tested and the risk of that.
- **Decision** — go / no-go, with the reasoning.

## Structure

```
## Release
[what's shipping · build/version · date]

## Tested
[areas covered · depth per area]

## Results
[pass/fail summary · notable fixes verified]

## Known issues (shipping with this release)
- [issue · severity · why acceptable / ticket link]

## Coverage gaps
[what wasn't tested · risk]

## Decision
[GO / NO-GO] — [reasoning in the person's voice]
```

## Voice notes

- Tone defaults to between **Crisp and Spec** (Feel 6, Register 6) — precise and
  accountable, still readable. Match the individual profile.
- Leans **Systematizer** (what was covered) + **Risk-Framer** (the decision).
- The decision line is the moment of voice — it should sound like the person
  actually owning the call, not a template.
- Honesty over polish: an explicit known-issues and gaps section builds trust.

## Don't

- Don't imply full coverage if it was risk-based. State the gaps.
- Don't soften a no-go into ambiguity. If it's not ready, say so and why.
- Don't fabricate results or a decision. The decision is the person's; ask for
  it if it's not given.
