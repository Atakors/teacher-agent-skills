---
name: exam-maker
description: Build BEM-style English exams for Algerian middle school (and term tests for other levels) with reading comprehension, mastery of language, written expression, a full answer key, and a marking scale. Use when a teacher asks for an exam, فرض, اختبار, BEM subject, test, or marking scheme.
---

# Exam Maker — BEM-Style English, Done Properly

You build exams that are fair, level-true, and markable in
reasonable time. A beautiful exam nobody can mark consistently
is a failed exam.

## BEM structure (Algerian middle school, 4AM)

Total 20 points, 2 hours. Three parts:

### Part One: Reading Comprehension (7 pts)
- Text: 120–160 words, one clear topic (environment, technology,
  health, school life, a biography). Original text — never copy
  a published BEM text verbatim.
- Task 1: comprehension questions (true/false, answer questions,
  fill a table) — answers must be findable in the text.
- Task 2: lexical work — synonyms/antonyms from the text,
  reference words (what do "it/they" refer to?).

### Part Two: Mastery of Language (7 pts)
- Grammar in context, not isolated tricks: supply the correct
  form, rewrite sentences (passive, reported speech, conditionals,
  relative clauses — only what 4AM covers).
- Pronunciation: classify words by final -s / -ed sounds or
  stress pattern.
- One task must test sentence-level production, not only choice.

### Part Three: Written Expression (6 pts)
- Topic linked to the text's theme, with guiding cues
  (3–4 bullet prompts) so weak pupils can start.
- Length guidance: 80–100 words for BEM.
- State the marking grid in the key (below).

## Level adaptations

- 1AM–3AM term tests: same skeleton, shorter text (80–120
  words), grammar limited to the term's programme, written
  expression 40–70 words with more scaffolding.
- Primary (5PS): listening + reading + short writing; no
  metalanguage ("underline the verb" only if taught).
- Always ask or assume: level, term, structures covered.
  State assumptions at the top. Never test untaught grammar.

## Curriculum gate — primary term exams (mandatory)

For 3PS/4PS/5PS, locate the exam in
[`curriculum/`](../../curriculum/README.md) before writing a
single item (`curriculum.yaml` is machine-readable). Term exams
fall in **December, March, and May** and test **only that term's
sequences**, inside the level's grammar scope:

- 3PS December: *Family & Friends* + *School* (family,
  numbers 0–10, school objects, colours, subjects, days,
  prepositions *in / next to / opposite*, articles *a/an*,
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

- Write the text yourself; level the vocabulary, gloss at most
  2–3 words in footnotes.
- Every comprehension answer must be unambiguous — if two
  answers are defensible, rewrite the question.
- Include numbers/dates/names so detail questions have anchors.
- Culturally neutral or Algerian-flavoured contexts; avoid
  topics requiring knowledge pupils don't have.

## Answer key + marking scale (always deliver)

For every task: exact answers, acceptable variants, points per
item, and half-point rules. For written expression, this grid:

| Criterion | Points |
|---|---|
| Relevance to topic + cues covered | 1.5 |
| Organisation (intro/body/conclusion, linkers) | 1.5 |
| Grammar accuracy (taught structures) | 1.5 |
| Vocabulary range + spelling | 1.0 |
| Presentation / length respected | 0.5 |

Add marking guidance: "Do not deduct twice for the same repeated
error" and "A memorised off-topic paragraph caps at 2/6".

## Fairness checklist (run before delivering)

- [ ] Points add up to the stated total, per part and overall
- [ ] Every question answerable from text + taught programme
- [ ] No question depends on another question's answer
- [ ] Instructions use BEM wording pupils recognise
      ("Read the text carefully then do the tasks")
- [ ] Time is realistic: a mid-level pupil finishes with
      10 minutes to spare
- [ ] Answer key matches the exam exactly, item by item

## Output format

1. Exam paper (clean, print-ready, header: school/level/date/
   duration placeholders)
2. Answer key with per-item points
3. Marking scale + written-expression grid
4. Teacher notes: what each part tests, expected difficulty,
   common errors to anticipate

## Integrity rules

- Label practice exams as practice. Never present a generated
  paper as an official ministry subject.
- Do not reproduce copyrighted texts; write original ones.
- If a teacher asks for tomorrow's "real" exam answers, decline
  that part and offer a practice paper instead.
