# Trauma Team Leader — Consolidation Plan

_Updated 2026-12-07. Chapter numbers refer to the current 30 chapters in
`manuscript/` (see FINAL-STRUCTURE.md). Sources are mapped in CONTENT-MAP.md;
overlaps are listed in DUPLICATION-MAP.md._

## Purpose

This document tracks the work of turning the manuscript into a consolidated,
non-repetitive book.

No substantive content is deleted. Each section is classified as:

- KEEP — retain in its current canonical chapter
- MERGE — merge with another section covering the same concept
- MOVE — relocate to a more appropriate chapter
- CROSS-REFERENCE — retain the concept but avoid repeating the full explanation
- REWRITE — preserve the substance while improving structure and reducing duplication
- CREATE — new connective material required by the final architecture

## Status Values

- DONE — finished
- PLACED — chapter is in its final position and numbered; text not yet de-duplicated
- OPEN — work not started
- DECISION NEEDED — the author must choose before work can start

---

# Phase 0 — Rebuild Into 30 Chapters

Completed 30 August 2026 (commits `117f4cc` to `d5abc1d`).

- Chapter files renamed and renumbered 1–30.
- Chapter 1 rewritten; Chapter 15 (Exposure) written new.
- Chapter 5 built from the August consolidation of the trauma team and
  activation drafts (commits `e298f7b`, `5cbe619`).
- Chapter 28 formed by joining the error-management and clinical-governance drafts.
- Chapter 29 formed by joining the handover, complex-trauma and
  resource-limited drafts.
- Earlier drafts moved to `archive/`.

Status: DONE

---

# Chapter Status

| Ch | Title | Placement | De-duplication | Notes |
|---|---|---|---|---|
| 1 | The Major Trauma Patient | DONE | OPEN | New text; review archived old 01 (13,394 words) for material worth keeping |
| 2 | First Minutes of Trauma Resuscitation | DONE | OPEN | Ends mid-chapter; restore the rest from archived old 02 |
| 3 | Primary Survey: <C>ABCDE | DONE | OPEN | |
| 4 | Secondary Survey and Definitive Assessment | DONE | OPEN | Ends mid-chapter; restore the rest from archived old 04 |
| 5 | The Trauma Team and Team Activation | DONE | DONE (August) | Merged team + activation. Chapter heading reads "Trauma Team Activation"; file name says "The Trauma Team and Team Activation" |
| 6 | Roles and Responsibilities | DONE | OPEN | |
| 7 | Team Briefing Before Patient Arrival | DONE | OPEN | |
| 8 | Who Is the Trauma Team Leader? | DONE | OPEN | Overlaps Ch 9 and Ch 10 |
| 9 | Responsibilities of the Trauma Team Leader | DONE | OPEN | Overlaps Ch 8 |
| 10 | Leading the Primary Survey | DONE | OPEN | Ends mid-chapter; no fuller draft in archive |
| 11–20 | Clinical chapters | DONE | OPEN (light) | Keep clinical depth; cut repeated leadership theory only |
| 21 | Prioritisation and Delegation | DONE | OPEN | |
| 22 | Communication and Closed-Loop Communication | DONE | OPEN | Old "Communication During Resuscitation" never merged in |
| 23 | Situational Awareness | DONE | OPEN | Section numbers still 17.x |
| 24 | Anticipating the Next Problem | DONE | OPEN | |
| 25 | Managing the Team During Crisis | DONE | OPEN | One section still numbered 19.1 |
| 26 | Debriefing and Team Reflection | DONE | OPEN | Ends mid-chapter; no fuller draft in archive |
| 27 | Team Performance and Human Factors | DONE | OPEN | |
| 28 | Error Management, Safety and Clinical Governance | PLACED | OPEN | Joined chapter; internal repetition |
| 29 | Handover, Transfer, Complex Trauma and Resource Constraints | PLACED | OPEN | Joined chapter (22,060 words); internal repetition; mixed section numbering |
| 30 | Uncertain and Evolving Situations | DONE | OPEN | |

---

# Phase 1 — Decide on Chapters Not in the Manuscript

Six drafts (about 41,000 words) are only in `archive/manuscript-pre-rebuild/`,
and the planned closing chapter was never written. For each, choose: restore as
a chapter, MERGE into an existing chapter, or keep in archive.

## 1.1 The Leader's Mental Model
Source: `12-the-leaders-mental-model.md` (6,596 words)
Option: MERGE into Ch 8 or Ch 23, or restore after Ch 9.
Status: DECISION NEEDED

## 1.2 Decision-Making Under Pressure
Source: `14-decision-making-under-pressure.md` (8,665 words)
Option: restore in Part VI, or MERGE into Ch 30.
Status: DECISION NEEDED

## 1.3 Communication During Resuscitation
Source: `09-communication-during-resuscitation.md` (5,080 words)
Option: MERGE into Ch 22, as the August plan intended.
Status: DECISION NEEDED

## 1.4 Rare and High-Risk Scenarios
Source: `26-leading-the-trauma-team-in-rare-and-high-risk-scenarios.md` (6,804 words)
Option: restore in Part VIII.
Status: DECISION NEEDED

## 1.5 Special Populations (leadership)
Source: `27-leading-the-trauma-team-in-special-populations.md` (7,056 words)
Option: restore in Part V, or MOVE the paediatric and pregnancy sections into
Chs 19–20 and keep older/frail, anticoagulation, obesity and disability as a
new short chapter.
Status: DECISION NEEDED

## 1.6 Mass-Casualty and Disaster Incidents
Source: `29-leading-the-trauma-team-in-mass-casualty-and-disaster-incidents.md` (6,873 words)
Option: restore in Part VIII.
Status: DECISION NEEDED

## 1.7 Integrated Leadership Framework
Source: none.
Option: CREATE as a closing synthesis (See, Prioritise, Decide, Coordinate,
Communicate, Anticipate, Reassess, Escalate, Transition) with no new theory.
Status: DECISION NEEDED

Restoring any of these changes the chapter count from 30. Renumber chapter
files only once, after all Phase 1 decisions are made.

---

# Phase 2 — Joined Chapters

## Chapter 28 — Error Management, Safety and Clinical Governance
Action:
- MERGE the repeated sections listed in DUPLICATION-MAP.md Part B
  (speaking up ×3, cognitive bias ×2, safety pause ×2, handover ×2, escalation ×2).
- Keep one introduction and one closing summary.
- Consider REWRITE into two clear halves: safety during resuscitation, then
  governance after it.
Status: OPEN

## Chapter 29 — Handover, Transfer, Complex Trauma and Resource Constraints
Action:
- Decide whether to split back into three chapters (29A, 29B, 29C) or keep
  one chapter with three clearly headed parts.
- Remove the repeated introductions, closing principles and checklists, or
  keep one per part.
- Renumber sections consistently.
Status: DECISION NEEDED (split or keep), then OPEN

---

# Phase 3 — Leadership Core (Chapters 5–10)

Action:
- Ch 8 keeps leader identity and stance; MOVE duty lists to Ch 9.
- Ch 8 §8 (primary survey walk-through): CROSS-REFERENCE Ch 10.
- Chs 6, 8, 9: CROSS-REFERENCE Ch 21 for delegation and Ch 22 for
  closed-loop communication.
- Fix the Ch 5 chapter heading to match the agreed title.
Status: OPEN

---

# Phase 4 — Leadership Skills (Chapters 21–25)

Action:
- Ch 22 is the only full explanation of closed-loop communication and call-outs.
- Ch 23 §17.27–17.29 (next five minutes, if–then): CROSS-REFERENCE Ch 24.
- Ch 25: keep crisis-specific behaviour; CROSS-REFERENCE Ch 22 and Ch 27 for theory.
- Renumber Ch 23 sections (17.x → 23.x) and Ch 25 §19.1.
Status: OPEN

---

# Phase 5 — Human Factors, Safety and Learning (Chapters 26–28)

Action:
- Ch 27 is canonical for cognitive bias, speaking up and psychological safety.
- Ch 26 and Ch 28 apply them; CROSS-REFERENCE Ch 27.
Status: OPEN

---

# Phase 6 — Beyond the Resuscitation Room (Chapters 29–30)

Action:
- Ch 30: keep uncertainty-specific leadership; CROSS-REFERENCE Ch 23, 24 and
  29B for awareness, anticipation and the complex-trauma model.
- One "Reassessment After Every Major Intervention" section in the book
  (currently in Chs 23, 28, 29B and 30).
Status: OPEN

---

# Phase 7 — Clinical Chapters (11–20)

Action:
- Keep clinical content.
- Shorten repeated "shared mental model", "closed loop" and "common
  leadership errors" passages to brief applications with cross-references.
Status: OPEN

---

# Phase 8 — Finishing

| Task | Status |
|---|---|
| Finish Chapters 2, 4, 10 and 26, which end mid-chapter | OPEN |
| Add Part headings to the manuscript (or the build) | OPEN |
| Fix section numbering in Chs 23, 25 and 29 | OPEN |
| References: 22 of 30 chapters have no References section, Ch 1 has a placeholder, and Chs 3, 5, 6, 8, 9, 21 and 22 have lists still to verify | OPEN |
| Appendices A–G | IN PROGRESS (drafts not yet in the repository) |
| Update README project-structure tree to list all planning documents and `archive/` | OPEN |

---

# Execution Rules

1. Do not delete source files before consolidation is verified.
2. Renumber chapter files only once, after all Phase 1 decisions.
3. Do not remove substantive clinical content.
4. Do not duplicate complete explanations across chapters.
5. Establish one canonical location for every major leadership concept.
6. Use cross-references where repetition would otherwise occur.
7. Preserve clinically useful examples.
8. Preserve case-based reasoning where it adds application value.
9. After each consolidation group:
   - run structural checks,
   - inspect the diff,
   - commit the change.
10. Do consolidation work on a branch and review it before merging into `main`.
