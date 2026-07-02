# Integrating px-qa-voice with other QA skills

This explains how to make any other QA skill — for example
`pxqa-collaborative-assistant`, which generates test strategy documents — use
px-qa-voice so its output comes out in the QA's voice and passes the AI-pattern
check.

## The model

Keep responsibilities separate:

- **Your skill** (`pxqa-collaborative-assistant`) owns **generation**: the
  collaborative Q&A, the test-strategy structure, the actual content and facts.
- **px-qa-voice** owns the **finishing pass**: voicing the prose and scanning
  out AI tells.

Your skill does its normal job, then — as its last step before presenting the
draft — delegates the finished draft to px-qa-voice's `finish-qa-doc` skill.
That skill re-voices the prose and runs the scanner, leaving all your structure
and facts intact, and hands the polished draft back.

You do **not** need to know where the profile or scanner live. `finish-qa-doc`
owns those paths. You just call it by name.

## What to add to `pxqa-collaborative-assistant/SKILL.md`

Paste this section near the end of the skill's flow, right before it presents
or saves the test strategy:

```markdown
## Finishing pass — voice + AI check (px-qa-voice)

After the test strategy draft is fully assembled, and before presenting or
saving it, run a finishing pass so it reads in the QA's voice and passes the
AI-pattern check.

Delegate the completed draft to the **finish-qa-doc** skill (from the
px-qa-voice plugin). Pass it:
- the draft (text or file path), and
- the doc type: `test-strategy`.

finish-qa-doc will:
1. apply the QA's voice profile (`training/voice/profile.md`, or the team
   baseline if untrained) to the PROSE only — summaries, risk rationale,
   approach narrative, go/no-go reasoning;
2. leave all structured content untouched — scope/out-of-scope, coverage
   matrices, test-design tables, entry/exit criteria;
3. preserve every QA fact exactly — scope, risk levels, coverage, criteria;
4. run the AI-pattern scanner and fix flagged prose until it scores at least
   B (80);
5. return the polished draft plus its score.

Then present the finished draft as normal, including the score
("Voiced to your profile, scanned 94/100"). Do not post or save without the
QA's approval.

If px-qa-voice is not installed, skip this pass and present the draft as-is.
```

## If you'd rather inline it (no delegation)

If you prefer not to delegate and want the logic directly inside the assistant,
replace the delegation with these two steps (the assistant then needs the
plugin paths):

```markdown
1. Read the voice profile at `training/voice/profile.md` (fall back to the
   px-qa-voice team baseline at `<px-qa-voice>/references/team-baseline.md`).
   Apply it to the prose using
   `<px-qa-voice>/references/voice-matching-rules.md`. Keep structured content
   and all QA facts intact.
2. Scan the prose:
   `python3 <px-qa-voice>/scripts/qa-pattern-scanner.py <draft-file>`
   Fix flagged prose until the score is >= 80, then present with the score.
```

Replace `<px-qa-voice>` with the installed plugin path. Delegation to
`finish-qa-doc` is preferred because it keeps those paths in one place.

## First-run behavior for a QA who hasn't trained yet

If the QA runs `pxqa-collaborative-assistant` before training a voice profile,
the finishing pass uses the **team baseline** and the result still passes the
AI check. finish-qa-doc will mention they can train their own voice so the next
strategy sounds like them. Nothing blocks.

## Quick test

1. Run `pxqa-collaborative-assistant` and generate a short test strategy.
2. Confirm the presented draft ends with a scanner score.
3. Confirm scope tables / coverage matrices / criteria are unchanged, and only
   the prose reads in the QA's voice.
