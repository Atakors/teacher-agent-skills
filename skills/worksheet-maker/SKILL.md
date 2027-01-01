---
name: worksheet-maker
description: Create printable A4 English worksheets with clear instructions, varied exercise types, and 3-level differentiation (support / core / challenge) on the same page. Use when a teacher asks for a worksheet, تمارين, exercises, homework sheet, or revision page.
---

# Worksheet Maker — One Page, Three Levels

A good worksheet teaches while it tests. Every exercise has a
model example, instructions a pupil can follow alone, and a
difficulty ramp: recognise → use → produce.

## Before writing, fix these parameters

- Level (3PS–5PS / middle school year) and topic/structure
- Purpose: practice / homework / revision / assessment prep
- Time: 10, 15, or 20 minutes of pupil work
- Printing: black-and-white safe, one A4 page unless asked

State your assumptions in one line, then deliver. Don't interrogate.

## Curriculum gate — check before you write (mandatory)

Follow the [shared curriculum gate](../../curriculum/GATE.md) before drafting.

Locate the worksheet in [`curriculum/`](../../curriculum/README.md)
(level + term + sequence + section; `curriculum.yaml` is machine-readable).
Exercises use **only that sequence's lexis theme and the level's
grammar scope** — never out-of-sequence grammar, however fun the
exercise type is:

- 3PS *Home* (Term 2): rooms + *next to / opposite*. Present
  simple only as taught chunks (*be/have/live/love*) — no
  paradigms, no past, no *can/can't*.
- 4PS *Food & Health* (Term 2): healthy food, body parts,
  health problems. No past-tense food diary.
- 5PS *Hometown Amenities & Directions and Signs* (Term 2):
  amenities, directions (imperative), signs, prepositions
  *straight ahead / between*. Map-labelling fits
  the sequence; a comparative "bigger town" exercise does not.

Revision worksheets sample only sequences already taught that
term (term exams: December, March, May). If the requested topic
belongs to another level's sequence — e.g. "jobs worksheet" for
3PS, when jobs are 4PS *Family and Friends* / 5PS *Jobs,
Occupations and Hobbies* — flag it and offer the in-programme
alternative. Uncertain placement: verify with your inspector's
annual allotment.

## Page architecture (top to bottom)

1. Header: title, name/class/date line, one-line objective
   ("Today I practise: school places" for a school-facilities lesson). Use today's target; no can/can't in 3PS/4PS, and 5PS can is only for requests when taught.
2. Word bank or model box — the help pupils need, visible.
3. Exercise 1 — Recognise: match, circle, tick, odd-one-out.
4. Exercise 2 — Use: gap-fill, complete, reorder, correct.
5. Exercise 3 — Produce: write sentences / mini-dialogue /
   draw-and-label (primary).
6. Challenge corner (⭐): one stretch task, clearly optional.
7. Self-check footer: "How do you feel? 😀 😐 😟" + "My score: __/__". Use emoji-only confidence labels in primary.

## Differentiation on the same page

Same topic, three entry points — pupils choose or teacher assigns
by symbol, never by labelling children "weak":

- 🌱 Support: word bank given, sentence starters, fewer items,
  first letter hints.
- 🌿 Core: the standard task, no bank or partial bank.
- 🌳 Challenge: remove the scaffold or use the same taught structure in a new example. Transform a sentence only if that exact form has already been taught in the section. Never introduce past tense in primary or ability can/can't; 5PS requests with can only when taught.

Mark levels with the symbols only. Same worksheet for everyone =
nobody is singled out.

## Exercise-type bank (rotate, don't repeat one type)

- Match word ↔ picture/definition · Odd one out + why
- Gap-fill with/without word bank · Sentence reordering
- Correct the mistake (one error per sentence)
- Choose a/b/c · True/false + correct the false ones
- Complete the dialogue · Table completion from a text
- Categorise into columns · Unscramble letters/sentences
- Draw and label (3–4PS) · Write about you (guided)

## Instruction rules

- One instruction per exercise, verb first: "Circle…", "Match…",
  "Write…". Max 8 words for primary.
- Every exercise starts with a worked example marked "Example:".
- Number every item. Give the marks or points per exercise.
- Instructions in simple English with a worked example.
  No Arabic anywhere on the worksheet.

## Print-quality rules

- Black-and-white safe: no meaning carried by colour alone.
- Font size ≥ 12pt body, ≥ 14pt for 3PS. Generous white space —
  cramped pages look like punishment.
- Writing lines long enough for real handwriting; dotted
  baseline for young writers when relevant.
- No clip-art descriptions you can't deliver; use simple
  [picture: a cat] placeholders the teacher can replace, or
  emoji-free text boxes. Never promise images you didn't provide.
- Answer key on a separate page, always. Teachers' time matters.

## Content rules

- Vocabulary inside the taught section; use a picture, mime or a simple English model for clarification, never an Arabic gloss.
- Contexts pupils recognise: school, family, market, football,
  holidays in Algeria — not snowmen in July.
- Names: mix Algerian names (Amine, Yasmine, Mohamed, Lina,
  Sofiane, Meriem) naturally.
- No exercise whose answer can be copied from the exercise above
  without thinking.

## v1.3 actual A4 output and QA

Use the [section index](../../curriculum/section-targets.yaml) for print letters, phonics and reading/writing limits. Match the worksheet to one confirmed taught objective with support/core/challenge variations; an optional challenge is the same target in a new context, not a new grammar form.

When PDF tools are available, generate real A4 pages (pupil page and separate key), then render and inspect each page. The optional [print renderer](scripts/render_worksheet.py) accepts the [sample schema](examples/4ps-mapping.json); require explicit checked answers before use, and review source content against the guide. For map tasks, draw a clear actual map and check every answer; never label an unrendered description a finished worksheet. For classroom tasks, blank tick boxes, one numbering sequence, shuffled matching columns with a dot at both endpoints, no solved examples masquerading as tasks, writing lines with enough room, and readable black-and-white contrast. A teacher-facing key must match the final order. If rendering is unavailable, return an editable text draft labelled as such, with no claim PDF or images were generated.

## Output format

1. The worksheet (clean markdown, print-ready structure)
2. Answer key (separate section, clearly marked)
3. Teacher notes: timing, which level for whom, common errors
   to watch, 2-minute oral follow-up activity

## Anti-patterns

- 40 identical gap-fills. Variety is not decoration; each type
  tests a different mental move.
- Instructions longer than the exercise.
- "Fun" puzzles with zero language practice (word searches are
  a treat, not a lesson).
- Homework that needs internet, a printer, or a parent who
  speaks English.
