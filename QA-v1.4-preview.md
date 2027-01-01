# Phase 3 — v1.4.0 release QA (original preview checks)

Public release approved following the original private review. Earlier tags and counters remain intact. This release includes Phase 2 changes plus four new workflows.

## New skills and real sample outputs

- **remediation-planner**: accepts anonymous counts, four categories with missing separate, one 5-minute action and recheck; optional deterministic aggregate script, no pupil record or diagnosis.
- **flashcards-maker**: original B&W school object illustrations (book, bag, pen, chair), typed labels and cut lines. One A4 PDF, visually checked.
- **listening-designer**: actual one-page listen-and-tick sheet, nine blank boxes (3 rows of 3), distinct pictures, separate teacher-read script and answer key (B, A, C). Two A4 pages, visual check completed. No recorded audio claimed.
- **speaking-missions**: actual A/B cut-apart cards, answers hidden on the other partner's card, each pupil asks/ticks twice and holds/speaks twice. Rounds 1–2 A asks B: bag, pen; rounds 3–4 B asks A: book, book. Repetition intentional. Key B, C, B, D, verified each against final choice order; separate teacher sheet. Model uses a different chair picture held by pupil while teacher asks and ticks. Two A4 pages visually checked. No pupil phones, no paid Milo app or artwork reused.

[Worked whole lesson](examples/3ps-school-objects-package.md) uses 3PS School Objects source KS1 p.35, exact 60-minute split, shared taught wordlist, flashcards, listening, simultaneous speaking, three separate exit checks and conditional re-teach. Oral exit evidence sampling does not mark unobserved pupils wrong. The source index also supports 4PS/5PS; example files illustrate 3PS only, not a 29-section commercial pack.

## Checks

- 36 original regression checks, 85 foundation, 108 Phase 2, 111 Phase 3 = **340 deterministic checks** on the candidate.
- All 12 SKILL.md frontmatter pass the skill validator; every grade starter contains exactly 12 workflows, correct section data and integrated workflow. Simulated installs/reinstalls in Claude/Cursor/Codex folder layouts resolve the four new skills' gate and section-index links.
- Verified the anonymous helper matches the exit-ticket classifier for zero evidence, 35/44 = 79.55% (must re-teach, not round to 80%), 50%, 80% and missing observations. Reject invalid/identifying fields.
- Verified regenerated PDF text, page sizes/count, original sample keys, explicit role ledger, model ownership and integrated timing. Read the final rendered pupil/teacher pages of all sample PDFs; the speaking model was clarified and re-rendered after the live test.
- Actual author-side visual/semantic QA is distinct from the deterministic structural tests. A real print-size pupil/partner trial is still pending.

Run from the extracted candidate:
```
python -m pip install -r requirements-qa.txt
python scripts/build_starters.py --check
python tests/check_curriculum.py
python tests/check_foundation.py
python tests/check_phase2.py
python tests/check_phase3.py
```

## Live ordinary ChatGPT excerpt test (signed out)

1 Jan 2027. Synthetic 3PS School Objects case: 35 achieved, 6 partial, 3 need support, 5 unassessed. The live response correctly used 35/44 = 79.55%, excluded missing, selected five-minute re-teach, kept the 1+2+1+1 split and did not infer a cause for article omission. The initial A/B output **failed** role ownership (swapped clue holder and ticker) despite claiming all checks passed; it also mislabelled guide page as textbook and reused a task answer in the model. A correction using an explicit four-round role ledger fixed card ownership and key, plus clarified sampling. Its model wording still reversed the hidden-holder role; therefore the independently constructed, visually verified sample uses the correct separate demonstration, and the skill now requires a teacher-only ledger, same asker/ticker, other holder/speaker, distinct practice model and independent reconciliation, not trusting a generated checklist. Added source-label and one-minute sampling safeguards to the shared instructions.

This is one observed paste-text test, not full file upload, a native desktop invocation, an automated LLM certification, official endorsement or a classroom trial. Real teacher review remains essential before classroom use. No AI output is guaranteed correct.
