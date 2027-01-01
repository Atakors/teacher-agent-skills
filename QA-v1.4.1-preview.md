# Phase 4 | v1.4.1 public pilot release
**Status:** public pilot release approved; technically prepared for pilot but not classroom validated. Earlier releases unchanged.

## What changed
- 16 reviewer scenarios covering all 12 workflows (12 individual cases and four cross-skill cases).
- 61 review criteria, including 53 critical checks; independent grading of the first result and fresh retest. The latest retest supersedes the first result for the checklist gate, while original failures remain exported.
- Self-contained HTML review dashboard, grade/run/filter controls, local storage (best effort), copy prompt, anonymous JSON export/import, reset confirmation, and print.
- Fixed stale “all eight” text in the twelve-workflow starter, clarified unsupported marketing claims, and distinguished private preview from public install/update flow.
- Section prompts checked against existing printed Didactic Guide section index and grade session rubrics; 3PS p33/35, 4PS p66 and 5PS pp66–67. The test prompts are teacher-supplied scope fixtures, not an assertion that these are the only targets in the official guide.

## Automated evidence
| Suite | Result |
|---|---:|
| v1.2.1 curriculum/install layout | 36 passed |
| v1.2.2 foundation | 85 passed |
| Phase 2 section index and workflows | 108 passed |
| Phase 3 twelve skills, actual example files and workflow | 111 passed |
| Phase 4 fixtures, schema, documentation, aggregate agreement | 37 passed |
| Dashboard event/state tests on the actual inline script (Node DOM test double) | 15 passed |
| **Total automated assertions** | **392 passed** |

The Phase 4 arithmetic regression includes 5,317 enumerated class-count combinations (0–60 pupils, 0/1/5 missing where valid, all achieved counts), both helpers compared against an independent exact rational threshold. All 27 individual classification patterns passed. These are cases contained within assertions, not extra AI or classroom trials. The dashboard tests cover first/retest separation, grading, filters, export/import, invalid file preservation, reset/cancel, persistence state and gate precedence. The complete tests were rerun from the packaged archive.

## Browser and live AI boundary
The separate optional real-browser integration script is included. This turn's local Chromium executable was unavailable; installation returned an access denial, and the live browser session ended before a fresh ChatGPT test could be started. Thus dashboard layout, actual clipboard/print/download and mobile UI could not be verified in a real browser in this phase. The JS event/state test double is not equivalent. Do not call this dashboard browser-tested; published as a pilot with these limitations.

Earlier v1.2.2, v1.3 and v1.4 live signed-out ChatGPT excerpt tests found first-response failures and follow-up corrections (scope/timings, ambiguous reading key, speaking role ownership); those reports remain in the archive. This phase adds independent review criteria to catch those issues without trusting the model's self-asserted QA. No new model pass rate is claimed.

## Remaining validation gates
- 16/16 first/retest cases genuinely run and reviewed, with original failures preserved; all 61 latest applicable checks pass.
- Signed-in ordinary ChatGPT starter attachment, actual native agent invocation, actual A4 print and one teacher-led trial per grade.
- Confirm actual client/model, anonymous classroom observations, and teacher verdicts; no pupil identities.
- Obtain teacher sign-off on classroom use; future releases require separate maintainer approval.
