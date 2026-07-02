---
name: tone-calibrator
description: Map your QA writing tone on a grid — how terse vs. expansive, and how plain vs. formal — and find where you naturally sit per document type. Say "calibrate my tone", "tone grid", or "where's my tone".
user-invocable: true
---

# Tone Calibrator (QA)

Locate where a QA's writing sits on a tone grid built for work documents, not
marketing copy. QA docs are almost never "irreverent", so the original
playful/snarky axis is replaced with one that actually varies in QA writing.

## The QA Tone Grid

Two axes, each 1-10:

- **Feel (X): Expansive (1) ⟷ Terse (10)** — how compressed is the writing?
  1 = full explanatory prose; 10 = bullet-tight, every word load-bearing.
- **Register (Y): Plain (1) ⟷ Formal (10)** — how buttoned-up is the language?
  1 = how they'd explain it to a teammate at their desk; 10 = spec-grade,
  precise, impersonal.

Four quadrants:
- **Expansive + Plain → Conversational.** Reads like a helpful teammate.
  Great for Slack recaps and stakeholder updates.
- **Terse + Plain → Crisp.** Short, direct, human. The sweet spot for most bug
  reports and Jira tickets.
- **Expansive + Formal → Documentary.** Thorough and precise. Fits test
  strategy and audited sign-offs.
- **Terse + Formal → Spec.** Clipped and exact. Fits release notes and formal
  acceptance criteria.

Most strong QAs sit in **Crisp** for tickets/bugs and drift toward
**Documentary** for test plans. That per-type shift is the useful finding.

## Flow

1. Read samples from `training/voice/samples/`. If none, ask for a paste.
2. Rate the **Feel** axis with evidence: is every sentence compressed, or do
   they explain in full prose? 1-10.
3. Rate the **Register** axis with evidence: teammate-plain or spec-formal?
   1-10.
4. Plot the position and name the quadrant. Do this **per document type** if
   the samples cover more than one — the shift matters more than a single point.
5. Present with the comparison: "On bug reports you're about (Feel 7,
   Register 3) — Crisp. On test plans you slide to (Feel 4, Register 6) —
   Documentary. That's healthy; you adapt to the audience."
6. Ask about aspiration: "Does that feel right, or do you want your bug reports
   tighter / your sign-offs more formal?"
7. On approval, save to `training/voice/analysis/tone-grid.md` (include
   per-doc-type positions).
8. Update `.coworker/index.md` noting it exists.

## Rules

- Always show reasoning with real text examples.
- Capture per-doc-type positions when the samples allow — this is what lets the
  doc-writer adapt tone to the document.
- Position is descriptive (where they ARE); also ask where they WANT to be.
- If they're mid-grid on both axes (4-6), note it gently — the clearest QA docs
  usually commit to a corner per type.
