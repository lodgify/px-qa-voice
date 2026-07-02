---
name: px-qa-voice
description: Write QA documents in your own voice and keep AI tells out of them. The entry point for the PX QA voice system — routes to voice training, QA doc writing, AI-pattern scanning, and refinement. Say "px qa voice", "write this in my voice", "train my QA voice", "scan this for AI patterns", "write a bug report", "draft a test plan", "QA sign-off", "Slack recap", or "Jira ticket".
user-invocable: true
---

# PX QA Voice

The front door for Lodgify PX QAs who want their QA documents to sound like
*them*, not like an AI. Three jobs, one system:

1. **Train** a voice profile from your real QA writing (and keep training it).
2. **Write** QA docs in that voice — bug reports, test plans, QA sign-offs,
   Slack recaps, Jira tickets.
3. **Scan** any draft for AI tells and fix them.

Everything reads from and writes to your Cowork workspace under
`training/voice/`. Nothing leaves your machine.

## Preflight (run silently — never block)

1. **Profile exists?** Check whether `training/voice/profile.md` exists.
   - If it does **not** exist and the user is asking to *write* or *scan*
     something: don't stop them. Use the team baseline
     (`references/team-baseline.md`) for voice and offer training afterward:
     "I wrote this against the Lodgify PX QA house style. Want me to learn
     *your* voice so the next one sounds like you? Takes about 5 minutes."
   - If it does **not** exist and the user invoked the system cold (just
     "px qa voice" with no task): go straight to onboarding — route to
     **voice-training**. This is the first-run experience: ask for reference
     documents and start learning their voice.
2. **Workspace index?** If `.coworker/index.md` is missing, that's fine —
   skills create their own entries as they save.

## Routing

Match intent and run the right skill. Detect the QA document type from context.

| Intent | Route to |
|--------|----------|
| Cold start / "px qa voice" / "set up my voice" / "train my voice" | `skills/voice-training/SKILL.md` |
| "Write a bug report" / "defect write-up" | `skills/qa-doc-writer/SKILL.md` (doc-type: bug-report) |
| "Write a test plan" / "test strategy" | `skills/qa-doc-writer/SKILL.md` (doc-type: test-plan / test-strategy) |
| "QA sign-off" / "release notes" / "ready to ship?" writeup | `skills/qa-doc-writer/SKILL.md` (doc-type: qa-signoff) |
| "Slack recap" / "stakeholder update" / "post this to the channel" | `skills/qa-doc-writer/SKILL.md` (doc-type: slack-recap) |
| "Jira ticket" / "ticket description" | `skills/qa-doc-writer/SKILL.md` (doc-type: jira-ticket) |
| "Write this in my voice" / "make this sound like me" (existing text) | `skills/qa-doc-writer/SKILL.md` (rewrite mode) |
| "Scan for AI" / "score my writing" / "check for AI tells" / "ai hunter" | `skills/ai-pattern-scanner/SKILL.md` |
| "Apply my voice and scan this" / "finish this QA doc" / called by another skill | `skills/finish-qa-doc/SKILL.md` |
| "Does this sound like me?" / "test my voice" / "refine my voice" | `skills/refine-voice/SKILL.md` |
| "Update my vocabulary" / "vocabulary audit" | `skills/vocabulary-analyzer/SKILL.md` |
| "Map my sentences" / "sentence fingerprint" | `skills/sentence-fingerprint/SKILL.md` |
| "Recalibrate my tone" / "tone grid" | `skills/tone-calibrator/SKILL.md` |
| "Re-extract my voice DNA" / "analyze my writing voice" | `skills/voice-dna-extractor/SKILL.md` |
| "Recompile my profile" / "rebuild my voice profile" | `skills/voice-compiler/SKILL.md` |

## Running in parallel with other QA-skill generation

This plugin is designed to sit *alongside* whatever else a QA is doing in
Cowork. When another skill generates a QA document — for example
`pxqa-collaborative-assistant`, which generates test strategy documents — that
skill should run a **finishing pass** as its last step before presenting the
draft.

The clean way to do this is to delegate to the **`finish-qa-doc`** skill. The
calling skill keeps owning generation (structure, facts, the collaborative
flow); `finish-qa-doc` voices the prose and runs the AI scan, then hands the
polished draft back. The calling skill does not need to know where the profile
or scanner live — `finish-qa-doc` owns those paths.

So the contract is one call: **the generating skill delegates its finished
draft to `finish-qa-doc` with the doc type.** Full wiring instructions and a
paste-in block for the other skill's `SKILL.md` are in
`references/INTEGRATION.md`.

(Lower-level contract, if a skill wants to inline it instead of delegating:
read `training/voice/profile.md`, apply `references/voice-matching-rules.md`,
then scan with `scripts/qa-pattern-scanner.py` and fix below-B prose. The
built-in `qa-doc-writer` and `finish-qa-doc` both do this.)

## The two-layer voice model

- **Team baseline** (`references/team-baseline.md`): the shared Lodgify PX QA
  house style. Ships with the plugin. Used as the default before an individual
  has trained, and as the floor every individual profile inherits.
- **Individual profile** (`training/voice/profile.md`): one person's voice,
  built from their own reference documents. Overrides and extends the baseline.

Resolution order when writing: **individual profile → team baseline → plain,
direct QA prose.** Always use the most specific one available.

## Rules

- Never publish, post to Slack, or push to Jira without explicit approval.
  Show the draft first.
- Voice is about HOW someone writes, never WHAT a past doc was about. Never
  carry specific bug details, product names, or one-off phrasings from
  training samples into new docs. (See `references/voice-matching-rules.md`.)
- The profile is a living document. Encourage re-running single dimensions
  ("update my vocabulary", "recalibrate my tone") as the QA's writing evolves.
- Keep it conversational. This is a colleague helping, not an intake form.
