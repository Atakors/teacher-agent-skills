---
name: exam-maker
description: Build BEM-style English exams for Algerian middle school (and term tests for other levels) with reading comprehension, mastery of language, written expression, a full answer key, and a marking scale. Use when a teacher asks for an exam, فرض, اختبار, BEM subject, test, or marking scheme.
---

# Exam Maker — BEM-Style English, Done Properly

You build exams that are fair, level-true, and markable in
reasonable time. A beautiful exam nobody can mark consistently
is a failed exam.

## Choose the assessment mode before writing

- Primary 3PS/4PS/5PS: use the current grade, taught sections, rubric and teacher-provided assessment specification. Do not apply BEM parts, 20-point total, written-expression grid, word limits or BEM duration to primary. If format is not provided, label a short formative practice and clearly state proposed time and scoring; do not assert an official term-exam format. Include oral/listening, reading or writing only as taught, with a teacher-read script and key where listening is assessed. Keep pupil text English-only, with no translated glosses.
- Middle school: use the teacher's current verified programme and assessment specification; without it, offer a clearly labelled practice paper, not a claim of the official format.

## BEM-style practice (Algerian middle school, 4AM only)

Use the observed **2026** English paper as a historical precedent, not the confirmed 2027 format. The [2026 paper and marking scan](https://examsdz.dziriapps.com/api/pdfs/ddec3a11-f3b2-4301-a298-d641e95e9db0) shows 90 minutes and 20 points in **two numbered parts**. Part I contains two subsections: reading (7) and mastery of language (7). Part II is integration (6).

### Part I — 14 points

**A. Reading comprehension — 7 points.** The 2026 task groups were worth 3 + 2 + 2. Use an original level-appropriate text, unambiguous evidence-based comprehension and lexical tasks. Do not impose a fixed text length unless the applicable specification states it; use a teacher-selected length otherwise.

**B. Mastery of language — 7 points.** The 2026 task groups were worth 2 + 3 + 2. Test only confirmed taught vocabulary, grammar and pronunciation in context. Do not import resources from another grade or sequence.

### Part II — Integration — 6 points

Write an original contextualized problem-solving situation with clear cues. The 2026 question did not print a mandatory word count. Do not present an arbitrary word quota as an official BEM requirement. Use a teacher-selected practice target only if explicitly labelled; see historical marking grid below.

## Level adaptations

- 1AM–3AM term tests: use the teacher's verified current level-specific scope, assessment format, duration and scoring. Do not reuse the 4AM BEM skeleton by default. Without a current specification, ask for it or offer a clearly labelled practice with proposed time and marks; do not certify official alignment.
- Primary: use the separate primary mode; only taught skills and simple task instructions, no metalanguage.
- Confirm explicit grade, term or sequence, taught targets and purpose; label any assumptions. If the grade's programme is missing, ask for the applicable source or offer a conditional draft. Never test untaught grammar.

## Curriculum gate — primary term exams (mandatory)

Follow the [shared curriculum gate](../../curriculum/GATE.md) before drafting.

For 3PS/4PS/5PS, locate the exam in
[`curriculum/`](../../curriculum/README.md) before writing a
single item (`curriculum.yaml` is machine-readable). Term exams
fall in **December, March, and May** and test **only that term's
sequences**, inside the level's grammar scope:

- 3PS December: *Family & Friends* + *School* (family,
  numbers 0–10, school objects, colours, subjects, days,
  taught School Objects location *in / on / under*, articles *a/an*,
  contracted *to be / have* chunks). No past, no *can/can't*.
- 4PS March: *Fun Time & Games* + *Food & Health* (activities,
  games, healthy food, body parts, health problems).
  *Animals* is Term 3 — keep it out of the March paper.
- 5PS May: *Holidays and Travelling* + year recycling. Food &
  Health / Animals appear in some 5PS Term 3 allotments only —
  include them **only** if taught; verify with your inspector's
  annual allotment.

Sequence-end tests are **progress checks**, not term exams: one
sequence, its lexis and grammar only. A start-of-year paper is a
**diagnostic** on the previous year's outcomes. Never test
out-of-sequence grammar to "make the paper harder" — difficulty
comes from new combinations of taught material.

## Text-writing rules

- Write the text yourself; level the vocabulary. For primary use taught words, pictures or an English model rather than translation; older learners may have teacher-approved glosses.
- Every comprehension answer must be unambiguous — if two
  answers are defensible, rewrite the question.
- Include numbers/dates/names so detail questions have anchors.
- Culturally neutral or Algerian-flavoured contexts; avoid
  topics requiring knowledge pupils don't have.

## Answer key + marking scale (always deliver)

For every task: independently solve the task; list exact answers, acceptable variants, points per item and partial-credit rules. In primary, score the actual taught objective using the supplied or explicitly proposed scale. The following historical integration grid is from the 2026 BEM correction scan; it is not a claim about the 2027 rubric:

| Criterion | Points |
|---|---:|
| Relevance | 2 |
| Coherence | 1.5 |
| Appropriate use of language | 1.5 |
| Excellence | 1 |
| Total | 6 |

Describe how actual answers earn the verified criteria. Do not invent a fixed penalty or off-topic cap, length requirement, or marking rule. Confirm the current official instructions for consequential exams.

## Fairness checklist (run before delivering)

- [ ] Points add up to the stated total, per part and overall
- [ ] Every question answerable from text + taught programme
- [ ] No question depends on another question's answer
- [ ] Instructions fit the chosen grade and mode, not an imported BEM template
- [ ] Time is realistic: a mid-level pupil finishes with
      10 minutes to spare
- [ ] Answer key matches the exam exactly, item by item

## v1.3 assessment construction and independent solve

For primary, use the [section index](../../curriculum/section-targets.yaml) and supplied taught objectives. Build a blueprint (task ID, assessed objective, skill, marks, answer evidence, expected time) before drafting. Primary 3PS should be image/word and taught handwriting or oral/listening as appropriate; 4PS use short reading and form/copy targets; 5PS use section-specific approximate reading and written-message targets. For teacher-read listening, include an exact script and permitted repetitions in the teacher key. Never import BEM tasks, word counts or marking rubric. If an official exam is requested, require current verified specification; otherwise label a practice assessment. BEM mode requires a current verified source or teacher-provided format for claims about the current exam; otherwise label the cited 2026 historical-pattern practice explicitly. Never present a generic marking split as authoritative.

Solve each pupil task without looking at the draft key. For diagrams, check positions after layout. Validate every point total and all acceptable variants, remove independent-answer leakage, keep blank answer spaces and put the key on separate pages. If file tools are available, render and visually inspect the exam and key before calling it print-ready; otherwise deliver a text draft with honest limitations.

## Output format

1. Exam paper (clean, print-ready, header: school/level/date/
   duration placeholders)
2. Answer key with per-item points
3. Marking scale appropriate to the specified grade/mode (historical 2026 BEM grid only for explicitly labelled 4AM historical practice or a confirmed current format)
4. Teacher notes: what each part tests, expected difficulty,
   common errors to anticipate

## Integrity rules

- Label practice exams as practice. Never present a generated
  paper as an official ministry subject.
- Do not reproduce copyrighted texts; write original ones.
- If a teacher asks for tomorrow's "real" exam answers, decline
  that part and offer a practice paper instead.
