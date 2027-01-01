# QA — Teacher Agent Skills v1.2.1

## Scope

The eight existing skills are present. All primary regression scenarios below were worked through using the revised instructions and curriculum files; these are maintainer-side sample outputs and manual checks, not cross-platform execution or a classroom trial. A separate fresh-agent run (Claude Code, Cursor, Codex) and a teacher trial are recommended before claiming universal compatibility.

Source: Ministry of National Education/CNP, *Didactic Guide of English, Key Stage 1* (2023), printed pp. 65–66: Facilities vowel contrast /ʊ/ vs /uː/; Mapping consonant /ð/. Both have a short reading of about 30 words. 5PS scope follows the repository's sourced Key Stage 3 curriculum. Maintainer timing remains 60 minutes for 3PS/4PS and 45 for 5PS by default.

## Eight smoke scenarios (manual fixtures)

### 1. lesson-plan-dz — 4PS School Mapping
Prompt: “School Mapping, 60 minutes, board only; there is/are and phonics.”
Result: [worked lesson](examples/lesson-plan-4ps-school-there-is-are.md). Warm-up 5, Pre 10, During 25 (15+10), Post 15, Buffer 3, Wrap-up 2 = 60. Board map: library beside office; canteen and garden opposite. Model locations, voiced /ð/ in *the library*, pair talk, writing, differentiation. Exactly three exit questions and key. **Pass:** timing, section, target, answers, English-only.

### 2. exit-ticket — 4PS School Mapping
Prompt: “Three items including a written sentence.”
Board sketch (same viewpoint): LIBRARY | STAFFROOM | PLAYGROUND.
1. Circle the place for reading: library / staffroom.
2. Complete: The library is ___ the staffroom. (next to / opposite)
3. Write one sentence about the playground. Starter: The playground is ___ the staffroom.
Key: 1 library; 2 next to; 3 The playground is next to the staffroom. Confidence footer 😀 😐 😟.
Decision: 3/3 or 2/3 with Q2 correct = got it; correct recall but Q2 wrong = re-teach; missing recall = revisit words. ≥80% got it move on; 50–79% re-teach location; <50% reteach with a simpler sketch. **Pass:** three items, single answer for each, no ability modal.

### 3. worksheet-maker — 3PS Home / Locating Rooms
Prompt: “Short differentiated worksheet with challenge; include pictures or board sketches.”
Model: a bedroom beside a kitchen. “The bedroom is next to the kitchen.”
Support (bank: kitchen, bedroom): Look at teacher's sketch of a bed. Label: ___.
Core (sketch: kitchen beside bathroom): Complete: The kitchen is ___ the bathroom. (next to / opposite)
Challenge (sketch: living room beside bedroom): Write: The living room is ___ the bedroom.
Separate key: bedroom; next to; next to (complete sentence accepted). Teacher note: 10–15 minutes, draw each sketch on board if no printer. **Pass:** same taught location target; no past tense, no modal, English only. This fixture describes sketches and does not claim actual illustrated printable output.

### 4. pronunciation-drill — 4PS Mapping
Prompt: “A three-minute voiced /ð/ drill.”
0:00–0:20 point to library and model “the library”; 0:20–0:50 listen for the voiced sound at the start of *the*; 0:50–1:20 tongue tip lightly between teeth, voice on; 1:20–2:20 repeat “the library”, “the office”, “the staffroom” in groups; 2:20–3:00 pairs point and say “The library is next to the office.” Check voiced /ð/ and intelligibility.
**Pass:** 180 seconds, correct section sound, familiar vocabulary, no past-tense remediation.

### 5. correction-codes — 3PS Family
Prompt: “Mark anonymised pupil writing: this is my modher.”
Feedback: Cap under *this*; Sp under *modher*; P at end only if punctuation is absent. Given sentence has a full stop, so two codes. Teacher-only corrected line: “This is my mother.” Strength: correct family sentence frame. Micro-drill: compare *mother* and *father*, copy the word once, write one new sentence. **Pass:** primary-only codes Cap/Sp, actual code count 2, taught chunks only, no invented pupil details.

### 6. classroom-management — noisy transition
Prompt: “Class will not settle after break, no projector.”
Routine: teach one quiet hand signal; model, practise twice with no countdown penalty; praise the first ready group, reset silently. Exact script: "Eyes here. Books open. Wait." Day 1 model, Day 2 practise on return, Day 3 review. No shouting or collective punishment. **Pass:** practical, calm, board-only, exact repeatable script.

### 7. teacher-content — wait time
Prompt: “One natural Darija post for fellow teachers about waiting after a question.”
Draft: "كي نسقسي سؤال ونلقى نفس التلميذ رافع يدو، نخلي شوية وقت قبل ما نختار شكون يجاوب... خمس ثواني برك، بصح تخلي حتى اللي مازال يخمم يلقى فرصتو. وانتوما واش تديرو باش يشارك القسم كامل؟"
Suggested comment: "جرّبو سؤال واحد واضح، خمس ثواني صمت، ومن بعد اختارو تلميذ." No claims of results, no fake ministry news or private chat work. **Pass:** teacher-to-teacher, actionable, no engagement bait.

### 8. exam-maker — primary March formative practice, 4PS
Prompt: “Practice assessment for taught Fun Time and Games, 10 points, no later sequences.”
Original model text: “My name is Lina. I like football. My friend Amine likes chess. We play games at school.” Only use after these chunks and game words have been taught.
Reading (4): 1. Lina likes football / chess (2). 2. Amine likes chess / football (2).
Language (4): 3. I like / likes football (2). 4. Amine like / likes chess (2).
Writing (2): 5. Complete “I like ___.” with a taught game. 1 point for correct game, 1 for complete intelligible target sentence.
Key: football, chess, like, likes, acceptable taught game. 4+4+2=10. Label as short practice, not a BEM or official term paper.
**Pass:** points total, in-scope language, key aligned, no fabricated official format. BEM execution not tested in this primary fixture.

### Additional 5PS request-only check
Prompt: “5PS Directions and Signs, ask for help and show the way.” Assuming this request chunk has been taught: “Can you help me, please?” “Yes. Go straight ahead.” Then “Where is the shop?” “Turn left.” The modal serves a request, not a statement of ability; no past-tense transformation. **Pass:** correct communicative function, verify taught vocabulary before practice.

## Static safeguards

Run `python -m pip install pyyaml` and `python tests/check_curriculum.py` from the extracted project directory. **36/36 checks passed** on the release candidate: YAML is parseable, term names and section counts reconcile, relative curriculum links resolve, and two simulated folder-copy installs per platform do not nest directories. This checks installation layout, not actual desktop app execution.

- All eight SKILL.md files retain frontmatter and matching names.
- All five curriculum-gated skills reference the shared curriculum.
- School section phonics match guide pp. 65–66 in both curriculum representations.
- School worked example contains no Arabic text, old Facilities phonics or ability prompt; the answer key and 60-minute split are explicit.
- The default exit-ticket writing starter, worksheet header and challenge prompts use taught targets. 3PS/4PS pupil-language modal exclusions and 5PS request-only scope are explicit.
- Check physical printing, actual external-agent installation, real generated outputs and classroom results separately; none is claimed by this document.
