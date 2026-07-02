---
name: vocabulary-analyzer
description: Audit your QA vocabulary and build your Power Words, Avoid Words, and Replacement Words lists so drafts use your actual terminology. Say "analyze my vocabulary", "update my word lists", or "vocabulary audit".
user-invocable: true
---

# Vocabulary Analyzer (QA)

Find the words a QA actually reaches for, so generated docs use *their*
terminology instead of default AI phrasing. The point is consistency: if they
always write "repro steps", drafts shouldn't say "reproduction procedure".

## Flow

1. Read samples from `training/voice/samples/` (any `.md` files present).
2. If none: "I need to see your real QA docs to find your word patterns. Paste
   a couple?"
3. Analyze all samples for:
   - Words/phrases used repeatedly (3+ times per 1000 words)
   - Distinctly-theirs phrasings ("repro", "ship-blocker", "smoke pass")
   - QA jargon they use *naturally* (keep these — they're not AI tells in a
     QA doc)
   - Words they conspicuously avoid
4. Build three lists:
   - **Power Words (10-15)** — their signature QA vocabulary. "These are yours —
     'repro', 'blocker', 'flaky', 'happy path' show up again and again."
   - **Avoid Words (10-15)** — words to cut. Two kinds: AI tells
     (game-changer, supercharge, seamless, robust, leverage, delve) and filler
     they don't actually use. Be specific about which is which.
   - **Replacement Words (5-10 pairs)** — "Instead of [X], you'd write [Y]."
     e.g. *utilize → use*, *reproduction procedure → repro steps*,
     *prior to → before*.
5. Show evidence from their writing: "You wrote 'repro' four times in that bug
   report — that's a Power Word."
6. Format the lists as instructions a writer can apply mechanically.
7. On approval, save to `training/voice/analysis/vocabulary-lists.md`.
8. Update `.coworker/index.md` noting vocabulary analysis exists.

## QA-specific guidance

- **Don't ban legitimate QA terms.** "framework" (test framework), "regression",
  "edge case", "coverage", "scope", "blocker", "smoke", "flaky", "rollback" are
  normal QA vocabulary, not corporate jargon. Only flag a QA term if *this
  person* clearly avoids it.
- **Do flag marketing-flavored words** that creep into QA writing: "robust",
  "seamless", "leverage", "empower", "streamline", "holistic". These read as AI
  even in a bug report.
- If you're unsure whether a word is theirs or noise, ask:
  "Do you actually like writing 'mitigate', or does it just show up?"

## Rules

- Power Words must come FROM their samples — never suggest words they've never
  used.
- Avoid Words need evidence or a clear AI-tell rationale.
- Replacement pairs must sound natural to THEM, not to a thesaurus.
- Always surface AI-tell words found in their samples, gently.
