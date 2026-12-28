# Changelog

## v1.1.0 — 2026-12-28 · The real curriculum

The skills now teach inside the actual Algerian primary English
programme instead of a generic approximation of it.

### Added

- `curriculum/` folder:
  - `README.md` — programme structure (year → term → sequence →
    section → session), session rubrics, sources, and the rules
    agents must follow when using the curriculum.
  - `3ps.md` — 1h30/week, 28 weeks, 42h/year, 4 weeks assessment/
    remediation (Didactic Guide 2022, Ministry/CNP); 7 sequences
    with term map, lexis themes, grammar scope, assessment points.
  - `4ps.md` — 5 sequences (Family and Friends · School | Fun
    Time and Games · Food and Health | Animals); present simple,
    *there is / are*, possessive adjectives, plurals; phonics
    /ʊ/ vs /uː/, /ð/ in the School sequence.
  - `5ps.md` — 3 sequences (Jobs, Occupations and Hobbies |
    Hometown / Directions / Signs | Holidays and Travelling);
    *like / love / enjoy*, yes/no + Wh-questions; phonics /ŋ/,
    /ʃ/ vs /dʒ/. Flags the known allotment variation (Food &
    Health / Animals in some 5PS Term 3 allotments).
  - `curriculum.yaml` — machine-readable mirror of the above.
- **Curriculum gate** in `lesson-plan-dz`, `exit-ticket`,
  `worksheet-maker`, `exam-maker`, and `pronunciation-drill`:
  locate level + term + sequence before generating; never teach
  or test out-of-sequence grammar; uncertain items are flagged
  "verify with your inspector's annual allotment", never invented.

### Changed

- `lesson-plan-dz` curriculum anchors replaced with the sourced
  programme (the v1.0 summary wrongly placed food/body in 3PS,
  can/can't in 4PS, and past simple/comparatives in 5PS).
- README example prompts corrected to in-programme requests;
  curriculum section and install note added.
- Worked example replaced: the out-of-programme 4PS can/can't
  lesson plan is gone, replaced by
  `examples/lesson-plan-4ps-school-there-is-are.md` — 4PS School
  sequence (facilities, mapping, *there is / are*, prepositions,
  phonics /ʊ/ vs /uː/).

### Notes

- 4PS/5PS weekly volume, exact section titles, and handwriting
  progression are marked "verify" until sourced from an official
  allotment. Corrections with sources are welcome via PR.

## v1.0.0 — 2026-12-28 · First release

- 8 skills: `lesson-plan-dz`, `exit-ticket`, `correction-codes`,
  `pronunciation-drill`, `worksheet-maker`,
  `classroom-management`, `teacher-content`, `exam-maker`.
- README, MIT licence, contributing guide, 2 worked examples.
