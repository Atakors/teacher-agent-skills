---
name: exit-ticket
description: Design 3-question exit tickets that check real understanding in the last 5 minutes of a lesson, with answer key, quick marking codes, and a next-lesson decision rule. Use when a teacher wants a quick check, formative assessment, تذكرة خروج, or end-of-lesson quiz.
---

# Exit Ticket — 3 Questions, 5 Minutes, Real Data

An exit ticket is not a mini-exam. It answers one question:
Did they learn today's objective, yes or no — and who didn't?

## Curriculum gate — check before you write (mandatory)

Follow the [shared curriculum gate](../../curriculum/GATE.md) before drafting.

Locate the lesson in [`curriculum/`](../../curriculum/README.md)
(level + term + sequence + section; `curriculum.yaml` is machine-readable).
The ticket tests **only that section's taught lexis and grammar** —
never grammar from a later year. Concrete anchors:

- 3PS *School* (Term 1): ticket may test school objects,
  colours, subjects, days, prepositions, articles *a/an*.
  It may not test past tense or *can/can't* — out of 3PS scope.
- 4PS *School* (Term 1): facilities + mapping prepositions
  (*on the left/right, behind, in front of*); a listening item
  uses /ʊ/ vs /uː/ in Facilities and /ð/ in Mapping, only once taught.
- 5PS *Jobs, Occupations and Hobbies* (Term 1): *like / love /
  enjoy* + gerund, yes/no and Wh-questions; phonics /ŋ/, /dʒ/, /ʒ/.

A sequence-end ticket doubles as the sequence **progress check**;
a term-end ticket samples only that term's sequences (term exams
fall in December, March, May). If the teacher's topic sits in no
sequence at that level, flag it and test the nearest taught
sequence instead. Uncertain placement: verify with your
inspector's annual allotment — say so, don't guess."

## Design rules

1. Exactly 3 questions. More than 3 and you will not mark them.
2. Question 1 — Recall: the core vocabulary or fact of the lesson.
3. Question 2 — Use: the target structure in a new sentence.
4. Question 3 — Transfer: apply the taught target in a new familiar context. Confidence (😀 😐 😟) is unscored and optional.
5. Every question must be answerable in under 90 seconds.
6. No trick questions, no vocabulary that was not taught today.
7. One question must separate "memorised" from "understood":
   change the person, number, or context from the board examples.

## Formats that mark themselves

Prefer formats you can scan in 10 seconds per pupil:

- Choose: circle the correct word (a / b)
- Complete: one gap, one word
- Correct: fix the underlined mistake
- Match: 3 items, draw lines
- Write: one sentence with a starter from today's taught section, e.g. "The library is ___ the staffroom." (4PS School Mapping). Do not introduce a new structure. Primary pupils: no can/can't in 3PS/4PS; 5PS can is for requests only when taught, never ability practice. No past tense in primary tasks.

Avoid open paragraphs. If you need writing, cap it at one sentence
and give the starter.

## Level calibration

- 3PS: picture + word choice, tracing or copying one word,
  tick the correct picture. Reading load near zero.
- 4PS: gap-fill with word bank, choose the correct form,
  one sentence with a starter.
- 5PS / middle school: transform the sentence, correct the error,
  write one original sentence, justify a choice in 3–5 words.

## Always deliver with the ticket

### Answer key
Exact expected answers, plus acceptable variants
(e.g. accept "next to" if the pupil correctly locates the school facility). Mark only the structure the lesson teaches.

### 60-second marking system
Sort completed tickets into the three assessed categories defined below; keep unassessed/incomplete tickets separate. Count and report both totals.

### Decision rule for next lesson
- ≥ 80% ✅ → move on; start next lesson with 2 retrieval questions.
- ≥50% and <80% ✅ → 5-minute re-teach of Q2's structure, new examples,
  pair the 🔴 pupils with ✅ pupils.
- < 50% ✅ → do not move on. Re-teach differently tomorrow:
  change the examples, add movement or drawing, halve the content.

### Common wrong answers — what they mean
List the 2–3 errors you expect and the misconception behind each:
- "He don't" → third-person -s not internalised; drill contrast.
- Blank Q3 → check whether the pupil needs comprehension, vocabulary, writing or confidence support; do not infer the cause from a blank alone.

## Pupil-facing layout

```
Name: ____________  Class: ______  Date: ________
My new word: _______________________________
1. …
2. …
3. …
How do you feel?  😀 😐 😟
```

Keep it to half an A4 page so two tickets print per sheet.
Large font (14pt+) for primary. Instructions in simple English
only — no Arabic.

## v1.3 evidence and next-day plan

Use the [section-level index](../../curriculum/section-targets.yaml) plus the teacher's taught objective. Score independent evidence: move model texts/answers out of sight for recall and transfer unless the objective requires reading the source, and do not leak one answer in another prompt. The three scored checks are recall, use and transfer; confidence is an optional unscored emoji footer. Do not substitute it for the transfer item. Give the key (model plus all defensible variants) before reporting any score.

For completed tickets classify with the following mutually exclusive priority:
- Achieved: at least 2/3 correct AND Q2 (target use) correct.
- Needs support: both Q1 and Q2 wrong (including entirely wrong completed tickets).
- Partial: every other completed ticket.
- Unassessed/incomplete: any item not observed/attempted. Do not silently treat it as wrong; follow up to gather evidence.

Report counts for the three assessed categories and separately the incomplete count. Use completed tickets only as denominator; no recommendation from zero completed tickets. Preserve objective-specific errors: Q2/Q3 patterns may indicate a need for more modelling, not a diagnosis of a child. Thresholds use exact percentages (>=80%, >=50% and <80%, <50%); state sample size. For each group give one 5-minute in-scope next-lesson action and one check for progress. Example fixture: 20 achieved, 6 partial, 4 need support, 5 incomplete => 20/30 = 66.7%, not 20/35. Re-teach the target using new examples, then reassess; collect missing evidence separately. Use aggregate counts or anonymous codes; never upload named pupils. The optional [aggregate classifier](scripts/classify.py) accepts only anonymous three-value observations (true/false/null) and calculates the same rules deterministically. The thresholds are teacher options, not official rules.

## Output format

1. The ticket (ready to print, half-page)
2. Answer key with acceptable variants
3. Pile-sorting guide (what ✅/🟡/🔴 look like for THIS ticket)
4. Decision rule applied: what to do tomorrow for each outcome
5. Expected errors and what they diagnose

## Anti-patterns — never do these

- 10 questions "to be thorough" — unmarked data is no data.
- Grading exit tickets into the mark book — it kills honesty;
  pupils copy instead of showing you the truth.
- Questions copied verbatim from the board — you test memory of
  the board, not learning.
- Punishing pupils who need support — the ticket grades the teaching first.
