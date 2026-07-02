---
name: refine-voice
description: Test your voice profile on a real QA doc and refine it from your feedback — this is how the profile learns over time. Say "does this sound like me", "test my voice", or "refine my voice".
user-invocable: true
---

# Refine Voice (QA)

The learning loop. Write a real QA document using the profile, get the QA's
reaction, and feed that reaction back into the profile so it sharpens. This is
what "learns over time" actually means — every round of "that's not how I'd say
it" makes the next draft closer.

## Flow

**1. Load the profile**
Read `training/voice/profile.md`. If missing, route to `../voice-compiler` (or
`../voice-training` if nothing's been analyzed yet).

**2. Pick a realistic test**
Ask what to test on — ideally a doc type and topic they write often:
"Want me to write a sample bug report, a Jira ticket, a test-plan section, a
sign-off, or a Slack recap? Pick something you'd normally write."
Use a generic-but-realistic scenario so no real defect data is needed, OR let
them hand you a real one.

**3. Generate**
Write 150-250 words (or the natural length for the type) via
`../qa-doc-writer/SKILL.md`, applying the profile. Scan it clean first.

**4. Get the reaction**
Present it and ask directly: "Does this sound like you? What's off — too
formal, wrong words, wrong rhythm, wrong order?"

**5. Map feedback to the profile**
- Tone is off → adjust the tone-grid position (which doc type?)
- Wrong words → update Power / Avoid / Replacement lists
- Rhythm is off → update the sentence fingerprint
- Structure is off → update structure habits
- Wrong emphasis (e.g., "I lead with impact, you led with steps") → adjust the
  archetype mix and voice attributes

**6. Apply and regenerate**
Update the relevant profile sections, regenerate, scan, show again.

**7. Iterate**
Up to 5 rounds. After 5, if it's still off, recommend deeper work: "We're
chasing it round in circles — adding 2-3 more real samples would fix this
faster than more tweaks. Want to do that?"

**8. Save**
Save the updated `training/voice/profile.md` with a new timestamp and a short
note on what changed and why. Update `.coworker/index.md`.

## Rules

- Generate in formats they actually write — never a generic paragraph.
- Take all feedback without pushback. They're the ground truth on their voice.
- Show the exact profile changes after each round so they can see it learning.
- Stop the moment they're satisfied.
- Cap at 5 rounds per cycle; beyond that, recommend more samples instead.
- Never bake a single document's specifics into the profile — only the
  patterns the feedback reveals.
