---
name: voice-dna-extractor
description: Extract your QA Voice DNA from your writing — the core voice and style attributes plus your QA archetype mix. Say "extract my voice DNA", "analyze my QA writing voice", or "what's my voice DNA".
user-invocable: true
---

# Voice DNA Extractor (QA)

The core analysis. Reads a QA's reference documents and pulls out the
fingerprint of how they write — what they emphasize (voice), how they say it
(style), and which QA archetypes they lean on.

## Flow

**1. Check for existing DNA**
If `training/voice/analysis/voice-dna.md` exists, read it and offer to update
rather than overwrite.

**2. Get samples**
If running inside the full training pipeline, samples are already in
`training/voice/samples/` — read those, don't re-ask. Otherwise delegate to
`../voice-training/sub-skills/sample-gatherer/SKILL.md`. If there are no
samples and the user wants to proceed: "I need a few of your QA docs to work
from. Paste a couple, or point me to them?"

**3. Extract voice attributes**
Read every sample. Pull out how this person *approaches* a QA document:
- How they open (jump to the defect? set context first? lead with impact?)
- How they signal severity and risk
- How directly they state findings vs. hedge
- How they address the reader (peer dev? release manager? stakeholder?)
- Where their attention goes (repro precision? business impact? evidence?
  coverage? the user's experience?)

Quote real lines as *evidence* to show them — but the saved DNA captures
PATTERNS ("leads bug reports with one-line impact, then repro steps"), not the
quotes themselves. A specific bug's wording belongs to that bug, not the profile.

**4. Analyze writing style**
On the technical dimensions:
1. **Word choice** — formal vs. plain; how much QA jargon, used how
2. **Sentence structure** — simple vs. complex; how much variety
3. **Rhythm / pacing** — terse throughout, or long setup + short verdict
4. **Point of view** — "I reproduced", "we should", passive "it was observed"
5. **Structure habits** — headers? bullet-heavy? tables? numbered repro steps?

**5. Profile the QA archetype mix**
Score the samples against the 5 QA archetypes (full definitions in
`../../references/qa-archetypes.md`):
1. **The Reproducer** — leads with exact steps, env, preconditions
2. **The Risk-Framer** — frames by impact, severity, who/what is affected
3. **The Evidence-Anchorer** — logs, request IDs, screenshots, data first
4. **The Systematizer** — coverage matrices, checklists, structured test design
5. **The User-Advocate** — frames from guest/host/PX perspective, plain pain

Give a percentage mix that sums to 100, each percentage backed by actual
markers in the text — not vibes. Show evidence for every archetype above 10%.
Present it as a discovery: "You're mostly Reproducer with a strong Risk-Framer
streak — you nail the steps, then always tell the reader why it matters."

**6. Merge and compile**
Deduplicate patterns across samples. If samples differ by type (terse on Jira,
fuller in test plans), record that range — it's how the profile will adapt per
doc type.

**7. Save**
On approval, save to `training/voice/analysis/voice-dna.md` with a timestamp
and the archetype mix. Update `.coworker/index.md` noting Voice DNA exists.

## Rules

- Minimum 3 samples. If only 2, encourage a third.
- Quote real evidence — don't list traits abstractly.
- Find what's DISTINCTIVE first, then what's common.
- Never invent traits or archetype scores not in the samples.
- Patterns, not content: store "draws on log evidence", never the specific log
  line from a past ticket.
- If samples are all one type, say so: "These are all Jira tickets, so I've got
  your terse voice down but not your longer test-plan voice. Add one and I'll
  round it out."
