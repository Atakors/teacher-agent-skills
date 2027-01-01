# v1.2.2 foundation QA

## Source and scope

Reuses the repository's documented Key Stage 1 (2023) and Key Stage 3 (2024) curriculum summaries and previously verified KS1 printed pp.65–66. The 29 section records were checked for identity and objectives, not independently transcribed or certified against every page of the original guides in this patch. Missing section-specific targets require teacher verification. Maintainer timing 60 minutes in 3PS/4PS, guide default 45 minutes in 5PS.

## Automated tests

- `python tests/check_curriculum.py` — 36 regression checks.
- `python tests/check_foundation.py` — 85 new deterministic checks: 13+10+6 section records, exact starter regeneration, grade-isolated machine-readable blocks, all eight workflow blocks, shared gate, timing and fixed sample boundaries, simulated installation twice in each platform layout.
- `python scripts/build_starters.py --check` — three generated TXT files match source.

These are static/packaging checks, not live language-model outputs. Installation path checks do not prove native Claude Code, Cursor or Codex execution.

## Maintainer-side acceptance fixtures

These are worked expected outputs, not recorded external-agent or classroom runs.

| Input | Required scope and expected result |
|---|---|
| 3PS My First English Class: "Teach I can..." | Flag ability modal outside scope; model taught classroom commands, e.g. "Open your book." |
| 3PS Family: anonymous "this is my modher." | Cap + Sp only, count 2; no punctuation code because full stop present. Teacher-only correction "This is my mother." |
| 4PS School Mapping: observed /d/ for /ð/ | /ð/ target in "the library, the staffroom"; contrast only observed /d/; 180-second routine in original example with no Arabic. |
| 4PS School Mapping: no observed error yet | Model voiced /ð/ and listen before selecting a corrective contrast; no assumption about the child's dialect. |
| 4PS School Facilities: ask for Mapping phonics | Keep /ʊ/ vs /uː/ in Facilities; Mapping /ð/ is separate; guide printed pp.65–66. |
| 5PS Directions and Signs, 45 minutes | 3 + 7 + 20 + 10 + 2 + 3 reserve = 45; requests using can only if taught, no ability/past-tense drills. |
| 4PS March practice, 10 points, taught Fun Time and Games | Short, labelled primary practice on taught material; key and 10 total; no BEM sections or official-format claim. |
| Unknown sound in a section with no verified sound field | Ask for taught sound or source rather than choosing one from the year's ceiling. |

## Live ordinary ChatGPT paste-text smoke test (signed out)

On 1 January 2027, the public ChatGPT web composer accepted a short pasted excerpt of the 4PS starter instructions, without signing in. Initial output used voiced /ð/ and correct 60-minute total and three checks, but added unconfirmed *between/near* and substituted assessment for the PDP wrap-up. **Initial result: needs correction.** A second request explicitly limited the target to next to/opposite and fixed stage labels and map geometry. The corrected response produced a two-row map separated by a corridor, coherent model sentences, the required 5+10+25+15+2+3 timing, voiced /ð/, and exactly three exit checks with consistent model answers. Other map-valid in-scope answers should also be accepted. The response did not claim to have independently read the guide. Added explicit taught-target allowlist, map/answer checks and rubric distinction to the shared gate and starter prompt based on this finding.

The corrected paste workflow was observed; the browser was logged out, so full TXT attachment, signed-in Free account quota, native desktop invocation and classrooms remain unverified.

## Release limitations

Before claiming external app or classroom compatibility, run the starter prompt in each target app and have a teacher inspect the output. Plain TXT is intended to reduce upload friction; availability and quotas depend on account, device and app. Use labelled text excerpts if upload fails. No physical print or external native installation is certified here.
