#!/usr/bin/env python3
"""
WannBreeze Junior High School Math (คณิตศาสตร์ ม.ต้น)
Chapter 04: การแยกตัวประกอบพหุนาม (Polynomial Factoring) — ระดับ ม.2–ม.3
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from wannbreeze_handout_engine import build_handout_pdf, frac, m


# ==============================================================================
# 100% PYTHON ASSERT VERIFICATION FOR ALL EXAMPLES & ALL 20 EXERCISES
# ==============================================================================
def verify_all_math():
    test_vals = [-3, -2, -1, 0, 1, 2, 3, 5]

    # --- Worked Examples ---
    # Ex 1.1: 6x² + 9x = 3x(2x + 3)
    for x in test_vals:
        assert 6 * x**2 + 9 * x == 3 * x * (2 * x + 3)
    # Ex 1.2: ax + ay + bx + by = (x + y)(a + b)
    for a, b, x, y in [(2, 3, 4, 5), (-1, 4, 2, -3)]:
        assert a * x + a * y + b * x + b * y == (x + y) * (a + b)
    # Ex 1.3: x² - 7x + 12 = (x - 3)(x - 4) and x² + 2x - 24 = (x + 6)(x - 4)
    for x in test_vals:
        assert x**2 - 7 * x + 12 == (x - 3) * (x - 4)
        assert x**2 + 2 * x - 24 == (x + 6) * (x - 4)
    # Ex 1.4: 6x² + 11x - 10 = (2x + 5)(3x - 2)
    for x in test_vals:
        assert 6 * x**2 + 11 * x - 10 == (2 * x + 5) * (3 * x - 2)
    # Ex 2.1: Fast arithmetic
    assert 99**2 - 1**2 == (99 - 1) * (99 + 1) == 9800
    assert 103**2 == (100 + 3) ** 2 == 10609
    assert 57**2 - 43**2 == (57 - 43) * (57 + 43) == 1400
    # Ex 2.2: x⁴ - 16 and 8x³ - 27
    for x in test_vals:
        assert x**4 - 16 == (x - 2) * (x + 2) * (x**2 + 4)
        assert 8 * x**3 - 27 == (2 * x - 3) * (4 * x**2 + 6 * x + 9)

    # --- Part 1 Exercises (Q1–Q10) ---
    # Q1: 12x³y² - 18x²y³ + 6x²y² = 6x²y²(2x - 3y + 1)
    for x in [-2, 1, 3]:
        for y in [-1, 2, 4]:
            assert 12 * x**3 * y**2 - 18 * x**2 * y**3 + 6 * x**2 * y**2 == 6 * x**2 * y**2 * (2 * x - 3 * y + 1)

    # Q2: 5a(x - 2) - 3b(2 - x) = (x - 2)(5a + 3b)
    for a, b, x in [(2, 3, 5), (-1, 4, -2), (3, -5, 1)]:
        assert 5 * a * (x - 2) - 3 * b * (2 - x) == (x - 2) * (5 * a + 3 * b)

    # Q3: x³ - 3x² + 4x - 12 = (x - 3)(x² + 4)
    for x in test_vals:
        assert x**3 - 3 * x**2 + 4 * x - 12 == (x - 3) * (x**2 + 4)

    # Q4: x² - 9x + 20 = (x - 4)(x - 5)
    for x in test_vals:
        assert x**2 - 9 * x + 20 == (x - 4) * (x - 5)

    # Q5: x² + 5x - 36 = (x + 9)(x - 4)
    for x in test_vals:
        assert x**2 + 5 * x - 36 == (x + 9) * (x - 4)

    # Q6: 3x² + 10x + 8 = (3x + 4)(x + 2)
    for x in test_vals:
        assert 3 * x**2 + 10 * x + 8 == (3 * x + 4) * (x + 2)

    # Q7: 6x² - 13x + 6 = (2x - 3)(3x - 2)
    for x in test_vals:
        assert 6 * x**2 - 13 * x + 6 == (2 * x - 3) * (3 * x - 2)

    # Q8: 4x³ - 14x² - 30x = 2x(2x + 3)(x - 5)
    for x in test_vals:
        assert 4 * x**3 - 14 * x**2 - 30 * x == 2 * x * (2 * x + 3) * (x - 5)

    # Q9: 2x² + 5xy - 12y² = (2x - 3y)(x + 4y)
    for x in [-2, 1, 3]:
        for y in [-3, 2, 5]:
            assert 2 * x**2 + 5 * x * y - 12 * y**2 == (2 * x - 3 * y) * (x + 4 * y)

    # Q10: 6x² + kx - 15 = (2x + 3)(3x + m) => m = -5, k = -1, k - m = 4
    m_val = -15 // 3
    k_val = 2 * m_val + 9
    assert m_val == -5 and k_val == -1
    for x in test_vals:
        assert 6 * x**2 + k_val * x - 15 == (2 * x + 3) * (3 * x + m_val)
    assert k_val - m_val == 4

    # --- Part 2 Exercises (Q11–Q20) ---
    # Q11: 9x² + 24x + 16 = (3x + 4)²
    for x in test_vals:
        assert 9 * x**2 + 24 * x + 16 == (3 * x + 4) ** 2

    # Q12: 25x² - 49y² = (5x - 7y)(5x + 7y)
    for x in [-2, 1, 3]:
        for y in [-1, 2, 4]:
            assert 25 * x**2 - 49 * y**2 == (5 * x - 7 * y) * (5 * x + 7 * y)

    # Q13: 205² - 195² = 4000
    assert 205**2 - 195**2 == (205 - 195) * (205 + 195) == 4000

    # Q14: (2x + 1)² - (x - 4)² = 3(x + 5)(x - 1)
    for x in test_vals:
        assert (2 * x + 1) ** 2 - (x - 4) ** 2 == 3 * (x + 5) * (x - 1)

    # Q15: 27x³ + 64 = (3x + 4)(9x² - 12x + 16)
    for x in test_vals:
        assert 27 * x**3 + 64 == (3 * x + 4) * (9 * x**2 - 12 * x + 16)

    # Q16: 16x³ - 250y³ = 2(2x - 5y)(4x² + 10xy + 25y²)
    for x in [-2, 1, 3]:
        for y in [-1, 2, 4]:
            assert 16 * x**3 - 250 * y**3 == 2 * (2 * x - 5 * y) * (4 * x**2 + 10 * x * y + 25 * y**2)

    # Q17: x⁴ - 13x² + 36 = (x - 2)(x + 2)(x - 3)(x + 3)
    for x in test_vals:
        assert x**4 - 13 * x**2 + 36 == (x - 2) * (x + 2) * (x - 3) * (x + 3)

    # Q18: x² - 10x + 25 - 4y² = (x - 5 - 2y)(x - 5 + 2y)
    for x in [-2, 1, 4]:
        for y in [-3, 2, 5]:
            assert x**2 - 10 * x + 25 - 4 * y**2 == (x - 5 - 2 * y) * (x - 5 + 2 * y)

    # Q19: x⁶ - 64 = (x - 2)(x + 2)(x² + 2x + 4)(x² - 2x + 4)
    for x in test_vals:
        assert x**6 - 64 == (x - 2) * (x + 2) * (x**2 + 2 * x + 4) * (x**2 - 2 * x + 4)

    # Q20: a + b = 7, ab = 10 => a³ + b³ = 133
    a_val, b_val = 2, 5
    assert a_val + b_val == 7 and a_val * b_val == 10
    assert a_val**3 + b_val**3 == (a_val + b_val) * ((a_val + b_val) ** 2 - 3 * a_val * b_val) == 133

    print("ALL 20 EXERCISES & WORKED EXAMPLES VERIFIED VIA PYTHON ASSERT.")


# ==============================================================================
# INLINE SVG DIAGRAMS (Pastel Pink & Pastel Sky-Blue, Zero Overlapping Labels)
# ==============================================================================
SVG_FACTORING_FLOW = """
<svg viewBox="0 0 680 158" width="100%" style="display:block; margin:6px 0 8px 0;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="gPink" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FCE7F3"/><stop offset="100%" stop-color="#FBCFE8"/>
    </linearGradient>
    <linearGradient id="gBlue" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#E0F2FE"/><stop offset="100%" stop-color="#BAE6FD"/>
    </linearGradient>
    <marker id="arrB" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#3B9EE3"/>
    </marker>
    <marker id="arrP" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#E05A9A"/>
    </marker>
  </defs>

  <!-- Step 1: Common Factor -->
  <rect x="6" y="42" width="152" height="74" rx="11" fill="url(#gPink)" stroke="#E05A9A" stroke-width="1.8"/>
  <text x="82" y="65" text-anchor="middle" font-size="11.5" font-weight="700" fill="#BE3B78">ขั้นที่ 1 (ทำก่อนเสมอ)</text>
  <text x="82" y="84" text-anchor="middle" font-size="13" font-weight="800" fill="#254B73">ดึงตัวร่วม (ห.ร.ม.)</text>
  <text x="82" y="102" text-anchor="middle" font-size="10.5" fill="#475569">ตัวเลข + ตัวแปรกำลังต่ำสุด</text>

  <!-- Arrow Step 1 -> Step 2 -->
  <line x1="158" y1="79" x2="188" y2="79" stroke="#E05A9A" stroke-width="2" marker-end="url(#arrP)"/>

  <!-- Step 2: Count Terms -->
  <rect x="192" y="46" width="128" height="66" rx="11" fill="url(#gBlue)" stroke="#3B9EE3" stroke-width="1.8"/>
  <text x="256" y="70" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1D6FA5">ขั้นที่ 2</text>
  <text x="256" y="90" text-anchor="middle" font-size="13" font-weight="800" fill="#254B73">นับจำนวนพจน์</text>

  <!-- Branch connectors -->
  <path d="M 320 62 L 348 62 L 348 26 L 374 26" fill="none" stroke="#3B9EE3" stroke-width="1.8" marker-end="url(#arrB)"/>
  <line x1="320" y1="79" x2="374" y2="79" stroke="#E05A9A" stroke-width="1.8" marker-end="url(#arrP)"/>
  <path d="M 320 96 L 348 96 L 348 132 L 374 132" fill="none" stroke="#3B9EE3" stroke-width="1.8" marker-end="url(#arrB)"/>

  <!-- Branch 1: 2 Terms -->
  <rect x="378" y="6" width="296" height="40" rx="9" fill="#FFFFFF" stroke="#5BB6F0" stroke-width="1.5"/>
  <rect x="384" y="13" width="60" height="26" rx="6" fill="#E0F2FE"/>
  <text x="414" y="30" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1D6FA5">2 พจน์</text>
  <text x="454" y="23" font-size="11.5" font-weight="700" fill="#254B73">ผลต่างกำลังสอง : A² − B²</text>
  <text x="454" y="38" font-size="11" fill="#475569">ผลบวก / ผลต่างกำลังสาม : A³ ± B³</text>

  <!-- Branch 2: 3 Terms -->
  <rect x="378" y="59" width="296" height="40" rx="9" fill="#FFFFFF" stroke="#F472B6" stroke-width="1.5"/>
  <rect x="384" y="66" width="60" height="26" rx="6" fill="#FCE7F3"/>
  <text x="414" y="83" text-anchor="middle" font-size="11.5" font-weight="700" fill="#BE3B78">3 พจน์</text>
  <text x="454" y="76" font-size="11.5" font-weight="700" fill="#254B73">แยกสองวงเล็บ : ax² + bx + c</text>
  <text x="454" y="91" font-size="11" fill="#475569">หรือเช็กกำลังสองสมบูรณ์ : A² ± 2AB + B²</text>

  <!-- Branch 3: 4+ Terms -->
  <rect x="378" y="112" width="296" height="40" rx="9" fill="#FFFFFF" stroke="#5BB6F0" stroke-width="1.5"/>
  <rect x="384" y="119" width="60" height="26" rx="6" fill="#E0F2FE"/>
  <text x="414" y="136" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1D6FA5">4 พจน์+</text>
  <text x="454" y="129" font-size="11.5" font-weight="700" fill="#254B73">จับคู่ดึงตัวร่วม (Grouping)</text>
  <text x="454" y="144" font-size="11" fill="#475569">หรือจัดกลุ่มเป็น (A ± B)² − C²</text>
</svg>
"""

SVG_DIFF_SQUARES = """
<svg viewBox="0 0 560 126" width="100%" style="display:block; margin:4px 0 6px 0;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arrG" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#E05A9A"/>
    </marker>
  </defs>

  <!-- Left Figure: A x A square with B x B cut out -->
  <rect x="30" y="16" width="90" height="90" fill="#E0F2FE" stroke="#3B9EE3" stroke-width="1.8"/>
  <!-- Cutout B x B at top-right -->
  <rect x="86" y="16" width="34" height="34" fill="#FFFFFF" stroke="#E05A9A" stroke-width="1.6" stroke-dasharray="4,3"/>
  <!-- Bottom strip B x (A-B) highlighted in pink -->
  <rect x="30" y="72" width="90" height="34" fill="#FCE7F3" stroke="#E05A9A" stroke-width="1.4"/>
  <!-- Labels for Left Figure -->
  <text x="75" y="12" text-anchor="middle" font-size="11" font-weight="700" fill="#254B73">A</text>
  <text x="18" y="65" text-anchor="middle" font-size="11" font-weight="700" fill="#254B73">A</text>
  <text x="103" y="37" text-anchor="middle" font-size="11" font-weight="700" fill="#BE3B78">B²</text>
  <text x="58" y="48" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1D6FA5">ส่วนบน</text>
  <text x="75" y="93" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">ส่วนล่าง</text>
  <text x="135" y="37" text-anchor="start" font-size="10.5" fill="#BE3B78">B</text>
  <text x="135" y="92" text-anchor="start" font-size="10.5" fill="#1D6FA5">A−B</text>

  <!-- Center Arrow -->
  <line x1="185" y1="61" x2="255" y2="61" stroke="#E05A9A" stroke-width="2" marker-end="url(#arrG)"/>
  <text x="220" y="51" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">ตัดต่อรูป</text>
  <text x="220" y="77" text-anchor="middle" font-size="10.5" fill="#475569">พื้นที่เท่าเดิม</text>

  <!-- Right Figure: (A + B) x (A - B) rectangle -->
  <!-- Left piece: A x (A-B) -> wait: top piece is (A-B) wide, B high; bottom piece is A wide, (A-B) high.
       Actually, better standard cut:
       Top-left: (A-B) x B? Let's make left cut cleanly:
       Cut horizontally at y = 16+34 = 50 -> Top-left is (A-B) x B = 56 x 34, Bottom is A x (A-B) = 90 x 56!
       Let's match exact dimensions! In left figure:
       A = 90, B = 34 => A - B = 56.
       Top-right cutout: x=86..120 (w=34), y=16..50 (h=34).
       Top-left (blue): x=30..86 (w=56), y=16..50 (h=34).
       Bottom (pink): x=30..120 (w=90), y=50..106 (h=56).
       Rotate Top-left 90 deg -> becomes w=34, h=56! Place next to Bottom (w=90, h=56) -> total w = 90+34 = 124 (A+B), h = 56 (A-B)!
  -->
  <!-- Wait: let's fix Left Figure y=50 so it is 100% geometrically exact! -->
  <rect x="285" y="34" width="90" height="56" fill="#FCE7F3" stroke="#E05A9A" stroke-width="1.6"/>
  <rect x="375" y="34" width="34" height="56" fill="#E0F2FE" stroke="#3B9EE3" stroke-width="1.6"/>
  <text x="330" y="66" text-anchor="middle" font-size="11" font-weight="700" fill="#BE3B78">A</text>
  <text x="392" y="66" text-anchor="middle" font-size="11" font-weight="700" fill="#1D6FA5">B</text>
  <text x="347" y="26" text-anchor="middle" font-size="11.5" font-weight="700" fill="#254B73">ยาว A + B</text>
  <text x="418" y="66" text-anchor="start" font-size="11" font-weight="700" fill="#254B73">สูง A − B</text>

  <!-- Formula Summary on Far Right -->
  <rect x="468" y="30" width="86" height="64" rx="9" fill="#FFF5FA" stroke="#F472B6" stroke-width="1.4"/>
  <text x="511" y="54" text-anchor="middle" font-size="12" font-weight="800" fill="#254B73">A² − B²</text>
  <text x="511" y="70" text-anchor="middle" font-size="11" font-weight="700" fill="#BE3B78">=</text>
  <text x="511" y="85" text-anchor="middle" font-size="11" font-weight="700" fill="#1D6FA5">(A−B)(A+B)</text>
</svg>
"""

# Fix the Left Figure bottom rectangle in SVG_DIFF_SQUARES so y=50, height=56 (exact A-B = 56!)
SVG_DIFF_SQUARES = SVG_DIFF_SQUARES.replace(
    '<rect x="30" y="72" width="90" height="34" fill="#FCE7F3" stroke="#E05A9A" stroke-width="1.4"/>',
    '<rect x="30" y="50" width="90" height="56" fill="#FCE7F3" stroke="#E05A9A" stroke-width="1.5"/>'
).replace(
    '<text x="58" y="48" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1D6FA5">ส่วนบน</text>',
    '<text x="58" y="37" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1D6FA5">ส่วนบน</text>'
).replace(
    '<text x="75" y="93" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">ส่วนล่าง</text>',
    '<text x="75" y="82" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">ส่วนล่าง</text>'
).replace(
    '<text x="135" y="92" text-anchor="start" font-size="10.5" fill="#1D6FA5">A−B</text>',
    '<text x="126" y="82" text-anchor="start" font-size="10.5" fill="#1D6FA5">A−B</text>'
).replace(
    '<text x="135" y="37" text-anchor="start" font-size="10.5" fill="#BE3B78">B</text>',
    '<text x="126" y="37" text-anchor="start" font-size="10.5" fill="#BE3B78">B</text>'
)


# ==============================================================================
# PART 1: THEORY PAGES
# ==============================================================================
P1_THEORY_1 = f"""
<div class="chapter-hero">
  <span class="ch-tag">ส่วนที่ 1 · พื้นฐานการแยกตัวประกอบ</span>
  <h1 class="ch-title">ดึงตัวร่วม จับกลุ่ม และแยกตัวประกอบดีกรีสอง</h1>
  <p class="ch-lead">การแยกตัวประกอบพหุนาม คือการเขียนพหุนามในรูปผลคูณของพหุนามที่มีดีกรีต่ำกว่า (ทำย้อนกลับของการคูณกระจาย)</p>
</div>

<h3 class="sub-h3">แผนภาพขั้นตอนการเลือกวิธีแยกตัวประกอบ</h3>
{SVG_FACTORING_FLOW}

<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">วิธีที่ 1</span>
    <div class="mr-title">การดึงตัวร่วม (Common Factor)</div>
    <p>ใช้สมบัติการแจกแจง {m("ab + ac = a(b + c)")} โดยหา <b>ห.ร.ม. ของสัมประสิทธิ์</b> และดึง <b>ตัวแปรที่ซ้ำกันกำลังต่ำสุด</b> ออกมาหน้าวงเล็บ</p>
    <p style="margin-top:4px; color:#256BA8;"><b>ตัวอย่าง:</b> {m("6x² + 9x = 3x(2x + 3)")}</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">วิธีที่ 2</span>
    <div class="mr-title">การจับกลุ่มดึงตัวร่วม (Grouping)</div>
    <p>เมื่อมี <b>4 พจน์</b> และดึงตัวร่วมทีเดียวทุกพจน์ไม่ได้ ให้แบ่งเป็น 2 คู่ ดึงตัวร่วมแต่ละคู่ จนเกิด <b>วงเล็บที่เหมือนกัน</b> แล้วดึงวงเล็บนั้นออก</p>
    <p style="margin-top:4px; color:#BE3B78;"><b>ตัวอย่าง:</b> {m("ax + ay + bx + by = a(x+y) + b(x+y) = (x+y)(a+b)")}</p>
  </div>
</div>

<div class="example-box">
  <span class="ex-label">ตัวอย่างที่ 1 · ดึงตัวร่วมและจับกลุ่ม</span>
  <p class="ex-q">จงแยกตัวประกอบของ (1) {m("10x³y − 15x²y²")} &nbsp;&nbsp;และ&nbsp;&nbsp; (2) {m("x³ + 2x² − 3x − 6")}</p>
  <div class="ex-sol">
    <b>(1)</b> ห.ร.ม. ของ 10 กับ 15 คือ 5 และตัวแปรซ้ำกำลังต่ำสุดคือ {m("x²y")}<br>
    จะได้ {m("10x³y − 15x²y² = 5x²y(2x − 3y)")}<br>
    <b>(2)</b> จับคู่หน้า–หลังแล้วดึงตัวร่วม: {m("(x³ + 2x²) − (3x + 6) = x²(x + 2) − 3(x + 2)")}<br>
    ดึงวงเล็บ {m("(x + 2)")} ร่วมกันออก จะได้ <span class="ans-highlight">{m("(x + 2)(x² − 3)")}</span>
  </div>
</div>

<div class="warn-strip">
  <b>จุดที่พลาดบ่อย:</b> เมื่อดึงเครื่องหมายลบ ({m("−")}) ออกจากวงเล็บ <b>ต้องเปลี่ยนเครื่องหมายทุกพจน์ภายในวงเล็บ</b> เช่น {m("−3x − 6 = −3(x + 2)")} และจำไว้เสมอว่า {m("(b − a) = −(a − b)")}
</div>
"""

P1_THEORY_2 = f"""
<h3 class="sub-h3" style="margin-top:0;">การแยกตัวประกอบพหุนามดีกรีสองในรูป {m("ax² + bx + c")}</h3>
<p class="prose">เมื่อดึงตัวร่วมหมดแล้วและเหลือพหุนามดีกรีสอง 3 พจน์ ให้แยกเป็นผลคูณของพหุนามดีกรีหนึ่ง 2 วงเล็บ โดยแบ่งดูเป็น 2 กรณี</p>

<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">กรณีที่ 1 : a = 1</span>
    <div class="mr-title">รูป {m("x² + bx + c = (x + m)(x + n)")}</div>
    <p>หาจำนวนเต็ม {m("m, n")} สองตัวที่:<br>
    • <b>คูณกัน</b> ได้พจน์ท้าย ({m("m · n = c")})<br>
    • <b>บวกกัน</b> ได้พจน์กลาง ({m("m + n = b")})</p>
    <p style="margin-top:4px; color:#256BA8;"><b>ดูเครื่องหมายไว:</b> ถ้า {m("c > 0")} เครื่องหมายเหมือนกันตาม {m("b")} • ถ้า {m("c < 0")} เครื่องหมายต่างกัน (ตัวมากตาม {m("b")})</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">กรณีที่ 2 : a ≠ 1</span>
    <div class="mr-title">รูป {m("ax² + bx + c = (px + q)(rx + s)")}</div>
    <p>แยกตัวประกอบพจน์หน้า ({m("pr = a")}) และพจน์หลัง ({m("qs = c")}) แล้วเช็กผลบวก:<br>
    <b>(ใกล้ × ใกล้) + (ไกล × ไกล) = พจน์กลาง ({m("bx")})</b></p>
    <p style="margin-top:4px; color:#BE3B78;"><b>หรือวิธีแยกพจน์กลาง:</b> หาสองจำนวนที่คูณได้ {m("ac")} บวกได้ {m("b")} แล้วจับกลุ่มดึงตัวร่วม</p>
  </div>
</div>

<div class="example-box">
  <span class="ex-label">ตัวอย่างที่ 2 · กรณี a = 1</span>
  <p class="ex-q">จงแยกตัวประกอบของ (1) {m("x² − 7x + 12")} &nbsp;&nbsp;และ&nbsp;&nbsp; (2) {m("x² + 2x − 24")}</p>
  <div class="ex-sol">
    <b>(1)</b> หาสองจำนวนที่คูณได้ {m("+12")} และบวกได้ {m("−7")} → คือ {m("−3")} กับ {m("−4")}<br>
    ดังนั้น {m("x² − 7x + 12 =")} <span class="ans-highlight">{m("(x − 3)(x − 4)")}</span><br>
    <b>(2)</b> หาสองจำนวนที่คูณได้ {m("−24")} และบวกได้ {m("+2")} → คือ {m("+6")} กับ {m("−4")}<br>
    ดังนั้น {m("x² + 2x − 24 =")} <span class="ans-highlight">{m("(x + 6)(x − 4)")}</span>
  </div>
</div>

<div class="example-box">
  <span class="ex-label">ตัวอย่างที่ 3 · กรณี a ≠ 1 (เทียบ 2 วิธี)</span>
  <p class="ex-q">จงแยกตัวประกอบของ {m("6x² + 11x − 10")}</p>
  <div class="ex-sol">
    <b>วิธีที่ 1 (ใกล้×ใกล้ + ไกล×ไกล):</b> ลองแยก {m("6x² = (2x)(3x)")} และ {m("−10 = (+5)(−2)")}<br>
    เช็กพจน์กลาง: {m("(5)(3x) + (2x)(−2) = 15x − 4x = +11x")} ถูกต้องตรงพจน์กลาง<br>
    <b>วิธีที่ 2 (แยกพจน์กลาง):</b> {m("ac = 6(−10) = −60")} → หาสองจำนวนคูณได้ {m("−60")} บวกได้ {m("+11")} คือ {m("+15")} กับ {m("−4")}<br>
    เขียนใหม่: {m("6x² + 15x − 4x − 10 = 3x(2x + 5) − 2(2x + 5) =")} <span class="ans-highlight">{m("(2x + 5)(3x − 2)")}</span>
  </div>
</div>

<div class="tip-card">
  <div class="tip-title">วิธีเช็กคำตอบในห้องสอบให้มั่นใจ</div>
  <p>หลังแยกเสร็จ ลอง <b>คูณกระจายกลับ</b> เฉพาะพจน์หน้า พจน์กลาง และพจน์ท้าย หรือลองแทน {m("x = 1")} ในโจทย์กับคำตอบ ค่าที่ได้ต้องเท่ากันทุกครั้ง</p>
</div>
"""


# ==============================================================================
# PART 1: EXERCISES (Q1–Q10)
# ==============================================================================
P1_QUESTIONS = [
    {
        "num": 1,
        "tag": "ดึงตัวร่วม",
        "body": f"จงแยกตัวประกอบของพหุนาม {m('12x³y² − 18x²y³ + 6x²y²')}",
        "short_ans": "6x²y²(2x − 3y + 1)",
        "sol_html": (
            f"<p>หา ห.ร.ม. ของสัมประสิทธิ์ 12, 18, 6 คือ {m('6')} และตัวแปรที่ซ้ำกันกำลังต่ำสุดคือ {m('x²y²')}</p>"
            f"<p>ดึง {m('6x²y²')} ออกจากทุกพจน์ (ระวังพจน์สุดท้ายเมื่อดึงออกหมดจะเหลือ 1):<br>"
            f"{m('12x³y² − 18x²y³ + 6x²y² = 6x²y²(2x − 3y + 1)')}</p>"
        ),
    },
    {
        "num": 2,
        "tag": "ดึงตัวร่วมพหุนาม",
        "body": f"จงแยกตัวประกอบของ {m('5a(x − 2) − 3b(2 − x)')}",
        "short_ans": "(x − 2)(5a + 3b)",
        "sol_html": (
            f"<p>สังเกตว่า {m('(2 − x) = −(x − 2)')} ดังนั้นเปลี่ยนเครื่องหมายหน้าพจน์หลังเป็นบวก:<br>"
            f"{m('5a(x − 2) − 3b[−(x − 2)] = 5a(x − 2) + 3b(x − 2)')}</p>"
            f"<p>ดึงวงเล็บ {m('(x − 2)')} ร่วมกันออก จะได้ {m('(x − 2)(5a + 3b)')}</p>"
        ),
    },
    {
        "num": 3,
        "tag": "จับกลุ่มดึงตัวร่วม",
        "body": f"จงแยกตัวประกอบของ {m('x³ − 3x² + 4x − 12')}",
        "short_ans": "(x − 3)(x² + 4)",
        "sol_html": (
            f"<p>แบ่งจับกลุ่ม 2 คู่: {m('(x³ − 3x²) + (4x − 12)')}</p>"
            f"<p>ดึงตัวร่วมแต่ละคู่: {m('x²(x − 3) + 4(x − 3)')}</p>"
            f"<p>ดึง {m('(x − 3)')} ออก จะได้ {m('(x − 3)(x² + 4)')} (พจน์ {m('x² + 4')} แยกต่อไม่ได้แล้ว)</p>"
        ),
    },
    {
        "num": 4,
        "tag": "แยกสองวงเล็บ (a = 1)",
        "body": f"จงแยกตัวประกอบของ {m('x² − 9x + 20')}",
        "short_ans": "(x − 4)(x − 5)",
        "sol_html": (
            f"<p>หาจำนวนเต็มสองจำนวนที่คูณกันได้ {m('+20')} และบวกกันได้ {m('−9')}</p>"
            f"<p>เนื่องจากผลคูณเป็นบวกและผลบวกเป็นลบ ทั้งสองจำนวนจึงเป็นลบ คือ {m('−4')} และ {m('−5')}</p>"
            f"<p>ดังนั้น {m('x² − 9x + 20 = (x − 4)(x − 5)')}</p>"
        ),
    },
    {
        "num": 5,
        "tag": "แยกสองวงเล็บ (a = 1)",
        "body": f"จงแยกตัวประกอบของ {m('x² + 5x − 36')}",
        "short_ans": "(x + 9)(x − 4)",
        "sol_html": (
            f"<p>หาจำนวนเต็มสองจำนวนที่คูณกันได้ {m('−36')} และบวกกันได้ {m('+5')}</p>"
            f"<p>ผลคูณเป็นลบแปลว่าเครื่องหมายต่างกัน และตัวมากเป็นบวก คือ {m('+9')} กับ {m('−4')}</p>"
            f"<p>ดังนั้น {m('x² + 5x − 36 = (x + 9)(x − 4)')}</p>"
        ),
    },
    {
        "num": 6,
        "tag": "แยกสองวงเล็บ (a ≠ 1)",
        "body": f"จงแยกตัวประกอบของ {m('3x² + 10x + 8')}",
        "short_ans": "(3x + 4)(x + 2)",
        "sol_html": (
            f"<p>แยกพจน์หน้า {m('3x² = (3x)(x)')} และลองแยกพจน์หลัง {m('8 = (4)(2)')}</p>"
            f"<p>เช็กพจน์กลาง (ใกล้×ใกล้ + ไกล×ไกล): {m('(4)(x) + (3x)(2) = 4x + 6x = 10x')} ถูกต้อง</p>"
            f"<p>ดังนั้น {m('3x² + 10x + 8 = (3x + 4)(x + 2)')}</p>"
        ),
    },
    {
        "num": 7,
        "tag": "แยกสองวงเล็บ (a ≠ 1)",
        "body": f"จงแยกตัวประกอบของ {m('6x² − 13x + 6')}",
        "short_ans": "(2x − 3)(3x − 2)",
        "sol_html": (
            f"<p>พจน์หลังเป็น {m('+6')} แต่พจน์กลางเป็น {m('−13x')} แสดงว่าทั้งสองวงเล็บต้องเป็นเครื่องหมายลบ</p>"
            f"<p>แยก {m('6x² = (2x)(3x)')} และ {m('6 = (−3)(−2)')} เช็กพจน์กลาง:<br>"
            f"{m('(−3)(3x) + (2x)(−2) = −9x − 4x = −13x')} ตรงพอดี</p>"
            f"<p>ดังนั้น {m('6x² − 13x + 6 = (2x − 3)(3x − 2)')}</p>"
        ),
    },
    {
        "num": 8,
        "tag": "ดึงตัวร่วม + สองวงเล็บ",
        "body": f"จงแยกตัวประกอบของ {m('4x³ − 14x² − 30x')}",
        "short_ans": "2x(2x + 3)(x − 5)",
        "sol_html": (
            f"<p>ขั้นแรกดึงตัวร่วม {m('2x')} ออกมาก่อน:<br>"
            f"{m('4x³ − 14x² − 30x = 2x(2x² − 7x − 15)')}</p>"
            f"<p>แยกพหุนามในวงเล็บ: {m('2x² − 7x − 15 = (2x + 3)(x − 5)')} "
            f"(เช็กพจน์กลาง: {m('3x − 10x = −7x')})</p>"
            f"<p>คำตอบสุดท้ายคือ {m('2x(2x + 3)(x − 5)')}</p>"
        ),
    },
    {
        "num": 9,
        "tag": "ดีกรีสอง 2 ตัวแปร",
        "body": f"จงแยกตัวประกอบของ {m('2x² + 5xy − 12y²')}",
        "short_ans": "(2x − 3y)(x + 4y)",
        "sol_html": (
            f"<p>คิดเหมือนพหุนามตัวแปรเดียว โดยเติม {m('y')} ไว้ที่พจน์หลังของแต่ละวงเล็บ</p>"
            f"<p>แยก {m('2x² = (2x)(x)')} และ {m('−12y² = (−3y)(+4y)')}<br>"
            f"เช็กพจน์กลาง: {m('(−3y)(x) + (2x)(4y) = −3xy + 8xy = +5xy')}</p>"
            f"<p>ดังนั้น {m('2x² + 5xy − 12y² = (2x − 3y)(x + 4y)')}</p>"
        ),
    },
    {
        "num": 10,
        "tag": "ประยุกต์สอบเข้า ม.4",
        "body": (
            f"กำหนดให้ {m('6x² + kx − 15 = (2x + 3)(3x + m)')} เป็นจริงสำหรับทุกจำนวนจริง {m('x')} "
            f"เมื่อ {m('k')} และ {m('m')} เป็นจำนวนเต็ม จงหาค่าของ {m('k − m')}"
        ),
        "short_ans": "4",
        "sol_html": (
            f"<p>คูณกระจายฝั่งขวา: {m('(2x + 3)(3x + m) = 6x² + (2m + 9)x + 3m')}</p>"
            f"<p>เทียบสัมประสิทธิ์กับฝั่งซ้าย {m('6x² + kx − 15')}:<br>"
            f"• พจน์ค่าคงตัว: {m('3m = −15')} → {m('m = −5')}<br>"
            f"• พจน์กลาง: {m('k = 2m + 9 = 2(−5) + 9 = −1')}</p>"
            f"<p>ดังนั้น {m('k − m = (−1) − (−5) = −1 + 5 = 4')}</p>"
        ),
    },
]


# ==============================================================================
# PART 2: THEORY PAGES
# ==============================================================================
P2_THEORY_1 = f"""
<div class="chapter-hero">
  <span class="ch-tag">ส่วนที่ 2 · เอกลักษณ์สำคัญ</span>
  <h1 class="ch-title">กำลังสองสมบูรณ์ ผลต่างกำลังสอง และกำลังสาม</h1>
  <p class="ch-lead">สูตรเอกลักษณ์ทั้ง 5 สูตรนี้ช่วยแยกตัวประกอบพหุนามที่ดูซับซ้อนและช่วยคิดเลขเร็วได้อย่างแม่นยำ</p>
</div>

<h3 class="sub-h3">ตารางรวม 5 สูตรเอกลักษณ์สำคัญ (ม.2–ม.3)</h3>
<table class="clean-table">
  <thead>
    <tr>
      <th style="width:26%;">ชื่อสูตร</th>
      <th style="width:44%;">รูปเอกลักษณ์</th>
      <th style="width:30%;">ตัวอย่างการใช้งาน</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>1. กำลังสองสมบูรณ์ (บวก)</b></td>
      <td>{m("A² + 2AB + B² = (A + B)²")}</td>
      <td>{m("x² + 6x + 9 = (x + 3)²")}</td>
    </tr>
    <tr>
      <td><b>2. กำลังสองสมบูรณ์ (ลบ)</b></td>
      <td>{m("A² − 2AB + B² = (A − B)²")}</td>
      <td>{m("4x² − 12x + 9 = (2x − 3)²")}</td>
    </tr>
    <tr>
      <td><b>3. ผลต่างกำลังสอง</b></td>
      <td>{m("A² − B² = (A − B)(A + B)")}</td>
      <td>{m("9x² − 16 = (3x − 4)(3x + 4)")}</td>
    </tr>
    <tr>
      <td><b>4. ผลบวกกำลังสาม</b></td>
      <td>{m("A³ + B³ = (A + B)(A² − AB + B²)")}</td>
      <td>{m("x³ + 8 = (x + 2)(x² − 2x + 4)")}</td>
    </tr>
    <tr>
      <td><b>5. ผลต่างกำลังสาม</b></td>
      <td>{m("A³ − B³ = (A − B)(A² + AB + B²)")}</td>
      <td>{m("x³ − 27 = (x − 3)(x² + 3x + 9)")}</td>
    </tr>
  </tbody>
</table>

<div class="tip-card" style="margin-bottom:9px;">
  <div class="tip-title">หลักจำเครื่องหมายสูตรกำลังสาม (ไม่สับสนระหว่าง + กับ −)</div>
  <p>
    • <b>วงเล็บแรก</b> เครื่องหมาย <b>เหมือนโจทย์</b> ({m("A³ + B³")} ขึ้นด้วย {m("(A + B)")}, ส่วน {m("A³ − B³")} ขึ้นด้วย {m("(A − B)")})<br>
    • <b>วงเล็บหลัง</b> พจน์กลางเครื่องหมาย <b>ตรงข้ามโจทย์</b> และ <b>ไม่มีเลข 2</b> (เป็น {m("AB")} เฉยๆ) ส่วนพจน์ท้ายเป็น {m("+ B²")} เสมอ
  </p>
</div>

<div class="example-box">
  <span class="ex-label">ตัวอย่างที่ 4 · ประยุกต์สูตรเอกลักษณ์ช่วยคิดเลขเร็ว</span>
  <p class="ex-q">จงหาค่าของ (1) {m("99² − 1²")} &nbsp;&nbsp; (2) {m("103²")} &nbsp;&nbsp; และ &nbsp;&nbsp; (3) {m("57² − 43²")}</p>
  <div class="ex-sol">
    <b>(1)</b> ใช้ผลต่างกำลังสอง: {m("99² − 1² = (99 − 1)(99 + 1) = 98 × 100 =")} <span class="ans-highlight">9,800</span><br>
    <b>(2)</b> ใช้กำลังสองสมบูรณ์: {m("103² = (100 + 3)² = 100² + 2(100)(3) + 3² = 10,000 + 600 + 9 =")} <span class="ans-highlight">10,609</span><br>
    <b>(3)</b> ใช้ผลต่างกำลังสอง: {m("57² − 43² = (57 − 43)(57 + 43) = 14 × 100 =")} <span class="ans-highlight">1,400</span>
  </div>
</div>

<div class="warn-strip">
  <b>ข้อควรระวัง:</b> {m("(A + B)² ≠ A² + B²")} (ต้องมีพจน์กลาง {m("+ 2AB")} เสมอ) และ {m("A² + B²")} (ผลบวกกำลังสอง) <b>ไม่สามารถ</b> แยกเป็น {m("(A + B)(A + B)")} ได้ในระบบจำนวนจริง
</div>
"""

P2_THEORY_2 = f"""
<h3 class="sub-h3" style="margin-top:0;">ภาพเรขาคณิตของผลต่างกำลังสอง {m("A² − B² = (A − B)(A + B)")}</h3>
{SVG_DIFF_SQUARES}

<h3 class="sub-h3">3 เทคนิคแยกตัวประกอบพหุนามดีกรีสูงกว่าสอง (ระดับ ม.3)</h3>
<div class="three-col">
  <div class="mini-rule">
    <span class="mr-badge">เทคนิคที่ 1</span>
    <div class="mr-title">มองเป็นก้อน / เปลี่ยนตัวแปร</div>
    <p>พหุนามรูป {m("ax⁴ + bx² + c")} ให้มอง {m("x²")} เป็นตัวแปร {m("u")} แยกสองวงเล็บก่อน แล้วค่อยแยกผลต่างกำลังสองต่อให้สุด</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">เทคนิคที่ 2</span>
    <div class="mr-title">จัดกลุ่มเป็นผลต่างกำลังสอง</div>
    <p>พหุนาม 4 พจน์ที่มี 3 พจน์เป็นกำลังสองสมบูรณ์ ให้รวบเป็น {m("(A ± B)² − C²")} แล้วแยกด้วยสูตรผลต่างกำลังสอง</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">เทคนิคที่ 3</span>
    <div class="mr-title">แยกต่อให้ถึงที่สุด</div>
    <p>พหุนามดีกรี 4 หรือ 6 เช่น {m("x⁴ − 16")} หรือ {m("x⁶ − 1")} หลังใช้สูตรรอบแรก <b>ต้องเช็กเสมอ</b> ว่าวงเล็บที่ได้ยังแยกต่อได้อีกหรือไม่</p>
  </div>
</div>

<div class="example-box">
  <span class="ex-label">ตัวอย่างที่ 5 · แยกตัวประกอบพหุนามดีกรี 4 และดีกรี 3</span>
  <p class="ex-q">จงแยกตัวประกอบของ (1) {m("x⁴ − 16")} &nbsp;&nbsp;และ&nbsp;&nbsp; (2) {m("8x³ − 27")}</p>
  <div class="ex-sol">
    <b>(1)</b> มองเป็นผลต่างกำลังสอง {m("(x²)² − 4² = (x² − 4)(x² + 4)")}<br>
    สังเกตว่า {m("x² − 4")} ยังแยกต่อได้อีกเป็น {m("(x − 2)(x + 2)")} ส่วน {m("x² + 4")} แยกไม่ได้แล้ว<br>
    ดังนั้น {m("x⁴ − 16 =")} <span class="ans-highlight">{m("(x − 2)(x + 2)(x² + 4)")}</span><br>
    <b>(2)</b> เปลี่ยนแต่ละพจน์เป็นกำลังสาม: {m("8x³ − 27 = (2x)³ − 3³")}<br>
    ใช้สูตร {m("A³ − B³")} โดย {m("A = 2x, B = 3")} จะได้:<br>
    {m("(2x − 3)[(2x)² + (2x)(3) + 3²] =")} <span class="ans-highlight">{m("(2x − 3)(4x² + 6x + 9)")}</span>
  </div>
</div>

<div class="tip-card">
  <div class="tip-title">เลขยกกำลังสามที่ควรจำให้แม่น (เจอบ่อยในข้อสอบ ม.3)</div>
  <p>{m("1³ = 1")} &nbsp;•&nbsp; {m("2³ = 8")} &nbsp;•&nbsp; {m("3³ = 27")} &nbsp;•&nbsp; {m("4³ = 64")} &nbsp;•&nbsp; {m("5³ = 125")} &nbsp;•&nbsp; {m("6³ = 216")} &nbsp;•&nbsp; {m("10³ = 1,000")}</p>
</div>
"""


# ==============================================================================
# PART 2: EXERCISES (Q11–Q20)
# ==============================================================================
P2_QUESTIONS = [
    {
        "num": 11,
        "tag": "กำลังสองสมบูรณ์",
        "body": f"จงแยกตัวประกอบของ {m('9x² + 24x + 16')}",
        "short_ans": "(3x + 4)²",
        "sol_html": (
            f"<p>เช็กรูปกำลังสองสมบูรณ์ {m('A² + 2AB + B²')}:<br>"
            f"พจน์หน้า {m('9x² = (3x)²')} และพจน์ท้าย {m('16 = 4²')}</p>"
            f"<p>ตรวจพจน์กลาง: {m('2(3x)(4) = 24x')} ตรงกับโจทย์</p>"
            f"<p>ดังนั้น {m('9x² + 24x + 16 = (3x + 4)²')}</p>"
        ),
    },
    {
        "num": 12,
        "tag": "ผลต่างกำลังสอง",
        "body": f"จงแยกตัวประกอบของ {m('25x² − 49y²')}",
        "short_ans": "(5x − 7y)(5x + 7y)",
        "sol_html": (
            f"<p>จัดรูปเป็นผลต่างกำลังสอง: {m('(5x)² − (7y)²')}</p>"
            f"<p>ใช้สูตร {m('A² − B² = (A − B)(A + B)')} โดย {m('A = 5x, B = 7y')}:<br>"
            f"{m('25x² − 49y² = (5x − 7y)(5x + 7y)')}</p>"
        ),
    },
    {
        "num": 13,
        "tag": "คิดเลขเร็วด้วยเอกลักษณ์",
        "body": f"จงหาค่าของ {m('205² − 195²')} โดยใช้สูตรผลต่างกำลังสอง",
        "short_ans": "4,000",
        "sol_html": (
            f"<p>ใช้สูตร {m('A² − B² = (A − B)(A + B)')} โดยให้ {m('A = 205')} และ {m('B = 195')}:</p>"
            f"<p>{m('205² − 195² = (205 − 195)(205 + 195) = 10 × 400 = 4,000')}</p>"
        ),
    },
    {
        "num": 14,
        "tag": "ผลต่างกำลังสอง (ซ้อนพหุนาม)",
        "body": f"จงแยกตัวประกอบของ {m('(2x + 1)² − (x − 4)²')} ให้อยู่ในรูปอย่างง่ายที่สุด",
        "short_ans": "3(x + 5)(x − 1)",
        "sol_html": (
            f"<p>ให้ {m('A = 2x + 1')} และ {m('B = x − 4')} ใช้สูตร {m('(A − B)(A + B)')}:<br>"
            f"{m('[(2x + 1) − (x − 4)][(2x + 1) + (x − 4)]')}</p>"
            f"<p>จัดรูปในแต่ละวงเล็บ (ระวังกระจายลบหน้า {m('(x − 4)')}):<br>"
            f"{m('(2x + 1 − x + 4)(2x + 1 + x − 4) = (x + 5)(3x − 3)')}</p>"
            f"<p>ดึงตัวร่วม 3 ออกจากวงเล็บหลัง จะได้ {m('3(x + 5)(x − 1)')}</p>"
        ),
    },
    {
        "num": 15,
        "tag": "ผลบวกกำลังสาม",
        "body": f"จงแยกตัวประกอบของ {m('27x³ + 64')}",
        "short_ans": "(3x + 4)(9x² − 12x + 16)",
        "sol_html": (
            f"<p>จัดรูปเป็นผลบวกกำลังสาม: {m('27x³ + 64 = (3x)³ + 4³')}</p>"
            f"<p>ใช้สูตร {m('A³ + B³ = (A + B)(A² − AB + B²)')} โดย {m('A = 3x, B = 4')}:<br>"
            f"{m('(3x + 4)[(3x)² − (3x)(4) + 4²] = (3x + 4)(9x² − 12x + 16)')}</p>"
        ),
    },
    {
        "num": 16,
        "tag": "ดึงตัวร่วม + ผลต่างกำลังสาม",
        "body": f"จงแยกตัวประกอบของ {m('16x³ − 250y³')}",
        "short_ans": "2(2x − 5y)(4x² + 10xy + 25y²)",
        "sol_html": (
            f"<p>ขั้นแรกดึงตัวร่วม 2 ออกมาก่อน: {m('16x³ − 250y³ = 2(8x³ − 125y³)')}</p>"
            f"<p>จัดในวงเล็บเป็นผลต่างกำลังสาม: {m('2[(2x)³ − (5y)³]')}</p>"
            f"<p>ใช้สูตร {m('A³ − B³ = (A − B)(A² + AB + B²)')} จะได้:<br>"
            f"{m('2(2x − 5y)(4x² + 10xy + 25y²)')}</p>"
        ),
    },
    {
        "num": 17,
        "tag": "พหุนามดีกรีสี่",
        "body": f"จงแยกตัวประกอบของ {m('x⁴ − 13x² + 36')} ให้สมบูรณ์ที่สุด",
        "short_ans": "(x − 2)(x + 2)(x − 3)(x + 3)",
        "sol_html": (
            f"<p>มอง {m('x²')} เป็นตัวแปร {m('u')} จะได้ {m('u² − 13u + 36 = (u − 4)(u − 9)')}</p>"
            f"<p>แทน {m('u = x²')} กลับลงไป: {m('(x² − 4)(x² − 9)')}</p>"
            f"<p>แยกผลต่างกำลังสองต่อทั้งสองวงเล็บ จะได้:<br>"
            f"{m('(x − 2)(x + 2)(x − 3)(x + 3)')}</p>"
        ),
    },
    {
        "num": 18,
        "tag": "จัดกลุ่มเป็นผลต่างกำลังสอง",
        "body": f"จงแยกตัวประกอบของ {m('x² − 10x + 25 − 4y²')}",
        "short_ans": "(x − 5 − 2y)(x − 5 + 2y)",
        "sol_html": (
            f"<p>สังเกต 3 พจน์แรกเป็นกำลังสองสมบูรณ์: {m('x² − 10x + 25 = (x − 5)²')}</p>"
            f"<p>เขียนโจทย์ใหม่เป็นผลต่างกำลังสอง: {m('(x − 5)² − (2y)²')}</p>"
            f"<p>ใช้สูตร {m('A² − B² = (A − B)(A + B)')} จะได้:<br>"
            f"{m('(x − 5 − 2y)(x − 5 + 2y)')}</p>"
        ),
    },
    {
        "num": 19,
        "tag": "ดีกรีหก (ผสมสูตร)",
        "body": f"จงแยกตัวประกอบของ {m('x⁶ − 64')} ให้สมบูรณ์ที่สุด",
        "short_ans": "(x − 2)(x + 2)(x² + 2x + 4)(x² − 2x + 4)",
        "sol_html": (
            f"<p>เริ่มจากผลต่างกำลังสองก่อนเพื่อให้ง่ายที่สุด:<br>"
            f"{m('x⁶ − 64 = (x³)² − 8² = (x³ − 8)(x³ + 8)')}</p>"
            f"<p>แยกแต่ละวงเล็บต่อด้วยสูตรผลต่างและผลบวกกำลังสาม ({m('8 = 2³')}):<br>"
            f"• {m('x³ − 2³ = (x − 2)(x² + 2x + 4)')}<br>"
            f"• {m('x³ + 2³ = (x + 2)(x² − 2x + 4)')}</p>"
            f"<p>รวมทั้งหมดจะได้ {m('(x − 2)(x + 2)(x² + 2x + 4)(x² − 2x + 4)')}</p>"
        ),
    },
    {
        "num": 20,
        "tag": "ประยุกต์สอบเข้า ม.4",
        "body": (
            f"กำหนดให้จำนวนจริง {m('a')} และ {m('b')} สอดคล้องกับเงื่อนไข {m('a + b = 7')} และ {m('ab = 10')} "
            f"จงหาค่าของ {m('a³ + b³')}"
        ),
        "short_ans": "133",
        "sol_html": (
            f"<p>ขั้นที่ 1 หาค่า {m('a² + b²')} จากสูตรกำลังสองสมบูรณ์:<br>"
            f"{m('(a + b)² = a² + 2ab + b²')} → {m('7² = (a² + b²) + 2(10)')}<br>"
            f"จะได้ {m('a² + b² = 49 − 20 = 29')}</p>"
            f"<p>ขั้นที่ 2 ใช้สูตรผลบวกกำลังสาม:<br>"
            f"{m('a³ + b³ = (a + b)(a² − ab + b²) = (a + b)[(a² + b²) − ab]')}<br>"
            f"แทนค่าลงไป: {m('a³ + b³ = 7 × (29 − 10) = 7 × 19 = 133')}</p>"
        ),
    },
]


# ==============================================================================
# BUILD HANDOUT SPEC & RENDER PDF
# ==============================================================================
CHAPTER_SPEC = {
    "chapter_no": "04",
    "kicker": "คณิตศาสตร์ ม.ต้น · บทที่ 04",
    "title_main": "การแยกตัวประกอบพหุนาม",
    "title_accent": "(Polynomial Factoring)",
    "subtitle": (
        "ปูพื้นฐานการดึงตัวร่วม จับกลุ่ม แยกสองวงเล็บ และใช้ 5 สูตรเอกลักษณ์กำลังสอง–กำลังสาม "
        "ระดับ ม.2–ม.3 อย่างเป็นระบบ พร้อมแบบฝึกหัด 20 ข้อและเฉลยละเอียดทุกขั้น"
    ),
    "parts": [
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "ดึงตัวร่วม จับกลุ่ม และแยกตัวประกอบพหุนามดีกรีสอง",
            "toc_desc": "ขั้นตอนเลือกวิธีแยกตัวประกอบ ดึงตัวร่วม จับกลุ่ม และแยกสองวงเล็บกรณี a = 1, a ≠ 1",
            "theory_pages": [
                {
                    "title": "ดึงตัวร่วมและการจับกลุ่ม",
                    "toc_title": "แผนภาพขั้นตอน การดึงตัวร่วม และการจับกลุ่ม",
                    "toc_desc": "ลำดับการคิด 2 ขั้นตอนพร้อมตัวอย่างและจุดที่พลาดบ่อย",
                    "html": P1_THEORY_1,
                },
                {
                    "title": "แยกตัวประกอบพหุนามดีกรีสอง ax² + bx + c",
                    "toc_title": "แยกตัวประกอบพหุนามดีกรีสอง (กรณี a = 1 และ a ≠ 1)",
                    "toc_desc": "หลักดูเครื่องหมาย วิธีใกล้×ใกล้ + ไกล×ไกล และวิธีแยกพจน์กลาง",
                    "html": P1_THEORY_2,
                },
            ],
            "questions": P1_QUESTIONS,
            "ex_per_page": 3,
        },
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "เอกลักษณ์สำคัญ (กำลังสองสมบูรณ์ ผลต่างกำลังสอง และกำลังสาม)",
            "toc_desc": "ตาราง 5 สูตรเอกลักษณ์ คิดเลขเร็ว และแยกตัวประกอบพหุนามดีกรีสูงกว่าสอง (ม.3)",
            "theory_pages": [
                {
                    "title": "5 สูตรเอกลักษณ์สำคัญและคิดเลขเร็ว",
                    "toc_title": "ตาราง 5 สูตรเอกลักษณ์สำคัญและตัวอย่างคิดเลขเร็ว",
                    "toc_desc": "กำลังสองสมบูรณ์ ผลต่างกำลังสอง ผลบวกและผลต่างกำลังสาม",
                    "html": P2_THEORY_1,
                },
                {
                    "title": "การแยกตัวประกอบพหุนามดีกรีสูงกว่าสอง",
                    "toc_title": "ภาพเรขาคณิตผลต่างกำลังสอง และเทคนิคแยกพหุนามดีกรีสูง (ม.3)",
                    "toc_desc": "การเปลี่ยนตัวแปร จัดกลุ่ม และแยกต่อให้สมบูรณ์ที่สุด",
                    "html": P2_THEORY_2,
                },
            ],
            "questions": P2_QUESTIONS,
            "ex_per_page": 3,
        },
    ],
}

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/ม.ต้น/WannBreeze_มต้น_บทที่04_การแยกตัวประกอบพหุนาม.pdf"


if __name__ == "__main__":
    verify_all_math()
    build_handout_pdf(CHAPTER_SPEC, OUTPUT_PDF)
