---
name: wannbreeze-handout-maker
description: >-
  Creates authentic WannBreeze GoodNotes-style math teaching handouts (PDF) in Pastel Pink & Sky-Blue
  with 22.5px Playpen Sans Thai handwriting locked onto a 38px ruled notebook grid, watercolor kawaii stickers,
  humanized Thai tutor explanations, Python-verified problems, faint WannBreeze watermark, bottom-right LINE QR,
  and full clickable TOC/Answer Key/Detailed Solution internal hyperlinks.
---

# WannBreeze GoodNotes Handout Maker Workflow (v5)

When creating or updating any WannBreeze math teaching handout (ม.ต้น or ม.ปลาย):

1. **Read Required Companion Skills & Rules First**:
   - Follow `.agents/rules/wannbreeze-handout-default.md`.
   - Apply `.agents/skills/humanizer/SKILL.md` for natural, un-templated Thai tutor phrasing.
   - Apply `.agents/skills/frontend-design/SKILL.md` and `.agents/skills/canvas-design/SKILL.md` to eliminate all web/CSS/AI layout tells.
   - Reference authentic human GoodNotes sheets in `data/Wann file/` and the gold-standard showcase script `tools/chapters/sample_prob_notebook.py`.

2. **Author Original, Python-Verified Math & Natural Tutor Copy**:
   - Verify 100% of examples and exercises with Python `assert` (`fractions.Fraction`, `itertools`, symbolic/brute-force checks) at the top of the chapter `.py` script.
   - Vary exercise openings, endings, and solution closers naturally. Highlight or wavy-underline only genuine trap words (`hl()`, `wavy()`) — NEVER put `<b>...</b>` bold black text on every question.
   - Never include forbidden phrases (`"ฉบับปรับปรุงใหม่"`, `"ภาษามนุษย์"`, `"ร้องอ๋อ"`, `"ปอกกล้วย"`, `"ทริคเทพ"`, `"เป๊ะ"`, `"✨"`, `·`, `|`, `—`, or Unicode arrows).

3. **Build with the Zero-Drift 38px GoodNotes Engine (`tools/wannbreeze_notebook_engine.py`)**:
   - Import `build_notebook_pdf, sticker_img, hl, wavy, note, arrow_l, arrow_r, arrow_down_r, heart_num, frac, fbox, dbl, heart, cnum, line, indent, title_slot, math_line, diag_slot, gap` from `tools/wannbreeze_notebook_engine.py`.
   - Use `line()` / `indent()` for single-line `38px` rows, `title_slot(..., 2)` for `76px` brush headings, `math_line(..., 2)` for any row with `frac()` or `fbox()`, and `diag_slot(..., N)` for hand-sketched SVG diagrams sized to exact `N * 38px` heights.
   - Ensure raw `.py` and `raw_html/*.html` are saved and `VERIFIED|<pages>|<links>` succeeds.

4. **Rasterize & Run Multi-Agent Anti-AI QA**:
   - Rasterize every PDF page to PNG via macOS Swift `PDFKit`.
   - Inspect rendered pages and run `anti-ai-handout-critic` (visual baseline & GoodNotes authenticity check) + `thai-tutor-copy-humanizer` (Thai copy check) to confirm zero floating lines, zero fraction misalignment, zero overflow, and zero AI tells.
