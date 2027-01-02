# 3PS School Objects picture-word flashcards

KS1 guide p.35. Confirmed list: book, bag, pen, chair. Four A4 picture-word cards, thin cut lines. The sample uses four visually reviewed colour raster illustrations made with the actual AI image tool, cropped from a four-cell artwork sheet, with separately typed labels and print-safe white backgrounds. Artwork files are `art/book.jpg`, `art/bag.jpg`, `art/pen.jpg`, `art/chair.jpg`. Title, labels and cut lines are PDF layout, not generated text. For low-ink printing use grayscale or a word-only version; do not silently redraw objects as SVG. Cover or fold labels for retrieval.

Model “What's this?” “It's a book.” Repeat for each taught word. Shuffle, show the picture only, ask the question again. Board-only: use real classroom objects or draw them quickly. Do not require pupils to read the printed label before listening.

## Example tool prompt
Generate four clearly separated premium child-friendly picture-book illustrations, each on white, without text: top-left a closed blue book, top-right a green school bag, bottom-left a red ballpoint pen (not pencil), bottom-right a yellow classroom chair. Large single objects, full silhouettes, distinct quadrants. Inspect each cell before cropping; place four raster images and separate English labels in A4 PDF. This is a verified sample prompt, not a guarantee that any other host will produce the same result.

## Choose a page density
Before generating a requested deck, confirm 1–9 cards per A4 page. This four-word example is the explicit 4-up choice, not a compulsory default. To reproduce it with an alternative density using the optional helper, create a JSON manifest with four entries: labels book/bag/pen/chair and image paths `art/book.jpg`, `art/bag.jpg`, `art/pen.jpg`, `art/chair.jpg`; save it beside this file. Run `python ../scripts/render_flashcards.py manifest.json output.pdf --cards-per-page 2` for two A4 cards per page. For 9-up with only these four words, render one page with four cards, not five invented words.
