#!/usr/bin/env python3
"""
WannBreeze Authentic GoodNotes Notebook Engine (v5 — Zero-Drift 38px Grid Edition)
----------------------------------------------------------------------------------
Upgrades from multi-agent visual & typographic forensics critique:
  1. Authentic GoodNotes ruling density: LH = 38px (~26 lines per A4 page) with 22.5px
     'Playpen Sans Thai' (`calt` contextual glyph alternates) + 36px 'Sriracha' brush titles
     + 20px 'Itim' gel-pen annotations so handwriting fills ~48% of the ruled channel.
  2. 100% ZERO cumulative baseline drift:
     - Every block (.nb-line, .nb-indent, .nb-math, .title-slot, .diag-slot, .qk-row, .sol-head-line)
       has an explicit fixed height equal to an exact integer multiple of LH (38px, 76px, 114px, 152px).
     - Inline widgets (.hand-cnum, .heart-wrap, .ink-arrow, .hand-dbl, .mk) never stretch line-box height,
       so wrapped multi-line questions (.nb-wrap) also lock every line onto the 38px ruled grid.
     - `.title-slot` places title & side-note baselines directly on Line 2 (67.6px) so Line 1 stays cleanly above.
     - `.nb-math` places equation text on Line 1 (29.8px) while fractions span Line 1 -> Line 2 cleanly.
  3. Round-capped GoodNotes highlighter strokes (`.mk::before`) instead of sharp-cut CSS gradients.
  4. Full-bleed GoodNotes spiral notebook cover (like `prob2_p01.png`): no 4-sided desk frame,
     zero CSS `dashed` coupon borders, trapezoid index tabs, asymmetric sticker placement around a
     hand-drawn cover label plate.
  5. Handwritten TOC (no Word dotted leaders, 2-column compact exercise links) & natural pen footer nav
     (no `·`, `|`, or Unicode `↩` — uses hand-drawn SVG return arrows).
"""
import base64
import os
import subprocess

CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
ROOT_DIR = "/Users/pongsakron/Documents/WannBreeze"
DEFAULT_QR_PATH = os.path.join(ROOT_DIR, "assets", "wannbreeze-handout-qr.png")
FONTS_DIR = os.path.join(ROOT_DIR, "assets", "fonts")
STICKERS_DIR = os.path.join(ROOT_DIR, "assets", "stickers")

LH = 38  # Exact 38px ruled line spacing (~26 lines per A4 page, matching real GoodNotes sheets)


def _data_uri(path, mime="image/png"):
    with open(path, "rb") as f:
        return f"data:{mime};base64," + base64.b64encode(f.read()).decode("ascii")


_STICKER_CACHE = {}


def sticker_img(name, height_px=72, rotate_deg=0, extra_style=""):
    """Embed one of our real watercolor transparent PNG stickers (bunny, puppy, ribbon, cupcake)."""
    if name not in _STICKER_CACHE:
        p = os.path.join(STICKERS_DIR, f"{name}.png")
        _STICKER_CACHE[name] = _data_uri(p, "image/png")
    uri = _STICKER_CACHE[name]
    rot = f"transform: rotate({rotate_deg}deg);" if rotate_deg else ""
    return (
        f'<img src="{uri}" alt="" class="real-sticker" '
        f'style="height:{height_px}px; width:auto; {rot} {extra_style}" />'
    )


# ------------------------------------------------------------------------------
# Hand-Crafted GoodNotes Pen & Marker Helpers
# ------------------------------------------------------------------------------
def hl(text, color="pink"):
    """Round-cap GoodNotes highlighter stroke covering lower ~62% of text."""
    return f'<span class="mk mk-{color}">{text}</span>'


def wavy(text, color="pink"):
    return f'<span class="wavy wavy-{color}">{text}</span>'


def note(text, color="pink"):
    """Side annotation written in 20px Itim colored gel-pen."""
    return f'<span class="gpen gpen-{color}">{text}</span>'


def arrow_l(color="pink"):
    """Hand-drawn curved SVG left-pointing arrow."""
    stroke = "#D16B97" if color == "pink" else "#4E8FBD"
    return (
        f'<svg viewBox="0 0 34 18" width="27" height="15" class="ink-arrow" xmlns="http://www.w3.org/2000/svg">'
        f'<path d="M32,11 Q18,14 4,9 M11,4 L3.5,9 L10,15" fill="none" stroke="{stroke}" '
        f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    )


def arrow_r(color="blue"):
    """Hand-drawn curved SVG right-pointing arrow."""
    stroke = "#D16B97" if color == "pink" else ("#6A5A5E" if color == "ink" else "#4E8FBD")
    return (
        f'<svg viewBox="0 0 34 18" width="27" height="15" class="ink-arrow" xmlns="http://www.w3.org/2000/svg">'
        f'<path d="M2,10 Q16,13 30,9 M23,4 L30.5,9 L24,15" fill="none" stroke="{stroke}" '
        f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    )


def arrow_down_r(color="pink"):
    """Hand-drawn curved hook arrow under equations (replaces Unicode ↳)."""
    stroke = "#D16B97" if color == "pink" else "#4E8FBD"
    return (
        f'<svg viewBox="0 0 26 22" width="21" height="17" class="ink-arrow" xmlns="http://www.w3.org/2000/svg">'
        f'<path d="M5,2 C5,13 7,15 22,15 M16,10 L22.5,15 L16,20" fill="none" stroke="{stroke}" '
        f'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    )


def arrow_back(color="blue"):
    """Hand-drawn curved return loop arrow (replaces computer Unicode ↩)."""
    stroke = "#C86492" if color == "pink" else "#4988B8"
    return (
        f'<svg viewBox="0 0 26 18" width="20" height="14" class="ink-arrow" xmlns="http://www.w3.org/2000/svg">'
        f'<path d="M19,4 C24,4 24,13 17,13 L5,13 M10,8.5 L4.5,13 L10,17" fill="none" stroke="{stroke}" '
        f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    )


def heart_num(text):
    """Hand-sketched pink heart outline around a digit (like ♡2, ♡4, ♡6 in prob1_p03)."""
    return (
        f'<span class="heart-wrap">'
        f'<svg viewBox="0 0 36 34" class="heart-ring" xmlns="http://www.w3.org/2000/svg">'
        f'<path d="M18,30 C18,30 4,21 4,11.5 C4,6.5 8.5,4 12.8,6 C15.5,7.3 17,9.5 18,11 C19,9.5 20.5,7.3 23.2,6 C27.5,4 32,6.5 32,11.5 C32,21 18,30 18,30 Z" '
        f'fill="rgba(250,214,233,0.45)" stroke="#DF7BA7" stroke-width="1.8" stroke-linejoin="round"/>'
        f'</svg><span class="hw-txt">{text}</span></span>'
    )


def frac(n, d):
    return f'<span class="frac"><span class="num">{n}</span><span class="den">{d}</span></span>'


def fbox(inner, color="pink"):
    """Hand-drawn slightly imperfect ink rectangle using inline SVG border overlay."""
    stroke = "#E598BE" if color == "pink" else "#89C2E8"
    bg = "rgba(255, 246, 251, 0.58)" if color == "pink" else "rgba(242, 250, 255, 0.58)"
    return (
        f'<span class="hand-box" style="background:{bg};">'
        f'<svg viewBox="0 0 200 70" preserveAspectRatio="none" class="hb-svg" xmlns="http://www.w3.org/2000/svg">'
        f'<path d="M4,6 Q100,2 196,5 Q199,35 195,65 Q98,68 5,64 Q2,34 6,4" '
        f'fill="none" stroke="{stroke}" stroke-width="2.3" stroke-linecap="round" vector-effect="non-scaling-stroke"/>'
        f'</svg>'
        f'<span class="hb-inner">{inner}</span></span>'
    )


def dbl(text):
    """Hand-drawn reddish-rose double ink underline under วิธีทำ / ตอบ."""
    return (
        f'<span class="hand-dbl">{text}'
        f'<svg viewBox="0 0 80 10" preserveAspectRatio="none" class="hdbl-svg" xmlns="http://www.w3.org/2000/svg">'
        f'<path d="M1,3 Q40,1.5 79,3.5 M2,7.8 Q42,6.5 78,8.2" fill="none" stroke="#C85A6E" '
        f'stroke-width="1.9" stroke-linecap="round"/></svg></span>'
    )


def heart(color="pink"):
    cls = "h-pink" if color == "pink" else "h-blue"
    return (
        f'<svg viewBox="0 0 20 18" width="15" height="14" class="hand-heart {cls}" xmlns="http://www.w3.org/2000/svg">'
        f'<path d="M10,16 C10,16 2,10.8 2,5.8 C2,3.1 4.4,1.8 6.8,3 C8.3,3.8 9.3,5.2 10,6.3 C10.7,5.2 11.7,3.8 13.2,3 C15.6,1.8 18,3.1 18,5.8 C18,10.8 10,16 10,16 Z" '
        f'fill="currentColor"/></svg>'
    )


def cnum(n, color="pink"):
    """Hand-sketched imperfect circle around a number (like ① ② ③ drawn with gel pen)."""
    stroke = "#D4749E" if color == "pink" else "#5596C4"
    fill = "rgba(252, 222, 238, 0.65)" if color == "pink" else "rgba(214, 240, 253, 0.65)"
    txt_col = "#8D3B61" if color == "pink" else "#2A628A"
    return (
        f'<span class="hand-cnum" style="color:{txt_col};">'
        f'<svg viewBox="0 0 34 34" class="hc-svg" xmlns="http://www.w3.org/2000/svg">'
        f'<path d="M17,3 C26,2.5 31.5,9 31,17.5 C30.5,26 24.5,31.2 16.2,31 C8,30.8 2.8,24.8 3.2,16.5 C3.6,8.5 9.8,3.2 18.5,3.8" '
        f'fill="{fill}" stroke="{stroke}" stroke-width="1.9" stroke-linecap="round"/>'
        f'</svg><span class="hc-txt">{n}</span></span>'
    )


# ------------------------------------------------------------------------------
# Strict 38px Baseline-Locked Row Builders (ZERO Drift Guaranteed)
# ------------------------------------------------------------------------------
def line(inner_html):
    """Exact 1-line row (38px) whose baseline sits dead-on the ruled line."""
    return f'<div class="nb-line">{inner_html}</div>'


def indent(inner_html):
    """Exact 1-line indented row (38px)."""
    return f'<div class="nb-indent">{inner_html}</div>'


def title_slot(inner_html, lines=2):
    """Header row (default 76px = 2*LH) whose text baseline sits dead-on Line 2 (67.6px)."""
    return f'<div class="title-slot" style="height:{lines * LH}px;">{inner_html}</div>'


def math_line(inner_html, lines=2, indented=False):
    """
    Fixed-height 2-line math row (76px = 2*LH) for equations containing `frac()` or `fbox()`.
    Main text sits dead-on Line 1 (29.8px), numerator rests on Line 1, fraction bar aligns
    with Line 1, denominator sits cleanly in the channel above Line 2 — ZERO drift!
    """
    pad = "padding-left:26px;" if indented else ""
    return f'<div class="nb-math" style="height:{lines * LH}px; {pad}">{inner_html}</div>'


def diag_slot(inner_html, lines=2, extra_style=""):
    """Fixed-height diagram row (exact integer multiple of LH = 38px)."""
    return f'<div class="diag-slot" style="height:{lines * LH}px; {extra_style}">{inner_html}</div>'


def slot(inner_html, lines=2, extra_style=""):
    """Legacy alias kept for compatibility; locks height to exact `lines * LH`."""
    return f'<div class="diag-slot" style="height:{lines * LH}px; {extra_style}">{inner_html}</div>'


def gap(lines=1):
    return f'<div class="nb-gap" style="height:{lines * LH}px;"></div>'


def _build_font_css():
    blocks = []
    playpen = os.path.join(FONTS_DIR, "PlaypenSansThai-Variable.ttf")
    if os.path.exists(playpen):
        blocks.append(f"""
        @font-face {{
          font-family: 'Playpen Sans Thai';
          src: url('file://{playpen}') format('truetype');
          font-weight: 100 800;
          font-style: normal;
        }}
        """)
    itim = os.path.join(FONTS_DIR, "Itim-Regular.ttf")
    if os.path.exists(itim):
        blocks.append(f"""
        @font-face {{
          font-family: 'Itim';
          src: url('file://{itim}') format('truetype');
          font-weight: 400;
          font-style: normal;
        }}
        """)
    sriracha = os.path.join(FONTS_DIR, "Sriracha-Regular.ttf")
    if os.path.exists(sriracha):
        blocks.append(f"""
        @font-face {{
          font-family: 'Sriracha';
          src: url('file://{sriracha}') format('truetype');
          font-weight: 400;
          font-style: normal;
        }}
        """)
    for fname, w in [("Mali-Regular.ttf", 400), ("Mali-SemiBold.ttf", 600), ("Mali-Bold.ttf", 700)]:
        fp = os.path.join(FONTS_DIR, fname)
        if os.path.exists(fp):
            blocks.append(f"""
            @font-face {{
              font-family: 'Mali';
              src: url('file://{fp}') format('truetype');
              font-weight: {w};
            }}
            """)
    return "\n".join(blocks)


def _spiral_rings_svg():
    """Realistic GoodNotes binder strip + punched paper holes + pastel twin-wire rings (like prob2_p01.png)."""
    rings = []
    for i in range(29):
        y = 18 + i * 38
        rings.append(f"""
        <circle cx="34" cy="{y+5}" r="5.5" fill="#D5C6D0"/>
        <rect x="4" y="{y}" width="32" height="10" rx="4.5" fill="#EFE4EC" stroke="#CBB7C4" stroke-width="1.2"/>
        <rect x="6" y="{y+2}" width="26" height="3" rx="1.5" fill="#FFFFFF" opacity="0.65"/>
        """)
    return f'<svg viewBox="0 0 46 1122" class="cover-spiral" xmlns="http://www.w3.org/2000/svg">{"".join(rings)}</svg>'


def _render_notebook_page(page_id, page_num, body_html, left_links_html, qr_uri, watermark_text="WannBreeze", paper="lined"):
    wm_html = f'<div class="watermark">{watermark_text}</div>' if watermark_text else ""
    paper_cls = "paper-grid" if paper == "grid" else "paper-lined"
    return f"""
    <section class="page notebook-page" id="{page_id}">
      <div class="margin-vline"></div>
      <div class="corner-pg">{page_num}</div>
      {wm_html}
      <main class="nb-body {paper_cls}">
        {body_html}
      </main>
      <footer class="nb-footer">
        <div class="nb-f-left">{left_links_html}</div>
        <div class="nb-f-right">
          <div class="qr-stamp">
            <img src="{qr_uri}" alt="LINE QR" class="qr-img" />
          </div>
        </div>
      </footer>
    </section>
    """


def _chunk_list(items, per_page):
    return [items[i:i + per_page] for i in range(0, len(items), per_page)]


def build_notebook_pdf(spec, output_pdf_path, qr_path=None, watermark_text=None):
    if qr_path is None:
        qr_path = os.environ.get("WANNBREEZE_QR_PATH", DEFAULT_QR_PATH)
    if watermark_text is None:
        watermark_text = os.environ.get("WANNBREEZE_WATERMARK", "WannBreeze")

    qr_uri = _data_uri(qr_path, "image/png")
    font_css = _build_font_css()

    theory_pages = spec.get("theory_pages", [])
    questions = spec.get("questions", [])
    ex_chunks = _chunk_list(questions, spec.get("ex_per_page", 2))
    sol_chunks = _chunk_list(questions, spec.get("sol_per_page", 2))

    t_start = 3
    ex_start = t_start + len(theory_pages)
    quick_key_pg = ex_start + len(ex_chunks)
    sol_start = quick_key_pg + 1
    expected_pages = sol_start + len(sol_chunks) - 1

    ex_page_map = {}
    for idx, ch in enumerate(ex_chunks):
        for q in ch:
            ex_page_map[q["num"]] = f"ex-pg-{idx+1}"

    pages = []

    # --------------------------------------------------------------------------
    # PAGE 1: FULL-BLEED GOODNOTES SPIRAL NOTEBOOK COVER (Like prob2_p01.png!)
    # --------------------------------------------------------------------------
    cover_tabs = "".join(
        f'<a href="#{t["target"]}" class="cover-tab tab-{i+1}">{t["label"]}</a>'
        for i, t in enumerate([
            {"label": "สารบัญ", "target": "toc"},
            {"label": "เนื้อหา", "target": "t-pg-1"},
            {"label": "แบบฝึก", "target": "ex-pg-1"},
            {"label": "เฉลย", "target": "quick-key"},
        ])
    )
    sub_text = spec.get("subtitle", "สรุปเนื้อหา + โจทย์ฝึกมือพร้อมเฉลยละเอียด")
    cover_html = f"""
    <section class="page cover-page" id="cover">
      <div class="cover-binder-edge">
        <div class="binder-hole bh-top"></div>
        <div class="binder-hole bh-bot"></div>
      </div>
      <div class="cover-notebook">
        {_spiral_rings_svg()}
        <div class="cover-tabs">{cover_tabs}</div>

        <div class="cover-inner">
          <div class="cover-top-row">
            <span class="cover-hand-sign">WannBreeze {heart('pink')}</span>
          </div>

          <div class="cover-label-wrap">
            <div class="cover-bunny-float">{sticker_img('bunny', height_px=152, rotate_deg=-5)}</div>
            <div class="cover-ribbon-float">{sticker_img('ribbon', height_px=82, rotate_deg=9)}</div>
            <div class="cover-label-plate">
              <svg viewBox="0 0 520 220" preserveAspectRatio="none" class="cover-plate-svg" xmlns="http://www.w3.org/2000/svg">
                <path d="M10,12 Q260,5 510,11 Q515,110 509,208 Q258,214 11,207 Q5,110 10,12" fill="#FFFEFD" stroke="#E7BFD5" stroke-width="2.6" stroke-linecap="round"/>
                <path d="M18,20 Q260,14 502,19 Q506,110 501,200 Q258,205 19,199 Q14,110 18,20" fill="none" stroke="#F4DCE9" stroke-width="1.5" stroke-linecap="round"/>
              </svg>
              <div class="cover-plate-content">
                <h1 class="cover-title"><span class="mk mk-pink">{spec['title']}</span></h1>
                <div class="cover-sub-hand">{sub_text} {heart('pink')}</div>
              </div>
            </div>
          </div>

          <div class="cover-bottom-band">
            <div class="cover-toc-jump">
              {sticker_img('puppy', height_px=112, rotate_deg=-3, extra_style='margin-right:8px; margin-bottom:-8px;')}
              <a href="#toc" class="hand-jump-link">เปิดดูสารบัญ {arrow_r('pink')}</a>
            </div>
            <div class="cover-qr-wrap">
              <img src="{qr_uri}" alt="LINE QR" class="cover-qr-img"/>
              <div class="cover-qr-cap">LINE : WannBreeze</div>
            </div>
          </div>
        </div>
      </div>
    </section>
    """
    pages.append(cover_html)

    # --------------------------------------------------------------------------
    # PAGE 2: HANDWRITTEN NOTEBOOK INDEX (สารบัญ — NO Word dots, 2-col exercises!)
    # --------------------------------------------------------------------------
    toc_theory_rows = "".join(
        line(
            f'<a href="#t-pg-{idx+1}" class="toc-hand-row">'
            f'<span>{cnum(idx+1, "pink" if idx%2==0 else "blue")} {tp["toc_title"]}</span>'
            f'<span class="toc-pg">{arrow_r("pink" if idx%2==0 else "blue")} หน้า {t_start + idx}</span></a>'
        )
        for idx, tp in enumerate(theory_pages)
    )

    # Group exercise chunks into 2-column rows so there is no repetitive 6-line loop!
    toc_ex_pairs = _chunk_list(list(enumerate(ex_chunks)), 2)
    toc_ex_rows = []
    for pair in toc_ex_pairs:
        cells = []
        for idx, ch in pair:
            q_label = f'ข้อ {ch[0]["num"]}–{ch[-1]["num"]}' if len(ch) > 1 else f'ข้อ {ch[0]["num"]}'
            col = "pink" if idx % 2 == 0 else "blue"
            cells.append(
                f'<a href="#ex-pg-{idx+1}" class="toc-ex-cell">'
                f'{heart(col)} {q_label} &nbsp;{note(f"(หน้า {ex_start + idx})", col)}</a>'
            )
        if len(cells) == 1:
            cells.append('<span class="toc-ex-cell"></span>')
        toc_ex_rows.append(f'<div class="nb-line toc-ex-grid">{"".join(cells)}</div>')

    toc_body = (
        title_slot(
            f'<div class="title-flex">{sticker_img("bunny", 78, -4, "margin-bottom:-8px;")}'
            f'<span class="brush-title"><span class="mk mk-pink">สารบัญ</span></span>'
            f'{note("(จิ้มหัวข้อไปหน้านั้นได้เลย)", "blue")}</div>',
            2
        )
        + gap(1)
        + line(f'{hl("สรุปเนื้อหา + ตัวอย่าง", "blue")}')
        + toc_theory_rows
        + gap(1)
        + line(f'{hl(f"แบบฝึกหัด ({len(questions)} ข้อ)", "pink")}')
        + "".join(toc_ex_rows)
        + gap(1)
        + line(f'{hl("เฉลย", "yellow")}')
        + line(
            f'<a href="#quick-key" class="toc-hand-row">'
            f'<span>{heart("pink")} เฉลยเฉพาะคำตอบ</span>'
            f'<span class="toc-pg">{arrow_r("pink")} หน้า {quick_key_pg}</span></a>'
        )
        + line(
            f'<a href="#sol-pg-1" class="toc-hand-row">'
            f'<span>{heart("blue")} เฉลยวิธีทำละเอียด</span>'
            f'<span class="toc-pg">{arrow_r("blue")} หน้า {sol_start}</span></a>'
        )
    )
    pages.append(_render_notebook_page(
        "toc", 2, toc_body,
        f'<a href="#cover" class="pen-nav pn-blue">{arrow_back("blue")} กลับหน้าปก</a>'
        f'<a href="#t-pg-1" class="pen-nav pn-pink">เริ่มเนื้อหา {arrow_r("pink")}</a>',
        qr_uri, watermark_text=watermark_text
    ))

    # --------------------------------------------------------------------------
    # THEORY PAGES
    # --------------------------------------------------------------------------
    for idx, tp in enumerate(theory_pages):
        pg_no = t_start + idx
        nav_parts = ['<a href="#toc" class="pen-nav pn-yellow">สารบัญ</a>']
        if idx > 0:
            nav_parts.append(f'<a href="#t-pg-{idx}" class="pen-nav pn-blue">หน้าก่อน</a>')
        if idx + 1 < len(theory_pages):
            nav_parts.append(f'<a href="#t-pg-{idx+2}" class="pen-nav pn-pink">หน้าถัดไป</a>')
        else:
            nav_parts.append('<a href="#ex-pg-1" class="pen-nav pn-pink">ไปทำแบบฝึกหัด</a>')
        pages.append(_render_notebook_page(
            f"t-pg-{idx+1}", pg_no, tp["html"],
            "".join(nav_parts),
            qr_uri, watermark_text=watermark_text, paper=tp.get("paper", "lined")
        ))

    # --------------------------------------------------------------------------
    # EXERCISE PAGES (2 questions per page, 22.5px handwriting locked on 38px lines!)
    # --------------------------------------------------------------------------
    for idx, ch in enumerate(ex_chunks):
        pg_no = ex_start + idx
        parts_html = []
        if idx == 0:
            parts_html.append(title_slot(
                f'<div class="title-flex">{sticker_img("puppy", 78, -3, "margin-bottom:-8px;")}'
                f'<span class="brush-title"><span class="mk mk-blue">แบบฝึกหัด</span></span>'
                f'{note(f"({len(questions)} ข้อ ลองทำเองก่อนดูเฉลยน้า)", "pink")}</div>',
                2
            ))
            parts_html.append(gap(1))
        for qi, q in enumerate(ch):
            blank_lines = 8 if (idx == 0 and len(ch) == 2) else 10
            parts_html.append(
                f'<div class="nb-wrap" id="q-{q["num"]}">'
                f'{cnum(q["num"], "pink" if q["num"]%2==1 else "blue")} {q["body"]}'
                f'</div>'
                + (gap(blank_lines) if qi < len(ch) - 1 else "")
            )
        sol_links = "".join(
            f'<a href="#sol-{q["num"]}" class="pen-nav pn-pink">เฉลยข้อ {q["num"]}</a>'
            for q in ch
        )
        left = (
            f'<span class="pn-label">ดูเฉลย:</span>{sol_links}'
            '<a href="#quick-key" class="pen-nav pn-yellow">รวมคำตอบ</a>'
            '<a href="#toc" class="pen-nav pn-blue">สารบัญ</a>'
        )
        pages.append(_render_notebook_page(
            f"ex-pg-{idx+1}", pg_no, "".join(parts_html), left, qr_uri, watermark_text=watermark_text
        ))

    # --------------------------------------------------------------------------
    # QUICK ANSWER KEY PAGE (Locked on Line 1 of each 76px row — ZERO line slicing!)
    # --------------------------------------------------------------------------
    qk_rows = []
    half = (len(questions) + 1) // 2
    for r in range(half):
        q1 = questions[r]
        left_cell = f'<a href="#sol-{q1["num"]}" class="qk-cell">{cnum(q1["num"], "pink")} <span class="qk-val">{q1["short_ans"]}</span></a>'
        if r + half < len(questions):
            q2 = questions[r + half]
            right_cell = f'<a href="#sol-{q2["num"]}" class="qk-cell">{cnum(q2["num"], "blue")} <span class="qk-val">{q2["short_ans"]}</span></a>'
        else:
            right_cell = '<span class="qk-cell"></span>'
        qk_rows.append(f'<div class="qk-row">{left_cell}{right_cell}</div>')

    quick_body = (
        title_slot(
            f'<div class="title-flex">{sticker_img("cupcake", 72, -4, "margin-bottom:-8px;")}'
            f'<span class="brush-title"><span class="mk mk-yellow">เฉลยเฉพาะคำตอบ</span></span>'
            f'{note("(จิ้มข้อเพื่อดูวิธีทำได้เลย)", "pink")}</div>',
            2
        )
        + gap(2)
        + "".join(qk_rows)
    )
    pages.append(_render_notebook_page(
        "quick-key", quick_key_pg, quick_body,
        f'<a href="#toc" class="pen-nav pn-blue">สารบัญ</a>'
        f'<a href="#sol-pg-1" class="pen-nav pn-pink">เปิดดูวิธีทำละเอียด {arrow_r("pink")}</a>',
        qr_uri, watermark_text=watermark_text
    ))

    # --------------------------------------------------------------------------
    # DETAILED SOLUTIONS PAGES (Zero drift between Question 1 and Question 2!)
    # --------------------------------------------------------------------------
    for idx, ch in enumerate(sol_chunks):
        pg_no = sol_start + idx
        qs, qe = ch[0]["num"], ch[-1]["num"]
        blocks = []
        if idx == 0:
            blocks.append(title_slot(
                f'<div class="title-flex">{sticker_img("ribbon", 68, -3, "margin-bottom:-6px;")}'
                f'<span class="brush-title"><span class="mk mk-pink">เฉลยวิธีทำละเอียด</span></span></div>',
                2
            ))
            blocks.append(gap(1))
        for bi, q in enumerate(ch):
            qnum = q["num"]
            qcol = "pink" if qnum % 2 == 1 else "blue"
            back = ex_page_map[qnum]
            blocks.append(
                f'<div class="sol-head-line" id="sol-{qnum}">'
                f'<span>{hl(f"ข้อ {qnum}", qcol)}</span>'
                f'<a href="#{back}" class="sol-back-pen">{arrow_back("blue")} ย้อนดูโจทย์</a>'
                f'</div>'
                + q["sol_html"]
                + (gap(2) if bi < len(ch) - 1 else "")
            )
        first_back = ex_page_map[ch[0]["num"]]
        left = (
            f'<a href="#{first_back}" class="pen-nav pn-pink">{arrow_back("pink")} ย้อนดูโจทย์ข้อ {qs}–{qe}</a>'
            '<a href="#quick-key" class="pen-nav pn-yellow">รวมคำตอบ</a>'
            '<a href="#toc" class="pen-nav pn-blue">สารบัญ</a>'
        )
        pages.append(_render_notebook_page(
            f"sol-pg-{idx+1}", pg_no, "".join(blocks), left, qr_uri, watermark_text=watermark_text
        ))

    # --------------------------------------------------------------------------
    # CSS (Playpen Sans Thai `calt` + Strict 38px Grid + Round-Cap Highlighters)
    # --------------------------------------------------------------------------
    css = f"""
    {font_css}
    @page {{ size: A4 portrait; margin: 0; }}
    * {{ box-sizing: border-box; }}
    html, body {{
      margin: 0; padding: 0;
      font-family: 'Playpen Sans Thai', 'Itim', 'Mali', sans-serif;
      font-weight: 430;
      font-feature-settings: "calt" 1, "kern" 1;
      color: #41373B;
      background: #E7E1E6;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
      font-size: 22.5px;
      line-height: {LH}px;
    }}
    b, strong {{ font-weight: 600; color: #392E32; }}
    a {{ text-decoration: none; color: inherit; }}

    .page {{
      width: 210mm; height: 297mm;
      position: relative; overflow: hidden;
      page-break-after: always; break-after: page;
    }}
    .page:last-child {{ page-break-after: auto; break-after: auto; }}

    /* ================= REAL CAMPUS / GOODNOTES 26-LINE PAPER ================= */
    .notebook-page {{
      background-color: #FFFEFC;
      display: flex; flex-direction: column;
      padding: 12mm 13mm 19mm 18.5mm;
    }}
    .margin-vline {{
      position: absolute; top: 0; bottom: 0; left: 14mm;
      width: 1.2px; background: rgba(236, 178, 204, 0.44);
      pointer-events: none; z-index: 1;
    }}
    .corner-pg {{
      position: absolute; top: 5.5mm; right: 11mm;
      font-family: 'Itim', 'Playpen Sans Thai', sans-serif;
      font-size: 18px; color: #C586A5;
      pointer-events: none; z-index: 4;
    }}

    /* Exact 38px ruled lines; baseline of 22.5px Playpen Sans Thai sits right on 29.6px! */
    .paper-lined {{
      background-image: repeating-linear-gradient(
        to bottom,
        transparent 0px,
        transparent 29.6px,
        #E6DFE9 29.6px,
        #E6DFE9 30.9px,
        transparent 30.9px,
        transparent {LH}px
      );
      background-position: 0 0;
    }}
    .paper-grid {{
      background-image:
        linear-gradient(to right, #EFEBF1 1px, transparent 1px),
        linear-gradient(to bottom, #EFEBF1 1px, transparent 1px);
      background-size: 19px 19px;
    }}

    /* Faint Centered Watermark */
    .watermark {{
      position: absolute; top: 50%; left: 50%;
      transform: translate(-50%, -50%) rotate(-24deg);
      font-family: 'Playpen Sans Thai', sans-serif;
      font-size: 76px; font-weight: 600; letter-spacing: 3px;
      color: rgba(155, 138, 148, 0.068);
      pointer-events: none; user-select: none; z-index: 10; white-space: nowrap;
    }}

    .nb-body {{
      position: relative; z-index: 2;
      flex: 1;
      font-size: 22.5px;
      line-height: {LH}px;
    }}

    /* Handwritten Footer + Bottom-Right QR */
    .nb-footer {{
      position: absolute; left: 18.5mm; right: 12mm; bottom: 4.5mm; height: 14.5mm;
      z-index: 3; display: flex; justify-content: space-between; align-items: flex-end;
      line-height: 1.25;
    }}
    .nb-f-left {{
      display: flex; align-items: center; flex-wrap: wrap; gap: 8px;
      font-family: 'Itim', 'Playpen Sans Thai', sans-serif;
      font-size: 16.5px; max-width: 146mm; padding-bottom: 2px;
    }}
    .pn-label {{ color: #9A8490; margin-right: 2px; }}
    .pen-nav {{
      position: relative; display: inline-flex; align-items: center; gap: 3px;
      padding: 1px 8px; z-index: 0;
    }}
    .pen-nav::before {{
      content: ""; position: absolute; left: 0; right: 0; bottom: 1px; height: 68%;
      border-radius: 7px 9px 8px 7px; z-index: -1;
    }}
    .pn-pink {{ color: #8D3B61; }}
    .pn-pink::before {{ background: rgba(250, 212, 232, 0.78); }}
    .pn-blue {{ color: #2B628A; }}
    .pn-blue::before {{ background: rgba(208, 238, 253, 0.80); }}
    .pn-yellow {{ color: #785818; }}
    .pn-yellow::before {{ background: rgba(254, 241, 176, 0.84); }}

    .qr-stamp {{
      background: rgba(255,255,255,0.94);
      padding: 2px; border-radius: 5px;
    }}
    .qr-img {{ width: 13.5mm; height: 13.5mm; display: block; }}

    /* ================= ROUND-CAP GOODNOTES HIGHLIGHTERS ================= */
    .mk {{
      position: relative;
      display: inline-block;
      line-height: 1.08;
      padding: 0 6px;
      margin: -4px 1px;
      z-index: 0;
    }}
    .mk::before {{
      content: "";
      position: absolute;
      left: 0; right: 0;
      bottom: 1px;
      height: 62%;
      border-radius: 8px 10px 7px 9px / 9px 7px 10px 8px;
      z-index: -1;
      transform: rotate(-0.35deg);
    }}
    .mk-pink::before   {{ background: rgba(250, 210, 231, 0.78); }}
    .mk-blue::before   {{ background: rgba(205, 237, 254, 0.82); }}
    .mk-yellow::before {{ background: rgba(254, 240, 170, 0.85); }}
    .mk-mint::before   {{ background: rgba(206, 245, 221, 0.82); }}
    .mk-lav::before    {{ background: rgba(230, 219, 254, 0.82); }}
    .mk-peach::before  {{ background: rgba(254, 221, 196, 0.84); }}

    /* Brush-pen headings & Gel-pen side notes */
    .brush-title {{
      font-family: 'Sriracha', 'Playpen Sans Thai', sans-serif;
      font-size: 36px; color: #46373C; line-height: 1;
    }}
    .gpen {{
      font-family: 'Itim', 'Playpen Sans Thai', sans-serif;
      font-size: 20px; line-height: 1;
    }}
    .gpen-pink {{ color: #C96A96; }}
    .gpen-blue {{ color: #4F8FBC; }}
    .gpen-lav {{ color: #8B70B8; }}

    .wavy {{ text-decoration-line: underline; text-decoration-style: wavy; text-underline-offset: 4px; }}
    .wavy-pink {{ text-decoration-color: #EA94BC; }}
    .wavy-blue {{ text-decoration-color: #7EC2EC; }}

    /* Hand-drawn SVG widgets — strictly negative vertical margins so they NEVER stretch 38px lines! */
    .ink-arrow {{ display: inline-block; vertical-align: -2px; margin: -6px 3px; }}
    .hand-heart {{ display: inline-block; vertical-align: -1px; margin: -4px 3px -4px 0; }}
    .h-pink {{ color: #EA8AB8; }}
    .h-blue {{ color: #7AC0EB; }}

    .hand-dbl {{ position: relative; display: inline-block; line-height: 1.05; font-weight: 600; color: #3D3035; margin: -4px 0; }}
    .hdbl-svg {{ position: absolute; left: -2px; right: -2px; bottom: -3px; width: calc(100% + 4px); height: 8px; }}

    .hand-cnum {{
      position: relative; display: inline-flex; align-items: center; justify-content: center;
      width: 31px; height: 31px; font-family: 'Itim', sans-serif; font-size: 19px;
      margin: -10px 5px -10px 0; vertical-align: -6px; line-height: 1;
    }}
    .hc-svg {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
    .hc-txt {{ position: relative; z-index: 1; }}

    .heart-wrap {{
      position: relative; display: inline-flex; align-items: center; justify-content: center;
      width: 33px; height: 31px; vertical-align: -6px; margin: -10px 1px; line-height: 1;
    }}
    .heart-ring {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
    .hw-txt {{ position: relative; z-index: 1; font-weight: 600; color: #7E395A; font-size: 19.5px; }}

    /* Fractions & formula boxes inside 76px (2*LH) .nb-math rows:
       Parent text sits on Line 1 (29.8px); numerator sits on Line 1, bar right on Line 1,
       denominator sits cleanly in Row 2 above Line 2! */
    .frac {{
      display: inline-flex; flex-direction: column; align-items: center;
      vertical-align: 9px;
      margin: -16px 5px -22px 5px;
      line-height: 21px;
      font-size: 20px;
    }}
    .frac .num {{ border-bottom: 1.9px solid currentColor; padding: 0 5px 1px 5px; }}
    .frac .den {{ padding: 2px 5px 0 5px; }}

    .hand-box {{
      position: relative; display: inline-flex; align-items: center;
      padding: 7px 16px; margin: -22px 6px; vertical-align: middle; line-height: 1.15;
    }}
    .hb-svg {{ position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }}
    .hb-inner {{ position: relative; z-index: 1; }}
    .hand-box .frac {{ vertical-align: 9px; margin: -4px 4px; }}

    .end-mark {{ font-family: 'Itim', sans-serif; font-size: 24px; color: #6E5861; margin-left: 10px; line-height: 0; }}
    .real-sticker {{ display: inline-block; vertical-align: middle; flex-shrink: 0; }}

    /* ================= STRICT 38PX BASELINE-LOCKED BLOCKS ================= */
    .nb-line {{
      height: {LH}px; line-height: {LH}px;
      margin: 0; padding: 0; overflow: visible; white-space: nowrap;
    }}
    .nb-indent {{
      height: {LH}px; line-height: {LH}px;
      margin: 0; padding: 0 0 0 26px; overflow: visible; white-space: nowrap;
    }}
    .nb-wrap {{
      line-height: {LH}px; margin: 0; padding: 0; overflow: visible;
    }}
    .nb-math {{
      line-height: {LH}px; margin: 0; padding: 0; overflow: visible; white-space: nowrap;
    }}
    .title-slot {{
      display: flex; align-items: flex-end;
      padding-bottom: 8.5px; /* Locks 36px Sriracha & 20px Itim baseline onto Line 2 (67.6px)! */
      margin: 0; overflow: visible;
    }}
    .diag-slot {{
      display: flex; align-items: center;
      margin: 0; padding: 0; overflow: visible;
    }}
    .nb-gap {{ display: block; margin: 0; padding: 0; }}
    .title-flex {{ display: flex; align-items: flex-end; gap: 12px; width: 100%; }}

    /* ================= FULL-BLEED GOODNOTES COVER (prob2_p01.png style) ================= */
    .cover-page {{
      padding: 0;
      background: #CFCBD0;
      display: flex;
      line-height: 1.4;
    }}
    .cover-binder-edge {{
      width: 14mm; height: 100%;
      background: #FAF8F9;
      border-right: 1px solid #DFD6DC;
      position: relative; flex-shrink: 0; z-index: 5;
    }}
    .binder-hole {{
      position: absolute; left: 3.2mm; width: 6.5mm; height: 11mm;
      border-radius: 50%; background: #D2CED3;
    }}
    .bh-top {{ top: 14mm; }}
    .bh-bot {{ bottom: 14mm; }}

    .cover-notebook {{
      position: relative;
      flex: 1;
      margin: 0 11mm 0 0;
      height: 100%;
      background: linear-gradient(175deg, #F9ECF4 0%, #FDF6FA 58%, #F3EAF4 100%);
      box-shadow: 3px 0 10px rgba(90, 75, 85, 0.14);
      display: flex;
    }}
    .cover-spiral {{
      position: absolute; left: -5px; top: 0; bottom: 0; width: 44px; height: 100%; z-index: 6;
    }}
    .cover-tabs {{
      position: absolute; right: -10.2mm; top: 22mm;
      display: flex; flex-direction: column; gap: 6mm; z-index: 2;
    }}
    .cover-tab {{
      writing-mode: vertical-rl;
      width: 10.5mm; height: 48mm;
      display: flex; align-items: center; justify-content: center;
      clip-path: polygon(0 0, 100% 12%, 100% 88%, 0 100%);
      font-family: 'Itim', sans-serif;
      font-size: 17px; color: #54464C;
      box-shadow: 2px 2px 5px rgba(0,0,0,0.08);
    }}
    .tab-1 {{ background: #C9EEDF; }}
    .tab-2 {{ background: #DFD5F7; }}
    .tab-3 {{ background: #EFD5E2; }}
    .tab-4 {{ background: #EFE5C6; }}

    .cover-inner {{
      flex: 1; padding: 14mm 15mm 0 21mm;
      display: flex; flex-direction: column; justify-content: space-between;
    }}
    .cover-top-row {{
      text-align: right;
    }}
    .cover-hand-sign {{
      font-family: 'Itim', sans-serif;
      font-size: 22px; color: #C2749B;
    }}

    /* Asymmetric GoodNotes Label Plate + Corner Stickers */
    .cover-label-wrap {{
      position: relative;
      width: 128mm;
      margin: 0 auto 12mm auto;
    }}
    .cover-bunny-float {{
      position: absolute; left: -12mm; top: -27mm; z-index: 4;
    }}
    .cover-ribbon-float {{
      position: absolute; right: -5mm; top: -12mm; z-index: 4;
    }}
    .cover-label-plate {{
      position: relative;
      padding: 15mm 10mm 13mm 10mm;
      text-align: center;
      z-index: 2;
    }}
    .cover-plate-svg {{
      position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none;
    }}
    .cover-plate-content {{ position: relative; z-index: 3; }}
    .cover-title {{
      margin: 0 0 8px 0;
      font-family: 'Sriracha', 'Playpen Sans Thai', sans-serif;
      font-size: 56px; font-weight: 400; color: #46373C; line-height: 1.2;
    }}
    .cover-sub-hand {{
      font-family: 'Itim', sans-serif;
      font-size: 22px; color: #78616B;
    }}

    /* Smooth Pastel Bottom Band (NO dashed coupon border!) */
    .cover-bottom-band {{
      background: rgba(242, 214, 232, 0.56);
      margin: 0 -15mm 12mm -21mm;
      padding: 12px 15mm 12px 18mm;
      display: flex; justify-content: space-between; align-items: center;
    }}
    .cover-toc-jump {{
      display: flex; align-items: center;
    }}
    .hand-jump-link {{
      position: relative; display: inline-flex; align-items: center; gap: 4px;
      font-family: 'Itim', sans-serif;
      font-size: 22px; color: #8F3E66;
      padding: 2px 10px; z-index: 0;
    }}
    .hand-jump-link::before {{
      content: ""; position: absolute; left: 0; right: 0; bottom: 2px; height: 64%;
      background: rgba(255, 250, 253, 0.85); border-radius: 8px; z-index: -1;
    }}
    .cover-qr-wrap {{
      background: #FFFFFF; border-radius: 7px;
      box-shadow: 0 2px 6px rgba(155, 118, 138, 0.14);
      padding: 6px; text-align: center;
    }}
    .cover-qr-img {{ width: 23mm; height: 23mm; display: block; margin: 0 auto 2px auto; }}
    .cover-qr-cap {{ font-family: 'Itim', sans-serif; font-size: 12.5px; color: #B86B90; }}

    /* ================= TOC / QUICK KEY / SOLUTIONS ================= */
    .toc-hand-row {{
      display: flex; justify-content: space-between; align-items: baseline;
      width: 100%; height: {LH}px; line-height: {LH}px;
    }}
    .toc-pg {{
      font-family: 'Itim', sans-serif; color: #B86B90; white-space: nowrap; font-size: 20px;
    }}
    .toc-ex-grid {{
      display: grid; grid-template-columns: 1fr 1fr; gap: 16px;
    }}
    .toc-ex-cell {{
      display: inline-block; height: {LH}px; line-height: {LH}px;
    }}

    /* Quick Answer Key: 76px (2*LH) per row; baseline sits on Line 1 (29.8px)! */
    .qk-row {{
      display: grid; grid-template-columns: 1fr 1fr; gap: 18px;
      width: 100%; height: {2 * LH}px; line-height: {LH}px;
      overflow: visible;
    }}
    .qk-cell {{
      display: block; height: {2 * LH}px; line-height: {LH}px;
      font-size: 22.5px; overflow: visible;
    }}
    .qk-val {{ font-weight: 560; color: #4A383E; }}

    .sol-head-line {{
      display: flex; justify-content: space-between; align-items: baseline;
      height: {LH}px; line-height: {LH}px; overflow: visible;
    }}
    .sol-back-pen {{
      font-family: 'Itim', sans-serif; font-size: 18px; color: #4988B8;
      border-bottom: 1.5px solid rgba(126, 194, 236, 0.7);
      line-height: 1.1;
    }}
    """

    full_html = f"""<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="UTF-8" />
  <title>WannBreeze — {spec['title']}</title>
  <style>{css}</style>
</head>
<body>
{"".join(pages)}
</body>
</html>
"""

    pdf_dir = os.path.dirname(os.path.abspath(output_pdf_path))
    os.makedirs(pdf_dir, exist_ok=True)
    raw_dir = os.path.join(pdf_dir, "raw_html")
    os.makedirs(raw_dir, exist_ok=True)
    stem = os.path.splitext(os.path.basename(output_pdf_path))[0]
    html_path = os.path.join(raw_dir, f"{stem}.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(full_html)

    subprocess.run(
        [
            CHROME_BIN,
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={output_pdf_path}",
            f"file://{html_path}",
        ],
        check=True,
        stderr=subprocess.DEVNULL,
    )

    verify_swift = f"""
import Foundation
import PDFKit
guard let doc = PDFDocument(url: URL(fileURLWithPath: "{output_pdf_path}")) else {{ exit(2) }}
var links = 0
for i in 0..<doc.pageCount {{
    links += doc.page(at: i)!.annotations.filter {{ $0.type == "Link" }}.count
}}
print("VERIFIED|\\(doc.pageCount)|\\(links)")
"""
    res = subprocess.run(["swift", "-e", verify_swift], capture_output=True, text=True, check=True)
    vline = [l for l in res.stdout.splitlines() if l.startswith("VERIFIED|")][-1]
    _, actual_pages, actual_links = vline.split("|")
    actual_pages, actual_links = int(actual_pages), int(actual_links)
    assert actual_pages == expected_pages, f"Expected {expected_pages} pages, got {actual_pages}"
    size_kb = os.path.getsize(output_pdf_path) / 1024
    print(f"OK: {os.path.basename(output_pdf_path)} | {actual_pages} pages | {actual_links} links | {size_kb:.1f} KB")
    return {"pages": actual_pages, "links": actual_links, "size_kb": round(size_kb, 1)}
