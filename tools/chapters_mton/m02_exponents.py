#!/usr/bin/env python3
"""
WannBreeze Junior High School Math Handout (คณิตศาสตร์ ม.ต้น)
Chapter 02: เลขยกกำลัง (Exponents)
Strict ม.1–ม.3 สสวท. level | 100% Python assert verified
"""
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from wannbreeze_handout_engine import build_handout_pdf, frac, m


# ==============================================================================
# 1. PYTHON VERIFICATION OF ALL WORKED EXAMPLES AND ALL 20 EXERCISES
# ==============================================================================
def verify_all_math():
    # --- Worked Examples ---
    # Example 1: (-3)^2 + (-2)^3 - 5^0 + 2^(-2)
    ex1 = Fraction((-3) ** 2) + Fraction((-2) ** 3) - Fraction(5 ** 0) + Fraction(1, 2 ** 2)
    assert ex1 == Fraction(1, 4), f"Ex1 failed: {ex1}"

    # Example 2: (12^3 * 4^(-2)) / (6^2 * 2^(-1))
    ex2 = (Fraction(12 ** 3) * Fraction(1, 4 ** 2)) / (Fraction(6 ** 2) * Fraction(1, 2))
    assert ex2 == 6, f"Ex2 failed: {ex2}"

    # Example 3a: 4.2e5 + 3.5e4 = 4.55e5
    ex3a = Fraction(42, 10) * 10**5 + Fraction(35, 10) * 10**4
    assert ex3a == Fraction(455, 100) * 10**5, f"Ex3a failed: {ex3a}"
    # Example 3b: (6e-3) * (5e7) = 3e5
    ex3b = Fraction(6, 10**3) * (5 * 10**7)
    assert ex3b == 3 * 10**5, f"Ex3b failed: {ex3b}"

    # Example 4: 9^(x-1) = 1 / 27^2  => x = -2
    x_ex4 = -2
    assert Fraction(1, 9 ** (1 - x_ex4)) == Fraction(1, 27 ** 2), "Ex4 failed"

    # Example 5: 5^(x+1) - 5^x = 100 => x = 2
    x_ex5 = 2
    assert 5 ** (x_ex5 + 1) - 5 ** x_ex5 == 100, "Ex5 failed"

    # --- Part 1 Exercises (1–10) ---
    # P1 Q1: (-2)^4 - 2^4 + (-3)^3 + 5^0
    p1_q1 = ((-2) ** 4) - (2 ** 4) + ((-3) ** 3) + (5 ** 0)
    assert p1_q1 == -26, f"P1 Q1 failed: {p1_q1}"

    # P1 Q2: 2^(-3) + (1/2)^(-2) - (-4)^0
    p1_q2 = Fraction(1, 2 ** 3) + Fraction(2 ** 2, 1) - Fraction((-4) ** 0)
    assert p1_q2 == Fraction(25, 8), f"P1 Q2 failed: {p1_q2}"

    # P1 Q3: (3^5 * 3^(-2)) / (3^(-1) * 3^2)
    p1_q3 = (Fraction(3 ** 5) * Fraction(1, 3 ** 2)) / (Fraction(1, 3) * Fraction(3 ** 2))
    assert p1_q3 == 9, f"P1 Q3 failed: {p1_q3}"

    # P1 Q4: (8^3 * 4^(-2)) / (16^2 * 2^(-3))
    p1_q4 = (Fraction(8 ** 3) * Fraction(1, 4 ** 2)) / (Fraction(16 ** 2) * Fraction(1, 2 ** 3))
    assert p1_q4 == 1, f"P1 Q4 failed: {p1_q4}"

    # P1 Q5: (18^2 * 12^(-1)) / (6^2 * 3^(-1))
    p1_q5 = (Fraction(18 ** 2) * Fraction(1, 12)) / (Fraction(6 ** 2) * Fraction(1, 3))
    assert p1_q5 == Fraction(9, 4), f"P1 Q5 failed: {p1_q5}"

    # P1 Q6: ((2 a^2 b^(-1))^3 * a^(-2) b^4) / (4 a^3 b^2) = 2a / b
    for a_val, b_val in [(2, 3), (5, 7), (-3, 4)]:
        a, b = Fraction(a_val), Fraction(b_val)
        lhs = ((2 * a**2 * (1 / b)) ** 3 * (1 / a**2) * b**4) / (4 * a**3 * b**2)
        rhs = (2 * a) / b
        assert lhs == rhs, f"P1 Q6 failed for a={a_val}, b={b_val}"

    # P1 Q7: ((2^(-2) * 6^2) / (3^2 * 2^(-1)))^(-3)
    inner = (Fraction(1, 4) * Fraction(36)) / (Fraction(9) * Fraction(1, 2))
    assert inner == 2
    p1_q7 = Fraction(1, inner ** 3)
    assert p1_q7 == Fraction(1, 8), f"P1 Q7 failed: {p1_q7}"

    # P1 Q8: (2^10 + 2^9) / (2^8 - 2^7)
    p1_q8 = Fraction(2**10 + 2**9, 2**8 - 2**7)
    assert p1_q8 == 12, f"P1 Q8 failed: {p1_q8}"

    # P1 Q9: 3^x = 5 => 3^(2x+1) - 3^(x+2) = 3*(3^x)^2 - 9*(3^x)
    t = 5
    p1_q9 = 3 * (t ** 2) - 9 * t
    assert p1_q9 == 30, f"P1 Q9 failed: {p1_q9}"

    # P1 Q10: A = 2^30, B = 3^20, C = 5^10 => C < A < B
    A, B, C = 2**30, 3**20, 5**10
    assert C < A < B, f"P1 Q10 failed: A={A}, B={B}, C={C}"

    # --- Part 2 Exercises (1–10) ---
    # P2 Q1: 0.0000725 = 7.25 * 10^(-5)
    assert Fraction(725, 10**7) == Fraction(725, 100) * Fraction(1, 10**5)

    # P2 Q2: (2.5 * 10^4) * (6 * 10^(-7)) = 1.5 * 10^(-2)
    p2_q2 = (Fraction(25, 10) * 10**4) * (Fraction(6, 10**7))
    assert p2_q2 == Fraction(15, 10) * Fraction(1, 10**2), f"P2 Q2 failed: {p2_q2}"

    # P2 Q3: (3.6 * 10^(-5)) / (9 * 10^(-9)) = 4 * 10^3
    p2_q3 = (Fraction(36, 10) * Fraction(1, 10**5)) / (9 * Fraction(1, 10**9))
    assert p2_q3 == 4 * 10**3, f"P2 Q3 failed: {p2_q3}"

    # P2 Q4: (5.4 * 10^6) - (8 * 10^5) = 4.6 * 10^6
    p2_q4 = Fraction(54, 10) * 10**6 - 8 * 10**5
    assert p2_q4 == Fraction(46, 10) * 10**6, f"P2 Q4 failed: {p2_q4}"

    # P2 Q5: speed = 3e8 m/s, t = 5e2 s => d = 1.5e11 m = 1.5e8 km
    d_m = (3 * 10**8) * (5 * 10**2)
    d_km = Fraction(d_m, 1000)
    assert d_km == Fraction(15, 10) * 10**8, f"P2 Q5 failed: {d_km}"

    # P2 Q6: 2^(3x - 4) = 32 => x = 3
    x6 = 3
    assert 2 ** (3 * x6 - 4) == 32

    # P2 Q7: 8^(x + 1) = 4^(2x - 1) => x = 5
    x7 = 5
    assert 8 ** (x7 + 1) == 4 ** (2 * x7 - 1)

    # P2 Q8: (1/9)^(x - 2) = 27^x => -2(x - 2) = 3x => x = 4/5
    x8 = Fraction(4, 5)
    assert -2 * (x8 - 2) == 3 * x8

    # P2 Q9: 3^(x + 2) - 3^x = 72 => x = 2
    x9 = 2
    assert 3 ** (x9 + 2) - 3 ** x9 == 72

    # P2 Q10: 4^x + 4^x + 4^x + 4^x = 2^14 => x = 6, x^2 - 1 = 35
    x10 = 6
    assert 4 * (4 ** x10) == 2 ** 14
    assert x10 ** 2 - 1 == 35


# ==============================================================================
# 2. INLINE SVG DIAGRAMS (Pastel Pink & Sky-Blue, Zero Overlapping Labels)
# ==============================================================================
SVG_NEG_AND_ZERO = """
<div style="text-align:center; margin: 6px 0 8px 0;">
<svg viewBox="0 0 660 176" width="100%" style="max-width:660px; height:auto; display:block; margin:0 auto;">
  <defs>
    <marker id="arr-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#3B9EE3"/>
    </marker>
  </defs>

  <!-- Left Panel: (-2)^4 vs -2^4 -->
  <rect x="4" y="4" width="312" height="168" rx="12" fill="#FFF7FB" stroke="#F4B4D4" stroke-width="1.5"/>
  <rect x="16" y="13" width="288" height="24" rx="7" fill="#EC74A8"/>
  <text x="160" y="29" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">เทียบให้ชัด: (-2)⁴ กับ -2⁴ ต่างกันอย่างไร</text>

  <!-- Box 1: (-2)^4 -->
  <rect x="16" y="46" width="288" height="54" rx="9" fill="#FFFFFF" stroke="#F472B6" stroke-width="1.3"/>
  <text x="28" y="67" font-size="15" font-weight="700" fill="#BE3B78">(-2)⁴</text>
  <text x="76" y="67" font-size="13" fill="#334155">= (-2) × (-2) × (-2) × (-2) =</text>
  <text x="262" y="67" font-size="15" font-weight="800" fill="#16A34A">+16</text>
  <text x="28" y="88" font-size="11.2" fill="#64748B">มีวงเล็บครอบลบ → ฐานคือ -2 คูณกัน 4 ตัว (ลบคู่ตัวได้บวก)</text>

  <!-- Box 2: -2^4 -->
  <rect x="16" y="108" width="288" height="54" rx="9" fill="#FFFFFF" stroke="#38BDF8" stroke-width="1.3"/>
  <text x="28" y="129" font-size="15" font-weight="700" fill="#256BA8">-2⁴</text>
  <text x="76" y="129" font-size="13" fill="#334155">= -(2 × 2 × 2 × 2) =</text>
  <text x="262" y="129" font-size="15" font-weight="800" fill="#DC2626">-16</text>
  <text x="28" y="150" font-size="11.2" fill="#64748B">ไม่มีวงเล็บ → ฐานคือ 2 ยกกำลัง 4 ก่อน แล้วค่อยใส่ลบข้างหน้า</text>

  <!-- Right Panel: Zero & Negative Exponent Ladder -->
  <rect x="328" y="4" width="328" height="168" rx="12" fill="#F2F9FF" stroke="#A7D7FA" stroke-width="1.5"/>
  <rect x="340" y="13" width="304" height="24" rx="7" fill="#3B9EE3"/>
  <text x="492" y="29" text-anchor="middle" font-size="12.5" font-weight="700" fill="#FFFFFF">ที่มาของ 2⁰ = 1 และเลขชี้กำลังติดลบ (หารด้วย 2 ทีละขั้น)</text>

  <!-- 5 step boxes -->
  <!-- Step 1: 2^2 = 4 -->
  <rect x="340" y="54" width="52" height="52" rx="8" fill="#FFFFFF" stroke="#9BD3F7" stroke-width="1.3"/>
  <text x="366" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="#254B73">2²</text>
  <line x1="348" y1="82" x2="384" y2="82" stroke="#E2E8F0" stroke-width="1"/>
  <text x="366" y="99" text-anchor="middle" font-size="13" font-weight="700" fill="#256BA8">4</text>

  <!-- Arrow 1 -->
  <line x1="394" y1="80" x2="407" y2="80" stroke="#3B9EE3" stroke-width="1.6" marker-end="url(#arr-blue)"/>
  <text x="400" y="71" text-anchor="middle" font-size="9.5" font-weight="700" fill="#3B9EE3">÷2</text>

  <!-- Step 2: 2^1 = 2 -->
  <rect x="410" y="54" width="52" height="52" rx="8" fill="#FFFFFF" stroke="#9BD3F7" stroke-width="1.3"/>
  <text x="436" y="75" text-anchor="middle" font-size="13" font-weight="700" fill="#254B73">2¹</text>
  <line x1="418" y1="82" x2="454" y2="82" stroke="#E2E8F0" stroke-width="1"/>
  <text x="436" y="99" text-anchor="middle" font-size="13" font-weight="700" fill="#256BA8">2</text>

  <!-- Arrow 2 -->
  <line x1="464" y1="80" x2="477" y2="80" stroke="#3B9EE3" stroke-width="1.6" marker-end="url(#arr-blue)"/>
  <text x="470" y="71" text-anchor="middle" font-size="9.5" font-weight="700" fill="#3B9EE3">÷2</text>

  <!-- Step 3: 2^0 = 1 (highlighted pink) -->
  <rect x="480" y="50" width="54" height="60" rx="8" fill="#FFF0F6" stroke="#EC74A8" stroke-width="2"/>
  <text x="507" y="73" text-anchor="middle" font-size="13.5" font-weight="800" fill="#BE3B78">2⁰</text>
  <line x1="488" y1="81" x2="526" y2="81" stroke="#F7C2DA" stroke-width="1"/>
  <text x="507" y="100" text-anchor="middle" font-size="14" font-weight="800" fill="#BE3B78">1</text>

  <!-- Arrow 3 -->
  <line x1="536" y1="80" x2="549" y2="80" stroke="#3B9EE3" stroke-width="1.6" marker-end="url(#arr-blue)"/>
  <text x="542" y="71" text-anchor="middle" font-size="9.5" font-weight="700" fill="#3B9EE3">÷2</text>

  <!-- Step 4: 2^-1 = 1/2 -->
  <rect x="552" y="54" width="44" height="52" rx="8" fill="#FFFFFF" stroke="#F4B4D4" stroke-width="1.3"/>
  <text x="574" y="74" text-anchor="middle" font-size="12.5" font-weight="700" fill="#254B73">2⁻¹</text>
  <line x1="558" y1="81" x2="590" y2="81" stroke="#E2E8F0" stroke-width="1"/>
  <text x="574" y="99" text-anchor="middle" font-size="12" font-weight="700" fill="#BE3B78">1/2</text>

  <!-- Arrow 4 -->
  <line x1="598" y1="80" x2="607" y2="80" stroke="#3B9EE3" stroke-width="1.5" marker-end="url(#arr-blue)"/>

  <!-- Step 5: 2^-2 = 1/4 -->
  <rect x="609" y="54" width="40" height="52" rx="8" fill="#FFFFFF" stroke="#F4B4D4" stroke-width="1.3"/>
  <text x="629" y="74" text-anchor="middle" font-size="12" font-weight="700" fill="#254B73">2⁻²</text>
  <line x1="614" y1="81" x2="644" y2="81" stroke="#E2E8F0" stroke-width="1"/>
  <text x="629" y="99" text-anchor="middle" font-size="12" font-weight="700" fill="#BE3B78">1/4</text>

  <!-- Bottom note inside right panel -->
  <rect x="340" y="120" width="304" height="40" rx="8" fill="#FFFFFF" stroke="#D9E8F7" stroke-width="1.2"/>
  <text x="492" y="137" text-anchor="middle" font-size="11.5" font-weight="700" fill="#254B73">สังเกต: เลขชี้กำลังติดลบไม่ได้ทำให้คำตอบติดลบ</text>
  <text x="492" y="153" text-anchor="middle" font-size="11.2" fill="#475569">แต่หมายถึงการกลับเป็นส่วนกลับ (a⁻ⁿ = 1 / aⁿ)</text>
</svg>
</div>
"""

SVG_SCI_SHIFT = """
<div style="text-align:center; margin: 6px 0 8px 0;">
<svg viewBox="0 0 660 144" width="100%" style="max-width:660px; height:auto; display:block; margin:0 auto;">
  <defs>
    <marker id="arr-l" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#256BA8"/>
    </marker>
    <marker id="arr-r" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#C94584"/>
    </marker>
  </defs>

  <!-- Left Panel: Shift Left -> +k -->
  <rect x="4" y="4" width="320" height="136" rx="12" fill="#F2F9FF" stroke="#9BD3F7" stroke-width="1.5"/>
  <rect x="16" y="13" width="296" height="24" rx="7" fill="#3B9EE3"/>
  <text x="164" y="29" text-anchor="middle" font-size="12.2" font-weight="700" fill="#FFFFFF">เลื่อนจุดไปทางซ้าย k ตำแหน่ง → กำลังเพิ่ม (+k)</text>

  <text x="164" y="65" text-anchor="middle" font-size="21" font-weight="800" fill="#254B73" letter-spacing="3">4 5 0 0 0 .</text>
  <!-- Curved arrow from after last 0 to between 4 and 5 -->
  <path d="M 218 72 Q 170 96 125 72" fill="none" stroke="#256BA8" stroke-width="2" marker-end="url(#arr-l)"/>
  <text x="172" y="96" text-anchor="middle" font-size="11.2" font-weight="700" fill="#256BA8">เลื่อนซ้าย 4 ตำแหน่ง</text>

  <rect x="34" y="106" width="260" height="24" rx="7" fill="#FFFFFF" stroke="#BAE0FA" stroke-width="1.2"/>
  <text x="164" y="122" text-anchor="middle" font-size="13" font-weight="700" fill="#254B73">45,000  =  4.5 × 10⁴</text>

  <!-- Right Panel: Shift Right -> -k -->
  <rect x="336" y="4" width="320" height="136" rx="12" fill="#FFF7FB" stroke="#F4B4D4" stroke-width="1.5"/>
  <rect x="348" y="13" width="296" height="24" rx="7" fill="#EC74A8"/>
  <text x="496" y="29" text-anchor="middle" font-size="12.2" font-weight="700" fill="#FFFFFF">เลื่อนจุดไปทางขวา k ตำแหน่ง → กำลังลด (-k)</text>

  <text x="496" y="65" text-anchor="middle" font-size="21" font-weight="800" fill="#254B73" letter-spacing="2.5">0 . 0 0 0 3 2</text>
  <!-- Curved arrow from after 0. to between 3 and 2 -->
  <path d="M 448 72 Q 492 96 534 72" fill="none" stroke="#C94584" stroke-width="2" marker-end="url(#arr-r)"/>
  <text x="492" y="96" text-anchor="middle" font-size="11.2" font-weight="700" fill="#C94584">เลื่อนขวา 4 ตำแหน่ง</text>

  <rect x="366" y="106" width="260" height="24" rx="7" fill="#FFFFFF" stroke="#F7C2DA" stroke-width="1.2"/>
  <text x="496" y="122" text-anchor="middle" font-size="13" font-weight="700" fill="#BE3B78">0.00032  =  3.2 × 10⁻⁴</text>
</svg>
</div>
"""


# ==============================================================================
# 3. CHAPTER SPECIFICATION
# ==============================================================================
SPEC = {
    "chapter_no": "02",
    "kicker": "คณิตศาสตร์ ม.ต้น · บทที่ 02",
    "title_main": "เลขยกกำลัง",
    "title_accent": "(Exponents)",
    "subtitle": (
        "สรุปครบตั้งแต่ความหมายของเลขยกกำลัง สมบัติทั้ง 7 ข้อ สัญกรณ์วิทยาศาสตร์ "
        "ไปจนถึงการแก้สมการเลขยกกำลังอย่างง่ายระดับ ม.1–ม.3 พร้อมแบบฝึกหัดไล่ระดับ 20 ข้อและเฉลยละเอียดทุกข้อ"
    ),
    "parts": [
        # ======================================================================
        # PART 1
        # ======================================================================
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "ความหมายและสมบัติของเลขยกกำลังที่มีเลขชี้กำลังเป็นจำนวนเต็ม",
            "toc_desc": "บทนิยาม ฐานติดลบ กฎกำลัง 0 กับกำลังติดลบ และสมบัติ 7 ข้อ",
            "ex_per_page": 3,
            "theory_pages": [
                {
                    "title": "ความหมายของเลขยกกำลัง ฐานติดลบ และกำลังติดลบ",
                    "toc_title": "1.1 ความหมายของเลขยกกำลัง ฐานติดลบ และกำลัง 0 / ติดลบ",
                    "toc_desc": "เข้าใจความต่างระหว่าง (-2)⁴ กับ -2⁴ และที่มาของ a⁰ = 1",
                    "html": f"""
                      <div class="chapter-hero">
                        <div class="ch-tag">ส่วนที่ 1 · หน้า 1 จาก 2</div>
                        <h2 class="ch-title">ความหมายของเลขยกกำลัง ฐานติดลบ และกำลังติดลบ</h2>
                        <p class="ch-lead">เลขยกกำลังคือวิธีเขียนการคูณจำนวนเดิมซ้ำ ๆ ให้สั้นลง แต่ต้องระวังเครื่องหมายลบและวงเล็บให้ดี</p>
                      </div>

                      <div class="formula-hero">
                        <div class="fh-eq">{m("a<sup>n</sup> = a × a × ⋯ × a")}</div>
                        <div class="fh-meta">
                          เมื่อ {m("a")} แทนจำนวนใด ๆ เรียกว่า <b>ฐาน (Base)</b> และ {m("n")} แทนจำนวนเต็มบวก เรียกว่า <b>เลขชี้กำลัง (Exponent)</b><br>
                          หมายถึงนำ {m("a")} มาคูณกันทั้งหมด {m("n")} ตัว (อ่านว่า “{m("a")} ยกกำลัง {m("n")}”)
                          <div class="fh-note">ข้อควรจำ: เลขยกกำลังคือการ “คูณซ้ำ” ไม่ใช่การเอาฐานมาคูณกับเลขชี้กำลัง เช่น 2³ = 2×2×2 = 8 (ไม่ใช่ 6)</div>
                        </div>
                      </div>

                      {SVG_NEG_AND_ZERO}

                      <div class="two-col">
                        <div class="mini-rule">
                          <span class="mr-badge">กฎกำลังศูนย์</span>
                          <div class="mr-title">{m("a<sup>0</sup> = 1")} &nbsp; (เมื่อ {m("a ≠ 0")})</div>
                          <p>จำนวนจริงใด ๆ ที่ไม่ใช่ศูนย์ เมื่อยกกำลังศูนย์จะได้ค่าเท่ากับ {m("1")} เสมอ เช่น {m("5<sup>0</sup> = 1")}, {m("(-7)<sup>0</sup> = 1")} แต่ {m("0<sup>0</sup>")} ไม่นิยาม</p>
                        </div>
                        <div class="mini-rule">
                          <span class="mr-badge">กฎกำลังติดลบ</span>
                          <div class="mr-title">{m("a<sup>-n</sup> = " + frac("1", "a<sup>n</sup>"))} &nbsp; และ &nbsp; {m("(" + frac("a", "b") + ")<sup>-n</sup> = (" + frac("b", "a") + ")<sup>n</sup>")}</div>
                          <p>เมื่อ {m("a, b ≠ 0")} กำลังติดลบคือการกลับเศษเป็นส่วน เช่น {m("3<sup>-2</sup> = " + frac("1", "3<sup>2</sup>") + " = " + frac("1", "9"))} และ {m("(" + frac("2", "5") + ")<sup>-1</sup> = " + frac("5", "2"))}</p>
                        </div>
                      </div>

                      <div class="warn-strip">
                        <b>จุดที่พลาดบ่อยในห้องสอบ:</b> เครื่องหมายลบหน้าฐานถ้า<b>ไม่มีวงเล็บ</b>จะไม่ถูกยกกำลังด้วย เช่น {m("-5<sup>0</sup> = -(5<sup>0</sup>) = -1")} แต่ {m("(-5)<sup>0</sup> = 1")} และ {m("2<sup>-3</sup> = " + frac("1", "8"))} ไม่ใช่ {m("-8")}
                      </div>

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่างที่ 1 · คำนวณค่าเลขยกกำลังพื้นฐาน</div>
                        <p class="ex-q">จงหาค่าของ {m("(-3)<sup>2</sup> + (-2)<sup>3</sup> - 5<sup>0</sup> + 2<sup>-2</sup>")}</p>
                        <div class="ex-sol">
                          คิดทีละพจน์อย่างรอบคอบ: {m("(-3)<sup>2</sup> = 9")}, &nbsp; {m("(-2)<sup>3</sup> = -8")}, &nbsp; {m("5<sup>0</sup> = 1")}, &nbsp; {m("2<sup>-2</sup> = " + frac("1", "2<sup>2</sup>") + " = " + frac("1", "4"))}<br>
                          แทนค่ากลับลงไป: {m("9 + (-8) - 1 + " + frac("1", "4") + " = 0 + " + frac("1", "4") + " = " + frac("1", "4"))}<br>
                          <span class="ans-highlight">ตอบ {m(frac("1", "4"))}</span>
                        </div>
                      </div>
                    """,
                },
                {
                    "title": "สมบัติของเลขยกกำลังทั้ง 7 ข้อ และการทำให้อยู่ในรูปอย่างง่าย",
                    "toc_title": "1.2 สมบัติของเลขยกกำลังทั้ง 7 ข้อ และการแปลงฐาน",
                    "toc_desc": "ตารางสรุป 7 สมบัติพร้อมตัวอย่าง และหลักแยกฐานเป็นจำนวนเฉพาะ",
                    "html": f"""
                      <div class="chapter-hero">
                        <div class="ch-tag">ส่วนที่ 1 · หน้า 2 จาก 2</div>
                        <h2 class="ch-title">สมบัติของเลขยกกำลังทั้ง 7 ข้อ และการทำให้อยู่ในรูปอย่างง่าย</h2>
                        <p class="ch-lead">เมื่อ {m("a, b ≠ 0")} และ {m("m, n")} เป็นจำนวนเต็มใด ๆ เราสามารถใช้สมบัติทั้ง 7 ข้อนี้จัดรูปโจทย์ได้รวดเร็ว</p>
                      </div>

                      <table class="clean-table">
                        <thead>
                          <tr>
                            <th style="width:7%;">ข้อ</th>
                            <th style="width:27%;">สมบัติ (สูตร)</th>
                            <th style="width:39%;">ความหมายที่ใช้จำ</th>
                            <th style="width:27%;">ตัวอย่างสั้น</th>
                          </tr>
                        </thead>
                        <tbody>
                          <tr>
                            <td><b>1</b></td>
                            <td>{m("a<sup>m</sup> × a<sup>n</sup> = a<sup>m+n</sup>")}</td>
                            <td style="text-align:left;">ฐานเหมือนกันคูณกัน นำเลขชี้กำลังมาบวกกัน</td>
                            <td>{m("2<sup>3</sup> × 2<sup>4</sup> = 2<sup>7</sup>")}</td>
                          </tr>
                          <tr>
                            <td><b>2</b></td>
                            <td>{m(frac("a<sup>m</sup>", "a<sup>n</sup>") + " = a<sup>m-n</sup>")}</td>
                            <td style="text-align:left;">ฐานเหมือนกันหารกัน นำเลขชี้กำลังมาลบกัน</td>
                            <td>{m(frac("5<sup>6</sup>", "5<sup>2</sup>") + " = 5<sup>4</sup>")}</td>
                          </tr>
                          <tr>
                            <td><b>3</b></td>
                            <td>{m("(a<sup>m</sup>)<sup>n</sup> = a<sup>mn</sup>")}</td>
                            <td style="text-align:left;">เลขยกกำลังซ้อนกัน นำเลขชี้กำลังมาคูณกัน</td>
                            <td>{m("(3<sup>2</sup>)<sup>4</sup> = 3<sup>8</sup>")}</td>
                          </tr>
                          <tr>
                            <td><b>4</b></td>
                            <td>{m("(ab)<sup>n</sup> = a<sup>n</sup>b<sup>n</sup>")}</td>
                            <td style="text-align:left;">กระจายเลขชี้กำลังเข้าผลคูณทุกตัวในวงเล็บ</td>
                            <td>{m("(2x)<sup>3</sup> = 2<sup>3</sup>x<sup>3</sup> = 8x<sup>3</sup>")}</td>
                          </tr>
                          <tr>
                            <td><b>5</b></td>
                            <td>{m("(" + frac("a", "b") + ")<sup>n</sup> = " + frac("a<sup>n</sup>", "b<sup>n</sup>"))}</td>
                            <td style="text-align:left;">กระจายเลขชี้กำลังเข้าทั้งตัวเศษและตัวส่วน</td>
                            <td>{m("(" + frac("2", "3") + ")<sup>2</sup> = " + frac("4", "9"))}</td>
                          </tr>
                          <tr>
                            <td><b>6</b></td>
                            <td>{m("a<sup>0</sup> = 1")}</td>
                            <td style="text-align:left;">จำนวนใดที่ไม่ใช่ศูนย์ ยกกำลังศูนย์ได้หนึ่ง</td>
                            <td>{m("(-9)<sup>0</sup> = 1")}</td>
                          </tr>
                          <tr>
                            <td><b>7</b></td>
                            <td>{m("a<sup>-n</sup> = " + frac("1", "a<sup>n</sup>"))}</td>
                            <td style="text-align:left;">ย้ายระหว่างเศษกับส่วน เลขชี้กำลังเปลี่ยนเครื่องหมาย</td>
                            <td>{m("4<sup>-2</sup> = " + frac("1", "16"))}</td>
                          </tr>
                        </tbody>
                      </table>

                      <div class="warn-strip">
                        <b>ห้ามกระจายเลขชี้กำลังเข้าการบวกหรือการลบเด็ดขาด:</b> {m("(a + b)<sup>2</sup> ≠ a<sup>2</sup> + b<sup>2</sup>")} ลองแทน {m("a = 2, b = 3")} จะเห็นว่า {m("(2+3)<sup>2</sup> = 25")} แต่ {m("2<sup>2</sup> + 3<sup>2</sup> = 13")} และถ้าเจอพจน์บวกกันเช่น {m("2<sup>10</sup> + 2<sup>9</sup>")} ให้ใช้วิธี<b>ดึงตัวร่วม</b>แทน
                      </div>

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่างที่ 2 · แปลงฐานเป็นจำนวนเฉพาะแล้วจัดรูป</div>
                        <p class="ex-q">จงหาค่าของ {m(frac("12<sup>3</sup> × 4<sup>-2</sup>", "6<sup>2</sup> × 2<sup>-1</sup>"))}</p>
                        <div class="ex-sol">
                          แยกฐานทุกตัวให้เป็นจำนวนเฉพาะ {m("2")} และ {m("3")}:<br>
                          • {m("12<sup>3</sup> = (2<sup>2</sup> × 3)<sup>3</sup> = 2<sup>6</sup> × 3<sup>3</sup>")}, &nbsp; {m("4<sup>-2</sup> = (2<sup>2</sup>)<sup>-2</sup> = 2<sup>-4</sup>")}, &nbsp; {m("6<sup>2</sup> = (2 × 3)<sup>2</sup> = 2<sup>2</sup> × 3<sup>2</sup>")}<br>
                          แทนค่าแล้วรวมเลขชี้กำลังของฐานเดียวกัน:<br>
                          {m(frac("2<sup>6</sup> × 3<sup>3</sup> × 2<sup>-4</sup>", "2<sup>2</sup> × 3<sup>2</sup> × 2<sup>-1</sup>") + " = " + frac("2<sup>6-4</sup> × 3<sup>3</sup>", "2<sup>2-1</sup> × 3<sup>2</sup>") + " = " + frac("2<sup>2</sup> × 3<sup>3</sup>", "2<sup>1</sup> × 3<sup>2</sup>") + " = 2<sup>2-1</sup> × 3<sup>3-2</sup> = 2 × 3 = 6")}<br>
                          <span class="ans-highlight">ตอบ 6</span>
                        </div>
                      </div>

                      <div class="tip-card">
                        <div class="tip-title">ขั้นตอนจัดรูปโจทย์เลขยกกำลังให้ไม่หลง</div>
                        <p>1) แยกฐานทุกตัวให้เป็นจำนวนเฉพาะ ({m("2, 3, 5, 7")}) &nbsp; 2) กระจายกำลังซ้อนด้วยสมบัติข้อ 3–5 &nbsp; 3) รวมฐานเดียวกันด้วยข้อ 1–2 แล้วปรับคำตอบให้เลขชี้กำลังเป็นบวก</p>
                      </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 1,
                    "tag": "พื้นฐาน · ฐานติดลบและวงเล็บ",
                    "body": f"จงหาค่าของ {m('(-2)<sup>4</sup> - 2<sup>4</sup> + (-3)<sup>3</sup> + 5<sup>0</sup>')}",
                    "short_ans": "-26",
                    "sol_html": (
                        f"<p>คำนวณทีละพจน์โดยดูวงเล็บ: {m('(-2)<sup>4</sup> = 16')}, {m('-2<sup>4</sup> = -16')}, {m('(-3)<sup>3</sup> = -27')}, {m('5<sup>0</sup> = 1')}<br>"
                        f"รวมค่าทั้งหมด: {m('16 - 16 + (-27) + 1 = 0 - 27 + 1 = -26')}</p>"
                    ),
                },
                {
                    "num": 2,
                    "tag": "พื้นฐาน · เลขชี้กำลังติดลบ",
                    "body": f"จงหาค่าของ {m('2<sup>-3</sup> + (' + frac('1', '2') + ')<sup>-2</sup> - (-4)<sup>0</sup>')} (ตอบในรูปเศษเกิน)",
                    "short_ans": frac("25", "8"),
                    "sol_html": (
                        f"<p>เปลี่ยนกำลังติดลบและกำลังศูนย์: {m('2<sup>-3</sup> = ' + frac('1', '8'))}, {m('(' + frac('1', '2') + ')<sup>-2</sup> = 2<sup>2</sup> = 4')}, {m('(-4)<sup>0</sup> = 1')}<br>"
                        f"รวมค่า: {m(frac('1', '8') + ' + 4 - 1 = ' + frac('1', '8') + ' + 3 = ' + frac('25', '8'))}</p>"
                    ),
                },
                {
                    "num": 3,
                    "tag": "พื้นฐาน · คูณและหารฐานเดียวกัน",
                    "body": f"จงหาค่าของ {m(frac('3<sup>5</sup> × 3<sup>-2</sup>', '3<sup>-1</sup> × 3<sup>2</sup>'))}",
                    "short_ans": "9",
                    "sol_html": (
                        f"<p>รวมเลขชี้กำลังฐาน {m('3')} ของตัวเศษและตัวส่วน: เศษ = {m('3<sup>5-2</sup> = 3<sup>3</sup>')}, ส่วน = {m('3<sup>-1+2</sup> = 3<sup>1</sup>')}<br>"
                        f"หารกันนำเลขชี้กำลังมาลบ: {m(frac('3<sup>3</sup>', '3<sup>1</sup>') + ' = 3<sup>3-1</sup> = 3<sup>2</sup> = 9')}</p>"
                    ),
                },
                {
                    "num": 4,
                    "tag": "มาตรฐาน · แปลงฐานเป็นจำนวนเฉพาะ",
                    "body": f"จงหาค่าของ {m(frac('8<sup>3</sup> × 4<sup>-2</sup>', '16<sup>2</sup> × 2<sup>-3</sup>'))}",
                    "short_ans": "1",
                    "sol_html": (
                        f"<p>แปลงทุกตัวเป็นฐาน {m('2')}: {m('8<sup>3</sup> = 2<sup>9</sup>')}, {m('4<sup>-2</sup> = 2<sup>-4</sup>')}, {m('16<sup>2</sup> = 2<sup>8</sup>')}<br>"
                        f"แทนค่าแล้วรวมกำลัง: {m(frac('2<sup>9-4</sup>', '2<sup>8-3</sup>') + ' = ' + frac('2<sup>5</sup>', '2<sup>5</sup>') + ' = 2<sup>0</sup> = 1')}</p>"
                    ),
                },
                {
                    "num": 5,
                    "tag": "มาตรฐาน · แยกตัวประกอบฐานผสม",
                    "body": f"จงหาค่าของ {m(frac('18<sup>2</sup> × 12<sup>-1</sup>', '6<sup>2</sup> × 3<sup>-1</sup>'))}",
                    "short_ans": frac("9", "4"),
                    "sol_html": (
                        f"<p>แยกเป็นฐาน {m('2')} และ {m('3')}: {m('18<sup>2</sup> = 2<sup>2</sup>·3<sup>4</sup>')}, {m('12<sup>-1</sup> = 2<sup>-2</sup>·3<sup>-1</sup>')}, {m('6<sup>2</sup> = 2<sup>2</sup>·3<sup>2</sup>')}<br>"
                        f"เศษ = {m('2<sup>0</sup>·3<sup>3</sup> = 3<sup>3</sup>')}, ส่วน = {m('2<sup>2</sup>·3<sup>1</sup>')} ⇒ ผลหาร = {m(frac('3<sup>3-1</sup>', '2<sup>2</sup>') + ' = ' + frac('9', '4'))}</p>"
                    ),
                },
                {
                    "num": 6,
                    "tag": "มาตรฐาน · จัดรูปนิพจน์ตัวแปร",
                    "body": f"กำหนดให้ {m('a, b ≠ 0')} จงเขียน {m(frac('(2a<sup>2</sup>b<sup>-1</sup>)<sup>3</sup> · a<sup>-2</sup>b<sup>4</sup>', '4a<sup>3</sup>b<sup>2</sup>'))} ให้อยู่ในรูปอย่างง่ายที่มีเลขชี้กำลังเป็นจำนวนเต็มบวก",
                    "short_ans": frac("2a", "b"),
                    "sol_html": (
                        f"<p>กระจายกำลัง {m('3')}: {m('(2a<sup>2</sup>b<sup>-1</sup>)<sup>3</sup> = 8a<sup>6</sup>b<sup>-3</sup>')} ⇒ ตัวเศษ = {m('8a<sup>6-2</sup>b<sup>-3+4</sup> = 8a<sup>4</sup>b<sup>1</sup>')}<br>"
                        f"หารด้วย {m('4a<sup>3</sup>b<sup>2</sup>')}: {m('2a<sup>4-3</sup>b<sup>1-2</sup> = 2ab<sup>-1</sup> = ' + frac('2a', 'b'))}</p>"
                    ),
                },
                {
                    "num": 7,
                    "tag": "มาตรฐาน · เลขยกกำลังซ้อน",
                    "body": f"จงหาค่าของ {m('(' + frac('2<sup>-2</sup> × 6<sup>2</sup>', '3<sup>2</sup> × 2<sup>-1</sup>') + ')<sup>-3</sup>')}",
                    "short_ans": frac("1", "8"),
                    "sol_html": (
                        f"<p>จัดรูปในวงเล็บโดยแยก {m('6<sup>2</sup> = 2<sup>2</sup>·3<sup>2</sup>')}: {m(frac('2<sup>-2</sup>·2<sup>2</sup>·3<sup>2</sup>', '3<sup>2</sup>·2<sup>-1</sup>') + ' = ' + frac('1', '2<sup>-1</sup>') + ' = 2')}<br>"
                        f"แล้วยกกำลัง {m('-3')}: {m('2<sup>-3</sup> = ' + frac('1', '2<sup>3</sup>') + ' = ' + frac('1', '8'))}</p>"
                    ),
                },
                {
                    "num": 8,
                    "tag": "ประยุกต์ · ดึงตัวร่วมเลขยกกำลัง",
                    "body": f"จงหาค่าของ {m(frac('2<sup>10</sup> + 2<sup>9</sup>', '2<sup>8</sup> - 2<sup>7</sup>'))}",
                    "short_ans": "12",
                    "sol_html": (
                        f"<p>ดึงตัวร่วมที่มีเลขชี้กำลังน้อยกว่า: เศษ = {m('2<sup>9</sup>(2 + 1) = 3·2<sup>9</sup>')}, ส่วน = {m('2<sup>7</sup>(2 - 1) = 2<sup>7</sup>')}<br>"
                        f"หารกันได้ {m(frac('3·2<sup>9</sup>', '2<sup>7</sup>') + ' = 3·2<sup>2</sup> = 3 × 4 = 12')}</p>"
                    ),
                },
                {
                    "num": 9,
                    "tag": "ประยุกต์ · แทนค่าเลขยกกำลัง",
                    "body": f"ถ้า {m('3<sup>x</sup> = 5')} แล้ว จงหาค่าของ {m('3<sup>2x+1</sup> - 3<sup>x+2</sup>')}",
                    "short_ans": "30",
                    "sol_html": (
                        f"<p>แยกให้อยู่ในรูป {m('3<sup>x</sup>')}: {m('3<sup>2x+1</sup> = (3<sup>x</sup>)<sup>2</sup>·3 = 5<sup>2</sup>·3 = 75')} และ {m('3<sup>x+2</sup> = 3<sup>x</sup>·3<sup>2</sup> = 5·9 = 45')}<br>"
                        f"ดังนั้น {m('3<sup>2x+1</sup> - 3<sup>x+2</sup> = 75 - 45 = 30')}</p>"
                    ),
                },
                {
                    "num": 10,
                    "tag": "ท้าทาย · เปรียบเทียบเลขยกกำลัง",
                    "body": f"กำหนดให้ {m('A = 2<sup>30</sup>')}, {m('B = 3<sup>20</sup>')} และ {m('C = 5<sup>10</sup>')} จงเรียงลำดับ {m('A, B, C')} จากน้อยไปมาก",
                    "short_ans": "C < A < B",
                    "sol_html": (
                        f"<p>ปรับเลขชี้กำลังให้เป็น {m('10')} เท่ากัน (ห.ร.ม. ของ {m('30, 20, 10')}): {m('A = (2<sup>3</sup>)<sup>10</sup> = 8<sup>10</sup>')}, {m('B = (3<sup>2</sup>)<sup>10</sup> = 9<sup>10</sup>')}, {m('C = 5<sup>10</sup>')}<br>"
                        f"เมื่อกำลังบวกเท่ากัน เปรียบเทียบฐานได้ {m('5 < 8 < 9')} ดังนั้น {m('C < A < B')}</p>"
                    ),
                },
            ],
        },
        # ======================================================================
        # PART 2
        # ======================================================================
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "สัญกรณ์วิทยาศาสตร์ (A × 10ⁿ) และสมการเลขยกกำลัง",
            "toc_desc": "กฎเลื่อนจุดทศนิยม บวก/ลบ/คูณ/หารสัญกรณ์วิทยาศาสตร์ และสมการฐานเท่ากัน",
            "ex_per_page": 3,
            "theory_pages": [
                {
                    "title": "สัญกรณ์วิทยาศาสตร์และการคำนวณ (บวก ลบ คูณ หาร)",
                    "toc_title": "2.1 สัญกรณ์วิทยาศาสตร์ กฎเลื่อนจุด และการคำนวณ",
                    "toc_desc": "รูปแบบ A × 10ⁿ เมื่อ 1 ≤ A < 10 และหลักคำนวณทั้ง 4 เครื่องหมาย",
                    "html": f"""
                      <div class="chapter-hero">
                        <div class="ch-tag">ส่วนที่ 2 · หน้า 1 จาก 2</div>
                        <h2 class="ch-title">สัญกรณ์วิทยาศาสตร์ (Scientific Notation) และการคำนวณ</h2>
                        <p class="ch-lead">สัญกรณ์วิทยาศาสตร์ช่วยให้เราเขียนและคำนวณจำนวนที่ใหญ่มากหรือเล็กมาก เช่น ระยะทางในอวกาศหรือขนาดเซลล์ได้สะดวก</p>
                      </div>

                      <div class="formula-hero">
                        <div class="fh-eq">{m("A × 10<sup>n</sup>")}</div>
                        <div class="fh-meta">
                          เงื่อนไขบังคับของสัญกรณ์วิทยาศาสตร์:<br>
                          1) {m("1 ≤ A < 10")} (ตัวเลขหน้าจุดทศนิยมต้องมี<b>หนึ่งหลัก</b> ตั้งแต่ {m("1")} ถึง {m("9")} เท่านั้น)<br>
                          2) {m("n")} เป็น<b>จำนวนเต็ม</b> (บวก ศูนย์ หรือลบก็ได้)
                          <div class="fh-note">เช็กให้ชัวร์: 12 × 10⁴ และ 0.4 × 10⁻³ ยังไม่ใช่สัญกรณ์วิทยาศาสตร์ ต้องปรับเป็น 1.2 × 10⁵ และ 4 × 10⁻⁴</div>
                        </div>
                      </div>

                      {SVG_SCI_SHIFT}

                      <div class="two-col">
                        <div class="mini-rule">
                          <span class="mr-badge">การคูณและการหาร</span>
                          <div class="mr-title">แยกคูณ/หารหน้าคูณ แล้วรวมฐาน {m("10")}</div>
                          <p>จับตัวเลขข้างหน้าคูณหรือหารกัน แล้วใช้สมบัติ {m("10<sup>m</sup> × 10<sup>n</sup> = 10<sup>m+n</sup>")} หรือ {m(frac("10<sup>m</sup>", "10<sup>n</sup>") + " = 10<sup>m-n</sup>")} จากนั้นค่อยเลื่อนจุดปรับ {m("A")} ให้อยู่ในช่วง {m("1 ≤ A < 10")}</p>
                        </div>
                        <div class="mini-rule">
                          <span class="mr-badge">การบวกและการลบ</span>
                          <div class="mr-title">ทำกำลังของ {m("10")} ให้เท่ากันก่อน</div>
                          <p>ไม่สามารถนำตัวเลขข้างหน้ามาบวกลบกันทันทีได้ถ้ากำลังของ {m("10")} ต่างกัน ต้องปรับให้มี {m("10<sup>n</sup>")} เท่ากันก่อน แล้วดึงตัวร่วม {m("10<sup>n</sup>")} ออกมา</p>
                        </div>
                      </div>

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่างที่ 3 · บวกและคูณจำนวนในรูปสัญกรณ์วิทยาศาสตร์</div>
                        <p class="ex-q">จงหาผลลัพธ์ต่อไปนี้ในรูปสัญกรณ์วิทยาศาสตร์ &nbsp; (ก) {m("(4.2 × 10<sup>5</sup>) + (3.5 × 10<sup>4</sup>)")} &nbsp;&nbsp; (ข) {m("(6 × 10<sup>-3</sup>) × (5 × 10<sup>7</sup>)")}</p>
                        <div class="ex-sol">
                          <b>(ก)</b> ปรับ {m("3.5 × 10<sup>4</sup>")} เลื่อนจุดซ้าย 1 ตำแหน่งเป็น {m("0.35 × 10<sup>5</sup>")} เพื่อให้กำลังเท่ากัน:<br>
                          &nbsp;&nbsp;&nbsp;&nbsp;{m("(4.2 + 0.35) × 10<sup>5</sup> = 4.55 × 10<sup>5</sup>")} &nbsp; <span class="ans-highlight">ตอบ {m("4.55 × 10<sup>5</sup>")}</span><br>
                          <b>(ข)</b> จับตัวเลขคูณกันและรวมฐาน {m("10")}: {m("(6 × 5) × 10<sup>-3+7</sup> = 30 × 10<sup>4</sup>")}<br>
                          &nbsp;&nbsp;&nbsp;&nbsp;ปรับ {m("30")} เลื่อนจุดซ้าย 1 ตำแหน่ง (กำลังเพิ่ม 1): {m("3 × 10<sup>5</sup>")} &nbsp; <span class="ans-highlight">ตอบ {m("3 × 10<sup>5</sup>")}</span>
                        </div>
                      </div>
                    """,
                },
                {
                    "title": "การแก้สมการเลขยกกำลังอย่างง่าย (ระดับ ม.ต้น)",
                    "toc_title": "2.2 การแก้สมการเลขยกกำลังอย่างง่าย",
                    "toc_desc": "หลักเทียบเลขชี้กำลังเมื่อฐานเท่ากัน และแนวโจทย์ที่ออกสอบบ่อย 3 แบบ",
                    "html": f"""
                      <div class="chapter-hero">
                        <div class="ch-tag">ส่วนที่ 2 · หน้า 2 จาก 2</div>
                        <h2 class="ch-title">การแก้สมการเลขยกกำลังอย่างง่าย (ระดับ ม.ต้น)</h2>
                        <p class="ch-lead">สมการที่มีตัวแปรอยู่บนเลขชี้กำลัง หัวใจสำคัญคือการแปลงทั้งสองฝั่งให้มี “ฐานเดียวกัน” แล้วจับเลขชี้กำลังมาเท่ากัน</p>
                      </div>

                      <div class="formula-box">
                        <div class="fb-row"><b>หลักการสำคัญ:</b> &nbsp; ถ้า {m("a<sup>x</sup> = a<sup>y</sup>")} โดยที่ {m("a > 0")} และ {m("a ≠ 1")} แล้วจะได้ &nbsp; <b>{m("x = y")}</b></div>
                        <div class="fb-row"><b>กรณีฝั่งขวาเป็น 1:</b> &nbsp; ถ้า {m("a<sup>x</sup> = 1")} (เมื่อ {m("a > 0, a ≠ 1")}) ให้เปลี่ยน {m("1 = a<sup>0</sup>")} จะได้ &nbsp; <b>{m("x = 0")}</b></div>
                      </div>

                      <div class="sub-h3">3 แนวสมการเลขยกกำลังที่ออกสอบบ่อยใน ม.ต้น</div>
                      <div class="three-col">
                        <div class="mini-rule">
                          <span class="mr-badge">แบบที่ 1</span>
                          <div class="mr-title">แปลงฐานตรง ๆ</div>
                          <p>เช่น {m("2<sup>x</sup> = 32")}<br>เปลี่ยนเป็น {m("2<sup>x</sup> = 2<sup>5</sup>")}<br>จะได้ {m("x = 5")}</p>
                        </div>
                        <div class="mini-rule">
                          <span class="mr-badge">แบบที่ 2</span>
                          <div class="mr-title">ฐานเศษส่วน/กำลังลบ</div>
                          <p>เช่น {m("3<sup>2x-1</sup> = " + frac("1", "27"))}<br>เปลี่ยนเป็น {m("3<sup>2x-1</sup> = 3<sup>-3</sup>")}<br>ได้ {m("2x - 1 = -3 ⇒ x = -1")}</p>
                        </div>
                        <div class="mini-rule">
                          <span class="mr-badge">แบบที่ 3</span>
                          <div class="mr-title">ดึงตัวร่วมก่อนเทียบ</div>
                          <p>เช่น {m("2<sup>x+1</sup> + 2<sup>x</sup> = 24")}<br>ดึง {m("2<sup>x</sup>(2+1) = 24")}<br>ได้ {m("2<sup>x</sup> = 8 = 2<sup>3</sup> ⇒ x = 3")}</p>
                        </div>
                      </div>

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่างที่ 4 · สมการแปลงฐานทั้งสองฝั่งพร้อมกำลังติดลบ</div>
                        <p class="ex-q">จงหาค่า {m("x")} ที่ทำให้ {m("9<sup>x-1</sup> = " + frac("1", "27<sup>2</sup>"))}</p>
                        <div class="ex-sol">
                          สังเกตว่า {m("9 = 3<sup>2</sup>")} และ {m("27 = 3<sup>3</sup>")} จึงเปลี่ยนทั้งสองฝั่งให้เป็นฐาน {m("3")}:<br>
                          {m("(3<sup>2</sup>)<sup>x-1</sup> = (3<sup>3</sup>)<sup>-2</sup>")} &nbsp;⇒&nbsp; {m("3<sup>2x-2</sup> = 3<sup>-6</sup>")}<br>
                          ฐานเท่ากันแล้ว จับเลขชี้กำลังเท่ากัน: {m("2x - 2 = -6 ⇒ 2x = -4 ⇒ x = -2")}<br>
                          <span class="ans-highlight">ตอบ x = -2</span>
                        </div>
                      </div>

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่างที่ 5 · สมการบวกลบเลขยกกำลัง (ดึงตัวร่วม)</div>
                        <p class="ex-q">จงหาค่า {m("x")} ที่ทำให้ {m("5<sup>x+1</sup> - 5<sup>x</sup> = 100")}</p>
                        <div class="ex-sol">
                          แยก {m("5<sup>x+1</sup> = 5<sup>x</sup> × 5")} แล้วดึงตัวร่วม {m("5<sup>x</sup>")} ออกมา:<br>
                          {m("5<sup>x</sup>(5 - 1) = 100")} &nbsp;⇒&nbsp; {m("4 × 5<sup>x</sup> = 100")} &nbsp;⇒&nbsp; {m("5<sup>x</sup> = 25 = 5<sup>2</sup>")} &nbsp;⇒&nbsp; {m("x = 2")}<br>
                          <span class="ans-highlight">ตอบ x = 2</span>
                        </div>
                      </div>

                      <div class="tip-card">
                        <div class="tip-title">ข้อควรระวังก่อนตอบสมการเลขยกกำลัง</div>
                        <p>เมื่อได้ค่า {m("x")} แล้วควรแทนกลับในสมการเดิมเพื่อตรวจทาน และจำไว้ว่าเมื่อฐาน {m("a > 0")} ค่าของ {m("a<sup>x</sup>")} จะเป็น<b>จำนวนบวกเสมอ</b> (ไม่มีค่า {m("x")} ที่ทำให้ {m("2<sup>x</sup> = 0")} หรือ {m("2<sup>x</sup> = -4")})</p>
                      </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 1,
                    "tag": "พื้นฐาน · สัญกรณ์วิทยาศาสตร์",
                    "body": f"จงเขียนจำนวน {m('0.0000725')} ให้อยู่ในรูปสัญกรณ์วิทยาศาสตร์",
                    "short_ans": m("7.25 × 10<sup>-5</sup>"),
                    "sol_html": (
                        f"<p>เลื่อนจุดทศนิยมไปทาง<b>ขวา</b>จนอยู่หลังเลข {m('7')} ได้เป็น {m('7.25')} (นับได้ {m('5')} ตำแหน่ง)<br>"
                        f"เลื่อนขวา {m('5')} ตำแหน่ง เลขชี้กำลังลดลง {m('-5')} จึงได้ {m('7.25 × 10<sup>-5</sup>')}</p>"
                    ),
                },
                {
                    "num": 2,
                    "tag": "พื้นฐาน · คูณสัญกรณ์วิทยาศาสตร์",
                    "body": f"จงหาผลคูณของ {m('(2.5 × 10<sup>4</sup>) × (6 × 10<sup>-7</sup>)')} ในรูปสัญกรณ์วิทยาศาสตร์",
                    "short_ans": m("1.5 × 10<sup>-2</sup>"),
                    "sol_html": (
                        f"<p>จับตัวเลขคูณกันและรวมฐาน {m('10')}: {m('(2.5 × 6) × 10<sup>4-7</sup> = 15 × 10<sup>-3</sup>')}<br>"
                        f"ปรับ {m('15')} เลื่อนจุดซ้าย {m('1')} ตำแหน่ง (กำลังเพิ่ม {m('+1')}): {m('1.5 × 10<sup>-2</sup>')}</p>"
                    ),
                },
                {
                    "num": 3,
                    "tag": "พื้นฐาน · หารสัญกรณ์วิทยาศาสตร์",
                    "body": f"จงหาผลหารของ {m(frac('3.6 × 10<sup>-5</sup>', '9 × 10<sup>-9</sup>'))} ในรูปสัญกรณ์วิทยาศาสตร์",
                    "short_ans": m("4 × 10<sup>3</sup>"),
                    "sol_html": (
                        f"<p>แยกหารตัวเลขและฐาน {m('10')}: {m(frac('3.6', '9') + ' × 10<sup>-5-(-9)</sup> = 0.4 × 10<sup>4</sup>')}<br>"
                        f"ปรับ {m('0.4')} เลื่อนจุดขวา {m('1')} ตำแหน่ง (กำลังลด {m('-1')}): {m('4 × 10<sup>3</sup>')}</p>"
                    ),
                },
                {
                    "num": 4,
                    "tag": "มาตรฐาน · บวกลบสัญกรณ์วิทยาศาสตร์",
                    "body": f"จงหาค่าของ {m('(5.4 × 10<sup>6</sup>) - (8 × 10<sup>5</sup>)')} ในรูปสัญกรณ์วิทยาศาสตร์",
                    "short_ans": m("4.6 × 10<sup>6</sup>"),
                    "sol_html": (
                        f"<p>ปรับ {m('8 × 10<sup>5</sup>')} เลื่อนจุดซ้าย {m('1')} ตำแหน่งเป็น {m('0.8 × 10<sup>6</sup>')} เพื่อให้กำลังเท่ากัน<br>"
                        f"ดึงตัวร่วม {m('10<sup>6</sup>')}: {m('(5.4 - 0.8) × 10<sup>6</sup> = 4.6 × 10<sup>6</sup>')}</p>"
                    ),
                },
                {
                    "num": 5,
                    "tag": "มาตรฐาน · โจทย์ปัญหาวิทยาศาสตร์",
                    "body": f"แสงเดินทางด้วยอัตราเร็วประมาณ {m('3 × 10<sup>8</sup>')} เมตรต่อวินาที หากแสงเดินทางจากดวงอาทิตย์มายังโลกใช้เวลา {m('5 × 10<sup>2</sup>')} วินาที จงหาระยะทางจากดวงอาทิตย์ถึงโลกในหน่วย<b>กิโลเมตร</b> (ตอบในรูปสัญกรณ์วิทยาศาสตร์)",
                    "short_ans": m("1.5 × 10<sup>8</sup> กม."),
                    "sol_html": (
                        f"<p>ระยะทาง = {m('(3 × 10<sup>8</sup>) × (5 × 10<sup>2</sup>) = 15 × 10<sup>10</sup> = 1.5 × 10<sup>11</sup>')} เมตร<br>"
                        f"เปลี่ยนเป็นกิโลเมตร (หารด้วย {m('10<sup>3</sup>')}): {m('1.5 × 10<sup>11-3</sup> = 1.5 × 10<sup>8</sup>')} กิโลเมตร</p>"
                    ),
                },
                {
                    "num": 6,
                    "tag": "พื้นฐาน · สมการฐานเท่ากัน",
                    "body": f"จงหาค่า {m('x')} ที่ทำให้ {m('2<sup>3x - 4</sup> = 32')}",
                    "short_ans": "3",
                    "sol_html": (
                        f"<p>เปลี่ยน {m('32 = 2<sup>5</sup>')} จะได้ {m('2<sup>3x - 4</sup> = 2<sup>5</sup>')}<br>"
                        f"เทียบเลขชี้กำลัง: {m('3x - 4 = 5 ⇒ 3x = 9 ⇒ x = 3')}</p>"
                    ),
                },
                {
                    "num": 7,
                    "tag": "มาตรฐาน · แปลงฐานทั้งสองฝั่ง",
                    "body": f"จงหาค่า {m('x')} ที่ทำให้ {m('8<sup>x + 1</sup> = 4<sup>2x - 1</sup>')}",
                    "short_ans": "5",
                    "sol_html": (
                        f"<p>เปลี่ยนเป็นฐาน {m('2')}: {m('(2<sup>3</sup>)<sup>x + 1</sup> = (2<sup>2</sup>)<sup>2x - 1</sup> ⇒ 2<sup>3x + 3</sup> = 2<sup>4x - 2</sup>')}<br>"
                        f"เทียบเลขชี้กำลัง: {m('3x + 3 = 4x - 2 ⇒ x = 5')}</p>"
                    ),
                },
                {
                    "num": 8,
                    "tag": "มาตรฐาน · ฐานเศษส่วนและกำลังติดลบ",
                    "body": f"จงหาค่า {m('x')} ที่ทำให้ {m('(' + frac('1', '9') + ')<sup>x - 2</sup> = 27<sup>x</sup>')}",
                    "short_ans": frac("4", "5"),
                    "sol_html": (
                        f"<p>เปลี่ยนเป็นฐาน {m('3')}: {m('(3<sup>-2</sup>)<sup>x - 2</sup> = (3<sup>3</sup>)<sup>x</sup> ⇒ 3<sup>-2x + 4</sup> = 3<sup>3x</sup>')}<br>"
                        f"เทียบเลขชี้กำลัง: {m('-2x + 4 = 3x ⇒ 5x = 4 ⇒ x = ' + frac('4', '5'))} (หรือ {m('0.8')})</p>"
                    ),
                },
                {
                    "num": 9,
                    "tag": "ประยุกต์ · สมการดึงตัวร่วม",
                    "body": f"จงหาค่า {m('x')} ที่ทำให้ {m('3<sup>x + 2</sup> - 3<sup>x</sup> = 72')}",
                    "short_ans": "2",
                    "sol_html": (
                        f"<p>แยก {m('3<sup>x + 2</sup> = 9·3<sup>x</sup>')} แล้วดึงตัวร่วม: {m('3<sup>x</sup>(9 - 1) = 72 ⇒ 8·3<sup>x</sup> = 72')}<br>"
                        f"หารด้วย {m('8')}: {m('3<sup>x</sup> = 9 = 3<sup>2</sup> ⇒ x = 2')}</p>"
                    ),
                },
                {
                    "num": 10,
                    "tag": "ท้าทาย · สอบเข้า ม.4",
                    "body": f"กำหนดให้ {m('4<sup>x</sup> + 4<sup>x</sup> + 4<sup>x</sup> + 4<sup>x</sup> = 2<sup>14</sup>')} จงหาค่าของ {m('x<sup>2</sup> - 1')}",
                    "short_ans": "35",
                    "sol_html": (
                        f"<p>ฝั่งซ้ายมี {m('4<sup>x</sup>')} บวกกัน {m('4')} ตัว จึงได้ {m('4·4<sup>x</sup> = 4<sup>x + 1</sup> = (2<sup>2</sup>)<sup>x + 1</sup> = 2<sup>2x + 2</sup>')}<br>"
                        f"เทียบกับ {m('2<sup>14</sup>')}: {m('2x + 2 = 14 ⇒ x = 6')} ดังนั้น {m('x<sup>2</sup> - 1 = 36 - 1 = 35')}</p>"
                    ),
                },
            ],
        },
    ],
}


def verify_copy_rules():
    forbidden = ["ภาษามนุษย์", "ฉบับปรับปรุงใหม่", "ร้องอ๋อ", "ปอกกล้วย", "ทริคเทพ", "สมบัติเทพ", "เป๊ะ", "✨"]
    text_blob = str(SPEC)
    for word in forbidden:
        assert word not in text_blob, f"Forbidden phrase found: {word}"


if __name__ == "__main__":
    verify_all_math()
    verify_copy_rules()
    print("MATH & COPY VERIFICATION PASSED (5 examples + 20 exercises)")
    out_pdf = "/Users/pongsakron/Documents/WannBreeze/handouts/ม.ต้น/WannBreeze_มต้น_บทที่02_เลขยกกำลัง.pdf"
    result = build_handout_pdf(SPEC, out_pdf)
    print(result)
