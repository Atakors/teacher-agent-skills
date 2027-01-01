# Curriculum — Algerian Primary English (3PS · 4PS · 5PS)

The real programme the skills in this repo must teach inside.
Generic AI invents sequences, teaches past simple to 8-year-olds,
and tests grammar nobody taught. This folder exists so that
never happens.

## Files

| File | Contents |
|---|---|
| [`3ps.md`](3ps.md) | Year 3 (first year of English): timing, term map, pre-sequence + 6 sequences × 2 sections, objectives |
| [`4ps.md`](4ps.md) | Year 4: timing, term map, 5 sequences × 2 sections, objectives |
| [`5ps.md`](5ps.md) | Year 5: timing, term map, 3 sequences × 2 sections, objectives (+ allotment variation note) |
| [`curriculum.yaml`](curriculum.yaml) | The same data, machine-readable — parse this, don't scrape the Markdown |
| [`GATE.md`](GATE.md) | Shared scope, timing, assessment and QA decisions |
| [`section-targets.yaml`](section-targets.yaml) | Verified section-level guide page index, phonics, literacy targets, grammar and lexis scope; 28 guide sections plus maintainer introduction |

## Sources

- **Didactic Guide of English — Key Stage 1** (Ministry of
  National Education / CNP, 2023) — 3PS + 4PS syllabus, topics
  and communicative objectives, planning framework, assessment.
- **Didactic Guide of English — Key Stage 3** (Ministry of
  National Education / CNP, 2024) — the same for 5PS.
- **Annual allotments** (التوزيع السنوي) — term split,
  December/March/May term exams, and the 5PS Term 3 variation;
  the guides specify assessment pauses, not term-exam months.
- **Maintainer corrections** (★ in the level files) — 3PS has a
  pre-sequence + 6 sequences; sessions run 60 minutes in
  3PS/4PS (the guides say 45). The maintainer's word overrides
  the guides where they conflict.

Everything else here is summarised from the guides in our own
words. Where a detail is allotment-level (exact sound order
inside a sequence, term-exam months), the files say
**"verify with your inspector's annual allotment"** instead of
guessing. If your inspector's allotment differs from this
folder, your inspector wins — and please open a PR.

## How the programme is structured

```
Year (3PS / 4PS / 5PS)
└── Term (1 · 2 · 3, per annual allotment)
    └── Sequence (e.g. 3PS "School") — always 2 sections
        └── Section (a thematic chunk, with its own objectives)
            └── Session (one lesson, built from session rubrics)
```

- **Session rubrics differ by level** (guide order):
  - 3PS, 4 sessions/section: *I Sing & Have Fun* +
    *I Listen & Repeat* · *I Read & Discover* ·
    *I Read & Write* · *I Play Roles*.
  - 4PS, 5 sessions/section: the 3PS set plus *I Read & Enjoy*
    (reading games) before *I Read & Write*.
  - 5PS, 8 sessions/section: *I Get Ready* (Section 1 only) ·
    *I Listen & Interact* · *I Listen & Discover* ·
    *I Read & Understand* · *I Read & Discover* ·
    *I Learn & Enjoy* · *I Learn to Write* · *I Write*, with
    *I Check my Progress* closing Section 2.
- 3PS opens with a ★ **pre-sequence** (*My First English Class*)
  before its 6 sequences; it is not a seventh sequence.
- Every sequence opens with an **initial situation** and closes
  with a **progress check** using the same task types.
- Three **assessment pauses** per year (assessment, remediation,
  standardisation); 4 weeks/year are reserved for assessment
  and remediation.
- Grammar and pronunciation are taught **implicitly**, in
  chunks, through use — not as rules with terminology.
- Year projects: 3PS *My Pictionary* · 4PS *Mini Dictionary* ·
  5PS *My booklet*.

## How agents must use this folder

Use [the shared curriculum gate](GATE.md). Use the section-targets index for the actual section-specific resources. Printed pages: KS1 (2023) pp. 33–44 and 63–72, KS3 (2024) pp. 58–69. The introduction is the maintainer pre-sequence. The index summarises source resources, not a guarantee of taught content; where the guide lists revision only, do not introduce new sounds. Resolve differences between year summaries, page-specific data and maintainer restrictions explicitly.

1. **Locate before generating.** Identify level + term +
   sequence + section from the teacher's request. If the teacher
   names a topic, find which sequence it belongs to (e.g.
   "colours" → 3PS *School*, Section 1). If it belongs to no
   sequence at that level, say so and offer the nearest
   in-programme alternative.
2. **Never teach out-of-scope grammar.** Scope is cumulative and
   deliberately narrow — see each level file. 3PS has no past
   and no *can/can't*; *can* appears only in 5PS, for requests.
   If a request needs grammar from a later year, flag it and
   simplify to what the level owns.
3. **Lexis stays inside the taught section.** Lesson plans, exit tickets and worksheets are English-only; clarify with pictures, gestures, mime or a simple English model, not Arabic glosses. Other skills keep their separate audience-specific language rules.
4. **Respect the term map and section order.** Sequence order
   is the programme; do not schedule Term 3 content in Term 1
   because it is "fun".
5. **Assessment only tests taught sequences.** A December exam
   covers Term 1 sequences only. See `exam-maker`.
6. **Uncertain = flagged, not invented.** Anything marked
   "verify with your inspector's annual allotment" must be
   presented to the teacher with that caveat, never as fact.

## Timing at a glance

| Level | Session | Weekly | Weeks | Yearly | Assessment |
|---|---|---|---|---|---|
| 3PS | ★ 60 min (guide: 45) | 1h30 | 28 | 42h | 4 weeks; 3 pauses × 2h |
| 4PS | ★ 60 min (guide: 45) | 1h30 | 28 | 42h | 4 weeks; 3 pauses × 2h15 |
| 5PS | 45 min (guide) | 1h30 | 28 | 42h | 4 weeks; 3 pauses × 2h |

Weekly/yearly figures and pauses are from the Didactic Guides
(Key Stage 1, 2023; Key Stage 3, 2024) and are identical for
all three levels. December/March/May term exams come from the
annual allotment.

## Contributing corrections

Teachers: if your wilaya allotment orders sequences differently
(5PS Term 3 is the known variation — see [`5ps.md`](5ps.md)),
open an issue or PR citing the allotment year. Curriculum data
changes need a source, not a memory.
