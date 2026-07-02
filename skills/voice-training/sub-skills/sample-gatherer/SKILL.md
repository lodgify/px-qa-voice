---
name: sample-gatherer
description: Gather a QA's real writing samples from wherever they live — Jira, Notion, Slack, local files, or paste.
user-invocable: false
---

# Sample Gatherer (QA)

Collect a PX QA's actual work documents to learn their voice. The richer and
more *typical* the samples, the better the profile.

## What makes a good sample

Ask for their **real, representative** QA writing — not their most polished
one-off. The voice we want is the one they use every day:
- Bug reports / defect write-ups
- Test plans or test strategy docs
- QA sign-offs or release notes
- Slack recaps / stakeholder updates
- Jira ticket descriptions

A spread across types is ideal — it tells us how their voice shifts between a
terse Jira ticket and a longer test strategy. Note that range; it's useful data.

## Flow

**1. Check the inbox first**
Look in `inbox/` and `training/voice/samples/` for anything already there.
If found: "Looks like you've already got some samples in — [list filenames].
Use these, or pull more from somewhere?"

**2. Offer sources** (only those actually available in this Cowork)
- **Jira** — if an Atlassian connector is available, search recent tickets
  authored by them (bug reports, ticket descriptions). Surface candidates with
  keys and titles; let them pick.
- **Notion** — search recent QA pages (test plans, sign-offs they wrote).
- **Slack** — pull a few of their recent recap/update messages from QA or
  release channels.
- **Local files** — ask for a folder path, glob for `.md`, `.txt`, `.docx`.
- **Paste** — always available as the fallback.

Present what's reachable. Never block on a missing connector — if Jira isn't
connected, just say "No Jira here, no problem — paste a couple or point me to a
folder."

**3. Confirm before reading**
Never read a file or fetch a page without confirming the path/selection first.

**4. Validate count**
- Minimum **3** to proceed.
- **5+** strongly preferred — more types = better range data.
- Under 3: ask for one more warmly. "One more bug report would really help me
  nail how you write these."

**5. Save samples**
Save each to `training/voice/samples/` with a clean, type-tagged filename:
`bug-report-2026-03.md`, `test-plan-checkout.md`, `slack-recap-feb.md`,
`jira-ticket-msg-1234.md`. One file per sample. Strip anything sensitive the QA
flags (customer PII, internal credentials) before saving.

**6. Update the index**
Add/update the Training Data section in `.coworker/index.md` with the new
sample count and the types covered.

**7. Hand off**
Return control to the caller with the sample count and the type breakdown.

## Rules

- Always check `inbox/` and `training/voice/samples/` before asking where
  writing lives — the answer may already be there.
- Always offer paste as a fallback.
- Confirm paths/selections before reading. Never auto-read.
- Ask for *typical* writing, not just their best — we want their real voice.
- Keep it a chat, not a form.
