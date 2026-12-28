# Contributing to Teacher Agent Skills

Shukran for being here. This project grows the way good staff rooms
do: one teacher shares what actually worked in their classroom.

## Who can contribute

- **Teachers** — new skills, better scripts, corrections, examples
  from real lessons. You don't need to code; Markdown is enough.
- **Developers** — format fixes, install docs for more agents,
  tooling, translations.

## The one rule: real classroom, no stubs

Every skill must be usable tomorrow morning by a teacher with
40 pupils and one board. Before opening a PR, check:

- [ ] Tested with at least one real prompt in an agent
- [ ] Output format section included (teachers copy-paste)
- [ ] Low-resource alternative for anything needing materials
- [ ] No invented ministry dates, circulars, or "official" claims
- [ ] Arabic/dialect used as a bridge, correctly spelled
- [ ] 80–150 lines: detailed, but an agent can hold it all

## Adding a new skill

1. Fork the repo, create a branch: `skill/your-skill-name`
2. Create `skills/your-skill-name/SKILL.md` with frontmatter:

```yaml
---
name: your-skill-name
description: What it does + when an agent should use it. This line
  is how agents decide to load your skill — make it specific.
---
```

3. Structure that works: role → rules → routines/scripts →
   output format → anti-patterns.
4. Add a row to the skills table in `README.md`.
5. Add one sample output in `examples/` if you can.
6. Open the PR. One skill per PR, please.

## Improving an existing skill

Small PRs are perfect: a better mouth cue, a missing error type,
a script that calmed your class. Explain in the PR what happened
in your classroom — that story is the review.

## Adapting to another country or subject

Yes, please. Either contribute a variant skill here
(`lesson-plan-ma`, `lesson-plan-fr`…) or fork the whole repo for
your curriculum and tell us — we'll link it in the README.

## Style

- Plain English, short sentences. Teachers read fast.
- Exact scripts in quotes; instructions as imperatives.
- Tables for codes, scales, and error maps.
- No engagement bait, no marketing speak, no emoji spam
  (one 🐸 is tradition).

## Licence

By contributing, you agree your contribution is released under
the project's [MIT licence](LICENSE).
