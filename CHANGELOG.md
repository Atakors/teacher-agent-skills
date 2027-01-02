# Changelog

## v1.4.3 — illustrated flashcards patch

- Teachers choose 1–9 flashcards per A4 page before creation; optional validated raster layout helper supports each density and either orientation, with no invented filler cards.
- Use the actual available AI image-generation tool for requested picture cards; no SVG/programmatic object art fallback. Explicitly report host limits, use separate typed labels and inspect actual assets and final print pages.
- Replaced the default School Objects demonstrator with original AI raster illustrations; updated reproducible sample renderer and grade starters. Retained the paid-resource catalogue, listening/speaking fixtures, curriculum, previous release assets and BEM guidance unchanged.

## v1.4.2 — assessment guidance patch

- Corrected the historical 2026 BEM duration (90 minutes), two-part paper, 7+7+6 marking and integration criteria. No invented fixed writing quota or off-topic cap.
- 1AM–3AM require their own assessment specifications; primary scope remains unchanged. No current 2027 BEM specification claimed.
- Regenerated the three grade-specific starters; the v1.4.1 tag, ZIP, counts and pilot dashboard remain intact.

## v1.4.1 — public pilot release

- Added 16 realistic review fixtures spanning all 12 workflows, plus an offline pass/fail/not-tested dashboard and anonymous review export/import.
- Corrected stale eight-workflow wording in the 12-workflow starter; clarified documentation claims and public versus private update paths.
- Expanded cross-helper threshold checks. Actual signed-in/native/classroom trials still require teacher review.

## v1.4.0 — public review release

- Four additions: remediation-planner, flashcards-maker, listening-designer, speaking-missions.
- Anonymous aggregate helper with clear assessed denominator, no pupil identifiers.
- Original A4 3PS School Objects flashcards, teacher-read listening check and A/B cards with separate teacher key; no paid resource assets or audio claims.
- Shared Plan → Teach → Assess → Remediate workflow and worked 60-minute lesson package.
- Three grade-specific single-file starters updated to twelve skills.
- No public deployment or release; explicit owner approval remains required.

## v1.3.0 — public review release

- Read the exact section plans in Key Stage 1 pp.33–44,63–72 and Key Stage 3 pp.58–69; added section-by-section page references, phonics, literacy scope and taught-resource ceilings (28 official sections, one maintainer introduction).
- Preserved grade-level maintainer exclusions and guide contradictions as teacher verification notes, including 5PS Holidays taught present continuous and section-specific reading lengths.
- Upgraded all eight workflows, with age-appropriate assessment, observations, exact stage timing and actual output checks.
- Added editable lesson-plan Markdown/Word template and a deterministic sample A4 worksheet and answer-key renderer.
- Refreshed three one-file grade starters to embed the section index and template.
- Released for teacher review; do not claim official certification.

## v1.2.2 — 2027-01-01 · One-file starters and curriculum safeguards

- Added reproducible, grade-specific TXT starters; one upload or copy/paste, with eight skill workflows and the grade's curriculum embedded.
- Centralised the primary curriculum gate; verified scope and taught section are required before selecting a target.
- Set explicit 60-minute and 45-minute daily timing defaults, clarified 5PS Section 1/2 rubrics, and aligned the worked lesson.
- Replaced the generic pronunciation example with a 4PS Mapping /ð/ drill and removed blanket accent assumptions.
- Separated English-only primary correction and assessment modes from older-learner guidance.
- Added 85 deterministic foundation checks covering all 29 structural section records, exact starter bytes, timing, and simulated install paths. Existing 36 checks still pass. See QA-v1.2.2.md for scope and limitations.
- The v1.2.1 tagged ZIP and download count are unchanged.

## v1.2.1 — 2027-01-01 · Curriculum consistency

- Correct School Mapping phonics to voiced /ð/ and distinguish Facilities /ʊ/ vs /uː/ (KS1 guide printed pp. 65–66); record both in the Markdown and YAML curriculum.
- Remove conflicting Arabic gloss guidance from lesson plans and the common curriculum instructions, and keep pupil-facing plans, exit tickets and worksheets English-only.
- Replace generic ability and past-tense prompts with section-taught targets; use emoji self-rating in primary and keep 5PS can for taught requests only.
- Correct the School Mapping worked example and supply its three-item answer key, preserving 60 minutes and board-only materials.
- Quote the 5PS Term 1 sequence name in YAML so the comma does not split it into two sequences.
- Add skill-by-skill QA scenarios and limitations; this is not a claim of certification across every agent or classroom.

## v1.2.0 — 2026-12-28 · Official Didactic Guides

Curriculum rebuilt from the maintainer's official PDFs:
*Didactic Guide of English — Key Stage 1* (Ministry of National
Education / CNP, 2023, 3PS + 4PS) and *Key Stage 3* (2024,
5PS). Summarised in our own words; no guide text copied.

### Changed
- `curriculum/3ps.md`, `4ps.md`, `5ps.md`, `curriculum.yaml`:
  exact 2 sections per sequence with communicative objectives
  from the guides' topics tables; year grammar, phonics,
  handwriting, lexis themes, numbers range (3PS 0–10, 4PS
  11–30, 5PS cardinals 31–100 + ordinals 1st–10th), reading /
  writing targets, year projects (My Pictionary / Mini
  Dictionary / My booklet).
- Timing sourced for **all** levels: 1h30/week, 28 weeks,
  42h/year, 4 assessment/remediation weeks, three assessment
  pauses per year (3PS 3×2h, 4PS 3×2h15, 5PS 3×2h). 5PS
  session length is 45 minutes per the guide (was "verify").
- Session rubrics per level: 3PS 4/section, 4PS 5/section
  (adds *I Read & Enjoy*), 5PS 8/section (*I Get Ready* …
  *I Check my Progress*). Initial-situation → progress-check
  rhythm documented.
- Skill gates (`lesson-plan-dz`, `pronunciation-drill`,
  `exam-maker`) updated to the guide facts.

### Fixed (contradictions with the guides)
- 5PS phonics: /ʒ/ (*pleasure*) — was written /ʃ/ vs /dʒ/;
  full 5PS set is /j/ /ʒ/ /dʒ/ /ŋ/ /w/ + intonation.
- *Can* is 5PS programme, for requests only (was absent);
  still banned in 3PS/4PS scope.
- 4PS grammar ceiling corrected: present continuous (as met),
  *how many*, *do/does* yes/no, demonstratives, *the*,
  *behind / in front of / on the left/right* — replacing the
  allotment-only list (*there is/are*, possessive adjectives,
  plurals as the headline scope).
- 3PS grammar widened to the guide: present-simple chunks
  (*be/have/live/love*), yes/no questions, prepositions
  *in/on* + *in/next to/opposite*, articles *a/an*.
- 4PS *Food & Health*: guide objective is healthy food (the
  healthy/unhealthy sort is allotment practice); seasons moved
  to allotment note. Sequence/section titles now match the
  guides (e.g. 3PS *Birthday*, allotment title *My Fancy
  Birthday* noted).

### Kept (maintainer overrides / allotment detail)
- ★ 3PS pre-sequence + 6 sequences; ★ 60-minute sessions in
  3PS/4PS (guides say 45 — both figures shown).
- December/March/May term exams and term split: annual
  allotment (guides specify pauses, not exam months).
- 5PS Term 3 Food & Health / Animals: allotment variation,
  not in the guide — still flagged verify.

## v1.1.3 — 2026-12-28 · Maintainer corrections

Corrections from the maintainer (a practising Algerian primary
English teacher); his word overrides the sourced docs where
they conflict.

### Fixed
- **3PS has 6 sequences, not 7.** *My First English Class* is a
  pre-sequence (intro before Sequence 1). Renumbered everywhere:
  `curriculum/3ps.md`, `curriculum/README.md`,
  `curriculum/curriculum.yaml` (now `pre_sequence` + 6
  `sequences`), README, and skills referencing 3PS sequences.
  (The v1.1.0 entry below still says "7 sequences" — that is
  the historical record, corrected here.)
- **Session timing is 60 minutes for 3PS and 4PS.**
  `lesson-plan-dz` now defaults to 60 minutes for 3PS/4PS
  (5PS: verify, plan 45–60); the 4PS School example is retimed
  to sum to 60' (5+10+25+15+3 buffer+2 wrap-up); session
  duration rows added to `curriculum/3ps.md` / `4ps.md`.
  3PS weekly volume stays 1h30/week as sourced.
- README mini-changelog synced: v1.1.2 and v1.1.3 lines added
  (it previously stopped at v1.1.1).

## v1.1.2 — 2026-12-28

### Fixed
- Reinstalling over an existing install nested
  `curriculum/curriculum/` and left skills reading the OLD
  programme. Install commands now use `curriculum/.`
  (dot-slash) with `mkdir -p` on the curriculum folder too;
  README explains how to clean an already-nested install.
- 3PS wrap-up is Arabic-only («اليوم تعلمت…»): the English
  "Today I learned…" is past tense, also out of 3PS scope.

## v1.1.1 — 2026-12-28 · Install & consistency fixes

Found by testing the skills in a real session; all five fixed.

### Fixed

- **Install broke the curriculum gate.** README copied only
  `skills/`, so the five gated skills' `../../curriculum` links
  pointed nowhere. Claude Code install now also copies
  `curriculum/` to `~/.claude/curriculum`; Cursor install copies
  it to `.cursor/curriculum` — the exact spots `../../curriculum`
  resolves to from each skills folder. README explains why.
- **`cp` failed on fresh installs** where the skills folder
  doesn't exist yet. Both install commands now start with
  `mkdir -p`.
- **"I can…" wrap-up vs 3PS scope.** `lesson-plan-dz` required
  "Today I can…" / "I can…" success criteria, but *can/can't*
  is out of 3PS grammar scope. 3PS now uses "Today I learned…"
  (or Arabic «اليوم تعلمت…»); "I can…" is 4PS+ only, as a fixed
  chunk, never taught grammar or assessed.
- **Exit-check count mismatch.** `lesson-plan-dz` said 2–3
  questions; `exit-ticket` says exactly 3. Aligned to exactly 3.
- **Worked example timings.** The 4PS School example had a 5'
  wrap-up (template: 2') and no buffer. Now: wrap-up 2',
  explicit 3' buffer row, exit check moved into Post, stages
  sum to 45' (5+8+17+10+3+2).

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
