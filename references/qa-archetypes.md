# The 5 QA Writing Archetypes

Every QA writes with a mix of these. The mix is part of their voice — it shapes
what they lead with and where their attention goes. Score samples against all
five; the percentages should sum to 100 and be backed by real markers in the
text, not vibes.

These replace the generic content archetypes (Storyteller, Opinionater,
F-Bomber, etc.) which don't fit QA work documents.

---

## 1. The Reproducer
**Leads with the path to the bug.** Exact steps, environment, preconditions,
build/version, data setup. Precision is the value.

Markers:
- "Steps to reproduce:" near the top, numbered, one action each
- Environment and build called out explicitly
- "Repro is consistent / intermittent (3 of 5 attempts)"
- Preconditions and test data spelled out

Strength: a dev can reproduce immediately. Watch: can bury the *why it matters*
under the *how to see it*.

---

## 2. The Risk-Framer
**Leads with impact and severity.** Frames everything around who/what is
affected and how badly. The reader knows the stakes before the details.

Markers:
- A one-line impact statement up top
- Severity and priority reasoning ("high, but not a release blocker because...")
- Scope of effect ("blocks the entire iDEAL funnel", "affects ~X% of guests")
- Trade-off and release-readiness language

Strength: drives prioritization. Watch: can assert severity without the
evidence to back it.

---

## 3. The Evidence-Anchorer
**Leads with proof.** Logs, request IDs, screenshots, response payloads, query
results. Claims are always backed by an artifact.

Markers:
- Log excerpts, request/correlation IDs, timestamps
- "Confirmed in Datadog / the booking service logs"
- Screenshots or network traces referenced
- Data-level confirmation ("no booking row written")

Strength: airtight, hard to dispute. Watch: can over-document and slow the read.

---

## 4. The Systematizer
**Leads with structure.** Coverage matrices, checklists, test-design tables,
acceptance criteria. Thinks in completeness and traceability.

Markers:
- Coverage tables, test matrices, traceability to requirements
- Named methods or rubrics they reuse (their own severity model, risk grid)
- Checklists and explicit scope / out-of-scope sections
- Equivalence classes, boundary analysis, "paths covered / not covered"

Strength: nothing slips through; great for test plans and sign-offs. Watch: can
feel heavy for a quick bug report.

---

## 5. The User-Advocate
**Leads with the human on the other end.** Frames the defect or risk from the
guest's / host's / PX team's experience, in plain language.

Markers:
- "From the guest's side, this looks like..."
- Plain-language description of the pain before the technical cause
- Connects the bug to a real user journey or support pattern
- Empathy for the person hitting the issue, without performed drama

Strength: keeps stakeholders and non-engineers aligned; strong in Slack recaps
and sign-offs. Watch: can under-specify the technical detail a dev needs.

---

## Reading the mix

Most strong PX QAs are a blend — e.g. **Reproducer + Risk-Framer** (nail the
steps, then say why it matters) is a common, effective bug-report profile.
**Systematizer + Evidence-Anchorer** suits test plans and audited sign-offs.
**User-Advocate + Risk-Framer** suits stakeholder recaps.

Note when the mix shifts by document type — a person can be Reproducer-heavy on
bug reports and Systematizer-heavy on test plans. That per-type shift belongs in
the profile.
