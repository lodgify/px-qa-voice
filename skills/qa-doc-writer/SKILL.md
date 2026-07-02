---
name: qa-doc-writer
description: Write a QA document in your voice — bug report, test plan, QA sign-off, Slack recap, or Jira ticket — then auto-scan it for AI tells before handing it back. Also rewrites existing text into your voice. Say "write a bug report", "draft a test plan", "QA sign-off", "Slack recap", "Jira ticket", or "write this in my voice".
user-invocable: true
---

# QA Doc Writer

Turn a rough description (or an existing draft) into a finished QA document that
reads like *this person* wrote it, in the right shape for the document type,
with AI tells scanned out before it's handed back.

## Resolve the voice (always, first)

1. If `training/voice/profile.md` exists → that's the voice. Read it.
2. Else read `../../references/team-baseline.md` (Lodgify PX QA house style) and
   tell the user: "I'm using the team house style — train your voice anytime
   and the next one will sound like you."
3. Apply it using `../../references/voice-matching-rules.md`. The cardinal rule:
   match HOW they write, never reuse WHAT past docs were about.

## Determine the document type

From the request or the router. Then load the matching guide:
`../../references/doc-types/{type}.md` where type is one of:
`bug-report`, `test-plan`, `qa-signoff`, `slack-recap`, `jira-ticket`.
("test-strategy" maps to the `test-plan` guide.)

If the type is ambiguous, ask one question: "Is this a bug report, a Jira
ticket, a test plan, a sign-off, or a Slack recap?" Don't guess and produce the
wrong shape.

## Gather the minimum facts

Each doc-type guide lists its required fields (e.g., a bug report needs
environment, steps, expected, actual, impact). If a required field is missing
and you can't infer it, ask — briefly, batched into one message. Don't invent
repro steps, severities, or test results. Fabricated QA facts are worse than
missing ones.

## Write

1. Follow the doc-type guide for **structure** (sections, fields, ordering).
2. Follow the profile for **voice** (tone position for *this* doc type,
   vocabulary, sentence cadence, archetype lean, structure habits).
3. Keep structured content structured: numbered repro steps, expected/actual
   blocks, coverage tables. These should be terse and parallel — that's correct,
   not an AI tell.
4. Keep prose in their cadence: vary sentence length, lead with the finding,
   close with impact. Use their Power Words; avoid their Avoid Words.

## Scan before handing back (the parallel AI-pattern pass)

Always run the scanner on the prose before showing the draft:

```bash
python3 ../../scripts/qa-pattern-scanner.py <draft-file>
```

- **Score ≥ 90 (A):** hand it over.
- **Score 80-89 (B):** fix the one or two flagged spots, re-scan, then hand over.
- **Score < 80:** revise the flagged prose (not the legitimate structured
  content), re-scan, and only then present. Mention the before/after score so
  the QA sees the pass happened: "Scanned clean — 94/100."

Never report a passing score without actually running the scanner.

## Rewrite mode

If the user pastes existing text and says "write this in my voice":
1. Keep all the QA facts intact — same steps, same severity, same results.
2. Re-voice the prose to match the profile.
3. Preserve structured blocks; only re-voice the prose around them.
4. Scan, fix, present. Show what changed at a high level.

## Approval gate

- Always show the draft before saving.
- **Never** post to Slack, push to Jira, publish to Notion, or send anything
  without explicit approval. Drafting is fine; the side-effectful action needs
  a clear yes. If asked to post, prepare it and confirm: "Ready to post to
  #qa-releases — go?"

## Rules

- Right shape for the doc type + right voice for the person + scanned clean.
  All three, every time.
- Never fabricate QA facts (steps, environments, severities, pass/fail).
- Generic prose means the profile wasn't applied — go back and apply it.
- Patterns not content: never echo a past bug's specifics or phrasings.
