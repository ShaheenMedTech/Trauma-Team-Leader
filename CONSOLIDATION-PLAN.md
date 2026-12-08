# Trauma Team Leader — Consolidation Plan

_Updated 2026-12-08. Chapter numbers refer to the current 36 chapters in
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
- NEW — chapter restored from the archive on 8 December 2026
- OPEN — work not started
- DECISION NEEDED — the author must choose before work can start

---

# Phase 0 — Rebuild, Layout and Archived Chapters

| Step | Date | Status |
|---|---|---|
| Rebuild into 30 chapters (commits `117f4cc` to `d5abc1d`) | 30 Aug 2026 | DONE |
| Planning documents matched to the manuscript (PR #2) | 7 Dec 2026 | DONE |
| References list added to every chapter | 7 Dec 2026 | DONE (entries still to be checked by the author) |
| Ten blueprint sections applied to every chapter, headings only (PR #4, PR #6) | 7 Dec 2026 | DONE |
| Former Chapter 29 split into three chapters (PR #6) | 7 Dec 2026 | DONE |
| Appendices A–G first drafts (PR #3) | 7 Dec 2026 | DONE (18 [AUTHOR CHECK] items open) |
| Six archived drafts brought back (author decision) and book renumbered to 36 chapters | 8 Dec 2026 | DONE |

---

# Phase 1 — Archived Chapters

Decided by the author on 8 December 2026. All text was inserted word for word
and given the ten blueprint sections; nothing has been edited yet.

| Archived draft | What was done | Status |
|---|---|---|
| Decision-Making Under Pressure | Restored as Ch 23; §29–33 (cognitive bias) left out | DONE |
| Communication During Resuscitation | 24 new sections merged into Ch 24 | DONE |
| The Leader's Mental Model | Six framework sections merged into Ch 8 | DONE |
| Rare and High-Risk Scenarios | Restored as Ch 33; burns, inhalation and electrical sections left out | DONE |
| Special Populations | Paediatric, pregnancy and burns sections moved into Chs 19, 20 and 18; rest restored as Ch 21, without the general-leadership sections | DONE |
| Mass-Casualty and Disaster Incidents | Restored as Ch 36 | DONE |
| Integrated Leadership Framework (never drafted) | Write a closing synthesis, or leave out | DECISION NEEDED |

Follow-up for the restored chapters:
- Chs 21, 33 and 36 have no Clinical Scenario, Learning Objectives or
  references yet; Ch 23's draft reference list needs checking.
- Ch 21 opens with an author note pointing to Chs 18–20.

Status: OPEN

---

# Chapter Status

| Ch | Title | Placement | De-duplication | Notes |
|---|---|---|---|---|
| 1 | The Major Trauma Patient | DONE | OPEN | New text; archived old 01 (13,394 words) could be checked for material worth keeping |
| 2 | First Minutes of Trauma Resuscitation | DONE | OPEN | Ends mid-chapter; restore the rest from archived old 02 |
| 3 | Primary Survey: <C>ABCDE | DONE | OPEN | |
| 4 | Secondary Survey and Definitive Assessment | DONE | OPEN | Ends mid-chapter; restore the rest from archived old 04 |
| 5 | The Trauma Team and Team Activation | DONE | DONE (August) | Chapter heading and file name differ in wording |
| 6 | Roles and Responsibilities | DONE | OPEN | |
| 7 | Team Briefing Before Patient Arrival | DONE | OPEN | |
| 8 | Who Is the Trauma Team Leader? | DONE | OPEN | Mental-model sections added; overlaps Ch 9 and Ch 10 |
| 9 | Responsibilities of the Trauma Team Leader | DONE | OPEN | Overlaps Ch 8 |
| 10 | Leading the Primary Survey | DONE | OPEN | Ends mid-chapter; no fuller draft in archive |
| 11–17 | Clinical chapters | DONE | OPEN (light) | Keep clinical depth; cut repeated leadership theory only |
| 18 | Burns and Thermal Trauma | DONE | OPEN | Special-population burns sections and scenario added |
| 19 | Paediatric Trauma | DONE | OPEN | Special-population sections added; overlap with existing communication and safeguarding sections |
| 20 | Pregnancy and Trauma | DONE | OPEN | Special-population sections added; overlap with existing obstetric sections |
| 21 | Older, Frail and Other Special Populations | NEW | OPEN | Restored 8 Dec; needs scenario, objectives, references |
| 22 | Prioritisation and Delegation | DONE | OPEN | |
| 23 | Decision-Making Under Pressure | NEW | OPEN | Restored 8 Dec; overlaps Chs 25, 26 and 35 |
| 24 | Communication and Closed-Loop Communication | DONE | OPEN | 24 sections added from the archived draft |
| 25 | Situational Awareness | DONE | OPEN | |
| 26 | Anticipating the Next Problem | DONE | OPEN | |
| 27 | Managing the Team During Crisis | DONE | OPEN | |
| 28 | Debriefing and Team Reflection | DONE | OPEN | Ends mid-chapter; no fuller draft in archive |
| 29 | Team Performance and Human Factors | DONE | OPEN | |
| 30 | Error Management, Safety and Clinical Governance | PLACED | OPEN | Joined chapter; internal repetition |
| 31 | Handover and Transfer | DONE | OPEN | Opening still introduces the former joint chapter |
| 32 | Leading Complex and Multi-System Trauma | DONE | OPEN | |
| 33 | Rare and High-Risk Scenarios | NEW | OPEN | Restored 8 Dec; needs scenario, objectives, case, references; overlaps Chs 19–21 |
| 34 | Resource-Limited and Constrained Environments | DONE | OPEN | |
| 35 | Uncertain and Evolving Situations | DONE | OPEN | |
| 36 | Mass-Casualty and Disaster Incidents | NEW | OPEN | Restored 8 Dec; needs scenario, objectives, case, references |

---

# Phase 2 — Chapter 30

Action:
- MERGE the repeated sections listed in DUPLICATION-MAP.md Part B
  (speaking up ×3, cognitive bias ×2, safety pause ×2, escalation ×3, handover ×3).
- Keep one introduction and one closing summary.
- Consider REWRITE into two clear halves: safety during resuscitation, then
  governance after it.

Status: OPEN

---

# Phase 3 — Leadership Core (Chapters 5–10)

Action:
- Ch 8 keeps leader identity, stance and the one full mental-model
  explanation; MERGE its two mental-model introductions; MOVE duty lists to Ch 9.
- Ch 8 "Leadership During the Primary Survey": CROSS-REFERENCE Ch 10.
- Chs 6, 8, 9: CROSS-REFERENCE Ch 22 for delegation and Ch 24 for
  closed-loop communication.

Status: OPEN

---

# Phase 4 — Special Injuries and Populations (Chapters 18–21, 33)

Action:
- Chs 19 and 20: MERGE the added leadership sections with the existing
  communication, safeguarding and obstetric sections.
- Ch 33: CROSS-REFERENCE Chs 19–21 for pregnancy, children, anticoagulation
  and frailty instead of repeating them.

Status: OPEN

---

# Phase 5 — Leadership Skills (Chapters 22–27)

Action:
- Ch 23: CROSS-REFERENCE Ch 25 for situation awareness, Ch 26 for the next
  five and thirty minutes, and Ch 29 for cognitive bias.
- Ch 24 is the only full explanation of closed-loop communication and
  call-outs; MERGE the added procedure, CT and transfer sections with the
  existing ones.
- Ch 25 "Anticipating the Next Five Minutes" and "The If–Then Model":
  CROSS-REFERENCE Ch 26.
- Ch 27: keep crisis-specific behaviour; CROSS-REFERENCE Ch 24 and Ch 29 for theory.

Status: OPEN

---

# Phase 6 — Human Factors, Safety and Learning (Chapters 28–30)

Action:
- Ch 29 is canonical for cognitive bias, speaking up and psychological safety.
- Ch 28 and Ch 30 apply them; CROSS-REFERENCE Ch 29.

Status: OPEN

---

# Phase 7 — Beyond the Resuscitation Room (Chapters 31–36)

Action:
- Ch 31: REWRITE the opening so it introduces handover and transfer only.
- Ch 35: keep uncertainty-specific leadership; CROSS-REFERENCE Ch 23, 25, 26
  and 32.
- Ch 36: keep incident-level leadership; CROSS-REFERENCE Ch 34 for resource
  scarcity and Ch 5 for activation.
- One "Reassessment After Every Major Intervention" section in the book
  (currently in Chs 30, 32 and 35, with near copies in Chs 23 and 25).

Status: OPEN

---

# Phase 8 — Clinical Chapters (11–17)

Action:
- Keep clinical content.
- Shorten repeated "shared mental model", "closed loop" and "common
  cognitive errors" passages to brief applications with cross-references.

Status: OPEN

---

# Phase 9 — Finishing

| Task | Status |
|---|---|
| Finish Chapters 2, 4, 10 and 28, which end mid-chapter | OPEN |
| The 66 empty blueprint sections ("this section is to be written") were removed on 8 December 2026 to shorten the book; chapters now omit blueprint sections they do not have | DONE |
| References for Chs 21, 33 and 36; check Ch 23's list | OPEN |
| Review the 18 [AUTHOR CHECK] items in the appendices | OPEN |
| Update section references in the appendices (chapters no longer number their sections) | OPEN |
| Author check of the reference lists | OPEN |
| Add Part headings to the manuscript (or the build) | OPEN |
| Update README project-structure tree to list all planning documents and `archive/` | OPEN |

---

# Execution Rules

1. Do not delete source files before consolidation is verified.
2. Archived drafts stay in `archive/` even after their content is used.
3. When chapters are added or removed, renumber files, headings and all cross-references in one pass.
4. Do not remove substantive clinical content.
5. Do not duplicate complete explanations across chapters.
6. Establish one canonical location for every major leadership concept.
7. Use cross-references where repetition would otherwise occur.
8. Preserve clinically useful examples and case-based reasoning.
9. After each consolidation group:
   - run structural checks,
   - inspect the diff,
   - commit the change.
10. Do consolidation work on a branch and review it before merging into `main`.
