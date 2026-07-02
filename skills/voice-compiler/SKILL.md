---
name: voice-compiler
description: Compile all your QA voice analysis into a single reusable voice profile that the doc-writer and any other skill can read. Say "compile my voice profile", "rebuild my profile", or "create my voice profile".
user-invocable: true
---

# Voice Compiler (QA)

Stitch every analysis component into one master file —
`training/voice/profile.md` — that the doc-writer and any other skill reads to
write in this QA's voice.

## Flow

1. Read all analysis files from `training/voice/analysis/`:
   - `voice-dna.md` — core voice/style attributes + archetype mix (**required**)
   - `vocabulary-lists.md` — power / avoid / replacement words
   - `sentence-fingerprint.md` — prose cadence + list/step habits
   - `tone-grid.md` — tone positions (ideally per doc type)
2. Check what's present. If `voice-dna.md` is missing: "I need your Voice DNA
   first — that's the foundation. Want me to run it?" For optional missing
   pieces, leave the section marked `TBD` and tell them how to fill it
   ("say 'recalibrate my tone' to add this").
3. Read `../../references/team-baseline.md`. For any dimension still `TBD`,
   inherit the baseline value rather than leaving it empty — the baseline is
   the floor.
4. Compile into this format and write it to `training/voice/profile.md`:

```markdown
# QA Voice Profile — [Name]
_Last updated: [timestamp] · Samples: [n] · Inherits: Lodgify PX QA baseline_

## Voice attributes
- [how they approach a QA doc — from Voice DNA]

## QA archetype mix
- Reproducer X% · Risk-Framer X% · Evidence-Anchorer X% · Systematizer X% · User-Advocate X%
- What that means in practice: [one line]

## Tone (per document type)
- Bug report: (Feel, Register) → [quadrant]
- Test plan: (Feel, Register) → [quadrant]
- Slack recap: (Feel, Register) → [quadrant]
- Jira ticket: (Feel, Register) → [quadrant]
- QA sign-off: (Feel, Register) → [quadrant]

## Vocabulary
- Power Words: [...]
- Avoid Words: [...]
- Replacements: [X → Y, ...]

## Sentence patterns (prose)
- Length: [...]  Structure: [...]  Beginnings: [...]  Transitions: [...]

## Structure habits
- [list/step format, expected/actual conventions, header style]

## Signature moves
- [structural tics that appear across 2+ samples — openers, verdict lines]

## Notes / aspirations
- [where they want to be vs. where they are]
```

5. Present it: "Here's your profile, distilled into instructions any skill can
   follow. I'll use this every time I write a QA doc for you."
6. Update `.coworker/index.md`: note the profile exists and that
   "QA doc-writer and the scanner read `training/voice/profile.md`."

## Rules

- Voice DNA is required; everything else enhances.
- The profile must work standalone — another skill should read it with no extra
  context.
- Use `TBD` for genuinely missing data, then fall back to the baseline value.
- **Patterns, not content.** Store metaphor/evidence DOMAINS and structural
  habits, never specific lines, bug details, or product names from samples. If
  a quote appears, label it `EXAMPLE`, never as text to reuse.
- **Exception:** named QA frameworks the person has built (a coverage model, a
  severity rubric they reuse) ARE part of their toolkit — include those.
- Always stamp a "last updated" timestamp. Remind them it improves every time
  they refine.
