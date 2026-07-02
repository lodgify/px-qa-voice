---
name: voice-training
description: Train your QA voice from your real writing. Gathers reference documents (bug reports, test plans, sign-offs, Slack recaps, Jira tickets), analyzes them across five dimensions, and compiles a reusable voice profile. This is the first-run onboarding. Say "train my QA voice", "set up my voice", "learn how I write", or "build my voice profile".
user-invocable: true
---

# Voice Training (QA)

Runs the full voice-training pipeline for a PX QA. The goal: by the end, the
system can draft a bug report or test plan that reads like *this specific
person* wrote it. Keep it feeling like a conversation with a colleague, not a
wizard. Never say "Step 1 of 8" — just flow through it.

## Preflight (run silently)

1. **Samples already gathered?** Read `.coworker/index.md` (if present) to see
   if `training/voice/samples/` already has documents. If yes, you can skip
   straight to analysis and just confirm: "Looks like you've already dropped
   some samples in — want me to use those?"
2. **Already trained?** If `training/voice/profile.md` exists:
   "You've already got a voice profile. Want to start fresh with new samples,
   or just tune up what we've got?" If tune-up, route to the single dimension
   they want instead of the full run.

## Flow

Execute these in sequence. Each step builds on the previous one's saved output.
Do **not** skip steps to save time.

### 1. Gather reference documents
Execute `sub-skills/sample-gatherer/SKILL.md`.
This is the "ask for references" moment the user expects on first invoke. Ask
for their **best** QA writing — the bug reports and test plans they'd be happy
to be judged on. Minimum 3, ideally 5+.

### 2. Extract Voice DNA + archetype mix
Execute `../voice-dna-extractor/SKILL.md` (tell it samples are already gathered
so it doesn't re-ask). This produces the core voice/style attributes AND the
QA archetype mix (Reproducer / Risk-Framer / Evidence-Anchorer / Systematizer /
User-Advocate).

### 3. Analyze vocabulary
Execute `../vocabulary-analyzer/SKILL.md`.

### 4. Map sentence fingerprint
Execute `../sentence-fingerprint/SKILL.md`.

### 5. Calibrate tone
Execute `../tone-calibrator/SKILL.md`.

### 6. Compile the profile
Execute `../voice-compiler/SKILL.md`. This stitches every analysis into
`training/voice/profile.md` — the master file everything else reads.

### 7. Test it once
Execute `../refine-voice/SKILL.md` with a quick first test so the QA sees the
profile working on a real doc type, and the profile gets its first refinement.

### Wrap up
Tell them plainly:
"Done. Your voice profile is saved at `training/voice/profile.md`. From now on,
when I write a bug report, test plan, sign-off, Slack recap, or Jira ticket,
I'll use it. This isn't locked in — say 'update my vocabulary' or 'recalibrate
my tone' anytime, and every time you tell me 'that doesn't sound like me,' it
gets sharper."

## Rules

- Run the full pipeline on first training. Don't cut steps for speed.
- Save the final profile only after the pipeline completes and the QA approves.
- If a step produces weak results (e.g., too few samples to find vocabulary
  patterns), say so honestly and recommend the fix (more samples), rather than
  inventing patterns.
- The team baseline (`../../references/team-baseline.md`) is the floor. If a
  dimension can't be determined from samples, inherit the baseline value rather
  than guessing.
