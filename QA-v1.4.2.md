# v1.4.2 — assessment guidance only
2 January 2027. Owner approved the separate patch release and correction note on 2 January 2027. The original v1.4.1 archive and tag remain unchanged.

The [2026 paper and marking scan](https://examsdz.dziriapps.com/api/pdfs/ddec3a11-f3b2-4301-a298-d641e95e9db0) was visually checked: 90 minutes, 20 points, two numbered parts (I: reading 7 + language 7; II: integration 6). The printed integration task does not state a mandatory word count. The correction criteria are relevance 2, coherence 1.5, language 1.5, excellence 1. This is a historical pattern only; the 2027 format is not authenticated.

Corrected the exam-maker workflow, public README and regenerated all three primary TXT starters. Removed unsupported mandatory writing length and penalty cap; 1AM–3AM must use current level-specific assessment instructions rather than default to a 4AM BEM structure. Existing primary data, all 12 skill workflows other than exam-maker, original pilot scenarios and dashboard remain unchanged. The private v2.0 curriculum is not part of this patch.

## QA
- Existing curriculum 36, foundation 85, phase 2 108, phase 3 111, phase 4 37, dashboard DOM double 15 = 392.
- New BEM patch static checks: 24. Total 416 deterministic assertions.
- All baseline checks pass, including the 5,317 enumerated aggregate cases and 27 classification patterns (not added into totals).
- New checks: all three starter files reproducible; correct historical format, point arithmetic, source reference and grade boundaries; no stale BEM fallback or quota.
- Manual prompts for later independent use: historical 4AM 2026 practice (90 minutes / 20 points / 7+7+6, no mandatory word quota); 2AM term exam without verified current specification (ask or conditional practice); 4PS term exam (primary gate, not BEM). These are proposed behavioral trials, not completed native or classroom tests.

## Release plan
Keep the original v1.4.1 ZIP, tag, checksum and counts unchanged. The approved release plan publishes a separately tagged v1.4.2 asset and add a short visible erratum to the v1.4.1 release notes; no Facebook post or message to other people. Erratum: “Historical BEM practice correction: the 2026 English paper was 90 minutes in two numbered parts (Reading 7 + Language 7, Integration 6). The 2027 format must be verified. For 1AM–3AM, follow current level-specific assessment instructions rather than reusing BEM. The corrected package is v1.4.2.” 
