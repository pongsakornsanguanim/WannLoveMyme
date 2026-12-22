---
description: Default design & formatting standard for all WannBreeze teaching handouts (Authentic Zero-Drift 38px GoodNotes Notebook Style learned from data/Wann file/).
---

# WannBreeze Teaching Handout Default Standard (GoodNotes v5 Zero-Drift Style)

Whenever creating, adapting, or updating teaching handouts for **WannBreeze**, replicate the authentic Thai GoodNotes notebook style learned from `data/Wann file/` (`ความน่าจะเป็น.pdf`, `ความน่าจะรักกก.pdf`, `เอกนาม.pdf`) using `tools/wannbreeze_notebook_engine.py` — NEVER make sheets look like generic web dashboards, CSS UI cards, or AI-generated templates!

## 1. Visual & Typographic Standard (Authentic Thai GoodNotes)
- **Multi-Pen Handwriting Font Hierarchy (`assets/fonts/`)**:
  - Body ink (`22.5px`): **`Playpen Sans Thai`** (`PlaypenSansThai-Variable.ttf`, `font-weight: 430`, `font-feature-settings: "calt" 1` so repeated Thai glyphs subtly vary like real handwriting!), warm dark ink `#41373B`.
  - Section & Cover Brush Headings (`36px` / `56px`): **`Sriracha`** (`Sriracha-Regular.ttf`).
  - Gel-Pen Margin Notes, Circled Numbers & Diagrams (`20px`): **`Itim`** (`Itim-Regular.ttf`) in soft pastel pink (`#C96A96`) and sky-blue (`#4F8FBC`).
- **Strict 38px Ruled Baseline Grid (~26 lines/A4 page, ZERO Cumulative Drift)**:
  - Clean Campus-style notebook paper (`#FFFEFC`) with subtle left vertical pink margin rule (`left: 14mm`) and casual handwritten page number in the top-right corner (**NO corporate top header bar!**).
  - Horizontal ruled lines repeat every `LH = 38px` with the gray rule drawn at `29.6px..30.9px` so `22.5px` handwriting sits **dead-on** every line.
  - Every layout block (`line()`, `indent()`, `title_slot(..., 2)`, `math_line(..., 2)`, `diag_slot(..., N)`) MUST occupy an exact integer multiple of `38px` (`38px`, `76px`, `114px`, `152px`).
  - Never use rule-based `<b>...</b>` bolding on keywords in exercises (GoodNotes pens don't have a bold button!); emphasize trap words selectively using round-cap highlighters `hl()` or wavy underlines `wavy()`.
- **Full-Bleed Spiral Notebook Cover (`prob2_p01.png` style)**:
  - Left punched binder strip + twin-wire spiral rings, trapezoid pastel divider tabs on the right edge, asymmetric watercolor stickers (`assets/stickers/bunny.png`, `ribbon.png`, `puppy.png`, `cupcake.png`) around a hand-sketched double-line label plate, and a smooth pastel bottom band (**ZERO CSS `dashed` coupon borders!**).
- **Hand-Drawn Ink & Marker Details**:
  - Round-cap GoodNotes highlighter strokes (`.mk::before` covering lower `62%` of text with rounded ends — never `border-radius: 999px` web pills).
  - Hand-drawn wobbly SVG formula boxes (`fbox()`), hand-drawn curved SVG ink arrows (`arrow_l()`, `arrow_r()`, `arrow_down_r()`, `arrow_back()`), hand-drawn pink hearts around numbers (`heart_num()`), hand-drawn double underlines (`dbl("วิธีทำ")`, `dbl("ตอบ")`), and `#` end marks.
  - Diagrams must use soft borderless marker blobs and organic hand-sketched SVG `<path>` curves aligned to `38px` multiples (never rigid CSS geometric circles or dashed boxes).

## 2. Natural Human Thai Tutor Copy (Consult `.agents/skills/humanizer/SKILL.md`)
- Write concise, natural Thai tutor notes as a real person writing by hand on an iPad:
  - **FORBIDDEN AI tells**: `"ฉบับปรับปรุงใหม่"`, `"ภาษามนุษย์"`, `"เข้าใจง่ายด้วยภาษามนุษย์"`, `"ร้องอ๋อ"`, `"ปอกกล้วย"`, `"ทริคเทพ"`, `"สมบัติเทพ"`, `"เป๊ะ"`, `"✨"`, em-dashes (`—`), middle-dot breadcrumbs (`·`), pipe separators (`|`), or Unicode `↩`/`→`/`←`.
  - Avoid mechanical repetition (don't start or end consecutive exercises/solutions with the exact same sentence pattern, and don't bold the final phrase of every question).

## 3. Branding, Clickable Hyperlinks & Raw Source Preservation
- **Watermark**: Faint centered diagonal `WannBreeze` (`rgba(155, 138, 148, 0.068)`, rotated `-24deg`, `pointer-events: none`).
- **QR Code**: WannBreeze LINE QR (`assets/wannbreeze-handout-qr.png`) at the bottom-right corner of every page.
- **Internal PDF Links**: Clickable cover tabs & TOC (no Word dotted leaders; use 2-column compact exercise links) → sections/exercises/answers; bottom-left exercise links → exact Detailed Solution + Quick Answer Key + TOC; Quick Answer Key → Detailed Solutions (with hand-drawn arrow `ย้อนดูโจทย์` back-links).
- **Raw Sources & Multi-Agent Verification**:
  - Keep all raw `.py` scripts (`tools/chapters/...`) and standalone `.html` (`handouts/raw_html/...`) supporting `WANNBREEZE_WATERMARK` and `WANNBREEZE_QR_PATH`.
  - Verify every math problem via Python `assert`, render all pages to PNGs via Swift `PDFKit`, and run multi-agent critique (`anti-ai-handout-critic` + `thai-tutor-copy-humanizer`) before finalizing.
