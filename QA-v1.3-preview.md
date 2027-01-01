# Phase 2 — v1.3.0 release QA (original preview checks)

Approved for public release; not an official ministry document. Earlier v1.2.2 release remains unmodified.

## Source review

Reviewed the actual user-authorised Didactic Guide of English Key Stage 1 (2023) and Key Stage 3 (2024) section-plan tables: KS1 printed pages 33–44 (3PS), 63–72 (4PS); KS3 printed pages 58–69 (5PS). Read communicative resources, handwriting, section phonics and literacy objectives; visually checked ambiguous 4PS Food p.69 symbol. Added a paraphrased reference index, not scans or copies of the source PDFs. 28 guide sections plus the maintainer 3PS introduction, which has no invented official page. Distinguish guide wording and maintainer 60-minute timing and 3PS/4PS no-can rules. 4PS Food p.69 prints /ɚ/ versus /ɜː/: verify pronunciation variety and notation with the teacher. Some 5PS resource lengths exceed objectives by five words; both values are recorded, target the objective until confirmed.

## Technical verification

Run:
```
python -m pip install -r requirements-qa.txt
python scripts/build_starters.py --check
python tests/check_curriculum.py
python tests/check_foundation.py
python tests/check_phase2.py
```

36 prior regression + 85 foundation + 108 phase-2 checks = 229. These are data/packaging/rendering/logic checks, not 229 classroom trials. Tests cover all 29 index records and ordering, 12 letter groups, exact section target progressions, all 27 anonymous ticket patterns, 80/50% decision boundaries including 35/44 fractional and zero-completed-with-incomplete cases, 4 matching list lengths × 50 seeds, no straight-across answers, invalid inputs, 2-page A4 PDF and exact key order, real Word native-table edit/save/reopen, 40/20 word counts, and grade-correct starter snapshots.

- Actual A4 worksheet PDF and answer key rendered with Poppler and both pages visually inspected; independent solutions: schoolyard, Library→C, Classrooms→A, Staffroom→B, toilets next to canteen. Empty checkboxes, six matching dots, non-direct pair order, no preset answers, two writing lines, page number once per page. This is a functional schematic map worksheet, not a premium workbook illustration.
- Editable Word template contains native fields as editable text and tables (not protected form controls), two pages rendered in bundled LibreOffice and visually inspected. Disposable copy of a table cell edited, saved and reopened using python-docx; Microsoft Word UI test pending. Plain Markdown version also included. No paid aitadz template copied.
- Starter files regenerate from the exact candidate and embed grade-specific section records, teacher template and eight workflows; ordinary ChatGPT one-file upload still depends on app plan and signed-in access.

## Eight worked workflow checks

1. **Lesson plan**: see updated 4PS School Mapping plain-text example, fictional map with corridor and six source-listed facilities, only next to/opposite, p.66 /ð/, 5+10+15+10+15+2+3 = 60. Exactly three checks and key with variants; rubric pending teacher confirmation.
2. **Exit ticket**: anonymous observation sample: 20 achieved, 6 partial, 4 support, 5 unassessed. Completed 30, 66.7% achieved, choose 5-minute re-teach; collect five missing separately. Model two contrasting map positions and collect new evidence rather than penalising the incomplete tickets.
3. **Worksheet maker**: see PDF and source JSON under skills/worksheet-maker/examples. Solve the visible map before reading the key.
4. **Pronunciation**: 4PS Mapping /ð/, prior observed /d/ substitution only. See revised three-minute example; otherwise listen and model first. 5PS hobbies /ŋ/ in taught activity chunks, not a new sound in Holidays (revision only).
5. **Correction codes**: 3PS Family, “this is my modher.” Cap and Sp only, exact count two, teacher-only corrected line; no punctuation error and no out-of-scope tense code. Recheck in another family-name chunk.
6. **Classroom management**: after break, teacher raises a hand and says “Eyes here. Books open.” Model once, practise twice, give quiet individual support, then praise a real improvement. Twenty-second reset if needed; observe how many rows are ready after one signal. No class shaming, no unverified improvement guarantee. Pair work is allowed appropriate voice level.
7. **Teacher content**: draft “كي نسقسي سؤال ونلقى نفس التلميذ يجاوب كل مرة، نستنى خمس ثواني قبل ما نختار شكون يجاوب. حتى اللي مزال يخمم عندو فرصة. واش تديرو باش كامل التلاميذ يشاركوا؟” Teacher voice, one tangible action, not a fabricated classroom result or a promise to publish.
8. **Primary exam maker**: example 4PS Fun Time short practice, 10 proposed points, taught chunks only. Reading about 35 words: teacher verifies section/session and taught words. Use four points for two specific comprehension tasks, four for two examples/choices with correct key, two for one taught sentence. No official BEM grid or time claim. Where no current official BEM specification is supplied, label a practice proposal and request that source.

## Live ordinary ChatGPT excerpt test, 5PS Holidays

1 Jan 2027: real signed-out ordinary ChatGPT accepted a compact pasted source excerpt with 5PS Holidays p.66–67, explicitly taught destination chunks, reading/writing limits, 45-minute stages and I Read & Understand. Initial response met target timing, 40-word count, no new phonics, but gave Sam two summer destinations and incorrectly expected one answer in an exit item. Marked **needs correction**, not a pass. Revised prompt asked for three pupils with one destination each; resulting 40-word text had unique answer evidence and separate three comprehension and three exit checks, with acceptable variants. Added a clearer original maintainer fixture in examples/5ps-holidays-reading.md, independently counted 40 and 20 words, and strengthened the gate on independent solve, word counts and covering prior examples for retrieval.

This is a live paste-text excerpt test, not a signed-in attachment or native-agent install test. AI still needs teacher review; classroom trial pending. No Facebook action was performed during testing.
