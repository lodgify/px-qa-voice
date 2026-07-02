---
name: sentence-fingerprint
description: Map your sentence patterns — length, structure, rhythm, how you open sentences — into a Sentence Style Guide so drafts match your cadence. Say "analyze my sentences", "sentence fingerprint", or "map my writing rhythm".
user-invocable: true
---

# Sentence Fingerprint (QA)

Map how a QA's sentences move, so generated prose matches their natural cadence
instead of the uniform medium-length rhythm that screams AI.

## Important: separate prose from structure

QA docs mix two kinds of text:
- **Structured content** — numbered repro steps, bullet checklists, tables,
  expected/actual blocks. These are *supposed* to be terse and parallel. Do
  NOT analyze these for "rhythm" — short parallel steps are correct here.
- **Prose** — summaries, impact statements, risk assessments, recap narrative.
  This is where cadence matters and where AI flatness shows up.

Analyze the **prose** only. Note separately how the person structures their
lists/steps (dense? one action per step? expected/actual format?) since that's
a style habit too — just not a "rhythm" one.

## Flow

1. Read samples from `training/voice/samples/`. If none, ask for a paste.
2. Separate prose from structured blocks (steps, tables, bullets, code).
3. On the prose, analyze five dimensions:
   - **Length** — words per sentence: average, range, preferred zone. "Your
     prose runs 10-18 words, with a short 4-6 word verdict to close."
   - **Structure** — simple / compound / complex mix.
   - **Beginnings** — subject-first? "I reproduced..."? "But"/"And" openers?
     questions?
   - **Transitions** — which connectors appear and how often. "You use 'so'
     and 'then', almost never 'however'."
   - **Rhythm** — paragraph length, how a verdict or impact line lands after a
     longer setup.
4. On the structure side, capture their list/step habits as a short note
   (e.g., "numbered repro steps, one action each; always an Expected/Actual
   pair; impact as a one-liner above the steps").
5. Build a Sentence Style Guide with specific numbers and real examples.
6. Present it: "Here's how your sentences move — the sheet music for your QA
   writing."
7. On approval, save to `training/voice/analysis/sentence-fingerprint.md`.
8. Update `.coworker/index.md` noting it exists.

## Rules

- Base everything on actual counts from the prose — not estimates.
- Always include real examples as evidence.
- Call out distinctive patterns positively ("you close bug reports with a
  short impact line — keep that").
- Note when patterns change by doc type (terse Jira vs. fuller test plan).
- The guide must be specific enough for a writer to follow mechanically.
