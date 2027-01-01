# Phase 4 | Teacher pilot
**Free public pilot.** This quality and adoption test is for Teacher Agent Skills v1.4.1 (12 skills). It does not certify classroom readiness.

## Start here (5 minutes)
1. Extract the preview ZIP. Open `pilot/pilot-dashboard.html` in a browser. It works offline and does not contact an AI or store pupil details.
2. Choose a test case. In a fresh ordinary ChatGPT conversation attach the appropriate `starters/3PS.txt`, `4PS.txt` or `5PS.txt`; then copy the case prompt. For an All-grade case, attach any one starter. If uploads are unavailable, paste the relevant labelled skill and curriculum text. These are manual instructions, not a native skill installation.
3. Evaluate the **first** response against the checks before giving the AI fixes; save one set of anonymous findings. Keep model, date, actual client, and whether you uploaded or pasted separately, without identifying pupils. Do not paste pupil names or personal details into the AI.
4. Mark only what you actually observed: Pass, Fail, or Not tested. A missing actual file/invalid key is Fail if the response claimed it was ready. No check may be passed by copying the AI's own QA assertion. For a fail, record a second run after one focused correction separately from the first run.
5. Download the dashboard's JSON and send it privately to the maintainer; the export has status choices only, no names or free-text fields. Print/copy your case instructions if useful. Browser persistence is best effort; export before closing.

## Three suggested reviewers
- 3PS: P01, P02, P05, P10, P11, X01.
- 4PS: P03, P04, P06, P12, X02, X04.
- 5PS: P07, P09, X03. P08 is a teacher-only voice test for any reviewer.

## Classroom trials (not yet performed)
Use a real teacher laptop and a fresh conversation. First check TXT attachment and ordinary text paste in the actual ChatGPT client. In a supported desktop agent, install and invoke one native skill using QUICKSTART, record path, version and output. Do not count folder-copy simulation as native execution.
Then obtain teacher consent to run one age-appropriate, guide-aligned activity per grade. Print the actual supplied A4 material or draw the specified no-print alternative. Verify answer key against actual pages and pupil response. Record only anonymous aggregate observations: number assessed, number unassessed, actual prep minutes, activity minutes, number of sampled pupils/pairs, any errors in keys or scope, and teacher verdict. No pupil names, images or identifying details.

## Proposed classroom-readiness gate
- All 16 cases reviewed, 12/12 skill workflows covered; **no failed or untested critical check**, and fix every failed noncritical check before release.
- No known curriculum, output/key, timing, privacy or role-ownership issue in release outputs.
- Real signed-in starter upload and native desktop-agent invocation verified separately; physical A4 print and teacher-run classroom tests confirmed.
- Any model failures recorded as first-pass failure even after successful correction; repeat each repaired case from a new conversation.
- Maintainer signs off on a specific validated candidate before any future release. No promotion or publication is automatic.

Cases describe designed QA fixtures, not a claim that the programme's actual individual pupils or all AI models passed.

## Technical verification
Maintainers can run `python tests/check_phase4.py` and `node tests/check_pilot_js.cjs` from the extracted root. The optional `python tests/check_pilot_browser.py` needs Playwright and its Chromium installation (or set CHROMIUM_EXECUTABLE to a supported Chromium binary). The Node test uses a DOM test double; a real browser still needs to be checked. Keep each teacher's export separate; do not overwrite one review with another.
