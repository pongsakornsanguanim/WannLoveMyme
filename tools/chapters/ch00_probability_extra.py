#!/usr/bin/env python3
"""
Builds the WannBreeze Advanced Probability teaching handout (HTML + PDF)
with:
- Faint centered gray 'WannBreeze' watermark on content pages
- Attached LINE QR code at the bottom-right of every page
- Interactive internal PDF hyperlinks (TOC -> chapters, Exercise bottom-left -> exact solutions,
  Quick Answer Key -> detailed solutions, Detailed Solutions -> back to exercise page / TOC)
- Friendly human-language Thai explanations, custom SVG Venn diagrams, 37 adapted problems,
  Quick Answer Key first, followed by step-by-step Detailed Solutions.
"""
import base64
import os
import subprocess
import sys

SCRATCH_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, SCRATCH_DIR)
from ch00_probability_extra_data import PART1_QUESTIONS, PART2_QUESTIONS, frac, m, comb_sym

QR_IMAGE_PATH = os.environ.get("WANNBREEZE_QR_PATH", "/Users/pongsakron/Documents/WannBreeze/assets/wannbreeze-handout-qr.png")
WATERMARK_TEXT = os.environ.get("WANNBREEZE_WATERMARK", "WannBreeze")
OUTPUT_HTML = "/Users/pongsakron/Documents/WannBreeze/handouts/raw_html/WannBreeze_ความน่าจะเป็นเพิ่มเติม.html"
OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/WannBreeze_ความน่าจะเป็นเพิ่มเติม.pdf"
CHROME_BIN = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

with open(QR_IMAGE_PATH, "rb") as f:
    QR_DATA_URI = "data:image/png;base64," + base64.b64encode(f.read()).decode("ascii")


# ------------------------------------------------------------------------------
# SVG Diagrams
# ------------------------------------------------------------------------------
def svg_venn_ops():
    """Four mini Venn diagrams illustrating Union, Intersection, Difference, Complement."""
    def box(title, sym, desc, shade_svg):
        return f"""
        <div class="venn-mini-card">
          <svg viewBox="0 0 150 96" width="136" height="86" xmlns="http://www.w3.org/2000/svg">
            <rect x="4" y="4" width="142" height="88" rx="8" fill="#FAFBFD" stroke="#DCE7F3" stroke-width="1.3"/>
            {shade_svg}
            <circle cx="57" cy="54" r="25" fill="none" stroke="#E05A9A" stroke-width="1.7"/>
            <circle cx="93" cy="54" r="25" fill="none" stroke="#3B9EE3" stroke-width="1.7"/>
            <text x="44" y="21" text-anchor="middle" font-size="10.5" font-weight="700" fill="#C94584">E₁</text>
            <text x="106" y="21" text-anchor="middle" font-size="10.5" font-weight="700" fill="#2580C4">E₂</text>
          </svg>
          <div class="vm-sym">{sym}</div>
          <div class="vm-title">{title}</div>
          <div class="vm-desc">{desc}</div>
        </div>
        """

    union_shade = """
      <circle cx="57" cy="54" r="25" fill="#F472B6" fill-opacity="0.26"/>
      <circle cx="93" cy="54" r="25" fill="#38BDF8" fill-opacity="0.26"/>
    """
    inter_shade = """
      <defs><clipPath id="clipE1"><circle cx="57" cy="54" r="25"/></clipPath></defs>
      <circle cx="93" cy="54" r="25" fill="#A78BFA" fill-opacity="0.40" clip-path="url(#clipE1)"/>
    """
    diff_shade = """
      <defs><mask id="maskNotE2"><rect width="150" height="96" fill="white"/><circle cx="93" cy="54" r="25" fill="black"/></mask></defs>
      <circle cx="57" cy="54" r="25" fill="#F472B6" fill-opacity="0.34" mask="url(#maskNotE2)"/>
    """
    comp_shade = """
      <defs><mask id="maskNotE1"><rect x="4" y="4" width="142" height="88" rx="8" fill="white"/><circle cx="57" cy="54" r="25" fill="black"/></mask></defs>
      <rect x="4" y="4" width="142" height="88" rx="8" fill="#38BDF8" fill-opacity="0.20" mask="url(#maskNotE1)"/>
    """
    return (
        '<div class="venn-mini-grid">'
        + box("ยูเนียน (หรือ)", "E₁ ∪ E₂", "อย่างใดอย่างหนึ่ง หรือทั้งคู่", union_shade)
        + box("อินเตอร์เซก (และ)", "E₁ ∩ E₂", "เกิดพร้อมกันทั้งสองอย่าง", inter_shade)
        + box("ผลต่าง (แต่ไม่...)", "E₁ − E₂", "เอา E₁ อย่างเดียว ไม่เอา E₂", diff_shade)
        + box("คอมพลีเมนต์ (ไม่...)", "E₁′", "ทุกอย่างที่อยู่นอก E₁", comp_shade)
        + '</div>'
    )


def svg_venn_example_counts():
    return """
    <svg viewBox="0 0 246 164" width="218" height="146" xmlns="http://www.w3.org/2000/svg">
      <rect x="4" y="4" width="238" height="156" rx="10" fill="#FAFBFD" stroke="#CBD5E1" stroke-width="1.5"/>
      <text x="123" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#64748B">ทั้งหมด 50 คน</text>
      <text x="79" y="38" text-anchor="middle" font-size="12" font-weight="700" fill="#C94584">แบดมินตัน</text>
      <text x="167" y="38" text-anchor="middle" font-size="12" font-weight="700" fill="#2580C4">ว่ายน้ำ</text>
      <circle cx="91" cy="88" r="42" fill="#F472B6" fill-opacity="0.16" stroke="#E05A9A" stroke-width="2"/>
      <circle cx="155" cy="88" r="42" fill="#38BDF8" fill-opacity="0.17" stroke="#3B9EE3" stroke-width="2"/>
      <text x="73" y="92" text-anchor="middle" font-size="13" font-weight="600" fill="#1E293B">24 − x</text>
      <text x="123" y="92" text-anchor="middle" font-size="14" font-weight="700" fill="#6B4C9A">x</text>
      <text x="173" y="92" text-anchor="middle" font-size="13" font-weight="600" fill="#1E293B">20 − x</text>
      <text x="123" y="149" text-anchor="middle" font-size="12" font-weight="700" fill="#475569">ข้างนอก = 14 คน</text>
    </svg>
    """


def svg_venn_example_probs():
    return """
    <svg viewBox="0 0 246 164" width="218" height="146" xmlns="http://www.w3.org/2000/svg">
      <rect x="4" y="4" width="238" height="156" rx="10" fill="#FAFBFD" stroke="#CBD5E1" stroke-width="1.5"/>
      <text x="123" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#64748B">ทุกช่องรวมกัน = 1</text>
      <text x="79" y="38" text-anchor="middle" font-size="12" font-weight="700" fill="#C94584">ดูหนัง</text>
      <text x="167" y="38" text-anchor="middle" font-size="12" font-weight="700" fill="#2580C4">ฟังเพลง</text>
      <circle cx="91" cy="88" r="42" fill="#F472B6" fill-opacity="0.16" stroke="#E05A9A" stroke-width="2"/>
      <circle cx="155" cy="88" r="42" fill="#38BDF8" fill-opacity="0.17" stroke="#3B9EE3" stroke-width="2"/>
      <text x="73" y="92" text-anchor="middle" font-size="13" font-weight="600" fill="#1E293B">1/2 − x</text>
      <text x="123" y="92" text-anchor="middle" font-size="14" font-weight="700" fill="#6B4C9A">x</text>
      <text x="173" y="92" text-anchor="middle" font-size="13" font-weight="600" fill="#1E293B">2/5 − x</text>
      <text x="123" y="149" text-anchor="middle" font-size="12" font-weight="700" fill="#475569">ข้างนอก = 1/4</text>
    </svg>
    """


# ------------------------------------------------------------------------------
# Page Builder Helpers
# ------------------------------------------------------------------------------
def render_page(page_id, page_num, running_title, body_html, left_links_html, show_watermark=True, extra_class=""):
    wm_html = f'<div class="watermark">{WATERMARK_TEXT}</div>' if (show_watermark and WATERMARK_TEXT) else ''
    return f"""
    <section class="page {extra_class}" id="{page_id}">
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
            <img src="{QR_DATA_URI}" alt="LINE QR Code" class="qr-img" />
          </div>
        </div>
      </footer>
    </section>
    """


def chunk_list(items, sizes):
    """Split items into chunks matching sizes list."""
    out = []
    idx = 0
    for s in sizes:
        out.append(items[idx:idx + s])
        idx += s
    assert idx == len(items), f"Size mismatch: consumed {idx} of {len(items)}"
    return out


# ------------------------------------------------------------------------------
# Build All Pages in Deterministic Order
# ------------------------------------------------------------------------------
def build_document():
    # Plan exercise chunks
    # Part 1: 26 questions -> 8 pages of 3 + 1 page of 2 = 9 pages
    p1_ex_chunks = chunk_list(PART1_QUESTIONS, [3, 3, 3, 3, 3, 3, 3, 3, 2])
    # Part 2: 11 questions -> 3 pages of 3 + 1 page of 2 = 4 pages
    p2_ex_chunks = chunk_list(PART2_QUESTIONS, [3, 3, 3, 2])

    # Plan detailed solution chunks (carefully sized so zero overflow!)
    # Part 1: 26 solutions -> mix of 3 and 4? Let's keep 3 per page mostly, and 2 on heavy pages (e.g., Q1/Q2, Q9/Q10, Q21/Q22, Q25/Q26)
    # Wait: let's check lengths:
    # Q1 is longer (4 short paras), Q9 longer, Q21 longer, Q25 longer, Q26 longer
    # Let's do: [2, 3, 3, 2, 3, 3, 3, 2, 3, 2] -> sum = 2+3+3+2+3+3+3+2+3+2 = 26! (10 pages, super spacious!)
    p1_sol_chunks = chunk_list(PART1_QUESTIONS, [2, 3, 3, 2, 3, 3, 3, 2, 3, 2])
    # Part 2: 11 solutions -> Q1, Q6, Q7, Q11 are slightly longer
    # [3, 3, 2, 3] -> sum = 11! (4 pages, spacious!)
    p2_sol_chunks = chunk_list(PART2_QUESTIONS, [3, 3, 2, 3])

    # Track page numbers dynamically!
    # Page 1: Cover
    # Page 2: TOC
    # Page 3: Part 1 Theory
    # Pages 4..12: Part 1 Exercises (9 pages)
    # Pages 13..15: Part 2 Theory (3 pages)
    # Pages 16..19: Part 2 Exercises (4 pages)
    # Page 20: Quick Answer Key (1 page)
    # Pages 21..30: Part 1 Detailed Solutions (10 pages)
    # Pages 31..34: Part 2 Detailed Solutions (4 pages)
    p1_theory_pg = 3
    p1_ex_start_pg = 4
    p2_theory_pg = p1_ex_start_pg + len(p1_ex_chunks) # 13
    p2_ex_start_pg = p2_theory_pg + 3 # 16
    quick_key_pg = p2_ex_start_pg + len(p2_ex_chunks) # 20
    p1_sol_start_pg = quick_key_pg + 1 # 21
    p2_sol_start_pg = p1_sol_start_pg + len(p1_sol_chunks) # 31
    total_pages = p2_sol_start_pg + len(p2_sol_chunks) - 1 # 34

    # Map question -> exercise page id (for back-links from solutions)
    ex_page_of_p1 = {}
    for idx, ch in enumerate(p1_ex_chunks):
        pid = f"p1-ex-pg-{idx+1}"
        for q in ch:
            ex_page_of_p1[q["num"]] = pid

    ex_page_of_p2 = {}
    for idx, ch in enumerate(p2_ex_chunks):
        pid = f"p2-ex-pg-{idx+1}"
        for q in ch:
            ex_page_of_p2[q["num"]] = pid

    pages_html = []

    # --------------------------------------------------------------------------
    # PAGE 1: COVER
    # --------------------------------------------------------------------------
    cover_html = f"""
    <section class="page cover-page" id="cover">
      <div class="cover-bg-blob blob-1"></div>
      <div class="cover-bg-blob blob-2"></div>
      <div class="cover-top-bar">
        <div class="cover-brand-pill">WannBreeze · Learning Series</div>
        <div class="cover-edition">เอกสารประกอบการเรียน</div>
      </div>

      <div class="cover-main">
        <div class="cover-kicker">คณิตศาสตร์เพิ่มเติม · มัธยมศึกษาตอนปลาย</div>
        <h1 class="cover-title">ความน่าจะเป็น<br><span class="accent">เพิ่มเติม</span></h1>
        <p class="cover-subtitle">
          สรุปแนวคิดสำคัญ เน้นความเข้าใจมากกว่าการท่องจำ<br>
          พร้อมแบบฝึกหัดประยุกต์ <b>37 ข้อ</b> ลิงก์กดข้ามไปหน้าเฉลยได้ทันที
        </p>

        <div class="cover-cards">
          <a href="#p1-theory" class="cover-card">
            <div class="cc-num">01</div>
            <div class="cc-info">
              <div class="cc-title">ทบทวนพื้นฐานความน่าจะเป็น</div>
              <div class="cc-desc">หลักการนับ • 3 กฎทอง • แบบฝึกหัด 26 ข้อ</div>
            </div>
          </a>
          <a href="#p2-theory-1" class="cover-card">
            <div class="cc-num">02</div>
            <div class="cc-info">
              <div class="cc-title">ความน่าจะเป็นกับเซต</div>
              <div class="cc-desc">แผนภาพเวนน์ • สูตรยูเนียน • เดอมอร์แกน • 11 ข้อ</div>
            </div>
          </a>
          <a href="#quick-key" class="cover-card">
            <div class="cc-num">KEY</div>
            <div class="cc-info">
              <div class="cc-title">เฉลยคำตอบย่อ + เฉลยละเอียด</div>
              <div class="cc-desc">เช็กคำตอบไวก่อน แล้วกดจิ้มดูวิธีทำทีละขั้นได้ทุกข้อ</div>
            </div>
          </a>
        </div>
      </div>

      <div class="cover-footer">
        <div class="cover-footer-left">
          <div class="cf-brand">WannBreeze</div>
          <div class="cf-note">เอกสารประกอบการเรียนฉบับลิขสิทธิ์ผู้สอน • กดปุ่มที่สารบัญหรือมุมซ้ายล่างเพื่อกระโดดข้ามหน้าได้ทันที</div>
          <div style="margin-top:10px;">
            <a href="#toc" class="cover-cta">เปิดหน้าสารบัญ →</a>
          </div>
        </div>
        <div class="cover-qr-card">
          <img src="{QR_DATA_URI}" alt="LINE QR Code" class="cover-qr-img" />
          <div class="cover-qr-label">สแกนแอด LINE<br><b>WannBreeze</b></div>
        </div>
      </div>
    </section>
    """
    pages_html.append(cover_html)

    # --------------------------------------------------------------------------
    # PAGE 2: TABLE OF CONTENTS (สารบัญ)
    # --------------------------------------------------------------------------
    def toc_row(target_id, title, subtitle, page_no, is_major=False):
        cls = "toc-row major" if is_major else "toc-row minor"
        sub_html = f'<span class="toc-sub">{subtitle}</span>' if subtitle else ''
        return f"""
        <a href="#{target_id}" class="{cls}">
          <span class="toc-left">
            <span class="toc-title">{title}</span>
            {sub_html}
          </span>
          <span class="toc-dots"></span>
          <span class="toc-pg">หน้า {page_no}</span>
        </a>
        """

    toc_body = f"""
      <div class="section-banner">
        <div class="sb-kicker">INTERACTIVE TABLE OF CONTENTS</div>
        <h2 class="sb-title">สารบัญ <span class="sb-hint">(กดจิ้มที่หัวข้อเพื่อกระโดดไปหน้านั้นได้ทันที)</span></h2>
      </div>

      <div class="toc-group">
        <div class="toc-group-label">ส่วนเนื้อหาและแบบฝึกหัด</div>
        {toc_row("p1-theory", "บทที่ 1 : ทบทวนพื้นฐานความน่าจะเป็น", "แนวคิด P(E) = n(E)/n(S) • 3 กฎทอง • ตัวอย่างอุ่นเครื่อง", p1_theory_pg, True)}
        {toc_row("p1-ex-pg-1", "แบบฝึกหัด บทที่ 1 : ข้อ 1 – 9", "เรียงแถวตรง, หยิบพร้อมกัน/ไม่ใส่คืน, แบ่งกลุ่ม, วงกลม, บัตรตัวเลข", p1_ex_start_pg, False)}
        {toc_row("p1-ex-pg-4", "แบบฝึกหัด บทที่ 1 : ข้อ 10 – 18", "ลูกเต๋า, ลำดับเลขคณิต, ของชำรุด, หยิบใส่คืน", p1_ex_start_pg + 3, False)}
        {toc_row("p1-ex-pg-7", "แบบฝึกหัด บทที่ 1 : ข้อ 19 – 26", "ถุงเท้า, แก้สมการหา n, เรขาคณิต, แจกของ, โยนเหรียญฟีโบนัชชี", p1_ex_start_pg + 6, False)}
      </div>

      <div class="toc-group">
        {toc_row("p2-theory-1", "บทที่ 2 : ความน่าจะเป็นกับเซต", "การแปลงเหตุการณ์เป็นเซต และแผนภาพเวนน์แบบจำนวนสมาชิก", p2_theory_pg, True)}
        {toc_row("p2-theory-2", "สูตร Inclusive–Exclusive, เหตุการณ์อิสระ และแผนภาพเวนน์แบบความน่าจะเป็น", "สูตร 2 เซต/3 เซต + เติมเศษส่วนลงวงกลมให้รวมกันได้ 1", p2_theory_pg + 1, False)}
        {toc_row("p2-theory-3", "เหตุการณ์เติมเต็ม (Complement) และกฎเดอมอร์แกนยอดฮิต", "P(E′) = 1 − P(E) พร้อมทริคลัดสำหรับข้อสอบ", p2_theory_pg + 2, False)}
        {toc_row("p2-ex-pg-1", "แบบฝึกหัด บทที่ 2 : ข้อ 1 – 11", "โจทย์ประยุกต์แผนภาพเวนน์ 2–3 วง และสมบัติความน่าจะเป็นของเซต", p2_ex_start_pg, False)}
      </div>

      <div class="toc-group">
        <div class="toc-group-label">ส่วนเฉลยคำตอบและวิธีทำละเอียด</div>
        {toc_row("quick-key", "เฉลยคำตอบอย่างย่อ (Quick Answer Key)", "ตรวจคำตอบไวครบทั้ง 37 ข้อ (กดที่แต่ละข้อเพื่อดูเฉลยละเอียดได้ทันที)", quick_key_pg, True)}
        {toc_row("p1-sol-pg-1", "เฉลยแบบละเอียด บทที่ 1 (ข้อ 1 – 26)", "อธิบายวิธีทำทีละขั้นแบบเข้าใจง่าย พร้อมจุดควรระวัง", p1_sol_start_pg, True)}
        {toc_row("p2-sol-pg-1", "เฉลยแบบละเอียด บทที่ 2 (ข้อ 1 – 11)", "แนวคิดวาดเวนน์ + วิธีลัดเดอมอร์แกน ครบทุกข้อ", p2_sol_start_pg, True)}
      </div>

      <div class="tip-card" style="margin-top: 14px;">
        <div class="tip-title">วิธีใช้งานไฟล์นี้ให้คุ้มที่สุด</div>
        <p>
          • <b>จากหน้าสารบัญ:</b> แตะชื่อบทหรือช่วงข้อที่ต้องการ ระบบจะพาไปหน้านั้นทันที<br>
          • <b>จากหน้าแบบฝึกหัด:</b> มองที่ <b>มุมซ้ายล่าง</b> จะมีปุ่มลิงก์กดไปดู <b>เฉลยคำตอบย่อ</b> หรือ <b>เฉลยละเอียดเฉพาะข้อ</b> บนหน้านั้นได้เลย<br>
          • <b>จากหน้าเฉลย:</b> กดปุ่ม <b>↩ กลับหน้าโจทย์</b> เพื่อกระโดดกลับมาทำข้อถัดไปได้แบบไม่ต้องเลื่อนหาเอง
        </p>
      </div>
    """
    pages_html.append(render_page(
        "toc", 2, "สารบัญ", toc_body,
        '<a href="#cover" class="nav-pill">← หน้าปก</a><a href="#p1-theory" class="nav-pill primary">เริ่มบทที่ 1 →</a>',
        show_watermark=True
    ))

    # --------------------------------------------------------------------------
    # PAGE 3: PART 1 THEORY (ทบทวนพื้นฐาน)
    # --------------------------------------------------------------------------
    p1_theory_body = f"""
      <div class="chapter-hero">
        <div class="ch-tag">บทที่ 1</div>
        <h2 class="ch-title">ทบทวนพื้นฐานความน่าจะเป็น</h2>
        <p class="ch-lead">เรื่องนี้จริง ๆ มีหัวใจอยู่แค่ประโยคเดียวคือ <b>“โอกาสที่เราอยากได้ หารด้วย โอกาสที่เป็นไปได้ทั้งหมด”</b></p>
      </div>

      <div class="formula-hero">
        <div class="fh-eq">{m("P(E)  =  " + frac("n(E)", "n(S)"))}</div>
        <div class="fh-meta">
          <div><b>{m("n(E)")}</b> = จำนวนวิธีที่ “เราอยากให้เกิด” (เหตุการณ์ที่สนใจ)</div>
          <div><b>{m("n(S)")}</b> = จำนวนวิธีที่ “เกิดขึ้นได้ทั้งหมด” (แซมเปิลสเปซ)</div>
          <div class="fh-note">ค่าความน่าจะเป็นจะอยู่ระหว่าง <b>0</b> (ไม่มีทางเกิด) ถึง <b>1</b> (เกิดขึ้นชัวร์ 100%) เสมอ</div>
        </div>
      </div>

      <h3 class="sub-h3">3 กฎทองที่ต้องเช็กทุกครั้งก่อนลงมือคำนวณ</h3>
      <div class="three-col">
        <div class="mini-rule">
          <div class="mr-badge">กฎที่ 1</div>
          <div class="mr-title">สนลำดับไหม?</div>
          <p>
            • <b>หยิบพร้อมกัน / เลือกเป็นกลุ่ม</b> → ไม่สนลำดับ ใช้ <b>{m("C(n, r) = " + comb_sym("n", "r"))}</b><br>
            • <b>เรียงแถวตรง / หยิบทีละชิ้นระบุตำแหน่ง</b> → สนลำดับ ใช้หลักการคูณหรือ <b>{m("P(n, r)")}</b>
          </p>
        </div>
        <div class="mini-rule">
          <div class="mr-badge">กฎที่ 2</div>
          <div class="mr-title">ใส่คืนหรือเปล่า?</div>
          <p>
            • <b>ไม่ใส่คืน:</b> ตัวส่วนจะลดลงทีละ 1 ทุกครั้งที่หยิบ (ของในกล่องน้อยลงเรื่อยๆ)<br>
            • <b>ใส่คืน:</b> ตัวส่วนเท่าเดิมทุกรอบ โอกาสแต่ละครั้งคงที่และเป็นอิสระต่อกัน
          </p>
        </div>
        <div class="mini-rule">
          <div class="mr-badge">กฎที่ 3</div>
          <div class="mr-title">เจอ “อย่างน้อย 1”</div>
          <p>
            ถ้าต้องแยกนับหลายกรณีจนตาลาย ให้กลับข้างไปนับ <b>“กรณีตรงข้าม (ไม่ได้เลย)”</b> แล้วเอา <b>1 ลบออก</b><br>
            {m("P(อย่างน้อย 1) = 1 − P(ไม่ได้เลย)")}
          </p>
        </div>
      </div>

      <div class="warn-strip">
        <b>จุดที่คนพลาดบ่อยมาก:</b> ของที่เหมือนกันในชีวิตจริง (เช่น ลูกบอลสีขาว 4 ลูก หรือถุงเท้าสีดำ 3 คู่) เวลาคิดความน่าจะเป็นต้องมองว่า <b>ทุกชิ้นแตกต่างกันหมด</b> (เหมือนแปะเบอร์ 1, 2, 3 ไว้) เพื่อให้ทุกกรณีใน {m("n(S)")} มีโอกาสเกิดขึ้นเท่ากันจริง ๆ
      </div>

      <h3 class="sub-h3">ตัวอย่างอุ่นเครื่องก่อนลุยแบบฝึกหัด</h3>
      <div class="example-box">
        <div class="ex-label">ตัวอย่างที่ 1 · หยิบพร้อมกัน + คิดกรณีตรงข้าม</div>
        <p class="ex-q">กล่องดินสอมีปากกาสีน้ำเงิน 4 ด้าม และสีแดง 2 ด้าม สุ่มหยิบพร้อมกัน 2 ด้าม จงหาความน่าจะเป็นที่จะได้ปากกาสีแดงอย่างน้อย 1 ด้าม</p>
        <div class="ex-sol">
          <b>วิธีคิดแบบไว:</b> ทั้งหมดมี 6 ด้าม หยิบ 2 ด้ามได้ {m("n(S) = " + comb_sym("6", "2") + " = 15")} วิธี<br>
          เจอคำว่า “อย่างน้อย 1 ด้าม” → คิดกรณีตรงข้ามคือ <b>ไม่ได้สีแดงเลย (ได้สีน้ำเงินทั้ง 2 ด้าม)</b> ได้ {m(comb_sym("4", "2") + " = 6")} วิธี<br>
          ดังนั้น {m("P(ได้สีแดงอย่างน้อย 1 ด้าม) = 1 − " + frac("6", "15") + " = " + frac("9", "15") + " = " + frac("3", "5"))}
        </div>
      </div>

      <div class="example-box" style="margin-top:8px;">
        <div class="ex-label">ตัวอย่างที่ 2 · หยิบทีละชิ้นแบบไม่ใส่คืน</div>
        <p class="ex-q">จากกล่องดินสอเดิม (น้ำเงิน 4 ด้าม, แดง 2 ด้าม) ถ้าสุ่มหยิบทีละด้าม 2 ครั้งโดยไม่ใส่คืน ความน่าจะเป็นที่ด้ามแรกได้สีน้ำเงิน และด้ามที่สองได้สีแดงเท่ากับเท่าใด</p>
        <div class="ex-sol">
          <b>วิธีคิด:</b> ระบุลำดับชัดเจน คูณโอกาสทีละรอบได้เลย → รอบแรกหยิบน้ำเงินได้ {m(frac("4", "6"))} (เหลือ 5 ด้าม) รอบสองหยิบแดงได้ {m(frac("2", "5"))}<br>
          ดังนั้น {m("P(น้ำเงิน แล้ว แดง) = " + frac("4", "6") + " × " + frac("2", "5") + " = " + frac("8", "30") + " = " + frac("4", "15"))}
        </div>
      </div>
    """
    pages_html.append(render_page(
        "p1-theory", p1_theory_pg, "บทที่ 1 : ทบทวนพื้นฐาน", p1_theory_body,
        '<a href="#toc" class="nav-pill">↑ สารบัญ</a><a href="#p1-ex-pg-1" class="nav-pill primary">ไปแบบฝึกหัด บทที่ 1 →</a>'
    ))

    # --------------------------------------------------------------------------
    # PAGES 4..12: PART 1 EXERCISES (26 questions)
    # --------------------------------------------------------------------------
    for idx, chunk in enumerate(p1_ex_chunks):
        pg_num = p1_ex_start_pg + idx
        pid = f"p1-ex-pg-{idx+1}"
        is_first = (idx == 0)
        q_start, q_end = chunk[0]["num"], chunk[-1]["num"]

        header_banner = ""
        if is_first:
            header_banner = """
            <div class="ex-section-head">
              <div class="esh-badge">แบบฝึกหัด บทที่ 1</div>
              <div class="esh-title">ทบทวนพื้นฐานความน่าจะเป็น (26 ข้อ)</div>
              <div class="esh-sub">ลองทำเองก่อนนะ • ติดข้อไหนกดลิงก์มุมซ้ายล่างไปดูเฉลยของข้อนั้นได้เลย</div>
            </div>
            """

        # Calculate generous scratch space per question (more space if 2 questions on page)
        space_cls = "q-card spacious" if len(chunk) == 2 else "q-card normal"
        cards = []
        for q in chunk:
            cards.append(f"""
            <div class="{space_cls}" id="q-p1-{q['num']}">
              <div class="q-head">
                <span class="q-num">ข้อ {q['num']}</span>
                <span class="q-tag">{q['tag']}</span>
              </div>
              <div class="q-body">{q['body']}</div>
              <div class="q-work-area"></div>
            </div>
            """)

        # Bottom-left hyperlinks to exact solutions of the questions on this page!
        sol_pills = "".join(
            f'<a href="#sol-p1-{q["num"]}" class="nav-pill sol">เฉลยข้อ {q["num"]}</a>'
            for q in chunk
        )
        left_links = (
            '<span class="nav-label">ไปหน้าเฉลย:</span>'
            + sol_pills
            + '<a href="#quick-key" class="nav-pill subtle">คำตอบย่อ</a>'
            + '<a href="#toc" class="nav-pill subtle">สารบัญ</a>'
        )

        pages_html.append(render_page(
            pid, pg_num, f"แบบฝึกหัด บทที่ 1 (ข้อ {q_start}–{q_end})",
            header_banner + '<div class="q-stack">' + "".join(cards) + '</div>',
            left_links
        ))

    # --------------------------------------------------------------------------
    # PAGES 13..15: PART 2 THEORY (ความน่าจะเป็นกับเซต)
    # --------------------------------------------------------------------------
    p2_t1_body = f"""
      <div class="chapter-hero">
        <div class="ch-tag">บทที่ 2</div>
        <h2 class="ch-title">ความน่าจะเป็นกับเซต</h2>
        <p class="ch-lead">เพราะสูตร {m("P(E) = " + frac("n(E)", "n(S)"))} ก็คือการนับ <b>“จำนวนสมาชิกของเซต”</b> ทุกเครื่องมือในเรื่องเซตจึงเอามาใช้ได้ทั้งหมด</p>
      </div>

      <h3 class="sub-h3">แปลสัญลักษณ์เซตให้เข้าใจง่าย</h3>
      <p class="prose">
        สมมติสุ่มถามเพื่อน 1 คนในห้องว่าชอบเครื่องดื่มอะไร โดยให้ <b>{m("E<sub>1</sub>")}</b> = เหตุการณ์ที่ “ชอบชาไข่มุก” และ <b>{m("E<sub>2</sub>")}</b> = เหตุการณ์ที่ “ชอบกาแฟ” เราจะเอามาผสมกันได้ 4 แบบหลักๆ ดังนี้:
      </p>

      {svg_venn_ops()}

      <h3 class="sub-h3" style="margin-top:12px;">วิธีใช้แผนภาพเวนน์ (แบบเติมจำนวนคน)</h3>
      <div class="example-box">
        <div class="ex-label">ตัวอย่างที่ 1 · เติมจำนวนคนลงแผนภาพเวนน์แล้วหารด้วยทั้งหมด</div>
        <p class="ex-q">
          สำรวจนักเรียน 50 คน พบว่าเล่นแบดมินตัน 24 คน ว่ายน้ำ 20 คน และไม่เล่นทั้งสองกีฬาเลย 14 คน
          ถ้าสุ่มนักเรียนมา 1 คน จงหาความน่าจะเป็นที่จะได้นักเรียนที่ <b>ว่ายน้ำ แต่ไม่เล่นแบดมินตัน</b>
        </p>
        <div class="ex-split">
          <div class="ex-split-svg">{svg_venn_example_counts()}</div>
          <div class="ex-split-text">
            <b>วิธีทำแบบค่อยๆ แกะทีละช่อง:</b><br>
            1) สมมติให้คนที่เล่น <b>ทั้งสองอย่าง</b> มี {m("x")} คน<br>
            2) แบดมินตันอย่างเดียว = {m("24 − x")} คน | ว่ายน้ำอย่างเดียว = {m("20 − x")} คน<br>
            3) จับทุกช่องรวมกันต้องได้ 50 คนพอดี:<br>
            <div class="eq-line">{m("(24 − x) + x + (20 − x) + 14  =  50")}</div>
            <div class="eq-line">{m("58 − x  =  50   ⇒   x  =  8")} คน</div>
            4) ดังนั้นคนที่ <b>ว่ายน้ำอย่างเดียว</b> = {m("20 − 8 = 12")} คน<br>
            <div class="ans-highlight">ตอบ: {m("P(ว่ายน้ำ แต่ไม่เล่นแบดมินตัน)  =  " + frac("12", "50") + "  =  " + frac("6", "25"))}</div>
          </div>
        </div>
      </div>

      <div class="tip-card" style="margin-top:10px;">
        <div class="tip-title">ทริคจำง่ายเวลาวาดแผนภาพเวนน์</div>
        <p>ให้เริ่มเติมเลขจาก <b>“ช่องตรงกลางสุด (ที่ซ้ำกันมากที่สุด)”</b> เสมอ ถ้ายังไม่รู้เลขตรงกลาง ให้ตั้งตัวแปร {m("x")} ไว้ตรงกลางก่อน แล้วค่อยๆ ลบไล่ออกไปด้านนอก จะไม่สับสนและไม่นับซ้ำแน่นอน</p>
      </div>
    """
    pages_html.append(render_page(
        "p2-theory-1", p2_theory_pg, "บทที่ 2 : ความน่าจะเป็นกับเซต", p2_t1_body,
        '<a href="#toc" class="nav-pill">↑ สารบัญ</a><a href="#p2-theory-2" class="nav-pill primary">หน้าถัดไป (สูตร & เวนน์) →</a>'
    ))

    p2_t2_body = f"""
      <h3 class="sub-h3" style="margin-top:0;">สูตร Inclusive–Exclusive (รวมแล้วหักส่วนซ้ำ)</h3>
      <p class="prose">ในเรื่องความน่าจะเป็น เราไม่ต้องรู้จำนวนคนก็ได้ แค่รู้ค่าความน่าจะเป็นก็ใช้สูตรเดียวกันกับเรื่องเซตได้เลย:</p>

      <div class="formula-box">
        <div class="fb-row">{m("P(E<sub>1</sub> ∪ E<sub>2</sub>)  =  P(E<sub>1</sub>) + P(E<sub>2</sub>) − P(E<sub>1</sub> ∩ E<sub>2</sub>)")}</div>
        <div class="fb-row">{m("P(E<sub>1</sub> − E<sub>2</sub>)  =  P(E<sub>1</sub>) − P(E<sub>1</sub> ∩ E<sub>2</sub>)")}</div>
        <div class="fb-row">{m("P(E<sub>1</sub> ∪ E<sub>2</sub> ∪ E<sub>3</sub>)  =  P(E<sub>1</sub>) + P(E<sub>2</sub>) + P(E<sub>3</sub>) − P(E<sub>1</sub>∩E<sub>2</sub>) − P(E<sub>1</sub>∩E<sub>3</sub>) − P(E<sub>2</sub>∩E<sub>3</sub>) + P(E<sub>1</sub>∩E<sub>2</sub>∩E<sub>3</sub>)")}</div>
      </div>

      <div class="info-pill-row">
        <b>เหตุการณ์อิสระต่อกัน (Independent Events) คืออะไร?</b>
        คือเหตุการณ์สองอย่างที่เกิดหรือไม่เกิด <i>ไม่ส่งผลกระทบต่อโอกาสของอีกฝ่ายเลย</i> (เช่น โยนเหรียญพร้อมทอยลูกเต๋า)
        เมื่อโจทย์บอกว่า {m("E<sub>1</sub>")} และ {m("E<sub>2</sub>")} อิสระต่อกัน จะจับมาคูณกันได้ทันที: &nbsp;
        <span class="inline-badge">{m("P(E<sub>1</sub> ∩ E<sub>2</sub>) = P(E<sub>1</sub>) · P(E<sub>2</sub>)")}</span>
      </div>

      <div class="example-box">
        <div class="ex-label">ตัวอย่างที่ 2 · ใช้สูตรกับเหตุการณ์อิสระต่อกัน</div>
        <p class="ex-q">กำหนดให้ {m("P(E<sub>1</sub>) = 0.3")} และ {m("P(E<sub>2</sub>) = 0.5")} โดยที่ {m("E<sub>1</sub>")} และ {m("E<sub>2</sub>")} เป็นอิสระต่อกัน จงหา {m("P(E<sub>1</sub>′), P(E<sub>2</sub>′), P(E<sub>1</sub> ∩ E<sub>2</sub>), P(E<sub>1</sub> ∪ E<sub>2</sub>)")} และ {m("P(E<sub>1</sub> − E<sub>2</sub>)")}</p>
        <div class="ex-sol">
          • {m("P(E<sub>1</sub>′) = 1 − 0.3 = 0.7")} &nbsp;&nbsp;|&nbsp;&nbsp; {m("P(E<sub>2</sub>′) = 1 − 0.5 = 0.5")}<br>
          • เพราะเป็นอิสระต่อกัน: {m("P(E<sub>1</sub> ∩ E<sub>2</sub>) = P(E<sub>1</sub>) · P(E<sub>2</sub>) = 0.3 × 0.5 = 0.15")}<br>
          • {m("P(E<sub>1</sub> ∪ E<sub>2</sub>) = 0.3 + 0.5 − 0.15 = 0.65")}<br>
          • {m("P(E<sub>1</sub> − E<sub>2</sub>) = 0.3 − 0.15 = 0.15")}
        </div>
      </div>

      <h3 class="sub-h3" style="margin-top:12px;">เติม “ความน่าจะเป็น” ลงแผนภาพเวนน์โดยตรง</h3>
      <p class="prose">ไม่จำเป็นต้องรู้จำนวนคนทั้งหมด เราสามารถใส่ตัวเลขความน่าจะเป็นลงแต่ละช่องในแผนภาพเวนน์ได้เลย โดยมีกฎเหล็กข้อเดียวคือ <b>ทุกช่องในกรอบบวกกันต้องเท่ากับ 1 เสมอ</b></p>

      <div class="example-box">
        <div class="ex-label">ตัวอย่างที่ 3 · เติมความน่าจะเป็นลงแผนภาพเวนน์</div>
        <p class="ex-q">
          จากการสุ่มสัมภาษณ์วัยรุ่นกลุ่มหนึ่ง พบว่าความน่าจะเป็นที่จะได้คนชอบดูหนังเท่ากับ {frac("1", "2")}, ชอบฟังเพลงเท่ากับ {frac("2", "5")}
          และไม่ชอบทั้งดูหนังและฟังเพลงเท่ากับ {frac("1", "4")} ถ้าสุ่มมา 1 คน จงหาความน่าจะเป็นที่จะได้คนชอบ <b>ฟังเพลง แต่ไม่ชอบดูหนัง</b>
        </p>
        <div class="ex-split">
          <div class="ex-split-svg">{svg_venn_example_probs()}</div>
          <div class="ex-split-text">
            <b>วิธีทำ:</b> ให้ส่วนซ้ำตรงกลางเท่ากับ {m("x")} แล้วจับทุกช่องบวกกันให้เท่ากับ 1:<br>
            <div class="eq-line">{m("(" + frac("1", "2") + " − x) + x + (" + frac("2", "5") + " − x) + " + frac("1", "4") + "  =  1")}</div>
            <div class="eq-line">{m("x  =  " + frac("1", "2") + " + " + frac("2", "5") + " + " + frac("1", "4") + " − 1  =  " + frac("10 + 8 + 5 − 20", "20") + "  =  " + frac("3", "20"))}</div>
            ดังนั้น ชอบฟังเพลงอย่างเดียว = {m(frac("2", "5") + " − " + frac("3", "20") + " = " + frac("8 − 3", "20") + " = " + frac("5", "20") + " = " + frac("1", "4"))}
            <div class="ans-highlight">ตอบ: {m(frac("1", "4"))} (หรือ 0.25)</div>
          </div>
        </div>
      </div>
    """
    pages_html.append(render_page(
        "p2-theory-2", p2_theory_pg + 1, "บทที่ 2 : ความน่าจะเป็นกับเซต", p2_t2_body,
        '<a href="#toc" class="nav-pill">↑ สารบัญ</a><a href="#p2-theory-1" class="nav-pill">← หน้าก่อน</a><a href="#p2-theory-3" class="nav-pill primary">หน้าถัดไป (คอมพลีเมนต์) →</a>'
    ))

    p2_t3_body = f"""
      <h3 class="sub-h3" style="margin-top:0;">เหตุการณ์เติมเต็ม (Complement) คู่ตรงข้ามที่บวกกันได้ 1 เสมอ</h3>
      <p class="prose">
        ในเมื่อทุกความเป็นไปได้ในจักรวาลรวมกันต้องเท่ากับ <b>1 (100%)</b> ถ้าเราอยากรู้โอกาสที่เรื่องหนึ่งจะ <b>“ไม่เกิด”</b>
        ก็แค่เอา 1 ตั้งแล้วลบด้วยโอกาสที่มันจะเกิดได้เลย
      </p>

      <div class="formula-hero compact">
        <div class="fh-eq">{m("P(E′)  =  1 − P(E)")}</div>
        <div class="fh-meta">
          <div>• โอกาสสอบตก = {frac("2", "7")} &nbsp;→&nbsp; โอกาสสอบผ่าน = {m("1 − " + frac("2", "7") + " = " + frac("5", "7"))}</div>
          <div>• โอกาสสุ่มกาชาได้ตัวแรร์ = 0.03 &nbsp;→&nbsp; โอกาสเกลือ (ไม่ได้) = {m("1 − 0.03 = 0.97")}</div>
          <div>• โอกาสฝนตกวันนี้ = 35% &nbsp;→&nbsp; โอกาสฝนไม่ตก = {m("100% − 35% = 65%")}</div>
        </div>
      </div>

      <h3 class="sub-h3" style="margin-top:14px;">3 สูตรลัดเปลี่ยนรูปเซต (เจอบ่อยมากในข้อสอบ A-Level / PAT 1)</h3>
      <p class="prose">ข้อสอบชอบเขียนสัญลักษณ์คอมพลีเมนต์ให้ดูงงๆ เพื่อหลอกเรา ถ้ารู้วิธีแปล 3 ตัวนี้ จะทำข้อสอบไวขึ้นเป็นเท่าตัว</p>

      <div class="cheat-grid">
        <div class="cheat-card">
          <div class="cc-formula">{m("P(A′ ∩ B′) = 1 − P(A ∪ B)")}</div>
          <div class="cc-explain">
            <b>ความหมาย:</b> “ไม่เอา A และไม่เอา B” ก็คือ <b>พื้นที่ข้างนอกวงกลมทั้งสองวง</b><br>
            วิธีหาไวสุด = เอา 1 ลบด้วยพื้นที่ในวงกลมทั้งหมด {m("P(A ∪ B)")}
          </div>
        </div>
        <div class="cheat-card">
          <div class="cc-formula">{m("P(A ∪ B′) = 1 − P(B − A)")}</div>
          <div class="cc-explain">
            <b>ความหมาย:</b> ระบายวง A ทั้งวง รวมกับทุกอย่างที่อยู่นอก B → จะเหลือช่องว่างที่ไม่ได้ระบายอยู่แค่ช่องเดียวคือ <b>เสี้ยว B อย่างเดียว ({m("B − A")})</b>!
          </div>
        </div>
        <div class="cheat-card">
          <div class="cc-formula">{m("P(A′ ∪ B) = 1 − P(A − B)")}</div>
          <div class="cc-explain">
            <b>ความหมาย:</b> สลับฝั่งกันกับสูตรบน ระบายวง B ทั้งวง รวมกับทุกอย่างที่อยู่นอก A → จะเว้นว่างไว้แค่ <b>เสี้ยว A อย่างเดียว ({m("A − B")})</b>!
          </div>
        </div>
      </div>

      <div class="example-box" style="margin-top:14px;">
        <div class="ex-label">ตัวอย่างที่ 4 · ลองใช้สูตรลัดจบใน 2 บรรทัด</div>
        <p class="ex-q">กำหนดให้ {m("P(A) = 0.5, P(B) = 0.4")} และ {m("P(A ∩ B) = 0.15")} จงหา {m("P(A′ ∩ B′)")} และ {m("P(A ∪ B′)")}</p>
        <div class="ex-sol">
          1) หา {m("P(A ∪ B) = 0.5 + 0.4 − 0.15 = 0.75")} → จะได้ <b>{m("P(A′ ∩ B′) = 1 − 0.75 = 0.25")}</b><br>
          2) หาเสี้ยว B อย่างเดียว {m("P(B − A) = P(B) − P(A ∩ B) = 0.4 − 0.15 = 0.25")} → จะได้ <b>{m("P(A ∪ B′) = 1 − 0.25 = 0.75")}</b>
        </div>
      </div>

      <div class="ready-banner">
        <div>
          <div class="rb-title">พร้อมลุยแบบฝึกหัด บทที่ 2 แล้วหรือยัง?</div>
          <div class="rb-sub">มีทั้งหมด 11 ข้อ ค่อยๆ ไล่จากง่ายไปแนวข้อสอบจริง (A-Level / O-NET / PAT 1)</div>
        </div>
        <a href="#p2-ex-pg-1" class="rb-btn">ไปทำแบบฝึกหัดเลย →</a>
      </div>
    """
    pages_html.append(render_page(
        "p2-theory-3", p2_theory_pg + 2, "บทที่ 2 : ความน่าจะเป็นกับเซต", p2_t3_body,
        '<a href="#toc" class="nav-pill">↑ สารบัญ</a><a href="#p2-theory-2" class="nav-pill">← หน้าก่อน</a><a href="#p2-ex-pg-1" class="nav-pill primary">ไปแบบฝึกหัด บทที่ 2 →</a>'
    ))

    # --------------------------------------------------------------------------
    # PAGES 16..19: PART 2 EXERCISES (11 questions)
    # --------------------------------------------------------------------------
    for idx, chunk in enumerate(p2_ex_chunks):
        pg_num = p2_ex_start_pg + idx
        pid = f"p2-ex-pg-{idx+1}"
        is_first = (idx == 0)
        q_start, q_end = chunk[0]["num"], chunk[-1]["num"]

        header_banner = ""
        if is_first:
            header_banner = """
            <div class="ex-section-head">
              <div class="esh-badge">แบบฝึกหัด บทที่ 2</div>
              <div class="esh-title">ความน่าจะเป็นกับเซต (11 ข้อ)</div>
              <div class="esh-sub">วาดแผนภาพเวนน์ควบคู่ไปด้วยจะเห็นภาพง่ายขึ้นเยอะ • กดลิงก์มุมซ้ายล่างเพื่อดูเฉลยเฉพาะข้อได้ทันที</div>
            </div>
            """

        space_cls = "q-card spacious" if len(chunk) == 2 else "q-card normal"
        cards = []
        for q in chunk:
            cards.append(f"""
            <div class="{space_cls}" id="q-p2-{q['num']}">
              <div class="q-head">
                <span class="q-num">ข้อ {q['num']}</span>
                <span class="q-tag">{q['tag']}</span>
              </div>
              <div class="q-body">{q['body']}</div>
              <div class="q-work-area"></div>
            </div>
            """)

        sol_pills = "".join(
            f'<a href="#sol-p2-{q["num"]}" class="nav-pill sol">เฉลยข้อ {q["num"]}</a>'
            for q in chunk
        )
        left_links = (
            '<span class="nav-label">ไปหน้าเฉลย:</span>'
            + sol_pills
            + '<a href="#quick-key" class="nav-pill subtle">คำตอบย่อ</a>'
            + '<a href="#toc" class="nav-pill subtle">สารบัญ</a>'
        )

        pages_html.append(render_page(
            pid, pg_num, f"แบบฝึกหัด บทที่ 2 (ข้อ {q_start}–{q_end})",
            header_banner + '<div class="q-stack">' + "".join(cards) + '</div>',
            left_links
        ))

    # --------------------------------------------------------------------------
    # PAGE 20: QUICK ANSWER KEY (เฉลยคำตอบอย่างย่อ)
    # --------------------------------------------------------------------------
    p1_key_cells = "".join(
        f'<a href="#sol-p1-{q["num"]}" class="key-cell"><span class="kc-num">{q["num"]}.</span><span class="kc-ans">{q["short_ans"]}</span></a>'
        for q in PART1_QUESTIONS
    )
    p2_key_cells = "".join(
        f'<a href="#sol-p2-{q["num"]}" class="key-cell"><span class="kc-num">{q["num"]}.</span><span class="kc-ans">{q["short_ans"]}</span></a>'
        for q in PART2_QUESTIONS
    )

    quick_key_body = f"""
      <div class="section-banner key-banner">
        <div class="sb-kicker">QUICK ANSWER KEY</div>
        <h2 class="sb-title">เฉลยคำตอบอย่างย่อ <span class="sb-hint">(กดที่แต่ละข้อเพื่อกระโดดไปดูเฉลยแบบละเอียดได้ทันที)</span></h2>
      </div>

      <div class="key-section">
        <div class="key-sec-head">
          <span>บทที่ 1 : ทบทวนพื้นฐาน (26 ข้อ)</span>
          <a href="#p1-sol-pg-1" class="key-jump">ดูเฉลยละเอียด บทที่ 1 →</a>
        </div>
        <div class="key-grid cols-4">
          {p1_key_cells}
        </div>
      </div>

      <div class="key-section" style="margin-top:16px;">
        <div class="key-sec-head">
          <span>บทที่ 2 : ความน่าจะเป็นกับเซต (11 ข้อ)</span>
          <a href="#p2-sol-pg-1" class="key-jump">ดูเฉลยละเอียด บทที่ 2 →</a>
        </div>
        <div class="key-grid cols-3">
          {p2_key_cells}
        </div>
      </div>

      <div class="tip-card" style="margin-top:14px;">
        <div class="tip-title">เช็กคำตอบเสร็จแล้ว อยากรู้ที่มาของข้อไหน?</div>
        <p>ไม่ต้องไถหาให้เสียเวลา <b>กดจิ้มที่กล่องคำตอบของข้อนั้นด้านบน</b> ระบบจะพาไปหน้า <b>เฉลยแบบละเอียด</b> ที่มีคำอธิบายทีละขั้นทันที</p>
      </div>
    """
    pages_html.append(render_page(
        "quick-key", quick_key_pg, "เฉลยคำตอบอย่างย่อ", quick_key_body,
        '<a href="#toc" class="nav-pill">↑ สารบัญ</a><a href="#p1-sol-pg-1" class="nav-pill primary">เฉลยละเอียด บทที่ 1 →</a><a href="#p2-sol-pg-1" class="nav-pill">เฉลยละเอียด บทที่ 2 →</a>'
    ))

    # --------------------------------------------------------------------------
    # PAGES 21..30: PART 1 DETAILED SOLUTIONS
    # --------------------------------------------------------------------------
    for idx, chunk in enumerate(p1_sol_chunks):
        pg_num = p1_sol_start_pg + idx
        pid = f"p1-sol-pg-{idx+1}"
        q_start, q_end = chunk[0]["num"], chunk[-1]["num"]

        banner = ""
        if idx == 0:
            banner = """
            <div class="ex-section-head sol-head">
              <div class="esh-badge">เฉลยแบบละเอียด · บทที่ 1</div>
              <div class="esh-title">ทบทวนพื้นฐานความน่าจะเป็น (ข้อ 1 – 26)</div>
            </div>
            """

        sol_cards = []
        for q in chunk:
            back_pg = ex_page_of_p1[q["num"]]
            sol_cards.append(f"""
            <div class="sol-card" id="sol-p1-{q['num']}">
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

        first_back = ex_page_of_p1[chunk[0]["num"]]
        left_links = (
            f'<a href="#{first_back}" class="nav-pill primary">↩ กลับหน้าโจทย์ข้อ {q_start}–{q_end}</a>'
            '<a href="#quick-key" class="nav-pill">เฉลยคำตอบย่อ</a>'
            '<a href="#toc" class="nav-pill subtle">สารบัญ</a>'
        )
        pages_html.append(render_page(
            pid, pg_num, f"เฉลยละเอียด บทที่ 1 (ข้อ {q_start}–{q_end})",
            banner + '<div class="sol-stack">' + "".join(sol_cards) + '</div>',
            left_links
        ))

    # --------------------------------------------------------------------------
    # PAGES 31..34: PART 2 DETAILED SOLUTIONS
    # --------------------------------------------------------------------------
    for idx, chunk in enumerate(p2_sol_chunks):
        pg_num = p2_sol_start_pg + idx
        pid = f"p2-sol-pg-{idx+1}"
        q_start, q_end = chunk[0]["num"], chunk[-1]["num"]

        banner = ""
        if idx == 0:
            banner = """
            <div class="ex-section-head sol-head">
              <div class="esh-badge">เฉลยแบบละเอียด · บทที่ 2</div>
              <div class="esh-title">ความน่าจะเป็นกับเซต (ข้อ 1 – 11)</div>
            </div>
            """

        sol_cards = []
        for q in chunk:
            back_pg = ex_page_of_p2[q["num"]]
            sol_cards.append(f"""
            <div class="sol-card" id="sol-p2-{q['num']}">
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

        first_back = ex_page_of_p2[chunk[0]["num"]]
        left_links = (
            f'<a href="#{first_back}" class="nav-pill primary">↩ กลับหน้าโจทย์ข้อ {q_start}–{q_end}</a>'
            '<a href="#quick-key" class="nav-pill">เฉลยคำตอบย่อ</a>'
            '<a href="#toc" class="nav-pill subtle">สารบัญ</a>'
        )
        pages_html.append(render_page(
            pid, pg_num, f"เฉลยละเอียด บทที่ 2 (ข้อ {q_start}–{q_end})",
            banner + '<div class="sol-stack">' + "".join(sol_cards) + '</div>',
            left_links
        ))

    # --------------------------------------------------------------------------
    # Full HTML Document + CSS
    # --------------------------------------------------------------------------
    css = """
    @page {
      size: A4 portrait;
      margin: 0;
    }
    * { box-sizing: border-box; }
    html, body {
      margin: 0;
      padding: 0;
      background: #E2E8F0;
      font-family: "Sukhumvit Set", "Thonburi", -apple-system, BlinkMacSystemFont, sans-serif;
      color: #1E293B;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
      line-height: 1.55;
      font-size: 13.5px;
    }
    a { text-decoration: none; color: inherit; }

    /* Fixed A4 Page Container */
    .page {
      width: 210mm;
      height: 297mm;
      background: #FFFFFF;
      position: relative;
      overflow: hidden;
      page-break-after: always;
      break-after: page;
      display: flex;
      flex-direction: column;
      padding: 13mm 16mm 22mm 16mm;
    }
    .page:last-child {
      page-break-after: auto;
      break-after: auto;
    }

    /* Faint Centered Gray Watermark */
    .watermark {
      position: absolute;
      top: 50%;
      left: 50%;
      transform: translate(-50%, -50%) rotate(-28deg);
      font-size: 86px;
      font-weight: 700;
      letter-spacing: 5px;
      color: rgba(100, 116, 139, 0.068);
      pointer-events: none;
      user-select: none;
      z-index: 10;
      white-space: nowrap;
    }

    /* Running Header */
    .page-header {
      position: relative;
      z-index: 2;
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding-bottom: 6px;
      margin-bottom: 10px;
      border-bottom: 1.5px solid #E9DCF2;
      font-size: 11px;
      color: #64748B;
      flex-shrink: 0;
    }
    .ph-left {
      display: flex;
      align-items: center;
      gap: 6px;
      font-weight: 600;
      color: #33557A;
    }
    .brand-dot {
      width: 7px;
      height: 7px;
      border-radius: 50%;
      background: linear-gradient(135deg, #F472B6, #38BDF8);
      display: inline-block;
    }
    .ph-right {
      display: flex;
      align-items: center;
      gap: 8px;
      font-weight: 500;
    }
    .page-badge {
      background: linear-gradient(135deg, #F07FB0, #5BB6F0);
      color: #FFFFFF;
      font-weight: 700;
      font-size: 10.5px;
      padding: 1px 8px;
      border-radius: 10px;
    }

    /* Main Body */
    .page-body {
      position: relative;
      z-index: 2;
      flex: 1;
      display: flex;
      flex-direction: column;
    }

    /* Running Footer with Bottom-Left Hyperlinks & Bottom-Right QR */
    .page-footer {
      position: absolute;
      left: 16mm;
      right: 16mm;
      bottom: 6mm;
      height: 15.5mm;
      z-index: 3;
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      border-top: 1px solid #E6EBF5;
      padding-top: 4px;
    }
    .pf-left {
      display: flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 5px;
      padding-bottom: 2px;
      max-width: 132mm;
    }
    .nav-label {
      font-size: 10.5px;
      font-weight: 700;
      color: #64748B;
      margin-right: 2px;
    }
    .nav-pill {
      display: inline-block;
      font-size: 10.5px;
      font-weight: 600;
      padding: 2.5px 8px;
      border-radius: 999px;
      background: #F0F8FF;
      color: #256BA8;
      border: 1px solid #BAE0FA;
    }
    .nav-pill.primary {
      background: linear-gradient(95deg, #EC74A8 0%, #56B2EE 100%);
      color: #FFFFFF;
      border-color: transparent;
    }
    .nav-pill.sol {
      background: #FFF0F6;
      color: #BE3B78;
      border-color: #F7C2DA;
    }
    .nav-pill.subtle {
      background: #FFFFFF;
      color: #475569;
      border-color: #D6DFEB;
    }

    /* Bottom-Right QR Code Badge */
    .qr-box {
      display: flex;
      align-items: center;
      gap: 6px;
      background: #FFFFFF;
      border: 1px solid #DCE7F5;
      border-radius: 7px;
      padding: 2.5px 4px 2.5px 7px;
    }
    .qr-meta {
      text-align: right;
      line-height: 1.25;
    }
    .qr-brand {
      font-size: 9.5px;
      font-weight: 700;
      color: #C94584;
    }
    .qr-sub {
      font-size: 8.5px;
      color: #547494;
    }
    .qr-img {
      width: 13.5mm;
      height: 13.5mm;
      display: block;
      border-radius: 3px;
    }

    /* Math Typography */
    .math {
      font-family: "STIX Two Text", "Times New Roman", "Sukhumvit Set", serif;
      font-size: 1.03em;
      color: #0F172A;
    }
    .frac {
      display: inline-flex;
      flex-direction: column;
      align-items: center;
      vertical-align: middle;
      margin: 0 2px;
      line-height: 1.08;
      font-size: 0.9em;
      font-family: "STIX Two Text", "Times New Roman", "Sukhumvit Set", serif;
    }
    .frac .num {
      border-bottom: 1.1px solid currentColor;
      padding: 0 3px 1px 3px;
    }
    .frac .den {
      padding: 1px 3px 0 3px;
    }
    .binom {
      display: inline-flex;
      align-items: center;
      vertical-align: middle;
      margin: 0 1px;
      font-family: "STIX Two Text", "Times New Roman", serif;
    }
    .binom .b-paren {
      font-size: 1.6em;
      font-weight: 300;
      line-height: 1;
      transform: scaleY(1.1);
    }
    .binom .b-inner {
      display: inline-flex;
      flex-direction: column;
      align-items: center;
      font-size: 0.78em;
      line-height: 1.05;
      padding: 0 1.5px;
    }

    /* ================= COVER PAGE ================= */
    .cover-page {
      padding: 20mm 18mm 18mm 18mm;
      background: linear-gradient(155deg, #FFF3F8 0%, #FFFFFF 48%, #EEF8FF 100%);
      justify-content: space-between;
    }
    .cover-bg-blob {
      position: absolute;
      border-radius: 50%;
      pointer-events: none;
      z-index: 0;
    }
    .blob-1 {
      width: 150mm;
      height: 150mm;
      top: -48mm;
      right: -38mm;
      background: radial-gradient(circle, rgba(244,114,182,0.19) 0%, rgba(244,114,182,0) 70%);
    }
    .blob-2 {
      width: 140mm;
      height: 140mm;
      bottom: -40mm;
      left: -34mm;
      background: radial-gradient(circle, rgba(56,189,248,0.19) 0%, rgba(56,189,248,0) 70%);
    }
    .cover-top-bar {
      position: relative;
      z-index: 2;
      display: flex;
      justify-content: space-between;
      align-items: center;
      border-bottom: 2px solid #F3C4DC;
      padding-bottom: 10px;
    }
    .cover-brand-pill {
      background: linear-gradient(95deg, #EC74A8 0%, #56B2EE 100%);
      color: #FFFFFF;
      font-weight: 700;
      font-size: 13px;
      padding: 4px 15px;
      border-radius: 999px;
      letter-spacing: 0.5px;
    }
    .cover-edition {
      font-size: 12.5px;
      font-weight: 600;
      color: #2B7CB8;
    }
    .cover-main {
      position: relative;
      z-index: 2;
      margin: auto 0;
      padding: 12mm 0;
    }
    .cover-kicker {
      font-size: 14px;
      font-weight: 700;
      color: #D45692;
      letter-spacing: 0.8px;
      margin-bottom: 8px;
    }
    .cover-title {
      font-size: 54px;
      line-height: 1.15;
      font-weight: 800;
      color: #254B73;
      margin: 0 0 14px 0;
    }
    .cover-title .accent {
      color: #E3669E;
    }
    .cover-subtitle {
      font-size: 16px;
      color: #4B5D73;
      margin: 0 0 28px 0;
      line-height: 1.65;
    }
    .cover-cards {
      display: flex;
      flex-direction: column;
      gap: 11px;
      max-width: 150mm;
    }
    .cover-card {
      display: flex;
      align-items: center;
      gap: 14px;
      background: #FFFFFF;
      border: 1.5px solid #D9E8F7;
      border-left: 5px solid #F082B4;
      border-radius: 12px;
      padding: 11px 16px;
    }
    .cover-card:nth-child(2) {
      border-left-color: #5BB6F0;
    }
    .cover-card:nth-child(3) {
      border-left-color: #A78BFA;
    }
    .cc-num {
      font-size: 16px;
      font-weight: 800;
      color: #254B73;
      background: linear-gradient(135deg, #FFE4F0, #E0F2FE);
      width: 48px;
      height: 36px;
      border-radius: 9px;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }
    .cc-title {
      font-size: 15px;
      font-weight: 700;
      color: #254B73;
    }
    .cc-desc {
      font-size: 12.5px;
      color: #64748B;
    }
    .cover-footer {
      position: relative;
      z-index: 2;
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      border-top: 1.5px solid #D6E4F2;
      padding-top: 14px;
    }
    .cf-brand {
      font-size: 21px;
      font-weight: 800;
      color: #D45692;
    }
    .cf-note {
      font-size: 11.5px;
      color: #5B6E84;
      max-width: 115mm;
    }
    .cover-cta {
      display: inline-block;
      background: linear-gradient(95deg, #EC74A8 0%, #56B2EE 100%);
      color: #FFFFFF;
      font-size: 13px;
      font-weight: 700;
      padding: 7px 18px;
      border-radius: 999px;
    }
    .cover-qr-card {
      background: #FFFFFF;
      border: 1.5px solid #D9E8F7;
      border-radius: 12px;
      padding: 9px;
      text-align: center;
    }
    .cover-qr-img {
      width: 28mm;
      height: 28mm;
      display: block;
      margin: 0 auto 4px auto;
    }
    .cover-qr-label {
      font-size: 10.5px;
      color: #547494;
      line-height: 1.3;
    }
    .cover-qr-label b { color: #C94584; }

    /* ================= TOC PAGE ================= */
    .section-banner {
      background: linear-gradient(95deg, #EC78AB 0%, #5BB6F0 100%);
      color: #FFFFFF;
      padding: 12px 16px;
      border-radius: 12px;
      margin-bottom: 14px;
    }
    .key-banner {
      background: linear-gradient(95deg, #5BB6F0 0%, #EC78AB 100%);
    }
    .sb-kicker {
      font-size: 10px;
      letter-spacing: 1.5px;
      font-weight: 700;
      opacity: 0.92;
    }
    .sb-title {
      margin: 2px 0 0 0;
      font-size: 21px;
      font-weight: 700;
    }
    .sb-hint {
      font-size: 12px;
      font-weight: 400;
      opacity: 0.95;
    }
    .toc-group {
      margin-bottom: 12px;
    }
    .toc-group-label {
      font-size: 11px;
      font-weight: 700;
      color: #C94584;
      letter-spacing: 0.5px;
      text-transform: uppercase;
      margin-bottom: 5px;
      padding-left: 4px;
    }
    .toc-row {
      display: flex;
      align-items: baseline;
      padding: 6px 10px;
      border-radius: 8px;
      margin-bottom: 3px;
    }
    .toc-row.major {
      background: linear-gradient(95deg, #FFF2F8 0%, #EFF8FF 100%);
      border-left: 3.5px solid #EC74A8;
    }
    .toc-row.minor {
      padding-left: 20px;
    }
    .toc-left {
      display: flex;
      flex-direction: column;
    }
    .toc-row.major .toc-title {
      font-size: 14px;
      font-weight: 700;
      color: #254B73;
    }
    .toc-row.minor .toc-title {
      font-size: 13px;
      font-weight: 600;
      color: #334155;
    }
    .toc-sub {
      font-size: 11px;
      color: #64748B;
    }
    .toc-dots {
      flex: 1;
      border-bottom: 1.5px dotted #D5C8E3;
      margin: 0 10px;
      min-width: 14px;
    }
    .toc-pg {
      font-size: 12.5px;
      font-weight: 700;
      color: #2B7CB8;
      white-space: nowrap;
    }

    /* ================= THEORY PAGES ================= */
    .chapter-hero {
      background: linear-gradient(95deg, #FFF2F8 0%, #EEF8FF 100%);
      border: 1.5px solid #EBD6EE;
      border-left: 6px solid #EC74A8;
      border-radius: 11px;
      padding: 10px 15px;
      margin-bottom: 12px;
    }
    .ch-tag {
      display: inline-block;
      background: linear-gradient(95deg, #EC74A8, #5BB6F0);
      color: #FFFFFF;
      font-size: 11px;
      font-weight: 700;
      padding: 1px 11px;
      border-radius: 999px;
      margin-bottom: 3px;
    }
    .ch-title {
      margin: 0;
      font-size: 21px;
      font-weight: 800;
      color: #254B73;
    }
    .ch-lead {
      margin: 3px 0 0 0;
      font-size: 13px;
      color: #3B4F66;
    }
    .formula-hero {
      display: flex;
      align-items: center;
      gap: 18px;
      background: #FFFFFF;
      border: 2px solid #9BD3F7;
      border-radius: 11px;
      padding: 11px 16px;
      margin-bottom: 12px;
    }
    .formula-hero.compact {
      padding: 10px 16px;
    }
    .fh-eq {
      font-size: 22px;
      font-weight: 700;
      color: #254B73;
      white-space: nowrap;
      padding-right: 14px;
      border-right: 1.5px solid #F3D1E3;
    }
    .fh-meta {
      font-size: 12.5px;
      line-height: 1.55;
    }
    .fh-note {
      margin-top: 3px;
      color: #C94584;
      font-weight: 600;
      font-size: 12px;
    }
    .sub-h3 {
      font-size: 14.5px;
      font-weight: 700;
      color: #254B73;
      margin: 10px 0 6px 0;
      padding-left: 8px;
      border-left: 4px solid #F082B4;
    }
    .prose {
      margin: 0 0 8px 0;
      font-size: 13px;
      color: #334155;
    }
    .three-col {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 9px;
      margin-bottom: 10px;
    }
    .mini-rule {
      background: #FAFBFD;
      border: 1px solid #D9E8F7;
      border-radius: 10px;
      padding: 9px 10px;
      font-size: 12px;
      line-height: 1.48;
    }
    .mini-rule:nth-child(2) {
      background: #FFF8FB;
      border-color: #F6D2E4;
    }
    .mini-rule p { margin: 4px 0 0 0; }
    .mr-badge {
      display: inline-block;
      background: #5BB6F0;
      color: #FFFFFF;
      font-size: 10px;
      font-weight: 700;
      padding: 1px 8px;
      border-radius: 999px;
    }
    .mini-rule:nth-child(2) .mr-badge {
      background: #EC74A8;
    }
    .mr-title {
      font-size: 13px;
      font-weight: 700;
      color: #254B73;
      margin-top: 3px;
    }
    .warn-strip {
      background: #FFF1F6;
      border: 1px solid #F8C6DC;
      border-left: 4px solid #E85D9A;
      border-radius: 9px;
      padding: 7px 11px;
      font-size: 12px;
      color: #7D234D;
      margin-bottom: 10px;
    }
    .tip-card {
      background: linear-gradient(95deg, #FFF4F9 0%, #EFF8FF 100%);
      border: 1px solid #D5E7F7;
      border-left: 4px solid #5BB6F0;
      border-radius: 9px;
      padding: 8px 12px;
      font-size: 12.3px;
      color: #2A4365;
    }
    .tip-card p { margin: 3px 0 0 0; }
    .tip-title {
      font-weight: 700;
      font-size: 12.8px;
      color: #256BA8;
    }
    .example-box {
      background: #FFFFFF;
      border: 1.5px solid #DCE7F5;
      border-radius: 10px;
      padding: 9px 13px;
      font-size: 12.5px;
    }
    .ex-label {
      display: inline-block;
      background: linear-gradient(95deg, #FFE4F0, #E0F2FE);
      color: #254B73;
      font-weight: 700;
      font-size: 11.5px;
      padding: 1.5px 10px;
      border-radius: 999px;
      margin-bottom: 5px;
    }
    .ex-q {
      margin: 0 0 6px 0;
      font-weight: 600;
      color: #1E293B;
    }
    .ex-sol {
      background: #F8FBFF;
      border-radius: 7px;
      padding: 7px 10px;
      line-height: 1.55;
      color: #334155;
    }
    .ex-split {
      display: flex;
      gap: 12px;
      align-items: center;
      background: #F8FBFF;
      border-radius: 7px;
      padding: 7px 10px;
    }
    .ex-split-svg { flex-shrink: 0; }
    .ex-split-text { flex: 1; font-size: 12.2px; line-height: 1.52; }
    .eq-line { margin: 2px 0 2px 10px; }
    .ans-highlight {
      margin-top: 4px;
      display: inline-block;
      background: linear-gradient(95deg, #EC74A8 0%, #56B2EE 100%);
      color: #FFFFFF;
      font-weight: 700;
      padding: 2.5px 11px;
      border-radius: 7px;
      font-size: 12.3px;
    }
    .ans-highlight .math, .ans-highlight .frac { color: #FFFFFF; }

    /* Venn Mini Grid */
    .venn-mini-grid {
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 8px;
    }
    .venn-mini-card {
      background: #FFFFFF;
      border: 1px solid #DCE7F5;
      border-radius: 10px;
      padding: 6px 5px 7px 5px;
      text-align: center;
    }
    .vm-sym {
      font-family: "STIX Two Text", "Times New Roman", serif;
      font-weight: 700;
      font-size: 14px;
      color: #C94584;
      margin-top: 2px;
    }
    .vm-title {
      font-size: 11.5px;
      font-weight: 700;
      color: #254B73;
    }
    .vm-desc {
      font-size: 10.5px;
      color: #64748B;
      line-height: 1.3;
    }

    /* Formula Box & Cheat Cards */
    .formula-box {
      background: linear-gradient(95deg, #FFF5FA 0%, #F0F9FF 100%);
      border: 1.5px solid #B6DCF8;
      border-radius: 10px;
      padding: 9px 14px;
      margin-bottom: 9px;
    }
    .fb-row {
      font-size: 13px;
      padding: 2.5px 0;
    }
    .info-pill-row {
      background: #FAFBFD;
      border: 1px solid #DCE7F5;
      border-radius: 9px;
      padding: 7px 11px;
      font-size: 12px;
      margin-bottom: 9px;
      line-height: 1.5;
    }
    .inline-badge {
      display: inline-block;
      background: linear-gradient(95deg, #EC74A8, #56B2EE);
      color: #FFFFFF;
      padding: 1px 9px;
      border-radius: 6px;
      font-weight: 700;
    }
    .inline-badge .math { color: #FFFFFF; }
    .cheat-grid {
      display: flex;
      flex-direction: column;
      gap: 8px;
    }
    .cheat-card {
      display: flex;
      align-items: center;
      gap: 14px;
      background: #FFFFFF;
      border: 1.5px solid #DCE7F5;
      border-left: 5px solid #F082B4;
      border-radius: 10px;
      padding: 9px 13px;
    }
    .cheat-card:nth-child(2) { border-left-color: #5BB6F0; }
    .cc-formula {
      font-size: 14.5px;
      font-weight: 700;
      color: #254B73;
      min-width: 195px;
      background: linear-gradient(95deg, #FFF2F8, #EFF8FF);
      padding: 6px 10px;
      border-radius: 8px;
      text-align: center;
    }
    .cc-explain {
      font-size: 12.2px;
      color: #334155;
      line-height: 1.48;
    }
    .ready-banner {
      margin-top: auto;
      background: linear-gradient(95deg, #EC74A8 0%, #56B2EE 100%);
      color: #FFFFFF;
      border-radius: 11px;
      padding: 12px 16px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }
    .rb-title { font-size: 15px; font-weight: 700; }
    .rb-sub { font-size: 12px; opacity: 0.94; }
    .rb-btn {
      background: #FFFFFF;
      color: #C94584;
      font-weight: 700;
      font-size: 12.5px;
      padding: 7px 14px;
      border-radius: 999px;
      white-space: nowrap;
    }

    /* ================= EXERCISE PAGES ================= */
    .ex-section-head {
      background: linear-gradient(95deg, #FFF2F8 0%, #EEF8FF 100%);
      border-left: 5px solid #EC74A8;
      border-radius: 9px;
      padding: 8px 13px;
      margin-bottom: 10px;
    }
    .ex-section-head.sol-head {
      background: linear-gradient(95deg, #EEF8FF 0%, #FFF2F8 100%);
      border-left-color: #5BB6F0;
    }
    .esh-badge {
      display: inline-block;
      background: linear-gradient(95deg, #EC74A8, #5BB6F0);
      color: #FFFFFF;
      font-size: 10.5px;
      font-weight: 700;
      padding: 1px 9px;
      border-radius: 999px;
    }
    .esh-title {
      font-size: 16.5px;
      font-weight: 800;
      color: #254B73;
      margin-top: 2px;
    }
    .esh-sub {
      font-size: 11.5px;
      color: #4B5D73;
    }
    .q-stack {
      flex: 1;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 8px;
    }
    .q-card {
      flex: 1;
      display: flex;
      flex-direction: column;
      border-bottom: 1px dashed #DFD8EA;
      padding-bottom: 6px;
    }
    .q-card:last-child { border-bottom: none; }
    .q-head {
      display: flex;
      align-items: center;
      gap: 8px;
      margin-bottom: 4px;
    }
    .q-num {
      background: linear-gradient(95deg, #EC74A8, #5BB6F0);
      color: #FFFFFF;
      font-size: 12px;
      font-weight: 700;
      padding: 1.5px 10px;
      border-radius: 999px;
    }
    .q-tag {
      font-size: 11px;
      font-weight: 600;
      color: #256BA8;
      background: #EAF5FF;
      border: 1px solid #C8E4FB;
      padding: 1px 8px;
      border-radius: 999px;
    }
    .q-body {
      font-size: 13.5px;
      line-height: 1.62;
      color: #1E293B;
    }
    .sub-list {
      margin-top: 5px;
      padding-left: 14px;
      display: flex;
      flex-direction: column;
      gap: 3px;
    }
    .data-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 2px 16px;
      margin: 5px 0 6px 14px;
      font-size: 13px;
    }
    .q-work-area {
      flex: 1;
      min-height: 22mm;
    }

    /* ================= QUICK ANSWER KEY ================= */
    .key-section {
      background: #FFFFFF;
      border: 1.5px solid #DCE7F5;
      border-radius: 11px;
      padding: 10px 12px;
    }
    .key-sec-head {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 14px;
      font-weight: 700;
      color: #254B73;
      padding-bottom: 7px;
      margin-bottom: 8px;
      border-bottom: 1.5px solid #F2DFEC;
    }
    .key-jump {
      font-size: 11.5px;
      font-weight: 600;
      color: #BE3B78;
      background: #FFF0F6;
      border: 1px solid #F7C2DA;
      padding: 2px 10px;
      border-radius: 999px;
    }
    .key-grid {
      display: grid;
      gap: 6px;
    }
    .key-grid.cols-4 { grid-template-columns: repeat(4, 1fr); }
    .key-grid.cols-3 { grid-template-columns: repeat(3, 1fr); }
    .key-cell {
      display: flex;
      align-items: center;
      gap: 6px;
      background: #FAFBFD;
      border: 1px solid #DCE7F5;
      border-radius: 8px;
      padding: 5px 8px;
      font-size: 12px;
    }
    .kc-num {
      font-weight: 700;
      color: #C94584;
      min-width: 20px;
    }
    .kc-ans {
      font-weight: 600;
      color: #1E293B;
      line-height: 1.25;
    }

    /* ================= DETAILED SOLUTIONS ================= */
    .sol-stack {
      display: flex;
      flex-direction: column;
      gap: 10px;
    }
    .sol-card {
      background: #FFFFFF;
      border: 1.5px solid #DCE7F5;
      border-radius: 10px;
      padding: 9px 12px;
    }
    .sc-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding-bottom: 5px;
      margin-bottom: 6px;
      border-bottom: 1px solid #F1E3F0;
      gap: 8px;
    }
    .sc-left, .sc-right {
      display: flex;
      align-items: center;
      gap: 6px;
    }
    .sc-num {
      background: linear-gradient(95deg, #EC74A8, #5BB6F0);
      color: #FFFFFF;
      font-weight: 700;
      font-size: 12px;
      padding: 1.5px 10px;
      border-radius: 999px;
    }
    .sc-tag {
      font-size: 11px;
      color: #4B5D73;
      font-weight: 600;
    }
    .sc-ans-pill {
      background: #FFF0F6;
      color: #BE3B78;
      border: 1px solid #F7C2DA;
      font-size: 11.5px;
      font-weight: 700;
      padding: 1.5px 9px;
      border-radius: 7px;
    }
    .sc-back {
      font-size: 10.5px;
      font-weight: 600;
      color: #256BA8;
      background: #EFF8FF;
      border: 1px solid #BAE0FA;
      padding: 1.5px 8px;
      border-radius: 999px;
      white-space: nowrap;
    }
    .sc-body {
      font-size: 12.6px;
      line-height: 1.56;
      color: #1E293B;
    }
    .sc-body p {
      margin: 0 0 5px 0;
    }
    .sc-body p:last-child {
      margin-bottom: 0;
    }
    """

    full_html = f"""<!DOCTYPE html>
<html lang="th">
<head>
  <meta charset="UTF-8" />
  <title>WannBreeze ความน่าจะเป็นเพิ่มเติม (ฉบับเข้าใจง่าย)</title>
  <style>{css}</style>
</head>
<body>
{"".join(pages_html)}
</body>
</html>
"""

    with open(OUTPUT_HTML, "w", encoding="utf-8") as f:
        f.write(full_html)
    print(f"Wrote HTML ({len(pages_html)} pages, expected {total_pages}) -> {OUTPUT_HTML}")

    # Render to PDF with Headless Chrome
    cmd = [
        CHROME_BIN,
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={OUTPUT_PDF}",
        f"file://{OUTPUT_HTML}",
    ]
    subprocess.run(cmd, check=True)
    size_kb = os.path.getsize(OUTPUT_PDF) / 1024
    print(f"Generated PDF ({size_kb:.1f} KB) -> {OUTPUT_PDF}")


if __name__ == "__main__":
    build_document()
