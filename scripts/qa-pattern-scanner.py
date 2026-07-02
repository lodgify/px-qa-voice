#!/usr/bin/env python3
"""
QA-Aware AI Pattern Scanner
===========================
Deterministic, instant, zero-cost scan for AI writing tells, tuned for QA
work documents (bug reports, test plans, QA sign-offs, Slack recaps, Jira
tickets).

Adapted from the AI Hunter punctuation scanner. Key QA-specific changes:

  1. Strips code blocks, numbered/bulleted lists, and markdown tables BEFORE
     scanning. Test steps ("1. Open... 2. Click... 3. Observe...") are
     legitimately parallel and short — they must not be flagged as staccato
     or rule-of-three.
  2. A QA term allowlist protects legitimate vocabulary ("framework",
     "regression", "edge case", "coverage", "scope", "blocker") from the
     corporate-jargon check.
  3. The blanket "X isn't Y" negative-definition flag is REMOVED. QA docs use
     factual negation constantly ("not reproducible on staging", "isn't a
     regression", "doesn't occur in prod"). The genuine AI tell — the
     rhetorical "not X, but Y" pivot — is still caught.

Usage:
    from qa_pattern_scanner import scan
    result = scan("Your text here")
    print(result.score, result.flags)

    # CLI
    python3 qa-pattern-scanner.py file.md
    python3 qa-pattern-scanner.py -        # read stdin
    python3 qa-pattern-scanner.py --test
"""

import re
from dataclasses import dataclass, field


@dataclass
class Flag:
    category: str
    severity: int          # points deducted
    position: int
    landmark: str
    context: str           # what was found
    explanation: str       # how to fix it


@dataclass
class ScanResult:
    score: int             # 0-100, 100 = clean
    flags: list = field(default_factory=list)
    stats: dict = field(default_factory=dict)


# ─────────────────────────────────────────────────────────────────────────
# QA allowlist — terms that are legitimate QA vocabulary, never flagged as
# corporate jargon even though a generic scanner would catch them.
# ─────────────────────────────────────────────────────────────────────────
QA_ALLOWLIST = {
    "framework",      # test framework, automation framework
    "optimize",       # optimize a query/test run — legit
    "regression",
    "edge case",
    "edge-case",
    "coverage",
    "scope",
    "blocker",
    "smoke",
    "flaky",
    "rollback",
    "rollout",
    "pipeline",
    "staging",
    "preconditions",
    "repro",
    "reproducible",
}


def _strip_structured_blocks(text: str) -> str:
    """
    Remove content that is legitimately terse/parallel in QA docs so it does
    not trigger rhythm, staccato, or rule-of-three flags:
      - fenced code blocks  ```...```
      - inline code         `...`
      - markdown tables     | a | b |
      - numbered list items 1. 2. 3.
      - bulleted list items - * +
      - step labels         "Steps to reproduce:", "Expected:", "Actual:"
    Prose is preserved; structure is dropped.
    """
    # Fenced code blocks
    text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
    # Inline code
    text = re.sub(r"`[^`]+`", "", text)
    # Markdown table rows (any line containing a pipe between cells)
    text = re.sub(r"(?m)^\s*\|.*\|\s*$", "", text)
    # Numbered list items
    text = re.sub(r"(?m)^\s*\d+[\.\)]\s.*$", "", text)
    # Bulleted list items
    text = re.sub(r"(?m)^\s*[-*+]\s.*$", "", text)
    # Markdown headers (keep the words but drop the ## so they aren't 'sentences')
    text = re.sub(r"(?m)^\s*#{1,6}\s*", "", text)
    return text


def _build_punctuation_map(text: str):
    landmarks = []
    for i, c in enumerate(text):
        if c in ".?!:;":
            landmarks.append((c, i))
        elif c in "—–":
            landmarks.append(("dash", i))
        elif c == "-" and 0 < i < len(text) - 1 and text[i - 1] == " " and text[i + 1] == " ":
            landmarks.append(("dash", i))
        elif c == "\n" and i + 1 < len(text) and text[i + 1] == "\n":
            landmarks.append(("para", i))
    return landmarks


def _get_sentence_before(text: str, pos: int) -> str:
    search_from = max(0, pos - 200)
    chunk = text[search_from:pos]
    for marker in [". ", "! ", "? ", "\n\n", "\n"]:
        last = chunk.rfind(marker)
        if last >= 0:
            return chunk[last + len(marker):].strip()
    return chunk.strip()


def scan(text: str) -> ScanResult:
    """Scan text for AI tells. Returns ScanResult (score 0-100, 100 = clean)."""
    # Strip structured QA content first so steps/tables/code don't false-positive
    text = _strip_structured_blocks(text)

    flags = []
    landmarks = _build_punctuation_map(text)

    # ── STATS ────────────────────────────────────────────────────────────
    periods = [pos for char, pos in landmarks if char == "."]
    sentence_lengths = []
    prev = 0
    for p in periods:
        length = p - prev
        if length > 3:
            sentence_lengths.append(length)
        prev = p + 1

    para_breaks = [pos for char, pos in landmarks if char == "para"]
    para_lengths = []
    prev = 0
    for p in para_breaks:
        para_lengths.append(p - prev)
        prev = p + 2
    if prev < len(text):
        para_lengths.append(len(text) - prev)

    question_marks = [(c, p) for c, p in landmarks if c == "?"]
    colons = [(c, p) for c, p in landmarks if c == ":"]
    dashes = [(c, p) for c, p in landmarks if c == "dash"]
    exclamations = [(c, p) for c, p in landmarks if c == "!"]
    semicolons = [(c, p) for c, p in landmarks if c == ";"]

    stats = {
        "sentence_count": len(sentence_lengths),
        "avg_sentence_length": sum(sentence_lengths) / len(sentence_lengths) if sentence_lengths else 0,
        "sentence_lengths": sentence_lengths,
        "paragraph_count": len(para_lengths),
        "paragraph_lengths": para_lengths,
        "question_marks": len(question_marks),
        "colons": len(colons),
        "dashes": len(dashes),
        "exclamations": len(exclamations),
        "semicolons": len(semicolons),
    }

    # ── FLAT RHYTHM / MONOTONE (prose only — lists already stripped) ──────
    if len(sentence_lengths) >= 5:
        for i in range(len(sentence_lengths) - 2):
            a, b, c = sentence_lengths[i], sentence_lengths[i + 1], sentence_lengths[i + 2]
            spread = max(a, b, c) - min(a, b, c)
            if spread < 8 and min(a, b, c) > 20:
                flags.append(Flag(
                    "flat_rhythm", 8,
                    periods[i] if i < len(periods) else 0, "...",
                    f"Three prose sentences within {spread} chars: {a}, {b}, {c}",
                    "Flat rhythm. Vary sentence length — follow a long sentence with a short one.",
                ))
                break
        has_short = any(l < 30 for l in sentence_lengths)
        has_long = any(l > 80 for l in sentence_lengths)
        if not has_short and not has_long:
            flags.append(Flag(
                "monotone_length", 6, 0, "...",
                f"All prose sentences 30-80 chars (range {min(sentence_lengths)}-{max(sentence_lengths)})",
                "Monotone length. Add one very short or one longer sentence.",
            ))

    # ── DASHES (zero tolerance) ───────────────────────────────────────────
    for _, pos in dashes:
        context = text[max(0, pos - 20):pos + 20].strip()
        flags.append(Flag(
            "dash", 10, pos, "—/–/-", context,
            "No dashes. Use a comma, a period, or restructure the sentence.",
        ))

    # ── STACCATO IN PROSE (3+ consecutive short prose sentences) ──────────
    SHORT = 40
    consec = 0
    start_i = 0
    for i, length in enumerate(sentence_lengths):
        if length < SHORT:
            if consec == 0:
                start_i = i
            consec += 1
            if consec >= 3:
                flags.append(Flag(
                    "staccato", 12,
                    periods[start_i] if start_i < len(periods) else 0, "...",
                    f"{consec} consecutive short prose sentences",
                    "Staccato rhythm in prose. Vary length. (Numbered test steps are fine — this is prose.)",
                ))
                consec = 0
        else:
            consec = 0

    # ── EVEN PARAGRAPHS ───────────────────────────────────────────────────
    if len(para_lengths) >= 4:
        avg = sum(para_lengths) / len(para_lengths)
        if avg > 30:
            var = sum((p - avg) ** 2 for p in para_lengths) / len(para_lengths)
            std = var ** 0.5
            if std < avg * 0.2:
                flags.append(Flag(
                    "even_paragraphs", 8, 0, "\\n\\n",
                    f"Paragraph lengths: {para_lengths}",
                    f"Suspiciously even paragraphs (std={std:.0f}, avg={avg:.0f}). Vary paragraph size.",
                ))

    # ── CRINGE QUESTIONS ──────────────────────────────────────────────────
    cringe = [
        ("sound familiar", "Sound familiar?"),
        ("want to know", "Want to know X?"),
        ("ready to", "Ready to X?"),
        ("guess what", "Guess what?"),
        ("what if i told you", "What if I told you?"),
        ("and the wildest part", "And the wildest part?"),
        ("and the craziest part", "And the craziest part?"),
        ("and the best part", "And the best part?"),
        ("and the worst part", "And the worst part?"),
        ("you know what", "You know what's X?"),
        ("the brutal truth", "The brutal truth?"),
        ("the hard truth", "The hard truth?"),
        ("let that sink in", "Let that sink in?"),
        ("see the pattern", "See the pattern?"),
        ("see the problem", "See the problem?"),
        ("coincidence", "Coincidence?"),
    ]
    for _, pos in question_marks:
        s = _get_sentence_before(text, pos).lower()
        for starter, label in cringe:
            if starter in s:
                flags.append(Flag(
                    "cringe_question", 15, pos, "?", s[:60],
                    f"Cringe rhetorical question: {label}. Cut it; state the finding plainly.",
                ))
                break

    # ── THROAT-CLEARING (before a colon) ──────────────────────────────────
    throat = [
        "here's what", "here's the", "here's why", "here's how",
        "here is what", "here is the", "here is why",
        "the truth", "the reality", "the bottom line",
        "let me be", "i'll be honest", "the thing is",
    ]
    for _, pos in colons:
        before = _get_sentence_before(text, pos).lower()
        for starter in throat:
            if starter in before:
                flags.append(Flag(
                    "throat_clearing", 15, pos, ":",
                    text[max(0, pos - 40):pos + 1].strip(),
                    f"Throat-clearing before colon: '{starter}...'. Delete the windup, lead with the point.",
                ))
                break

    # ── CONTRAST PIVOT (the real AI tell: "not X, but Y") ─────────────────
    # Note: plain factual negation ("not reproducible on prod") is NOT flagged.
    contrast = [
        (r",\s+but\s+", "comma-but"),
        (r",\s+yet\s+", "comma-yet"),
        (r",\s+however\s+", "comma-however"),
    ]
    for pattern, label in contrast:
        for m in re.finditer(pattern, text, re.IGNORECASE):
            before = text[max(0, m.start() - 50):m.start()].lower()
            if any(neg in before for neg in ["not ", "isn't ", "wasn't ", "aren't ", "don't ", "didn't "]):
                flags.append(Flag(
                    "contrast_pivot", 12, m.start(), ",",
                    text[max(0, m.start() - 30):m.end() + 30].strip()[:60],
                    f"Negative-then-pivot ({label}). Rhetorical AI rhythm — say what IS, directly.",
                ))

    # ── FORMULAIC HOOKS ───────────────────────────────────────────────────
    hooks = [
        (r"(?im)^most\s+(people|teams|engineers|qas|testers|companies)", "Most [people]..."),
        (r"(?im)^everyone\s+(say|think|believe|know|assumes|does)", "Everyone [verbs]..."),
        (r"(?im)^nobody\s+", "Nobody..."),
        (r"(?im)^no\s+one\s+", "No one..."),
        (r"(?im)^stop\s+(doing|trying|thinking|believing)", "Stop [verb]ing..."),
    ]
    for pattern, label in hooks:
        for m in re.finditer(pattern, text):
            flags.append(Flag(
                "formulaic_hook", 10, m.start(), "hook", m.group()[:60],
                f"Formulaic hook: {label}. Open with the actual finding.",
            ))

    # ── CORPORATE JARGON (QA allowlist applied) ───────────────────────────
    jargon = [
        "leverage", "synergy", "robust", "seamless", "cutting-edge",
        "thought leader", "paradigm", "disrupt", "game-changer", "next-level",
        "level up", "supercharge", "holistic", "streamline", "empower",
        "utilize", "delve", "tapestry", "transformative", "unprecedented",
    ]
    text_lower = text.lower()
    for word in jargon:
        if word in QA_ALLOWLIST:
            continue
        if word in text_lower:
            pos = text_lower.index(word)
            flags.append(Flag(
                "corporate_jargon", 8, pos, "word", word,
                f"Corporate jargon: '{word}'. Use a plain QA term instead.",
            ))

    # ── AI TRANSITIONS ────────────────────────────────────────────────────
    transitions = [
        "furthermore", "moreover", "additionally", "consequently",
        "nevertheless", "in conclusion", "to summarize", "in summary",
        "at the end of the day",
    ]
    for word in transitions:
        if word in text_lower:
            pos = text_lower.index(word)
            flags.append(Flag(
                "ai_transition", 8, pos, "word", word,
                f"AI transition word: '{word}'. Cut it or use a plain connector.",
            ))

    # ── EXCLAMATION OVERUSE ───────────────────────────────────────────────
    if len(exclamations) > 1:
        flags.append(Flag(
            "exclamation_overuse", 5, exclamations[1][1], "!",
            f"{len(exclamations)} exclamation marks",
            "More than one exclamation mark. QA docs read calmer without them.",
        ))

    # ── DEDUPE + SCORE ────────────────────────────────────────────────────
    deduped = []
    seen = set()
    for f in sorted(flags, key=lambda x: -x.severity):
        key = (f.category, f.position // 5)
        if key not in seen:
            seen.add(key)
            deduped.append(f)

    score = max(0, 100 - sum(f.severity for f in deduped))
    return ScanResult(score=score, flags=deduped, stats=stats)


def grade(score: int) -> str:
    if score >= 90:
        return "A — ship it"
    if score >= 80:
        return "B — 1-2 small fixes"
    if score >= 70:
        return "C — 3-5 fixes needed"
    if score >= 60:
        return "D — major revision"
    return "F — rewrite"


# ─── CLI ──────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        sample = """## Summary

Checkout fails for guests paying with iDEAL on staging. The payment
redirect returns to a blank page and the booking is never created. This is
not reproducible on prod, so it looks specific to the staging Adyen config.

## Steps to reproduce
1. Open a property page on staging as a guest
2. Select dates and proceed to checkout
3. Choose iDEAL as the payment method
4. Complete the redirect on the Adyen test page

## Expected
The guest returns to a booking confirmation screen.

## Actual
The guest lands on a blank page. No booking row is created and no error is
logged on the booking service.

## Impact
Blocks the entire iDEAL funnel on staging, which means we cannot regression
test Dutch-market checkout before the release. Severity high, not a release
blocker for prod yet."""
        result = scan(sample)
        print(f"Score: {result.score}/100  ({grade(result.score)})  {len(result.flags)} flags")
        for f in sorted(result.flags, key=lambda x: x.position):
            print(f"  [{f.category}] sev:{f.severity}  {f.context!r}")
            print(f"      -> {f.explanation}")
        print(f"\nStats: {result.stats['sentence_count']} prose sentences, "
              f"avg {result.stats['avg_sentence_length']:.0f} chars, "
              f"{result.stats['dashes']} dashes")

    elif len(sys.argv) > 1:
        src = sys.argv[1]
        text = sys.stdin.read() if src == "-" else open(src).read()
        result = scan(text)
        print(f"Score: {result.score}/100 ({grade(result.score)})")
        for f in sorted(result.flags, key=lambda x: x.position):
            print(f"  [{f.category}] {f.context!r} -> {f.explanation}")
    else:
        print("Usage: python3 qa-pattern-scanner.py [file.md | - | --test]")
