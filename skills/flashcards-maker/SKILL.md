---
name: flashcards-maker
description: Design printable A4 visual or word flashcards for Algerian 3PS, 4PS and 5PS English, aligned to confirmed taught vocabulary, with clear oral retrieval routines and file-quality checks. Use for flashcards, word-picture cards and low-resource vocabulary practice, not a whole worksheet or commercial inventory.
---

# Flashcards Maker — recognisable before decorative

Follow [the curriculum gate](../../curriculum/GATE.md) and [section page index](../../curriculum/section-targets.yaml). Resolve grade, section and confirmed taught vocabulary. Ask for the target wordlist if insufficient. Do not invent a wider theme simply to fill a grid. For 3PS, use the exact taught spelling and large picture cues before reading.

## Ask for cards per A4 page (required before generation)

- If the teacher has not already specified the density, ask exactly: **How many flashcards per A4 page? Choose a whole number from 1 to 9.** Explain 1–3 for large presentation cards, 4–6 for small-group cards, 7–9 for compact pupil sets. Wait for the answer before generating images or assembling the printable deck. If the teacher gives a valid number already, do not ask again. If the answer is outside 1–9 or ambiguous, request a valid number; never silently choose a default. The count means cards per page, not total vocabulary items or distinct pictures.
- Use the selected number on every full page. For a portrait grid (columns × rows), use 1: 1×1; 2: 1×2; 3: 1×3; 4: 2×2; 5: 2×3 (one slot intentionally unused); 6: 2×3; 7: 3×3 (two unused); 8: 2×4; 9: 3×3. Transpose for landscape if selected. Keep equal card size, safe margins and readable labels. Do not add bordered blank cards, fake pictures, extra vocabulary or repeats to fill unused slots. On the last partial page put only the remaining cards; same size, no forced padding. If long labels or artwork make the chosen density unreadable, explain and ask the teacher whether to choose fewer cards; do not change the number silently.
- Offer picture-only, picture + word, or word-only if the choice matters; keep labels separate from AI illustrations. After approving the actual picture files, use [the optional A4 layout helper](scripts/render_flashcards.py) when Python/reportlab is available. It requires an explicit `--cards-per-page` integer, accepts a JSON manifest of `{ "title": "School objects", "cards": [{"label":"book","image":"book.jpg"}] }`, and uses existing raster files, never drawings. This helper is optional: if not accessible, assemble the same selected grid with available file tools. Do not claim a rendered file without inspecting it.

## Illustrated flashcards: use the actual AI image tool first (mandatory)

- For any new picture-only or picture + word deck, invoke the **available AI image-generation tool** in the current app/session (ChatGPT Create image / ImageGen, or the host's enabled image-generation capability). Make actual raster illustrations (PNG/JPEG), not SVG, hand-coded vector shapes, emoji, programmatic drawings, ASCII, or stock icons passed off as generated artwork. Do not merely write prompts if the image tool is available and the teacher requested a finished deck. If the teacher supplies suitable authorised pictures, preserve those when requested.
- Resolve the taught wordlist and use one clear object/action per image, uncluttered white or light neutral background, generous padding, consistent high-quality child-friendly illustration style, no generated words or letters. For large 1–3-up cards, prefer individual high-resolution generations at the host’s best practical size; avoid blurry crops. Generate one image per concept, or a small clearly separated contact sheet if batching saves tool calls; split only after visually verifying every quadrant. Regenerate just mismatched, ambiguous or clipped pictures. Do not invent extra concepts to fill rows.
- Keep English labels, page title, page numbers and cut lines as separately typeset layout elements, not baked into the AI art. Code/PDF tools may lay out, crop or place generated raster images and draw borders/cut lines; they must not draw the pictured objects. Assemble a print-safe A4 PDF, using the teacher-selected 1–9 cards per A4 page, generous margins, consistent sizing and optional word-only/picture-only versions.
- If image generation is unavailable, unsupported or quota-limited, say so and provide exact per-concept prompts, a word-only deck or an explicitly labelled blank layout; **never silently replace the artwork with SVG or programmatic clip art**. Do not claim the skill enables tools that the host does not expose. No external provider/account or API charges unless separately requested. If image generation works but PDF assembly tools do not, return the generated images and a clear printable-layout brief, without claiming a finished PDF.
- Inspect the actual artwork, target-object identity, spelling, image-to-label mapping and all rendered pages at print size before delivery. If an error remains, disclose it; no fake image or file claims. Teacher notes and keys stay separate from retrieval cards.

## Design the set

- Choose picture-only, picture + word, word-only, or two separate decks depending on whether pupils recognise the picture or retrieve the word. Separate picture and word cards for true matching practice.
- Use a consistent clean, recognisable view; one object per card, no text baked into artwork, no ambiguous extra objects, no labels on picture-only retrieval side.
- Print A4 portrait or landscape, at the selected density, 1–9 cards per page; a generous safe margin, clear thin cut lines and readable English labels. Use accessible contrast without requiring colour vision. If colour is the lesson target, deliver verified colour images and provide an oral fallback for black-and-white printing.
- Verify every picture against the intended word at the actual card size; avoid generic clip-art if it is ambiguous, and avoid copyrighted characters/recordings unless the teacher provided authorised assets. If no images or file tools are actually available, call it a labelled design/word-deck draft, not a finished illustrated printable file.
- Keep teacher notes and keys separate from picture-only cards. Word order and picture deck order differ for matching.

## Teach with the cards

1. Show and model the word briefly.
2. Mix and show again; pupils point, say or choose.
3. Hide the label; ask pairs to retrieve the word in the taught sentence frame.
4. Change order and recheck. Use a board sketch/object alternative if no printer.

## Deliver

Scope, confirmed wordlist and selected cards per A4 page, print arrangement and exact content of each card, teacher model and short retrieval game, actual rendered file only when tools can create it. Inspect all pages (image correctness, text size, cut lines, no clipping). For learner materials, only English.

See [3PS School Objects sample](examples/school-objects.md) and the [A4 flashcard PDF](examples/school-objects-flashcards.pdf) for a verified AI-illustrated colour example. The raster example assets are in `examples/art/`; use them only for the matching four words, not a new theme.
