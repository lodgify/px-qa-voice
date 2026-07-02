---
name: finish-qa-doc
description: Finishing pass for any QA draft produced by another skill — applies the QA's voice profile to the prose and runs the AI-pattern scan, without changing the facts or structured content. This is the integration point other skills (like pxqa-collaborative-assistant) delegate to. Say "apply my voice and scan this", "finish this QA doc", or "voice and AI-check this draft".
user-invocable: true
---

# Finish QA Doc (voice + AI-check finishing pass)

A self-contained finishing pass. Another skill hands over a *completed* QA
draft; this skill voices the prose and scans out AI tells, then hands it back.
It is the canonical way for any other skill to "work together" with
px-qa-voice without needing to know where the profile or scanner live.

**It does not generate content.** The calling skill owns the document's
structure, facts, and reasoning. This skill only:
1. re-voices the **prose** to match the QA's profile, and
2. removes **AI writing tells**.

## Inputs

Accept the draft any of these ways:
- a file path to the draft, or
- the draft text in context, or
- nothing — then ask: "Paste the draft (or give me the file path) and tell me
  the doc type."

Also accept (optional) the **doc type**. If not given, infer it. For the
`pxqa-collaborative-assistant`, the default type is **test-strategy**, which
uses the `test-plan` tone/structure guidance.

## Flow

**1. Resolve the voice**
- If `training/voice/profile.md` exists → read it; that's the voice.
- Else read `../../references/team-baseline.md` and note to the user that the
  team house style is being used (and that training their own voice will make
  the next one sound like them).

**2. Identify what is prose vs. structured content**
Read the draft and separate:
- **Structured content** — scope/out-of-scope lists, coverage matrices,
  test-design tables, entry/exit criteria, acceptance criteria, numbered steps.
  **Leave these alone.** They are the calling skill's output and are supposed to
  be terse and parallel.
- **Prose** — the summary, risk rationale, approach narrative, the
  go/no-go reasoning. This is what gets voiced and scanned.

**3. Apply the voice to the prose**
Use `../../references/voice-matching-rules.md`. Match the profile's tone
position for this doc type (test strategy → Documentary by default), the
vocabulary lists, the sentence cadence, and the archetype lean. Preserve every
QA fact exactly — do not change scope, risk levels, coverage claims, criteria,
or results. You are re-voicing *how* it reads, never *what* it says.

**4. Run the AI-pattern scan**
Write the current draft prose to a temp file and run:

```bash
python3 ../../scripts/qa-pattern-scanner.py <draft-file>
```

- Score ≥ 90 (A): done.
- Score 80-89 (B): fix the one or two flagged spots, re-scan.
- Score < 80: revise the flagged **prose** (never the structured content),
  re-scan, repeat until ≥ 80.

**5. Hand back**
Return the finished draft to the calling skill (or to the user) with the score
stated plainly: "Voiced to your profile, scanned 94/100 (A)." If the caller is
another skill, return the polished text so it can present/save as it normally
would. **Do not** post, publish, or save on your own — the calling skill (or
the user) owns that decision.

## Guardrails

- Never alter QA facts: scope, risk ratings, coverage, criteria, results,
  decisions. If voicing would change meaning, keep the original wording.
- Never delete or flatten legitimate structured content to chase a higher
  scanner score.
- If there is no individual profile yet, the team baseline is a valid result —
  say so rather than blocking.
- If a scanner flag is a false positive in context, say so plainly instead of
  mangling correct QA writing.
- No side effects (no posting/publishing/saving) unless the user explicitly
  asks here.
