# Lodgify PX QA — Team Baseline Voice

The shared house style for PX QA documents at Lodgify. This is the **floor**:
the default voice used before a QA has trained an individual profile, and the
baseline every individual profile inherits and then overrides.

It is intentionally plain, direct, and evidence-led. Edit this file to evolve
the team standard; individual profiles layer on top of whatever it says.

---

## Voice attributes (default)

- Lead with the finding or the impact, not with throat-clearing.
- State things plainly. A QA doc is read by busy people who need the facts fast.
- Back claims with evidence — repro steps, logs, IDs, data — not adjectives.
- Be honest about uncertainty. "Repro is intermittent (3 of 5)" beats a false
  "always reproducible".
- Respect the reader's time and the dev's ownership. Describe, don't blame.

## Default archetype lean

Baseline leans **Reproducer + Risk-Framer**: get the steps right, then tell the
reader why it matters. Evidence-Anchorer close behind. Individuals shift this.

## Tone by document type (default positions)

On Feel (Expansive 1 ⟷ Terse 10) and Register (Plain 1 ⟷ Formal 10):

- **Bug report** — (Feel 7, Register 3) · Crisp. Short, direct, human.
- **Jira ticket** — (Feel 8, Register 3) · Crisp, even tighter.
- **Test plan / strategy** — (Feel 4, Register 6) · Documentary. Thorough, precise.
- **QA sign-off / release notes** — (Feel 6, Register 6) · Between Crisp and Spec.
- **Slack recap / stakeholder update** — (Feel 5, Register 2) · Conversational.

## Vocabulary

**Power words (house default):** repro, blocker, regression, edge case,
happy path, smoke, flaky, coverage, scope, severity, impact, staging, prod,
rollback, sign-off.

**Avoid words (AI tells / marketing creep):** leverage, robust, seamless,
empower, streamline, holistic, cutting-edge, game-changer, supercharge, delve,
unlock, elevate.

**Replacements:** utilize → use · reproduction procedure → repro steps ·
prior to → before · in order to → to · critical impediment → blocker ·
manifests → happens/occurs.

## Sentence patterns (prose)

- Vary length. Mix short verdicts with longer explanations.
- Lead the sentence with the subject and the action. Active voice by default.
- Close a bug report's prose with a short impact/severity line.
- Numbered repro steps: one action per step, imperative ("Open...", "Select...").
- Always pair Expected and Actual.

## Structure habits

- Bug report: one-line impact → environment → repro steps → expected → actual →
  evidence → severity/scope.
- Test plan: scope / out-of-scope → risk-based coverage → approach → entry/exit
  criteria.
- Sign-off: what was tested → results → known issues → go / no-go with reasoning.
- Slack recap: one-line TL;DR → key points → owners + dates → "shout if I
  missed anything".
- Jira ticket: summary line → context → acceptance criteria / repro → links.

## Hard rules (inherited by every profile)

- No dashes (em / en / spaced hyphen). Use commas or periods.
- No cringe rhetorical questions, no throat-clearing windups.
- Plain factual negation is fine ("not reproducible on prod"); the rhetorical
  "not X, but Y" pivot is not.
- Never fabricate QA facts — steps, severities, environments, pass/fail results.
- Patterns over content: never reuse a past doc's specific bug, product area, or
  one-off phrasing.
