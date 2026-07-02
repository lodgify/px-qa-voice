# PX QA Voice

A Cowork plugin for Lodgify PX QAs. It makes your QA documents sound like
*you*, not like an AI, and keeps AI writing tells out of them. It learns your
voice from your real writing and gets sharper every time you correct it.

It runs alongside whatever else you do in Cowork: when you generate a QA
document, this applies your voice and scans the draft for AI patterns before
you hand it over.

## What it does

1. **Trains** an individual voice profile from your real QA writing — bug
   reports, test plans, sign-offs, Slack recaps, Jira tickets — layered on a
   shared Lodgify PX QA team baseline.
2. **Writes** QA docs in that voice, in the right shape for each document type.
3. **Scans** any draft for AI tells (QA-aware: it ignores numbered test steps,
   factual negation, and legitimate QA jargon) and helps you fix them.
4. **Refines** the profile from your feedback, so it learns over time.

## First run

Invoke it (`px qa voice`) and, if you haven't trained yet, it asks for a few of
your real QA documents as references. Give it your best, most *typical* writing
— 3 minimum, 5+ ideal, across a couple of document types. It analyzes them and
saves a profile. From then on, every QA doc it writes uses your voice.

## Everyday use

- "Write a bug report for [thing]" → drafts it in your voice, scanned clean.
- "Draft a test plan for the [feature] release"
- "QA sign-off for [release]"
- "Slack recap of the [topic] retro"
- "Jira ticket for [task/bug]"
- "Write this in my voice" (paste existing text) → re-voices it, keeps the facts.
- "Scan this for AI patterns" → score + fixes.
- "Does this sound like me?" → test and refine the profile.

Tune single dimensions anytime: "update my vocabulary", "recalibrate my tone",
"map my sentences".

## Where things live

```
training/voice/
  samples/        your reference documents
  analysis/       per-dimension analysis (DNA, vocabulary, sentences, tone)
  profile.md      your compiled voice profile — the master file
```

The team baseline ships in `references/team-baseline.md` and is the default
voice before you've trained, plus the floor your profile inherits. Edit it to
evolve the shared house style.

## How other skills plug in (parallel use)

When another skill generates a QA document — for example
`pxqa-collaborative-assistant`, which generates test strategy documents — it
runs a finishing pass as its last step by delegating the finished draft to the
**`finish-qa-doc`** skill. That skill applies the voice profile to the prose
and runs the AI-pattern scan, leaving the generating skill's structure and QA
facts intact, then hands the polished draft back with a score.

The calling skill doesn't need to know any paths — it just calls `finish-qa-doc`
by name with the doc type. Full wiring instructions and a paste-in block for the
other skill's `SKILL.md` are in `references/INTEGRATION.md`.

If a skill prefers to inline the logic instead: read `training/voice/profile.md`
(fall back to `references/team-baseline.md`), apply
`references/voice-matching-rules.md`, then scan with
`scripts/qa-pattern-scanner.py` and fix anything below a B (80). The built-in
`qa-doc-writer` and `finish-qa-doc` both do this automatically.

## The scanner

`scripts/qa-pattern-scanner.py` is deterministic, instant, and dependency-free
(standard-library Python only). It's QA-aware: it strips repro steps, tables,
and code before scoring, allowlists QA terms, and only flags the rhetorical
"not X, but Y" pivot rather than plain factual negation.

```
python3 scripts/qa-pattern-scanner.py path/to/draft.md
python3 scripts/qa-pattern-scanner.py -          # stdin
python3 scripts/qa-pattern-scanner.py --test     # demo
```

## Skills

| Skill | What it does |
|-------|--------------|
| `px-qa-voice` | Entry point / router; first-run onboarding |
| `voice-training` | Full training pipeline |
| `voice-dna-extractor` | Voice/style attributes + QA archetype mix |
| `vocabulary-analyzer` | Power / avoid / replacement word lists |
| `sentence-fingerprint` | Prose cadence + list/step habits |
| `tone-calibrator` | Tone grid position per document type |
| `voice-compiler` | Compiles the master profile |
| `qa-doc-writer` | Writes QA docs in voice + auto-scans |
| `finish-qa-doc` | Finishing pass other skills delegate to (voice + scan a draft) |
| `ai-pattern-scanner` | QA-aware AI-tell scan |
| `refine-voice` | Test + refine loop (learns over time) |
