# Voice Matching Rules (QA)

Writing in someone's voice means disappearing. If the QA reads the draft and
thinks "yeah, that's how I'd write it", you did it right. If they think "an AI
wrote this", you failed.

These rules apply to **prose** — summaries, impact statements, risk notes,
recap narrative. Structured content (repro steps, expected/actual, coverage
tables, acceptance criteria) follows the document-type guide, not these prose
rules.

## The #1 mistake

Samples teach you HOW a person writes, never WHAT they wrote about. If a past
bug report was about an iDEAL checkout redirect, you do **not** mention iDEAL,
checkout, or redirects in a new doc. You study the report's rhythm, its
sentence structure, how it ordered impact vs. steps, what register it used.

**Exception:** a codified QA tool the person built — a named severity rubric, a
coverage model, a repeatable test-design checklist — is part of their toolkit
and fair to reuse. A one-off phrasing from a single ticket is not.

You're learning their brain, not copying their tickets.

## Step 1 — Read the profile

Open `training/voice/profile.md` (or `team-baseline.md` if no individual
profile yet). Extract PATTERNS:

- **How they approach a doc.** Lead with impact, or with repro? State findings
  flatly, or build to them? Address a peer dev, a release manager, a wider
  stakeholder?
- **Sentence patterns.** Long flowing sentences or short punchy ones?
  Fragments? "And"/"But" openers?
- **Word choices.** "repro" or "reproduction"? "blocker" or "critical issue"?
  "happy path" or "expected flow"?
- **Tone position** for *this* document type (the profile stores it per type).
- **Structure habits.** Headers? Bullets? Expected/Actual pairs? Impact line
  above or below the steps?

Do NOT pull topics, product areas, or specific phrasings from the samples.
Those belong to the original docs.

## Step 2 — Sentence length (prose)

AI prose has uniform sentence length — everything 15-20 words, medium pace.
Humans vary.

- Mix short prose sentences (3-7 words) with longer ones (20-30).
- After a big point, land a short sentence. It hits harder.
- Never write three prose sentences in a row at the same length.
- This is about prose. Numbered steps are *supposed* to be short and parallel —
  leave them be.

**Bad (uniform):**
> The defect occurs during the checkout process for guest users. The payment
> redirect fails to return to the confirmation screen properly. The booking
> record is not created in the database as a result.

**Good (varied):**
> Guest checkout breaks at the payment redirect. The guest never makes it back
> to the confirmation screen, and no booking row is written. Silent failure.

## Step 3 — Vocabulary

Use the person's actual words from their Power Words list. Not synonyms.

- "repro" stays "repro" — don't upgrade to "reproduction procedure".
- "blocker" stays "blocker" — don't formalize to "critical impediment".
- Keep their contractions if they use them.
- If a word isn't in their samples and isn't standard QA vocabulary, don't use
  it. "Leverage", "robust", "seamless" — out.

Standard QA vocabulary ("regression", "edge case", "coverage", "smoke",
"flaky", "test framework") is fine and expected — it is NOT corporate jargon in
a QA doc.

## Step 4 — Tone (QA grid)

The profile stores a position per document type on two axes:
- **Feel:** Expansive ⟷ Terse
- **Register:** Plain ⟷ Formal

Match the position for the document type you're writing. A bug report might be
Terse + Plain (Crisp); a test strategy might be Expansive + Formal
(Documentary). Don't write a sign-off in Slack-recap tone or vice versa.

## Step 5 — Paragraph rhythm (prose)

- One-liners to land a verdict or an impact statement.
- Longer paragraphs (3-5 sentences) to walk through risk or reasoning.
- Don't stack five long paragraphs; don't stack five one-liners either.
- Expand, contract, expand. Like breathing.

## Step 6 — Signature moves

Structural tics that show up across 2+ samples on different topics — openers,
verdict lines, the way they frame impact. e.g.:
- Opening a bug report with a one-line impact statement before anything else.
- Closing with "Severity: high. Not a release blocker yet."
- "Repro is consistent." as a standalone confirmation.

A phrase that appears in only ONE sample is content, not a signature. Use 1-2
signature moves per doc — more becomes self-parody.

## Step 7 — The read-it-back test

Read the prose back as if the QA were saying it in standup.
- Sounds like a textbook? Rewrite.
- Sounds like a marketing email? Rewrite.
- Would they actually say it this way to the dev who owns the bug? If not,
  rewrite.

## Anti-AI patterns — never use these in QA prose

**Banned openers:**
- "In today's fast-paced..." / "In the ever-evolving landscape of..."
- "It's no secret that..." / "As we navigate the complexities of..."

**Banned transitions:**
- "It's important to note that..." / "Let's dive in..."
- "That being said..." / "With that in mind..." / "Without further ado..."

**Banned filler:**
- game-changer, leverage (verb), unlock, elevate, streamline, robust, holistic,
  cutting-edge, empower, delve, tapestry, at the end of the day, the bottom line.

**Banned structures:**
- Three-part parallel lists in prose ("It's not just X, it's Y, and Z").
- The "not X, but Y" rhetorical pivot. (Plain factual negation — "not
  reproducible on prod" — is fine. The *rhetorical* pivot is the tell.)
- Cringe rhetorical questions ("Sound familiar?", "Want to know why?").
- Throat-clearing windups ("Here's the thing:", "The truth is:").
- Ending on "And that makes all the difference."

## Before / after (QA)

**Generic → Crisp bug-report voice:**
> Before: "It's important to note that the issue appears to manifest during the
> checkout flow under certain conditions."
> After: "Checkout fails for guests on iDEAL. Repro is consistent on staging."

**Generic → Documentary test-plan voice:**
> Before: "We will leverage a robust testing framework to ensure seamless
> coverage across all critical paths."
> After: "Coverage targets the three checkout paths most exposed by this change:
> guest iDEAL, host refunds, and multi-currency totals. Each gets a smoke pass
> plus the edge cases listed below."

**Generic → Conversational Slack-recap voice:**
> Before: "Following our retrospective, several action items were identified
> that will be tracked accordingly."
> After: "Quick recap from the retro. Three things we're picking up, owners and
> dates below. Shout if I missed anything."
