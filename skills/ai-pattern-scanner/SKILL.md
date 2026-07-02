---
name: ai-pattern-scanner
description: Scan a QA document for AI writing tells and score it 0-100, with exact locations and how to fix each one. QA-aware — it ignores numbered test steps, factual negation, and legitimate QA jargon. Say "scan for AI", "score my writing", "check for AI tells", "ai hunter", or "audit this for AI".
user-invocable: true
---

# AI Pattern Scanner (QA-aware)

Deterministic, instant, zero-cost detection of AI writing tells, tuned so it
does not fight legitimate QA writing. Scores 0-100 (100 = clean) with exact
locations and fix direction.

## Why QA-aware matters

A generic AI-slop scanner punishes things QA docs do correctly:
- **Numbered test steps** look like "staccato rule-of-three".
- **Factual negation** ("not reproducible on prod", "isn't a regression",
  "doesn't occur on staging") looks like AI "negative parallelism".
- **"test framework", "regression", "coverage", "edge case"** look like
  corporate jargon.

This scanner strips structured content (steps, tables, code, bullets) before
scanning, allowlists QA terms, and only flags the *rhetorical* "not X, but Y"
pivot — not plain factual negation. So it scores the prose, not the test data.

## How to run

```bash
python3 ../../scripts/qa-pattern-scanner.py <file>     # a file
python3 ../../scripts/qa-pattern-scanner.py -          # stdin (piped text)
python3 ../../scripts/qa-pattern-scanner.py --test     # built-in demo
```

If the user pasted text rather than a file, write it to a temp file (or pipe
via stdin) and run the scanner. Then present the result conversationally.

## What it catches

| Severity | Pattern |
|----------|---------|
| 15 | Throat-clearing ("Here's the thing:", "The truth is:") |
| 15 | Cringe rhetorical questions ("Sound familiar?", "Want to know the secret?") |
| 12 | Contrast pivot ("not X, but Y" rhetorical rhythm) |
| 12 | Staccato in prose (3+ consecutive short prose sentences) |
| 10 | Dashes (em / en / spaced hyphen — zero tolerance) |
| 10 | Formulaic hooks ("Most teams...", "Nobody talks about...") |
| 8  | Corporate jargon (leverage, robust, seamless, empower — QA terms allowlisted) |
| 8  | AI transitions (furthermore, moreover, in conclusion) |
| 8  | Flat rhythm / even paragraph lengths |
| 5-6 | Monotone sentence length, exclamation overuse |

## Scoring

- **A (90-100):** ship it
- **B (80-89):** 1-2 small fixes
- **C (70-79):** 3-5 fixes needed
- **D (60-69):** major revision
- **F (<60):** rewrite

## How to present results

1. Lead with the score and grade: "82/100 — B. Two small things."
2. List each flag with its location and the fix direction (the scanner gives
   you both). Quote only the short snippet the scanner returns.
3. Offer to fix: "Want me to clean these up?" If yes, revise **only the prose**
   the flags point to — never strip legitimate structured content — then
   re-scan and report the new score.
4. If a flag is a false positive in context (rare, but possible), say so plainly
   rather than mangling correct QA writing to satisfy the scanner.

## Optional deeper pass

The deterministic scanner is the default — instant and free. If a QA wants a
second opinion on subtler tells (semantic negative parallelism, performed
empathy), you can additionally read the prose yourself and judge against
`../../references/voice-matching-rules.md` Anti-AI Patterns. Keep the
deterministic score as the headline number.

## Rules

- Always actually run the script. Never report a score you didn't compute.
- Scan **prose**, not test data — the script already strips steps/tables/code.
- Fix flagged prose; never delete or flatten legitimate structured QA content
  to chase a higher score.
- Plain factual negation is correct QA writing and is not flagged — don't
  reintroduce a rule that punishes it.
