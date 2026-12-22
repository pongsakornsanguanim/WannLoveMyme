#!/usr/bin/env python3
"""
WannBreeze Reusable Handout Engine (Default Theme: Pastel Pink & Sky-Blue)
--------------------------------------------------------------------------
Takes a structured chapter specification dict and builds:
  - Fixed A4 HTML with exact pagination (zero accidental blank spill pages)
  - Pastel Pink & Pastel Sky-Blue default WannBreeze palette (no 'ฉบับปรับปรุงใหม่')
  - Faint centered gray 'WannBreeze' watermark on every content page
  - WannBreeze LINE QR code at the bottom-right of every page
  - Full internal PDF hyperlinks:
      * Cover cards -> Chapters & Quick Key
      * Interactive TOC -> every section, exercise range, Quick Key, Detailed Solutions
      * Exercise page bottom-left -> exact detailed solution for each question on that page + Quick Key + TOC
      * Quick Answer Key -> every single answer box clicks straight to its detailed solution
      * Detailed Solutions -> back-link '↩ กลับหน้าโจทย์' + Quick Key + TOC
  - Automatic Chrome headless PDF rendering + Swift PDFKit verification (page count & link count)
"""
import base64
import os
import subprocess
import tempfile

CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
DEFAULT_QR_PATH = "/Users/pongsakron/Documents/WannBreeze/assets/wannbreeze-handout-qr.png"


# ------------------------------------------------------------------------------
# Math Formatting Helpers (vector-sharp HTML/CSS math, 100% offline)
# ------------------------------------------------------------------------------
def frac(n, d):
    return f'<span class="frac"><span class="num">{n}</span><span class="den">{d}</span></span>'


def m(expr):
    return f'<span class="math">{expr}</span>'


def comb_sym(n, r):
    return f'<span class="binom"><span class="b-paren">(</span><span class="b-inner"><span>{n}</span><span>{r}</span></span><span class="b-paren">)</span></span>'


def sqrt(expr):
    return f'<span class="sqrt"><span class="rad">√</span><span class="rad-body">{expr}</span></span>'


def matrix2(a, b, c, d):
    return (
        '<span class="mat"><span class="mat-br">[</span>'
        f'<span class="mat-grid cols-2"><span>{a}</span><span>{b}</span><span>{c}</span><span>{d}</span></span>'
        '<span class="mat-br">]</span></span>'
    )


def matrix3(rows):
    cells = "".join(f"<span>{x}</span>" for r in rows for x in r)
    return (
        '<span class="mat"><span class="mat-br">[</span>'
        f'<span class="mat-grid cols-3">{cells}</span>'
        '<span class="mat-br">]</span></span>'
    )


def vec_sym(name):
    return f'<span class="vec">{name}</span>'


def _load_qr_uri(qr_path=DEFAULT_QR_PATH):
    with open(qr_path, "rb") as f:
        return "data:image/png;base64," + base64.b64encode(f.read()).decode("ascii")


def _chunk_questions(questions, per_page=3):
    """Chunk questions nicely (3 per page by default; avoids leaving a lonely 1 on the last page by doing 2+2)."""
    n = len(questions)
    if n == 0:
        return []
    chunks = []
    i = 0
    while i < n:
        rem = n - i
        if rem == 4 and per_page == 3:
            chunks.append(questions[i:i + 2])
            chunks.append(questions[i + 2:i + 4])
            break
        take = min(per_page, rem)
        chunks.append(questions[i:i + take])
        i += take
    return chunks


def _chunk_solutions(questions):
    """Smartly chunk detailed solutions into 2 or 3 per page based on HTML text length to prevent overflow."""
    chunks = []
    cur = []
    cur_weight = 0
    for q in questions:
        # Estimate vertical weight based on stripped length + paragraph/br count
        sol = q["sol_html"]
        lines_est = sol.count("<br>") + sol.count("</p>") * 1.5 + len(sol) / 140.0
        w = max(2.2, lines_est)
        if cur and (len(cur) >= 3 or cur_weight + w > 12.5):
            chunks.append(cur)
            cur = [q]
            cur_weight = w
        else:
            cur.append(q)
            cur_weight += w
    if cur:
        chunks.append(cur)
    return chunks


def _render_page(page_id, page_num, running_title, body_html, left_links_html, qr_uri, show_watermark=True, watermark_text="WannBreeze"):
    wm_html = f'<div class="watermark">{watermark_text}</div>' if (show_watermark and watermark_text) else ""
    return f"""
    <section class="page" id="{page_id}">
      {wm_html}
      <header class="page-header">
        <div class="ph-left"><span class="brand-dot"></span>WannBreeze · คณิตศาสตร์เข้าใจง่าย</div>
        <div class="ph-right">{running_title} <span class="page-badge">{page_num}</span></div>
      </header>
      <main class="page-body">
        {body_html}
      </main>
      <footer class="page-footer">
        <div class="pf-left">{left_links_html}</div>
        <div class="pf-right">
          <div class="qr-box">
            <div class="qr-meta">
              <div class="qr-brand">WannBreeze</div>
              <div class="qr-sub">สแกน LINE สอบถาม</div>
            </div>
            <img src="{qr_uri}" alt="LINE QR Code" class="qr-img" />
          </div>
        </div>
      </footer>
    </section>
    """


CSS_STYLES = """
@page { size: A4 portrait; margin: 0; }
* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0;
  background: #E2E8F0;
  font-family: "Sukhumvit Set", "Thonburi", -apple-system, BlinkMacSystemFont, sans-serif;
  color: #1E293B;
  -webkit-print-color-adjust: exact;
  print-color-adjust: exact;
  line-height: 1.54;
  font-size: 13.3px;
}
a { text-decoration: none; color: inherit; }

/* Fixed A4 Page */
.page {
  width: 210mm; height: 297mm;
  background: #FFFFFF;
  position: relative;
  overflow: hidden;
  page-break-after: always;
  break-after: page;
  display: flex;
  flex-direction: column;
  padding: 13mm 16mm 22mm 16mm;
}
.page:last-child { page-break-after: auto; break-after: auto; }

/* Faint Centered Gray Watermark */
.watermark {
  position: absolute;
  top: 50%; left: 50%;
  transform: translate(-50%, -50%) rotate(-28deg);
  font-size: 86px; font-weight: 700; letter-spacing: 5px;
  color: rgba(100, 116, 139, 0.068);
  pointer-events: none; user-select: none;
  z-index: 10; white-space: nowrap;
}

/* Header */
.page-header {
  position: relative; z-index: 2;
  display: flex; justify-content: space-between; align-items: center;
  padding-bottom: 6px; margin-bottom: 10px;
  border-bottom: 1.5px solid #E9DCF2;
  font-size: 11px; color: #64748B; flex-shrink: 0;
}
.ph-left { display: flex; align-items: center; gap: 6px; font-weight: 600; color: #33557A; }
.brand-dot {
  width: 7px; height: 7px; border-radius: 50%;
  background: linear-gradient(135deg, #F472B6, #38BDF8);
  display: inline-block;
}
.ph-right { display: flex; align-items: center; gap: 8px; font-weight: 500; }
.page-badge {
  background: linear-gradient(135deg, #F07FB0, #5BB6F0);
  color: #FFFFFF; font-weight: 700; font-size: 10.5px;
  padding: 1px 8px; border-radius: 10px;
}

/* Body */
.page-body { position: relative; z-index: 2; flex: 1; display: flex; flex-direction: column; }

/* Footer */
.page-footer {
  position: absolute; left: 16mm; right: 16mm; bottom: 6mm; height: 15.5mm;
  z-index: 3; display: flex; justify-content: space-between; align-items: flex-end;
  border-top: 1px solid #E6EBF5; padding-top: 4px;
}
.pf-left { display: flex; align-items: center; flex-wrap: wrap; gap: 5px; padding-bottom: 2px; max-width: 132mm; }
.nav-label { font-size: 10.5px; font-weight: 700; color: #64748B; margin-right: 2px; }
.nav-pill {
  display: inline-block; font-size: 10.5px; font-weight: 600;
  padding: 2.5px 8px; border-radius: 999px;
  background: #F0F8FF; color: #256BA8; border: 1px solid #BAE0FA;
}
.nav-pill.primary { background: linear-gradient(95deg, #EC74A8 0%, #56B2EE 100%); color: #FFFFFF; border-color: transparent; }
.nav-pill.sol { background: #FFF0F6; color: #BE3B78; border-color: #F7C2DA; }
.nav-pill.subtle { background: #FFFFFF; color: #475569; border-color: #D6DFEB; }

.qr-box {
  display: flex; align-items: center; gap: 6px;
  background: #FFFFFF; border: 1px solid #DCE7F5; border-radius: 7px;
  padding: 2.5px 4px 2.5px 7px;
}
.qr-meta { text-align: right; line-height: 1.25; }
.qr-brand { font-size: 9.5px; font-weight: 700; color: #C94584; }
.qr-sub { font-size: 8.5px; color: #547494; }
.qr-img { width: 13.5mm; height: 13.5mm; display: block; border-radius: 3px; }

/* Math Typography */
.math { font-family: "STIX Two Text", "Times New Roman", "Sukhumvit Set", serif; font-size: 1.03em; color: #0F172A; }
.frac {
  display: inline-flex; flex-direction: column; align-items: center; vertical-align: middle;
  margin: 0 2px; line-height: 1.08; font-size: 0.9em;
  font-family: "STIX Two Text", "Times New Roman", "Sukhumvit Set", serif;
}
.frac .num { border-bottom: 1.1px solid currentColor; padding: 0 3px 1px 3px; }
.frac .den { padding: 1px 3px 0 3px; }
.binom { display: inline-flex; align-items: center; vertical-align: middle; margin: 0 1px; font-family: "STIX Two Text", "Times New Roman", serif; }
.binom .b-paren { font-size: 1.55em; font-weight: 300; line-height: 1; transform: scaleY(1.1); }
.binom .b-inner { display: inline-flex; flex-direction: column; align-items: center; font-size: 0.78em; line-height: 1.05; padding: 0 1.5px; }
.sqrt { display: inline-flex; align-items: baseline; }
.sqrt .rad { font-size: 1.1em; margin-right: 0.5px; }
.sqrt .rad-body { border-top: 1px solid currentColor; padding: 0 2px; line-height: 1.15; }
.mat { display: inline-flex; align-items: center; vertical-align: middle; margin: 0 3px; font-family: "STIX Two Text", "Times New Roman", serif; }
.mat-br { font-size: 2.1em; font-weight: 300; line-height: 0.9; transform: scaleY(1.1); }
.mat-grid { display: inline-grid; gap: 1px 8px; text-align: center; padding: 0 3px; font-size: 0.88em; line-height: 1.2; }
.mat-grid.cols-2 { grid-template-columns: repeat(2, auto); }
.mat-grid.cols-3 { grid-template-columns: repeat(3, auto); }
.vec { text-decoration: overline; font-weight: 600; }

/* Cover Page */
.cover-page {
  padding: 20mm 18mm 18mm 18mm;
  background: linear-gradient(155deg, #FFF3F8 0%, #FFFFFF 48%, #EEF8FF 100%);
  justify-content: space-between;
}
.cover-bg-blob { position: absolute; border-radius: 50%; pointer-events: none; z-index: 0; }
.blob-1 { width: 150mm; height: 150mm; top: -48mm; right: -38mm; background: radial-gradient(circle, rgba(244,114,182,0.19) 0%, rgba(244,114,182,0) 70%); }
.blob-2 { width: 140mm; height: 140mm; bottom: -40mm; left: -34mm; background: radial-gradient(circle, rgba(56,189,248,0.19) 0%, rgba(56,189,248,0) 70%); }
.cover-top-bar {
  position: relative; z-index: 2; display: flex; justify-content: space-between; align-items: center;
  border-bottom: 2px solid #F3C4DC; padding-bottom: 10px;
}
.cover-brand-pill {
  background: linear-gradient(95deg, #EC74A8 0%, #56B2EE 100%);
  color: #FFFFFF; font-weight: 700; font-size: 13px; padding: 4px 15px; border-radius: 999px; letter-spacing: 0.5px;
}
.cover-edition { font-size: 12.5px; font-weight: 600; color: #2B7CB8; }
.cover-main { position: relative; z-index: 2; margin: auto 0; padding: 10mm 0; }
.cover-kicker { font-size: 14px; font-weight: 700; color: #D45692; letter-spacing: 0.8px; margin-bottom: 8px; }
.cover-title { font-size: 48px; line-height: 1.18; font-weight: 800; color: #254B73; margin: 0 0 12px 0; }
.cover-title .accent { color: #E3669E; }
.cover-subtitle { font-size: 15.5px; color: #4B5D73; margin: 0 0 24px 0; line-height: 1.65; }
.cover-cards { display: flex; flex-direction: column; gap: 10px; max-width: 155mm; }
.cover-card {
  display: flex; align-items: center; gap: 14px; background: #FFFFFF;
  border: 1.5px solid #D9E8F7; border-left: 5px solid #F082B4; border-radius: 12px; padding: 10px 15px;
}
.cover-card:nth-child(2) { border-left-color: #5BB6F0; }
.cover-card:nth-child(3) { border-left-color: #A78BFA; }
.cover-card:nth-child(4) { border-left-color: #F472B6; }
.cc-num {
  font-size: 15.5px; font-weight: 800; color: #254B73;
  background: linear-gradient(135deg, #FFE4F0, #E0F2FE);
  width: 48px; height: 35px; border-radius: 9px;
  display: flex; align-items: center; justify-content: center; flex-shrink: 0;
}
.cc-title { font-size: 14.5px; font-weight: 700; color: #254B73; }
.cc-desc { font-size: 12px; color: #64748B; }
.cover-footer {
  position: relative; z-index: 2; display: flex; justify-content: space-between; align-items: flex-end;
  border-top: 1.5px solid #D6E4F2; padding-top: 14px;
}
.cf-brand { font-size: 21px; font-weight: 800; color: #D45692; }
.cf-note { font-size: 11.5px; color: #5B6E84; max-width: 115mm; }
.cover-cta {
  display: inline-block; background: linear-gradient(95deg, #EC74A8 0%, #56B2EE 100%);
  color: #FFFFFF; font-size: 13px; font-weight: 700; padding: 7px 18px; border-radius: 999px;
}
.cover-qr-card { background: #FFFFFF; border: 1.5px solid #D9E8F7; border-radius: 12px; padding: 9px; text-align: center; }
.cover-qr-img { width: 28mm; height: 28mm; display: block; margin: 0 auto 4px auto; }
.cover-qr-label { font-size: 10.5px; color: #547494; line-height: 1.3; }
.cover-qr-label b { color: #C94584; }

/* TOC */
.section-banner { background: linear-gradient(95deg, #EC78AB 0%, #5BB6F0 100%); color: #FFFFFF; padding: 12px 16px; border-radius: 12px; margin-bottom: 14px; }
.key-banner { background: linear-gradient(95deg, #5BB6F0 0%, #EC78AB 100%); }
.sb-kicker { font-size: 10px; letter-spacing: 1.5px; font-weight: 700; opacity: 0.92; }
.sb-title { margin: 2px 0 0 0; font-size: 20.5px; font-weight: 700; }
.sb-hint { font-size: 11.8px; font-weight: 400; opacity: 0.95; }
.toc-group { margin-bottom: 11px; }
.toc-group-label { font-size: 11px; font-weight: 700; color: #C94584; letter-spacing: 0.5px; margin-bottom: 5px; padding-left: 4px; }
.toc-row { display: flex; align-items: baseline; padding: 6px 10px; border-radius: 8px; margin-bottom: 3px; }
.toc-row.major { background: linear-gradient(95deg, #FFF2F8 0%, #EFF8FF 100%); border-left: 3.5px solid #EC74A8; }
.toc-row.minor { padding-left: 20px; }
.toc-left { display: flex; flex-direction: column; }
.toc-row.major .toc-title { font-size: 13.8px; font-weight: 700; color: #254B73; }
.toc-row.minor .toc-title { font-size: 12.8px; font-weight: 600; color: #334155; }
.toc-sub { font-size: 11px; color: #64748B; }
.toc-dots { flex: 1; border-bottom: 1.5px dotted #D5C8E3; margin: 0 10px; min-width: 14px; }
.toc-pg { font-size: 12.5px; font-weight: 700; color: #2B7CB8; white-space: nowrap; }

/* Theory Components */
.chapter-hero {
  background: linear-gradient(95deg, #FFF2F8 0%, #EEF8FF 100%);
  border: 1.5px solid #EBD6EE; border-left: 6px solid #EC74A8; border-radius: 11px;
  padding: 10px 15px; margin-bottom: 11px;
}
.ch-tag {
  display: inline-block; background: linear-gradient(95deg, #EC74A8, #5BB6F0);
  color: #FFFFFF; font-size: 11px; font-weight: 700; padding: 1px 11px; border-radius: 999px; margin-bottom: 3px;
}
.ch-title { margin: 0; font-size: 20px; font-weight: 800; color: #254B73; }
.ch-lead { margin: 3px 0 0 0; font-size: 12.8px; color: #3B4F66; }

.formula-hero {
  display: flex; align-items: center; gap: 16px; background: #FFFFFF;
  border: 2px solid #9BD3F7; border-radius: 11px; padding: 10px 15px; margin-bottom: 10px;
}
.fh-eq { font-size: 19px; font-weight: 700; color: #254B73; white-space: nowrap; padding-right: 14px; border-right: 1.5px solid #F3D1E3; }
.fh-meta { font-size: 12.3px; line-height: 1.52; }
.fh-note { margin-top: 2px; color: #C94584; font-weight: 600; font-size: 11.8px; }

.sub-h3 { font-size: 14.2px; font-weight: 700; color: #254B73; margin: 9px 0 6px 0; padding-left: 8px; border-left: 4px solid #F082B4; }
.prose { margin: 0 0 7px 0; font-size: 12.8px; color: #334155; }

.three-col { display: grid; grid-template-columns: repeat(3, 1fr); gap: 9px; margin-bottom: 9px; }
.two-col { display: grid; grid-template-columns: repeat(2, 1fr); gap: 9px; margin-bottom: 9px; }
.mini-rule { background: #FAFBFD; border: 1px solid #D9E8F7; border-radius: 10px; padding: 8px 10px; font-size: 11.9px; line-height: 1.48; }
.mini-rule:nth-child(2) { background: #FFF8FB; border-color: #F6D2E4; }
.mini-rule p { margin: 4px 0 0 0; }
.mr-badge { display: inline-block; background: #5BB6F0; color: #FFFFFF; font-size: 10px; font-weight: 700; padding: 1px 8px; border-radius: 999px; }
.mini-rule:nth-child(2) .mr-badge { background: #EC74A8; }
.mr-title { font-size: 12.8px; font-weight: 700; color: #254B73; margin-top: 3px; }

.warn-strip {
  background: #FFF1F6; border: 1px solid #F8C6DC; border-left: 4px solid #E85D9A;
  border-radius: 9px; padding: 7px 11px; font-size: 12px; color: #7D234D; margin-bottom: 9px;
}
.tip-card {
  background: linear-gradient(95deg, #FFF4F9 0%, #EFF8FF 100%);
  border: 1px solid #D5E7F7; border-left: 4px solid #5BB6F0; border-radius: 9px;
  padding: 8px 12px; font-size: 12.2px; color: #2A4365;
}
.tip-card p { margin: 3px 0 0 0; }
.tip-title { font-weight: 700; font-size: 12.6px; color: #256BA8; }

.formula-box {
  background: linear-gradient(95deg, #FFF5FA 0%, #F0F9FF 100%);
  border: 1.5px solid #B6DCF8; border-radius: 10px; padding: 8px 13px; margin-bottom: 9px;
}
.fb-row { font-size: 12.6px; padding: 2px 0; }

.example-box { background: #FFFFFF; border: 1.5px solid #DCE7F5; border-radius: 10px; padding: 8px 12px; font-size: 12.3px; margin-bottom: 8px; }
.ex-label {
  display: inline-block; background: linear-gradient(95deg, #FFE4F0, #E0F2FE);
  color: #254B73; font-weight: 700; font-size: 11.3px; padding: 1.5px 10px; border-radius: 999px; margin-bottom: 4px;
}
.ex-q { margin: 0 0 5px 0; font-weight: 600; color: #1E293B; }
.ex-sol { background: #F8FBFF; border-radius: 7px; padding: 6px 10px; line-height: 1.52; color: #334155; }
.ex-split { display: flex; gap: 12px; align-items: center; background: #F8FBFF; border-radius: 7px; padding: 7px 10px; }
.ex-split-svg { flex-shrink: 0; }
.ex-split-text { flex: 1; font-size: 12.1px; line-height: 1.5; }
.ans-highlight {
  margin-top: 4px; display: inline-block;
  background: linear-gradient(95deg, #EC74A8 0%, #56B2EE 100%);
  color: #FFFFFF; font-weight: 700; padding: 2px 10px; border-radius: 7px; font-size: 12px;
}
.ans-highlight .math, .ans-highlight .frac { color: #FFFFFF; }

.cheat-grid { display: flex; flex-direction: column; gap: 7px; margin-bottom: 9px; }
.cheat-card {
  display: flex; align-items: center; gap: 12px; background: #FFFFFF;
  border: 1.5px solid #DCE7F5; border-left: 5px solid #F082B4; border-radius: 10px; padding: 8px 12px;
}
.cheat-card:nth-child(2) { border-left-color: #5BB6F0; }
.cc-formula {
  font-size: 13.5px; font-weight: 700; color: #254B73; min-width: 175px;
  background: linear-gradient(95deg, #FFF2F8, #EFF8FF); padding: 5px 9px; border-radius: 8px; text-align: center;
}
.cc-explain { font-size: 12px; color: #334155; line-height: 1.46; }

.clean-table { width: 100%; border-collapse: collapse; margin: 6px 0 9px 0; font-size: 12px; }
.clean-table th {
  background: linear-gradient(95deg, #FFE4F0, #E0F2FE); color: #254B73;
  font-weight: 700; padding: 5px 8px; border: 1px solid #D9E8F7; text-align: center;
}
.clean-table td { padding: 5px 8px; border: 1px solid #E2EBF6; text-align: center; background: #FFFFFF; }

/* Exercises */
.ex-section-head {
  background: linear-gradient(95deg, #FFF2F8 0%, #EEF8FF 100%);
  border-left: 5px solid #EC74A8; border-radius: 9px; padding: 8px 13px; margin-bottom: 10px;
}
.ex-section-head.sol-head { background: linear-gradient(95deg, #EEF8FF 0%, #FFF2F8 100%); border-left-color: #5BB6F0; }
.esh-badge {
  display: inline-block; background: linear-gradient(95deg, #EC74A8, #5BB6F0);
  color: #FFFFFF; font-size: 10.5px; font-weight: 700; padding: 1px 9px; border-radius: 999px;
}
.esh-title { font-size: 16px; font-weight: 800; color: #254B73; margin-top: 2px; }
.esh-sub { font-size: 11.4px; color: #4B5D73; }

.q-stack { flex: 1; display: flex; flex-direction: column; justify-content: space-between; gap: 8px; }
.q-card { flex: 1; display: flex; flex-direction: column; border-bottom: 1px dashed #DFD8EA; padding-bottom: 6px; }
.q-card:last-child { border-bottom: none; }
.q-head { display: flex; align-items: center; gap: 8px; margin-bottom: 4px; }
.q-num {
  background: linear-gradient(95deg, #EC74A8, #5BB6F0);
  color: #FFFFFF; font-size: 12px; font-weight: 700; padding: 1.5px 10px; border-radius: 999px;
}
.q-tag {
  font-size: 11px; font-weight: 600; color: #256BA8;
  background: #EAF5FF; border: 1px solid #C8E4FB; padding: 1px 8px; border-radius: 999px;
}
.q-body { font-size: 13.3px; line-height: 1.6; color: #1E293B; }
.sub-list { margin-top: 5px; padding-left: 14px; display: flex; flex-direction: column; gap: 3px; }
.data-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 2px 16px; margin: 5px 0 6px 14px; font-size: 12.8px; }
.q-work-area { flex: 1; min-height: 20mm; }

/* Quick Answer Key */
.key-section { background: #FFFFFF; border: 1.5px solid #DCE7F5; border-radius: 11px; padding: 10px 12px; margin-bottom: 12px; }
.key-sec-head {
  display: flex; justify-content: space-between; align-items: center;
  font-size: 14px; font-weight: 700; color: #254B73;
  padding-bottom: 7px; margin-bottom: 8px; border-bottom: 1.5px solid #F2DFEC;
}
.key-jump {
  font-size: 11.5px; font-weight: 600; color: #BE3B78;
  background: #FFF0F6; border: 1px solid #F7C2DA; padding: 2px 10px; border-radius: 999px;
}
.key-grid { display: grid; gap: 6px; }
.key-grid.cols-4 { grid-template-columns: repeat(4, 1fr); }
.key-grid.cols-3 { grid-template-columns: repeat(3, 1fr); }
.key-cell {
  display: flex; align-items: center; gap: 6px; background: #FAFBFD;
  border: 1px solid #DCE7F5; border-radius: 8px; padding: 5px 8px; font-size: 11.8px;
}
.kc-num { font-weight: 700; color: #C94584; min-width: 20px; }
.kc-ans { font-weight: 600; color: #1E293B; line-height: 1.25; }

/* Detailed Solutions */
.sol-stack { display: flex; flex-direction: column; gap: 9px; }
.sol-card { background: #FFFFFF; border: 1.5px solid #DCE7F5; border-radius: 10px; padding: 8px 12px; }
.sc-header {
  display: flex; justify-content: space-between; align-items: center;
  padding-bottom: 5px; margin-bottom: 5px; border-bottom: 1px solid #F1E3F0; gap: 8px;
}
.sc-left, .sc-right { display: flex; align-items: center; gap: 6px; }
.sc-num {
  background: linear-gradient(95deg, #EC74A8, #5BB6F0);
  color: #FFFFFF; font-weight: 700; font-size: 11.8px; padding: 1.5px 10px; border-radius: 999px;
}
.sc-tag { font-size: 10.8px; color: #4B5D73; font-weight: 600; }
.sc-ans-pill {
  background: #FFF0F6; color: #BE3B78; border: 1px solid #F7C2DA;
  font-size: 11.2px; font-weight: 700; padding: 1.5px 9px; border-radius: 7px;
}
.sc-back {
  font-size: 10.3px; font-weight: 600; color: #256BA8;
  background: #EFF8FF; border: 1px solid #BAE0FA; padding: 1.5px 8px; border-radius: 999px; white-space: nowrap;
}
.sc-body { font-size: 12.4px; line-height: 1.54; color: #1E293B; }
.sc-body p { margin: 0 0 4.5px 0; }
.sc-body p:last-child { margin-bottom: 0; }
"""


def build_handout_pdf(spec, output_pdf_path, qr_path=None, watermark_text=None, save_raw_html=True):
    """
    Build a complete WannBreeze Pastel Pink–Blue handout PDF from a chapter spec dict:
    Supports overriding watermark via `watermark_text` or env `WANNBREEZE_WATERMARK`,
    and QR code via `qr_path` or env `WANNBREEZE_QR_PATH`.
    Automatically saves the raw HTML file to `<pdf_dir>/raw_html/<stem>.html` when `save_raw_html=True`.
    spec = {
        "chapter_no": "01",
        "kicker": "คณิตศาสตร์ ม.ปลาย · บทที่ 1",
        "title_main": "เซต",
        "title_accent": "(Sets)",
        "subtitle": "...",
        "parts": [
            {
                "id": "p1",
                "badge": "ส่วนที่ 1",
                "title": "...",
                "toc_desc": "...",
                "theory_pages": [
                    {"title": "...", "toc_title": "...", "toc_desc": "...", "html": "..."},
                    ...
                ],
                "questions": [
                    {"num": 1, "tag": "...", "body": "...", "short_ans": "...", "sol_html": "..."},
                    ...
                ],
                "ex_per_page": 3, # optional
            },
            ...
        ]
    }
    """
    if qr_path is None:
        qr_path = os.environ.get("WANNBREEZE_QR_PATH", DEFAULT_QR_PATH)
    if watermark_text is None:
        watermark_text = os.environ.get("WANNBREEZE_WATERMARK", "WannBreeze")
    qr_uri = _load_qr_uri(qr_path)
    parts = spec["parts"]

    # Pre-plan chunks & exact page numbers
    page_cursor = 3  # 1=Cover, 2=TOC
    part_plans = []
    total_q_count = 0

    for p in parts:
        pid = p["id"]
        theory_pages = p.get("theory_pages", [])
        questions = p.get("questions", [])
        total_q_count += len(questions)
        ex_chunks = _chunk_questions(questions, per_page=p.get("ex_per_page", 3))
        sol_chunks = _chunk_solutions(questions)

        t_start = page_cursor
        page_cursor += len(theory_pages)
        ex_start = page_cursor
        page_cursor += len(ex_chunks)

        ex_page_map = {}
        for idx, ch in enumerate(ex_chunks):
            for q in ch:
                ex_page_map[q["num"]] = f"{pid}-ex-{idx+1}"

        part_plans.append({
            "part": p,
            "t_start": t_start,
            "ex_start": ex_start,
            "ex_chunks": ex_chunks,
            "sol_chunks": sol_chunks,
            "ex_page_map": ex_page_map,
        })

    quick_key_pg = page_cursor
    page_cursor += 1

    for plan in part_plans:
        plan["sol_start"] = page_cursor
        page_cursor += len(plan["sol_chunks"])

    expected_total_pages = page_cursor - 1

    pages_html = []

    # --------------------------------------------------------------------------
    # PAGE 1: COVER
    # --------------------------------------------------------------------------
    cover_cards_html = []
    for idx, plan in enumerate(part_plans):
        p = plan["part"]
        target = f"{p['id']}-t-1" if p.get("theory_pages") else f"{p['id']}-ex-1"
        q_cnt = len(p.get("questions", []))
        cover_cards_html.append(f"""
        <a href="#{target}" class="cover-card">
          <div class="cc-num">0{idx+1}</div>
          <div class="cc-info">
            <div class="cc-title">{p['title']}</div>
            <div class="cc-desc">{p.get('toc_desc', '')} • แบบฝึกหัด {q_cnt} ข้อ</div>
          </div>
        </a>
        """)
    cover_cards_html.append(f"""
    <a href="#quick-key" class="cover-card">
      <div class="cc-num">KEY</div>
      <div class="cc-info">
        <div class="cc-title">เฉลยคำตอบอย่างย่อ + เฉลยแบบละเอียด</div>
        <div class="cc-desc">ตรวจคำตอบไวครบทั้ง {total_q_count} ข้อ แล้วกดจิ้มดูวิธีทำทีละขั้นได้ทุกข้อ</div>
      </div>
    </a>
    """)

    cover_html = f"""
    <section class="page cover-page" id="cover">
      <div class="cover-bg-blob blob-1"></div>
      <div class="cover-bg-blob blob-2"></div>
      <div class="cover-top-bar">
        <div class="cover-brand-pill">WannBreeze · Learning Series</div>
        <div class="cover-edition">เอกสารประกอบการเรียน</div>
      </div>
      <div class="cover-main">
        <div class="cover-kicker">{spec['kicker']}</div>
        <h1 class="cover-title">{spec['title_main']}<br><span class="accent">{spec['title_accent']}</span></h1>
        <p class="cover-subtitle">{spec['subtitle']}</p>
        <div class="cover-cards">{"".join(cover_cards_html)}</div>
      </div>
      <div class="cover-footer">
        <div class="cover-footer-left">
          <div class="cf-brand">WannBreeze</div>
          <div class="cf-note">เอกสารประกอบการเรียนฉบับผู้สอน • กดปุ่มที่สารบัญหรือมุมซ้ายล่างเพื่อกระโดดข้ามหน้าได้ทันที</div>
          <div style="margin-top:10px;"><a href="#toc" class="cover-cta">เปิดหน้าสารบัญ →</a></div>
        </div>
        <div class="cover-qr-card">
          <img src="{qr_uri}" alt="LINE QR Code" class="cover-qr-img" />
          <div class="cover-qr-label">สแกนแอด LINE<br><b>WannBreeze</b></div>
        </div>
      </div>
    </section>
    """
    pages_html.append(cover_html)

    # --------------------------------------------------------------------------
    # PAGE 2: TABLE OF CONTENTS
    # --------------------------------------------------------------------------
    def toc_row(target_id, title, subtitle, page_no, is_major=False):
        cls = "toc-row major" if is_major else "toc-row minor"
        sub_html = f'<span class="toc-sub">{subtitle}</span>' if subtitle else ""
        return f"""
        <a href="#{target_id}" class="{cls}">
          <span class="toc-left"><span class="toc-title">{title}</span>{sub_html}</span>
          <span class="toc-dots"></span>
          <span class="toc-pg">หน้า {page_no}</span>
        </a>
        """

    toc_sections = []
    for plan in part_plans:
        p = plan["part"]
        pid = p["id"]
        t_pages = p.get("theory_pages", [])
        if t_pages:
            toc_sections.append(toc_row(
                f"{pid}-t-1", f"{p['badge']} : {p['title']}", p.get("toc_desc", ""), plan["t_start"], True
            ))
            for ti in range(1, len(t_pages)):
                tp = t_pages[ti]
                toc_sections.append(toc_row(
                    f"{pid}-t-{ti+1}", tp.get("toc_title", tp["title"]), tp.get("toc_desc", ""), plan["t_start"] + ti, False
                ))
        qs = p.get("questions", [])
        if qs:
            toc_sections.append(toc_row(
                f"{pid}-ex-1",
                f"แบบฝึกหัด {p['badge']} : ข้อ {qs[0]['num']} – {qs[-1]['num']}",
                f"โจทย์ประยุกต์ {len(qs)} ข้อ พร้อมลิงก์ไปหน้าเฉลยมุมซ้ายล่าง",
                plan["ex_start"],
                False,
            ))

    sol_toc_rows = [
        toc_row("quick-key", "เฉลยคำตอบอย่างย่อ (Quick Answer Key)", f"ตรวจคำตอบไวครบทั้ง {total_q_count} ข้อ (กดจิ้มที่แต่ละข้อเพื่อดูเฉลยละเอียดได้ทันที)", quick_key_pg, True)
    ]
    for plan in part_plans:
        p = plan["part"]
        qs = p.get("questions", [])
        if qs:
            sol_toc_rows.append(toc_row(
                f"{p['id']}-sol-1",
                f"เฉลยแบบละเอียด {p['badge']} : {p['title']} (ข้อ {qs[0]['num']} – {qs[-1]['num']})",
                "อธิบายวิธีทำทีละขั้นแบบเข้าใจง่าย พร้อมจุดควรระวัง",
                plan["sol_start"],
                True,
            ))

    first_target = f"{parts[0]['id']}-t-1" if parts[0].get("theory_pages") else f"{parts[0]['id']}-ex-1"
    toc_body = f"""
      <div class="section-banner">
        <div class="sb-kicker">INTERACTIVE TABLE OF CONTENTS</div>
        <h2 class="sb-title">สารบัญ <span class="sb-hint">(กดจิ้มที่หัวข้อเพื่อกระโดดไปหน้านั้นได้ทันที)</span></h2>
      </div>
      <div class="toc-group">
        <div class="toc-group-label">ส่วนเนื้อหาและแบบฝึกหัด</div>
        {"".join(toc_sections)}
      </div>
      <div class="toc-group">
        <div class="toc-group-label">ส่วนเฉลยคำตอบและวิธีทำละเอียด</div>
        {"".join(sol_toc_rows)}
      </div>
      <div class="tip-card" style="margin-top:auto;">
        <div class="tip-title">วิธีใช้งานชีตนี้ให้คุ้มที่สุด</div>
        <p>
          • <b>จากหน้าสารบัญ:</b> กดจิ้มชื่อหัวข้อหรือช่วงแบบฝึกหัดเพื่อกระโดดไปหน้านั้นทันที<br>
          • <b>จากหน้าแบบฝึกหัด:</b> มุมซ้ายล่างมีปุ่ม <b>เฉลยข้อ …</b> พาไปหน้าเฉลยละเอียดของข้อนั้นโดยตรง และปุ่ม <b>คำตอบย่อ</b><br>
          • <b>จากหน้าเฉลย:</b> กดปุ่ม <b>↩ กลับหน้าโจทย์</b> เพื่อกระโดดกลับมาทำข้อถัดไปได้ทันที
        </p>
      </div>
    """
    pages_html.append(_render_page(
        "toc", 2, f"สารบัญ · {spec['title_main']}", toc_body,
        f'<a href="#cover" class="nav-pill">← หน้าปก</a><a href="#{first_target}" class="nav-pill primary">เริ่มเรียนเลย →</a>',
        qr_uri, watermark_text=watermark_text
    ))

    # --------------------------------------------------------------------------
    # CONTENT & EXERCISE PAGES
    # --------------------------------------------------------------------------
    for plan in part_plans:
        p = plan["part"]
        pid = p["id"]
        t_pages = p.get("theory_pages", [])
        for ti, tp in enumerate(t_pages):
            pg_num = plan["t_start"] + ti
            cur_id = f"{pid}-t-{ti+1}"
            if ti + 1 < len(t_pages):
                next_link = f'<a href="#{pid}-t-{ti+2}" class="nav-pill primary">หน้าถัดไป →</a>'
            else:
                next_link = f'<a href="#{pid}-ex-1" class="nav-pill primary">ไปแบบฝึกหัด {p["badge"]} →</a>'
            prev_link = f'<a href="#{pid}-t-{ti}" class="nav-pill">← หน้าก่อน</a>' if ti > 0 else ""
            left_links = f'<a href="#toc" class="nav-pill">↑ สารบัญ</a>{prev_link}{next_link}'
            pages_html.append(_render_page(
                cur_id, pg_num, f"{p['badge']} : {p['title']}", tp["html"], left_links, qr_uri, watermark_text=watermark_text
            ))

        for ei, chunk in enumerate(plan["ex_chunks"]):
            pg_num = plan["ex_start"] + ei
            cur_id = f"{pid}-ex-{ei+1}"
            q_s, q_e = chunk[0]["num"], chunk[-1]["num"]
            banner = ""
            if ei == 0:
                banner = f"""
                <div class="ex-section-head">
                  <div class="esh-badge">แบบฝึกหัด {p['badge']}</div>
                  <div class="esh-title">{p['title']} ({len(p['questions'])} ข้อ)</div>
                  <div class="esh-sub">ลองคิดเองก่อนนะ • ติดข้อไหนกดปุ่มมุมซ้ายล่างเพื่อกระโดดไปดูเฉลยของข้อนั้นได้เลย</div>
                </div>
                """
            cards = []
            for q in chunk:
                cards.append(f"""
                <div class="q-card" id="q-{pid}-{q['num']}">
                  <div class="q-head">
                    <span class="q-num">ข้อ {q['num']}</span>
                    <span class="q-tag">{q['tag']}</span>
                  </div>
                  <div class="q-body">{q['body']}</div>
                  <div class="q-work-area"></div>
                </div>
                """)
            sol_pills = "".join(
                f'<a href="#sol-{pid}-{q["num"]}" class="nav-pill sol">เฉลยข้อ {q["num"]}</a>'
                for q in chunk
            )
            left_links = (
                '<span class="nav-label">ไปหน้าเฉลย:</span>'
                + sol_pills
                + '<a href="#quick-key" class="nav-pill subtle">คำตอบย่อ</a>'
                + '<a href="#toc" class="nav-pill subtle">สารบัญ</a>'
            )
            pages_html.append(_render_page(
                cur_id, pg_num, f"แบบฝึกหัด {p['badge']} (ข้อ {q_s}–{q_e})",
                banner + '<div class="q-stack">' + "".join(cards) + '</div>',
                left_links, qr_uri, watermark_text=watermark_text
            ))

    # --------------------------------------------------------------------------
    # QUICK ANSWER KEY PAGE
    # --------------------------------------------------------------------------
    key_blocks = []
    for plan in part_plans:
        p = plan["part"]
        pid = p["id"]
        qs = p.get("questions", [])
        if not qs:
            continue
        cols = "cols-3" if any(len(q["short_ans"]) > 22 for q in qs) else "cols-4"
        cells = "".join(
            f'<a href="#sol-{pid}-{q["num"]}" class="key-cell"><span class="kc-num">{q["num"]}.</span><span class="kc-ans">{q["short_ans"]}</span></a>'
            for q in qs
        )
        key_blocks.append(f"""
        <div class="key-section">
          <div class="key-sec-head">
            <span>{p['badge']} : {p['title']} ({len(qs)} ข้อ)</span>
            <a href="#{pid}-sol-1" class="key-jump">ดูเฉลยละเอียด {p['badge']} →</a>
          </div>
          <div class="key-grid {cols}">{cells}</div>
        </div>
        """)

    first_sol_id = f"{part_plans[0]['part']['id']}-sol-1"
    quick_body = f"""
      <div class="section-banner key-banner">
        <div class="sb-kicker">QUICK ANSWER KEY</div>
        <h2 class="sb-title">เฉลยคำตอบอย่างย่อ <span class="sb-hint">(กดที่แต่ละข้อเพื่อกระโดดไปดูเฉลยแบบละเอียดได้ทันที)</span></h2>
      </div>
      {"".join(key_blocks)}
      <div class="tip-card" style="margin-top:auto;">
        <div class="tip-title">เช็กคำตอบเสร็จแล้ว อยากดูวิธีคิดข้อไหน?</div>
        <p><b>กดจิ้มที่กล่องคำตอบด้านบนได้เลย</b> ระบบจะพาไปหน้า <b>เฉลยแบบละเอียด</b> ของข้อนั้นทันที</p>
      </div>
    """
    pages_html.append(_render_page(
        "quick-key", quick_key_pg, "เฉลยคำตอบอย่างย่อ", quick_body,
        f'<a href="#toc" class="nav-pill">↑ สารบัญ</a><a href="#{first_sol_id}" class="nav-pill primary">ไปเฉลยแบบละเอียด →</a>',
        qr_uri, watermark_text=watermark_text
    ))

    # --------------------------------------------------------------------------
    # DETAILED SOLUTIONS PAGES
    # --------------------------------------------------------------------------
    for plan in part_plans:
        p = plan["part"]
        pid = p["id"]
        for si, chunk in enumerate(plan["sol_chunks"]):
            pg_num = plan["sol_start"] + si
            cur_id = f"{pid}-sol-{si+1}"
            q_s, q_e = chunk[0]["num"], chunk[-1]["num"]
            banner = ""
            if si == 0:
                banner = f"""
                <div class="ex-section-head sol-head">
                  <div class="esh-badge">เฉลยแบบละเอียด · {p['badge']}</div>
                  <div class="esh-title">{p['title']} (ข้อ {p['questions'][0]['num']} – {p['questions'][-1]['num']})</div>
                </div>
                """
            sol_cards = []
            for q in chunk:
                back_pg = plan["ex_page_map"][q["num"]]
                sol_cards.append(f"""
                <div class="sol-card" id="sol-{pid}-{q['num']}">
                  <div class="sc-header">
                    <div class="sc-left">
                      <span class="sc-num">เฉลยข้อ {q['num']}</span>
                      <span class="sc-tag">{q['tag']}</span>
                    </div>
                    <div class="sc-right">
                      <span class="sc-ans-pill">คำตอบ: {q['short_ans']}</span>
                      <a href="#{back_pg}" class="sc-back">↩ กลับหน้าโจทย์</a>
                    </div>
                  </div>
                  <div class="sc-body">{q['sol_html']}</div>
                </div>
                """)
            first_back = plan["ex_page_map"][chunk[0]["num"]]
            left_links = (
                f'<a href="#{first_back}" class="nav-pill primary">↩ กลับหน้าโจทย์ข้อ {q_s}–{q_e}</a>'
                '<a href="#quick-key" class="nav-pill">เฉลยคำตอบย่อ</a>'
                '<a href="#toc" class="nav-pill subtle">สารบัญ</a>'
            )
            pages_html.append(_render_page(
                cur_id, pg_num, f"เฉลยละเอียด {p['badge']} (ข้อ {q_s}–{q_e})",
                banner + '<div class="sol-stack">' + "".join(sol_cards) + '</div>',
                left_links, qr_uri, watermark_text=watermark_text
            ))

    full_html = f"""<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="UTF-8" />
  <title>WannBreeze — {spec['title_main']}</title>
  <style>{CSS_STYLES}</style>
</head>
<body>
{"".join(pages_html)}
</body>
</html>
"""

    pdf_dir = os.path.dirname(os.path.abspath(output_pdf_path))
    os.makedirs(pdf_dir, exist_ok=True)
    if save_raw_html:
        raw_dir = os.path.join(pdf_dir, "raw_html")
        os.makedirs(raw_dir, exist_ok=True)
        stem = os.path.splitext(os.path.basename(output_pdf_path))[0]
        html_path = os.path.join(raw_dir, f"{stem}.html")
        with open(html_path, "w", encoding="utf-8") as f:
            f.write(full_html)
        cleanup_html = False
    else:
        with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tf:
            tf.write(full_html)
            html_path = tf.name
        cleanup_html = True

    try:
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
    finally:
        if cleanup_html and os.path.exists(html_path):
            os.remove(html_path)

    # Verify page count & internal PDF links via Swift PDFKit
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
    line = [l for l in res.stdout.splitlines() if l.startswith("VERIFIED|")][-1]
    _, actual_pages, actual_links = line.split("|")
    actual_pages = int(actual_pages)
    actual_links = int(actual_links)
    assert actual_pages == expected_total_pages, (
        f"Page count mismatch! Expected {expected_total_pages}, got {actual_pages} in {output_pdf_path}"
    )
    size_kb = os.path.getsize(output_pdf_path) / 1024
    print(f"OK: {os.path.basename(output_pdf_path)} | {actual_pages} pages | {actual_links} links | {size_kb:.1f} KB")
    return {"pages": actual_pages, "links": actual_links, "size_kb": round(size_kb, 1), "path": output_pdf_path}
