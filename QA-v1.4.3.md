# v1.4.3 illustrated flashcards candidate — private pending release approval

Built from exact public v1.4.2. Narrow change to flashcards-maker (not the other skill modes, curriculum, BEM assessment, pilot scenario set, existing release assets or paid catalogue).

## Actual image proof
The built-in AI image-generation tool created a four-quadrant asset sheet: book, bag, pen, chair (KS1 p.35, confirmed School Objects example). All objects visually checked, no text, no other objects, no clipping. The crops are the four JPEG files under `skills/flashcards-maker/examples/art/`. The reportlab renderer places the exact raster files and typesets labels and cut lines separately. Inspected the A4 rendered page: correct images/labels and order, readable labels, print-safe margins, no overlapping artwork. Missing artwork raises an error instead of generating SVG/programmatic drawings. The older listening/speaking line-art fixtures are not changed; they are not the flashcard default.

## Selectable A4 card density
Teachers must choose an integer 1–9 before art generation unless already specified. Optional layout helper uses pre-approved raster files, validates label and page geometry, supports portrait or landscape and picture/word modes. Full pages use the chosen count; remaining cards retain size on a partial page without blank card borders, extra words or repeats. 105 new layout checks verified all densities, both orientations, exact counts, label order, no overlap, A4 sizing, missing/invalid artwork and starter prompts. Visually inspected 2-up (two pages) and 9-up (four-word partial page) examples using the actual generated art.

## QA
36 curriculum + 85 foundation + 108 phase 2 + 111 phase 3 + 37 phase 4 + 24 prior BEM + 17 new image-tool regression + 105 layout checks + 15 dashboard JS = **538 deterministic assertions**. New checks compare the exact embedded JPEG bytes, image-paint order and separate typed labels on regenerated and shipped flashcard pages; check missing-image failure and starter inclusion. The live image tool was used in this authoring session, not a signed-in ordinary ChatGPT attachment/native-agent smoke test. Tool availability varies by host and account; the skill instructs honest prompt/word-only fallback, never a synthetic picture. No image API charges or third-party generation required.

The release needs owner approval; no publication yet. Classroom/native testing remains pending. Other current-year primary timetable/assessment corrections are separately staged in the private middle-school upgrade, not part of this narrow patch.
