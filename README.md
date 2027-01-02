# 🐸 Teacher Agent Skills

> **v1.4.3 — illustrated flashcards patch for teacher review.** Free and open source; not an official Ministry resource or a classroom-certified product. Actual native-agent and classroom trials remain pending.

### Turn any AI agent into an Algerian English teacher's assistant.

**12 open-source skills** that teach Claude Code, Cursor, and any
agent that reads `SKILL.md` files how to do real teacher work:
lesson plans for 3/4/5PS, exit tickets, correction codes,
pronunciation drills for Arabic speakers, differentiated
worksheets, classroom-management scripts, teacher content in
Algerian dialect, and BEM-style exams with marking scales.

Built by **[aitadz](https://aitadz.pro)** 🇩🇿 — AI Teacher Assistant,
for teachers who have 40 pupils, one board, and no time.

**[⬇ Download the latest Teacher Agent Skills release ZIP](https://github.com/Atakors/teacher-agent-skills/releases/latest)** · [Quick-start guide](QUICKSTART.md) · [All releases](https://github.com/Atakors/teacher-agent-skills/releases)


---

## Why this exists

Generic AI writes generic lessons. It doesn't know that:

- Algerian primary English runs on **sequences** (3PS, 4PS, 5PS)
  and the **PDP framework**, in 60-minute sessions (3PS/4PS).
- Some learners substitute sounds; listen to the actual mispronunciation
  before choosing a taught contrast, such as /d/ vs /ð/ in *the library*.
- A classroom may have **no projector, no internet, no printer**
  — and the lesson still has to work.
- Teachers comment on posts written in **their dialect**, in a
  staff-room voice — not in brand-speak with hashtag spam.
- The [2026 English BEM paper and correction](https://examsdz.dziriapps.com/api/pdfs/ddec3a11-f3b2-4301-a298-d641e95e9db0) used **90 minutes, 20 points, two numbered parts**: Part I reading (7) and language (7), Part II integration (6). This is a historical precedent, not a verified 2027 specification.

These skills encode that knowledge as instructions any agent can
follow. The pack is free and open source. Your chosen AI app may require an account or have usage limits.

## The skills

| Skill | What it does |
|---|---|
| [`lesson-plan-dz`](skills/lesson-plan-dz/SKILL.md) | Teacher-reviewable 3/4/5PS lesson plans, PDP framework, low-resource alternatives |
| [`exit-ticket`](skills/exit-ticket/SKILL.md) | 3-question end-of-lesson checks + answer key + next-lesson decision rule |
| [`correction-codes`](skills/correction-codes/SKILL.md) | Focused feedback; pupils self-correct with codes |
| [`pronunciation-drill`](skills/pronunciation-drill/SKILL.md) | Wrong-vs-right drills for Arabic-speaker errors, mouth cues, minimal pairs |
| [`worksheet-maker`](skills/worksheet-maker/SKILL.md) | Printable A4 worksheets, 3 levels on one page, answer key included |
| [`classroom-management`](skills/classroom-management/SKILL.md) | Attention signals, noise routines, exact scripts in English + Arabic |
| [`teacher-content`](skills/teacher-content/SKILL.md) | Dialect Facebook posts, utility tips, captions — hooks without engagement bait |
| [`exam-maker`](skills/exam-maker/SKILL.md) | Level-specific assessment, historical 4AM BEM practice, answer key and marking grid |
| [`remediation-planner`](skills/remediation-planner/SKILL.md) | Anonymous evidence to targeted five-minute re-teach and recheck |
| [`flashcards-maker`](skills/flashcards-maker/SKILL.md) | Guide-scoped AI-illustrated picture/word cards and classroom retrieval |
| [`listening-designer`](skills/listening-designer/SKILL.md) | Teacher-read scripts, actual listening picture choices and separate key |
| [`speaking-missions`](skills/speaking-missions/SKILL.md) | Complementary A/B pair clues, role swapping and teacher reveal |

[Plan → Teach → Assess → Remediate](WORKFLOW.md): use the same confirmed section across a complete lesson package. See the [worked 3PS sample](examples/3ps-school-objects-package.md).

## The real curriculum, built in

Skills are only as good as the programme they teach inside.
[`curriculum/`](curriculum/README.md) encodes the actual
Algerian primary English programme — rebuilt from the official
**Didactic Guides** (Ministry of National Education / CNP:
Key Stage 1, 2023 for 3PS/4PS; Key Stage 3, 2024 for 5PS),
with annual-allotment detail and maintainer corrections
flagged where they apply:

- **3PS** — 60-minute sessions (guide: 45), 1h30/week,
  28 weeks, 42h/year. A pre-sequence (*My First English Class*)
  plus 6 sequences × 2 sections, *Family & Friends* to
  *Birthday*, each section with its communicative objectives;
  grammar capped at imperatives, contracted *to be / have*,
  present-simple chunks, Wh-/yes-no questions — no past, no
  *can/can't*.
- **4PS** — 60-minute sessions (guide: 45), same weekly volume.
  5 sequences × 2 sections: *Family & Friends · School |
  Fun Time & Games · Food & Health | Animals*; adds *the*,
  *behind / in front of / on the left/right*, demonstratives,
  present continuous as met, *how many*; phonics /ɪ/ /ʊ/
  /iː/ /ɑː/ /ɔː/ /ɜː/ /uː/, /θ/ /ð/ /ʃ/ /tʃ/; cursive
  handwriting, form-filling.
- **5PS** — 45-minute sessions (guide), same weekly volume.
  3 sequences × 2 sections, 8 sessions per section:
  *Jobs, Occupations & Hobbies | Hometown Amenities &
  Directions and Signs | Holidays & Travelling*;
  *like / love / enjoy* + gerund, *can* for requests only,
  possessive *'s*, taught present continuous holiday-destination chunks; phonics /j/ /ʒ/ /dʒ/ /ŋ/ /w/ + intonation.
  (Some allotments add Food & Health / Animals in Term 3 —
  flagged in the files, not hidden.)

Every primary content skill (including `correction-codes`) must follow the [shared curriculum gate](curriculum/GATE.md) and
locate level + term + sequence in the curriculum before
generating, and must never teach or test out-of-sequence
grammar. Session rubrics (*I sing and have fun · I listen and
repeat · I read and discover · I read and write · I play
roles* — the rubric set differs per level, see
`curriculum/README.md`), initial situations, sequence progress
checks, assessment pauses, and December/March/May term exams
(allotment) are all in there. Machine-readable version:
[`curriculum/curriculum.yaml`](curriculum/curriculum.yaml).
The [section-targets index](curriculum/section-targets.yaml) gives exact section pages and resources. Anything unsourced is marked "verify with your inspector's
annual allotment" — this repo does not invent programme facts.

## Install

New to skills? v1.2.2 introduces one grade-specific starter file in ordinary ChatGPT (also available in the source below): [3PS](starters/3PS.txt) · [4PS](starters/4PS.txt) · [5PS](starters/5PS.txt). One upload, or copy/paste the text. Read the [step-by-step teacher quick-start](QUICKSTART.md) for the full pack and desktop installation options.

Skills are just folders with a `SKILL.md` inside. Copy what you need.

> **Already installed?** Don't clone again — you'll get
> "destination path already exists". To update:
> `git -C teacher-agent-skills pull`, then run the copy part
> of your install command again.

### Claude Code

```bash
git clone https://github.com/Atakors/teacher-agent-skills.git
mkdir -p ~/.claude/skills ~/.claude/curriculum && cp -r teacher-agent-skills/skills/* ~/.claude/skills/ && cp -r teacher-agent-skills/curriculum/. ~/.claude/curriculum/
```

### Cursor

```bash
git clone https://github.com/Atakors/teacher-agent-skills.git
mkdir -p .cursor/skills .cursor/curriculum && cp -r teacher-agent-skills/skills/* .cursor/skills/ && cp -r teacher-agent-skills/curriculum/. .cursor/curriculum/
```

> **Why copy `curriculum/` too?** Six primary content skills link to the
> programme as `../../curriculum` (the curriculum gate). From
> `~/.claude/skills/<skill>/` that resolves to
> `~/.claude/curriculum`; from `.cursor/skills/<skill>/` it
> resolves to `.cursor/curriculum` in your project. Copy only
> `skills/` and the gate breaks — the agent can't find the
> programme. The `mkdir -p` makes the copy work on a fresh
> install where the skills folder doesn't exist yet. The
> `curriculum/.` (dot-slash) matters on reinstall: plain
> `cp -r curriculum ~/.claude/curriculum` nests a
> `curriculum/curriculum/` folder inside the old one, so
> upgraders would keep reading the OLD programme. If you
> already reinstalled that way, delete the nested folder
> (`rm -rf ~/.claude/curriculum/curriculum`) and copy again.

### Any other agent

Point your agent at the `skills/` folder, or paste a single
`SKILL.md` into your system prompt / rules file. The format is
plain Markdown with YAML frontmatter (`name`, `description`) —
the open Agent Skills convention. Keep `curriculum/` next to
`skills/` so the curriculum gate in each skill can resolve its
links; agents that only ingest one file should also be given
`curriculum/curriculum.yaml`.

## Example prompts

Once installed, just ask like a teacher:

- *"Lesson plan, 4PS, School Mapping, there is/are, board only."*
  → `lesson-plan-dz`
- *"Exit ticket for today's like/love/enjoy lesson, 5PS."* → `exit-ticket`
- *"Mark this composition with correction codes: …"* → `correction-codes`
- *"4PS School Mapping: pupils substitute /d/ for /ð/ in the library. Give me a three-minute drill."* → [`pronunciation-drill` example](examples/pronunciation-comfortable.md)
- *"Worksheet on prepositions of place, 4PS, 15 minutes."* → `worksheet-maker`
- *"Class won't settle after break. Scripts?"* → `classroom-management`
- *"Dialect post about correcting papers at midnight."* → `teacher-content`
- *"BEM practice exam, topic: environment, with key."* → `exam-maker`

See [`examples/`](examples/) for full sample outputs, including a
[4PS School lesson plan](examples/lesson-plan-4ps-school-there-is-are.md)
(School Mapping, *there is / are*, location, voiced /ð/; Facilities uses /ʊ/ vs /uː/).

## Design principles

1. **Real classroom first.** 30–45 pupils, one board, chalk.
   Every activity has a no-materials alternative.
2. **Teacher time is sacred.** Answer keys, marking scales, and
   decision rules ship with every output.
3. **English-only where pupils learn English.** Lesson plans, exit tickets and worksheets use mime, pictures and clear English, not Arabic glosses. Teacher-facing social content and classroom-management support may use Arabic/Darija as appropriate.
4. **No engagement bait, no invented facts.** Content skills ban
   hashtag spam and fake ministry dates alike.
5. **Open by default.** MIT licence. Fork it, translate it,
   adapt it to your country — that's the point.

## Roadmap

- [x] `flashcards-maker` — available; teacher review recommended
- [ ] `song-chant` — TPR songs/chants matched to sequences
- [ ] `parent-message` — polite Arabic/French messages to parents
- [ ] `inspector-visit` — ترسيم / inspection preparation checklist
- [ ] Middle-school lesson plans (1AM–4AM)
- [ ] French and Arabic subject skills (same format, new subjects)
- [ ] Community skills for other countries' curricula

## Contributing

Teachers and developers both welcome. A new skill, a better
script, a correction from your classroom — all valuable.
Read [CONTRIBUTING.md](CONTRIBUTING.md) first: one skill per PR,
real-classroom tested, no stubs.

## About aitadz

**AI Teacher Assistant / aitadz** helps Algerian teachers teach
English with AI — practical tools, honest content, dialect humour,
and a tired teacher named Mr. Milo Hart (and Gerald the frog 🐸).

- 🌐 [aitadz.pro](https://aitadz.pro)
- 📘 Facebook: [facebook.com/aitadz.pro](https://facebook.com/aitadz.pro)
- 📺 YouTube: [@aitadz](https://youtube.com/@aitadz)
- ✈️ Telegram: [t.me/aitadz](https://t.me/aitadz)

## Changelog

**v1.4.3** — flashcards let teachers choose 1–9 per A4 page and use the actual available AI image tool, not programmatic artwork; the sample uses real generated raster images. See [flashcard QA](QA-v1.4.3.md).

**v1.4.2** — corrected historical BEM guidance in exam-maker, README and all three one-file starters. See [assessment patch QA](QA-v1.4.2.md). Primary curriculum and the existing pilot kit remain unchanged.

**v1.4.1** — [teacher pilot kit](pilot/README.md), sixteen scenarios and an offline review dashboard; classroom trials and actual browser visual check remain pending. See [QA-v1.4.1-preview.md](QA-v1.4.1-preview.md).

**v1.4.0** — four new tested workflows; one integrated teaching package and original sample PDFs. See [QA-v1.4-preview.md](QA-v1.4-preview.md).

**v1.3.0** — original guide section page index (28 official sections plus maintainer introduction), eight upgraded workflows, optional editable template and deterministic A4 sample renderer. See QA-v1.3-preview.md.

**v1.2.2** — grade-specific single-file ChatGPT starters, shared curriculum decision gate, exact timing defaults, primary correction and assessment modes, and observed-error pronunciation drills. See [QA notes](QA-v1.2.2.md).

**v1.2.1** — section-specific School phonics, English-only pupil and lesson materials, guide-scoped writing and challenge prompts, and regression checks. See [QA notes](QA-v1.2.1.md).

**v1.2.0** — curriculum rebuilt from the official Didactic
Guides (Key Stage 1, 2023; Key Stage 3, 2024): exact sections
and communicative objectives per sequence, year grammar /
phonics / handwriting scope, session rubrics per level,
assessment pauses, timing for all levels. Contradictions with
the guides fixed (5PS phonics /ʒ/ not /ʃ/; *can* only in 5PS,
for requests; present continuous in 4PS). Maintainer
corrections kept on top: 3PS pre-sequence + 6 sequences,
60-minute 3PS/4PS sessions.
**v1.1.3** — maintainer corrections: 3PS has 6 sequences
(*My First English Class* is a pre-sequence, not a seventh);
sessions are 60 minutes in 3PS and 4PS (example retimed);
README changelog synced with CHANGELOG.md.
**v1.1.2** — reinstall fix: install commands use
`curriculum/.` so upgrading no longer nests
`curriculum/curriculum/` and leaves skills reading the old
programme; 3PS wrap-up Arabic-only (past tense out of scope).
**v1.1.1** — install & consistency fixes: install commands now
copy `curriculum/` too (the gate's `../../curriculum` links
resolve), `mkdir -p` for fresh installs, 3PS wrap-up no longer
uses out-of-scope *can*, exit check aligned to exactly 3,
example timings fixed (2' wrap-up + 3' buffer).
**v1.1.0** — the real curriculum: `curriculum/` folder (3PS /
4PS / 5PS sequence maps + `curriculum.yaml`), curriculum gate
added to five skills, out-of-programme examples corrected.
Full history in [CHANGELOG.md](CHANGELOG.md).

## Licence

[MIT](LICENSE) © Sadek Messaoud Khelifi (aitadz). Use it in your
school, your app, your country. Attribution appreciated, not required.
