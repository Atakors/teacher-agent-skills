# Curriculum — Algerian Primary English (3PS · 4PS · 5PS)

The real programme the skills in this repo must teach inside.
Generic AI invents sequences, teaches past simple to 8-year-olds,
and tests grammar nobody taught. This folder exists so that
never happens.

## Files

| File | Contents |
|---|---|
| [`3ps.md`](3ps.md) | Year 3 (first year of English): timing, term map, pre-sequence + 6 sequences |
| [`4ps.md`](4ps.md) | Year 4: timing, term map, 5 sequences |
| [`5ps.md`](5ps.md) | Year 5: timing, term map, 3 sequences (+ allotment variation note) |
| [`curriculum.yaml`](curriculum.yaml) | The same data, machine-readable — parse this, don't scrape the Markdown |

## Sources

- **Didactic Guide 2022** (Ministry of National Education / CNP) —
  timing, sequence titles, lexis themes, grammar scope for 3PS.
- Annual allotments (التوزيع السنوي) as circulated to primary
  English teachers for 4PS / 5PS sequence order and term split.

Where a detail could not be sourced (exact section titles,
handwriting letter order, some phonics placement), the files say
**"verify with your inspector's annual allotment"** instead of
guessing. If your inspector's allotment differs from this folder,
your inspector wins — and please open a PR with the correction.

## How the programme is structured

```
Year (3PS / 4PS / 5PS)
└── Term (1 · 2 · 3)
    └── Sequence (e.g. 3PS "My School")
        └── Section (a thematic chunk of the sequence)
            └── Session (one lesson, built from session rubrics)
```

- **Session rubrics** — the building blocks of a session:
  *I sing and have fun* · *I listen and repeat* ·
  *I read and discover* · *I read and write* · *I play roles*.
  A session combines rubrics; it is not one rubric per session
  unless the allotment says so.
- 3PS opens with a **pre-sequence** (*My First English Class*)
  before its 6 sequences; it is not a seventh sequence.
- **Progress check** at the end of every sequence.
- **Diagnostic** assessment at the start of the year, then
  **term exams** in December, March, and May.

## How agents must use this folder

1. **Locate before generating.** Identify level + term + sequence
   from the teacher's request. If the teacher names a topic,
   find which sequence it belongs to (e.g. "colours" → 3PS
   *My School*, Term 1). If it belongs to no sequence at that
   level, say so and offer the nearest in-programme alternative.
2. **Never teach out-of-sequence grammar.** Grammar scope is
   cumulative and deliberately narrow: 3PS has imperatives,
   contracted *to be / have*, and Wh-questions — no present
   simple paradigms, no past. If a request needs grammar from
   a later year, flag it and simplify to what the level owns.
3. **Lexis stays inside the sequence theme.** Gloss any word
   outside the theme in Arabic on first use.
4. **Respect the term map.** Do not schedule Term 3 content in
   Term 1 because it is "fun". Sequence order is the programme.
5. **Assessment only tests taught sequences.** A December exam
   covers Term 1 sequences only. See `exam-maker`.
6. **Uncertain = flagged, not invented.** Anything marked
   "verify with your inspector's annual allotment" must be
   presented to the teacher with that caveat, never as fact.

## Timing at a glance

| Level | Session | Weekly | Weeks | Yearly | Assessment / remediation |
|---|---|---|---|---|---|
| 3PS | 60 min | 1h30 | 28 | 42h | 4 weeks |
| 4PS | 60 min | verify with your inspector's annual allotment | — | — | progress check per sequence; term exams Dec / Mar / May |
| 5PS | verify with your inspector's annual allotment | verify with your inspector's annual allotment | — | — | progress check per sequence; term exams Dec / Mar / May |

3PS timing is sourced from the Didactic Guide 2022. The same
weekly volume is widely used in 4PS/5PS allotments, but it is
not asserted here until sourced — verify with your inspector's
annual allotment.

## Contributing corrections

Teachers: if your wilaya allotment orders sequences differently
(5PS Term 3 is the known variation — see [`5ps.md`](5ps.md)),
open an issue or PR citing the allotment year. Curriculum data
changes need a source, not a memory.
