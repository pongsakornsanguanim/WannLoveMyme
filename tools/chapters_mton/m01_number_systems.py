#!/usr/bin/env python3
"""
WannBreeze Math Handout ม.ต้น บทที่ 01 : ระบบจำนวนและตัวเลข (Number Systems)
--------------------------------------------------------------------------
- ระดับชั้น: คณิตศาสตร์ ม.ต้น (ม.1–ม.3 สสวท.)
- 2 ส่วน (4 หน้าเนื้อหา + แบบฝึกหัด 20 ข้อ + เฉลยคำตอบย่อ + เฉลยแบบละเอียด)
- ตรวจคำตอบทุกข้อและตัวอย่างด้วย Python assert 100%
- โทนสี Pastel Pink & Sky-Blue ผ่าน wannbreeze_handout_engine.py
"""
import math
import os
import sys
from fractions import Fraction

TOOLS_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from wannbreeze_handout_engine import build_handout_pdf, frac, m, sqrt

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/ม.ต้น/WannBreeze_มต้น_บทที่01_ระบบจำนวนและตัวเลข.pdf"


# ==============================================================================
# HELPER FUNCTIONS FOR BASE & ROMAN CONVERSIONS (FOR VERIFICATION)
# ==============================================================================
def to_base(n, base):
    if n == 0:
        return "0"
    digits = []
    while n > 0:
        digits.append(str(n % base))
        n //= base
    return "".join(reversed(digits))


def roman_to_int(s):
    vals = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
    total = 0
    for i, ch in enumerate(s):
        if i + 1 < len(s) and vals[ch] < vals[s[i + 1]]:
            total -= vals[ch]
        else:
            total += vals[ch]
    return total


def int_to_roman(n):
    pairs = [
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
    ]
    out = []
    for v, sym in pairs:
        while n >= v:
            out.append(sym)
            n -= v
    return "".join(out)


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL WORKED EXAMPLES + ALL 20 QUESTIONS)
# ==============================================================================
def verify_all_math():
    # --- Worked Examples ---
    # Ex 1 (PEMDAS): 24 - 18 / 3 + (-2)^3 * 2 = 24 - 6 + (-8)*2 = 18 - 16 = 2
    assert 24 - (18 // 3) + ((-2) ** 3) * 2 == 2
    # Ex 2 (Repeating decimal): 0.1666... = (16-1)/90 = 1/6; 0.2727... = 27/99 = 3/11
    assert Fraction(16 - 1, 90) == Fraction(1, 6)
    assert Fraction(27, 99) == Fraction(3, 11)
    # Ex 3 (GCD/LCM of 24 and 36)
    assert math.gcd(24, 36) == 12
    assert math.lcm(24, 36) == 72
    assert math.gcd(24, 36) * math.lcm(24, 36) == 24 * 36
    # Ex 4 (Roman & Base)
    assert roman_to_int("CDXLIV") == 444
    assert int_to_roman(1995) == "MCMXCV"
    assert int("10110", 2) == 22
    assert to_base(37, 5) == "122"

    # --- Part 1: Q1 - Q10 ---
    # Q1: |-18| - (-7) + (-12) - |9 - 15|
    q1 = abs(-18) - (-7) + (-12) - abs(9 - 15)
    assert q1 == 7, f"Q1 failed: {q1}"

    # Q2: (-4) * [18 - 3 * (-2)] / 6 + (-5)^2
    q2 = Fraction((-4) * (18 - 3 * (-2)), 6) + (-5) ** 2
    assert q2 == 9, f"Q2 failed: {q2}"

    # Q3: (-2 1/4) + 3 5/6 - (-1 5/12)
    q3 = Fraction(-9, 4) + Fraction(23, 6) - Fraction(-17, 12)
    assert q3 == 3, f"Q3 failed: {q3}"

    # Q4: (0.75 - 1/3) / (5/6) + 1.5 * (-2/5)
    q4 = (Fraction(3, 4) - Fraction(1, 3)) / Fraction(5, 6) + Fraction(3, 2) * Fraction(-2, 5)
    assert q4 == Fraction(-1, 10), f"Q4 failed: {q4}"

    # Q5: 0.777... + 0.2333... - 0.1666...
    q5 = Fraction(7, 9) + Fraction(23 - 2, 90) - Fraction(16 - 1, 90)
    assert q5 == Fraction(38, 45), f"Q5 failed: {q5}"

    # Q6: 2.3454545... = a/b (lowest terms), find a + b
    q6_frac = 2 + Fraction(345 - 3, 990)
    assert q6_frac == Fraction(129, 55), f"Q6 frac failed: {q6_frac}"
    assert math.gcd(129, 55) == 1
    assert q6_frac.numerator + q6_frac.denominator == 184

    # Q7: Classify 6 numbers: sqrt(16), sqrt(12), 22/7, pi, 0.3434..., 0.1010010001...
    # Rational: sqrt(16)=4, 22/7, 0.3434...=34/99 (3 numbers)
    # Irrational: sqrt(12)=2*sqrt(3), pi, 0.1010010001... (3 numbers)
    assert math.isqrt(16) ** 2 == 16
    assert math.isqrt(12) ** 2 != 12
    assert Fraction(34, 99) * 99 == 34

    # Q8: Cold room temp: -14 + 2.5*8 - 9
    q8 = Fraction(-14) + Fraction(5, 2) * 8 - 9
    assert q8 == -3, f"Q8 failed: {q8}"

    # Q9: Water tank: (3/4 - 2/5) * V = 28 -> V = 80
    q9 = Fraction(28) / (Fraction(3, 4) - Fraction(2, 5))
    assert q9 == 80, f"Q9 failed: {q9}"

    # Q10: Continued fraction: 1 + 1 / (2 + 1 / (3 + 1/2))
    q10 = 1 + Fraction(1, 2 + Fraction(1, 3 + Fraction(1, 2)))
    assert q10 == Fraction(23, 16), f"Q10 failed: {q10}"

    # --- Part 2: Q11 - Q20 ---
    # Q11: Positive divisors of 180
    divs_180 = [d for d in range(1, 181) if 180 % d == 0]
    assert len(divs_180) == 18, f"Q11 failed: {len(divs_180)}"
    assert (2 + 1) * (2 + 1) * (1 + 1) == 18  # 180 = 2^2 * 3^2 * 5^1

    # Q12: GCD and LCM of 48, 72, 120 -> sum
    g12 = math.gcd(48, 72, 120)
    l12 = math.lcm(48, 72, 120)
    assert g12 == 24 and l12 == 720 and (g12 + l12) == 744

    # Q13: GCD = 12, LCM = 360, a = 72 -> find b
    b13 = (12 * 360) // 72
    assert b13 == 60
    assert math.gcd(72, b13) == 12 and math.lcm(72, b13) == 360

    # Q14: Packing 84 notebooks, 126 pencils, 168 erasers into max equal bags
    bags14 = math.gcd(84, 126, 168)
    items_per_bag14 = (84 // bags14) + (126 // bags14) + (168 // bags14)
    assert bags14 == 42 and items_per_bag14 == 9

    # Q15: Flashing lights 12s, 18s, 24s starting at 08:00:00
    sec15 = math.lcm(12, 18, 24)
    assert sec15 == 72
    assert divmod(sec15, 60) == (1, 12)  # 08:01:12

    # Q16: Largest integer dividing 55, 92, 141 leaving remainders 7, 8, 9
    g16 = math.gcd(55 - 7, 92 - 8, 141 - 9)
    assert g16 == 12
    assert 55 % g16 == 7 and 92 % g16 == 8 and 141 % g16 == 9

    # Q17: Roman numerals: MCMLXXXIV -> 1984, 2026 -> MMXXVI
    assert roman_to_int("MCMLXXXIV") == 1984
    assert int_to_roman(2026) == "MMXXVI"

    # Q18: 11011_2 + 234_5 in base 10
    v18_a = int("11011", 2)
    v18_b = int("234", 5)
    assert v18_a == 27 and v18_b == 69 and (v18_a + v18_b) == 96

    # Q19: 89_10 to base 2 and base 5
    assert to_base(89, 2) == "1011001"
    assert to_base(89, 5) == "324"
    assert int("1011001", 2) == 89 and int("324", 5) == 89

    # Q20: Find digit x in base 5 such that 2x4_5 = 1000101_2
    rhs20 = int("1000101", 2)
    assert rhs20 == 69
    sols20 = [x for x in range(5) if int(f"2{x}4", 5) == rhs20]
    assert sols20 == [3], f"Q20 failed: {sols20}"


# ==============================================================================
# 2. INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE, ZERO OVERLAPPING LABELS)
# ==============================================================================
SVG_NUMBER_LINE = """
<svg viewBox="0 0 640 128" width="100%" height="122" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <defs>
    <marker id="arrR" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto">
      <path d="M0,1 L7,4 L0,7 Z" fill="#3B9EE3"/>
    </marker>
    <marker id="arrL" markerWidth="8" markerHeight="8" refX="2" refY="4" orient="auto">
      <path d="M8,1 L1,4 L8,7 Z" fill="#E05A9A"/>
    </marker>
  </defs>

  <!-- Subtle background card -->
  <rect x="2" y="2" width="636" height="124" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- Distance arcs for |-4| = 4 and |4| = 4 -->
  <path d="M 120 68 Q 220 22 316 64" fill="none" stroke="#E05A9A" stroke-width="2" stroke-dasharray="5,3"/>
  <path d="M 324 64 Q 420 22 520 68" fill="none" stroke="#3B9EE3" stroke-width="2" stroke-dasharray="5,3"/>

  <!-- Arc labels -->
  <rect x="160" y="16" width="116" height="22" rx="11" fill="#FFF0F6" stroke="#F472B6" stroke-width="1.2"/>
  <text x="218" y="31" text-anchor="middle" font-size="11.5" font-weight="700" fill="#BE3B78">|-4| = 4 หน่วย</text>

  <rect x="364" y="16" width="116" height="22" rx="11" fill="#EFF8FF" stroke="#38BDF8" stroke-width="1.2"/>
  <text x="422" y="31" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1D6FA5">|4| = 4 หน่วย</text>

  <!-- Main horizontal line -->
  <line x1="36" y1="74" x2="320" y2="74" stroke="#E05A9A" stroke-width="2.4" marker-start="url(#arrL)"/>
  <line x1="320" y1="74" x2="604" y2="74" stroke="#3B9EE3" stroke-width="2.4" marker-end="url(#arrR)"/>

  <!-- Ticks from -5 to +5 (spacing 50px, center 0 at x=320) -->
  <!-- -5:70, -4:120, -3:170, -2:220, -1:270, 0:320, 1:370, 2:420, 3:470, 4:520, 5:570 -->
  <g stroke="#64748B" stroke-width="1.5">
    <line x1="70" y1="68" x2="70" y2="80"/>
    <line x1="120" y1="68" x2="120" y2="80"/>
    <line x1="170" y1="68" x2="170" y2="80"/>
    <line x1="220" y1="68" x2="220" y2="80"/>
    <line x1="270" y1="68" x2="270" y2="80"/>
    <line x1="320" y1="66" x2="320" y2="82" stroke="#1E293B" stroke-width="2.2"/>
    <line x1="370" y1="68" x2="370" y2="80"/>
    <line x1="420" y1="68" x2="420" y2="80"/>
    <line x1="470" y1="68" x2="470" y2="80"/>
    <line x1="520" y1="68" x2="520" y2="80"/>
    <line x1="570" y1="68" x2="570" y2="80"/>
  </g>

  <!-- Highlight dots at -4, 0, +4 -->
  <circle cx="120" cy="74" r="5" fill="#E05A9A"/>
  <circle cx="320" cy="74" r="5" fill="#254B73"/>
  <circle cx="520" cy="74" r="5" fill="#3B9EE3"/>

  <!-- Numbers below ticks -->
  <g font-size="12" font-weight="600" text-anchor="middle" fill="#334155">
    <text x="70" y="96">-5</text>
    <text x="120" y="96" fill="#BE3B78" font-weight="800">-4</text>
    <text x="170" y="96">-3</text>
    <text x="220" y="96">-2</text>
    <text x="270" y="96">-1</text>
    <text x="320" y="96" fill="#0F172A" font-weight="800">0</text>
    <text x="370" y="96">1</text>
    <text x="420" y="96">2</text>
    <text x="470" y="96">3</text>
    <text x="520" y="96" fill="#1D6FA5" font-weight="800">4</text>
    <text x="570" y="96">5</text>
  </g>

  <!-- Bottom zone captions -->
  <text x="165" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#BE3B78">← จำนวนเต็มลบ (ค่าน้อยลงเรื่อยๆ)</text>
  <text x="320" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#254B73">ศูนย์</text>
  <text x="475" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#1D6FA5">จำนวนเต็มบวก (ค่ามากขึ้นเรื่อยๆ) →</text>
</svg>
"""

SVG_GCD_LCM = """
<svg viewBox="0 0 280 132" width="250" height="118" xmlns="http://www.w3.org/2000/svg">
  <rect x="2" y="2" width="276" height="128" rx="10" fill="#FFFFFF" stroke="#DCE7F5" stroke-width="1.2"/>
  <!-- Circle 24 -->
  <circle cx="108" cy="68" r="46" fill="rgba(244,114,182,0.16)" stroke="#E05A9A" stroke-width="2"/>
  <!-- Circle 36 -->
  <circle cx="172" cy="68" r="46" fill="rgba(56,189,248,0.16)" stroke="#3B9EE3" stroke-width="2"/>

  <!-- Circle headers -->
  <text x="76" y="19" text-anchor="middle" font-size="11.5" font-weight="700" fill="#BE3B78">24 = 2³ × 3</text>
  <text x="204" y="19" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1D6FA5">36 = 2² × 3²</text>

  <!-- Factors inside regions -->
  <text x="82" y="73" text-anchor="middle" font-size="15" font-weight="800" fill="#BE3B78">2</text>
  <text x="140" y="62" text-anchor="middle" font-size="12.5" font-weight="800" fill="#254B73">2, 2</text>
  <text x="140" y="80" text-anchor="middle" font-size="12.5" font-weight="800" fill="#254B73">3</text>
  <text x="198" y="73" text-anchor="middle" font-size="15" font-weight="800" fill="#1D6FA5">3</text>

  <!-- Bottom summary -->
  <text x="140" y="124" text-anchor="middle" font-size="10.5" font-weight="700" fill="#334155">ส่วนซ้ำ (ห.ร.ม.) = 12  |  รวมทั้งหมด (ค.ร.น.) = 72</text>
</svg>
"""


# ==============================================================================
# 3. CHAPTER SPECIFICATION
# ==============================================================================
SPEC = {
    "chapter_no": "01",
    "kicker": "คณิตศาสตร์ ม.ต้น · บทที่ 01",
    "title_main": "ระบบจำนวนและตัวเลข",
    "title_accent": "(Number Systems)",
    "subtitle": "ปูพื้นฐานจำนวนเต็ม เศษส่วน ทศนิยมซ้ำ จำนวนตรรกยะ–อตรรกยะเบื้องต้น ห.ร.ม. ค.ร.น. เลขโรมัน และระบบเลขฐาน พร้อมแบบฝึกหัด 20 ข้อและเฉลยละเอียด",
    "parts": [
        # ======================================================================
        # PART 1
        # ======================================================================
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "จำนวนเต็ม เศษส่วน ทศนิยม และจำนวนตรรกยะ–อตรรกยะ",
            "toc_desc": "เส้นจำนวน ค่าสัมบูรณ์ ลำดับการคำนวณ ทศนิยมซ้ำ และการจำแนกจำนวน",
            "theory_pages": [
                {
                    "title": "จำนวนเต็ม ค่าสัมบูรณ์ และสมบัติการดำเนินการ",
                    "toc_title": "1.1 จำนวนเต็ม ค่าสัมบูรณ์ และสมบัติการบวก–ลบ–คูณ–หาร",
                    "toc_desc": "เส้นจำนวน กฎเครื่องหมาย และจุดที่มักพลาด",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
                      <h2 class="ch-title">จำนวนเต็ม ค่าสัมบูรณ์ และสมบัติการดำเนินการ</h2>
                      <p class="ch-lead">ทำความเข้าใจจำนวนเต็มบวก ศูนย์ จำนวนเต็มลบ ระยะห่างบนเส้นจำนวน และกฎเครื่องหมายที่ใช้ตลอดระดับ ม.ต้น</p>
                    </div>

                    <div class="sub-h3">1. เส้นจำนวนและค่าสัมบูรณ์ (Number Line & Absolute Value)</div>
                    <p class="prose">
                      <b>จำนวนเต็ม (Integers)</b> แบ่งเป็น 3 กลุ่ม ได้แก่ <b>จำนวนเต็มบวก</b> ({m("1, 2, 3, ...")}), <b>ศูนย์</b> ({m("0")}) และ <b>จำนวนเต็มลบ</b> ({m("-1, -2, -3, ...")})
                      บนเส้นจำนวน ยิ่งอยู่ทางขวาค่าจะยิ่งมาก ส่วน <b>ค่าสัมบูรณ์</b> {m("|a|")} คือ <b>ระยะห่างจาก {m("0")} ถึง {m("a")}</b> จึงมีค่าไม่ติดลบเสมอ ({m("|a| ≥ 0")})
                    </p>
                    {SVG_NUMBER_LINE}

                    <div class="sub-h3">2. หลักการบวก ลบ คูณ และหารจำนวนเต็ม</div>
                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">การบวก &amp; การลบ</span>
                        <div class="mr-title">ดูเครื่องหมายให้ชัวร์ก่อนคิดเลข</div>
                        <p>
                          • <b>เครื่องหมายเหมือนกันบวกกัน:</b> นำค่าสัมบูรณ์มาบวกกัน แล้วใส่เครื่องหมายเดิม เช่น {m("(-5) + (-3) = -8")}<br>
                          • <b>เครื่องหมายต่างกันบวกกัน:</b> นำค่าสัมบูรณ์มาลบกัน แล้วใส่เครื่องหมายตามตัวที่ค่าสัมบูรณ์มากกว่า เช่น {m("(-9) + 4 = -5")}<br>
                          • <b>การลบ:</b> เปลี่ยนเป็นบวกด้วยจำนวนตรงข้าม {m("a - b = a + (-b)")} เช่น {m("6 - (-4) = 6 + 4 = 10")}
                        </p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">การคูณ &amp; การหาร</span>
                        <div class="mr-title">กฎเครื่องหมายเหมือนกันได้บวก ต่างกันได้ลบ</div>
                        <p>
                          • {m("(+) × (+) = (+)")} และ {m("(-) × (-) = (+)")}<br>
                          • {m("(+) × (-) = (-)")} และ {m("(-) × (+) = (-)")}<br>
                          • การหารใช้กฎเครื่องหมายเดียวกับการคูณทุกประการ เช่น {m("(-24) ÷ (-6) = 4")} และ {m("(-24) ÷ 6 = -4")}
                        </p>
                      </div>
                    </div>

                    <div class="sub-h3">3. สมบัติสำคัญของจำนวนจริงที่ใช้จัดรูปไว</div>
                    <div class="three-col">
                      <div class="mini-rule">
                        <span class="mr-badge">สลับที่ &amp; เปลี่ยนหมู่</span>
                        <div class="mr-title">ใช้ได้เฉพาะบวกกับคูณ</div>
                        <p>{m("a + b = b + a")}<br>{m("a × b = b × a")}<br>ลบและหารสลับที่ไม่ได้</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">การแจกแจง</span>
                        <div class="mr-title">ดึงตัวร่วมช่วยคิดเร็ว</div>
                        <p>{m("a(b + c) = ab + ac")}<br>เช่น {m("17×6 + 17×4 = 17×10 = 170")}</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">เอกลักษณ์ &amp; ศูนย์</span>
                        <div class="mr-title">บทบาทของ 0 และ 1</div>
                        <p>{m("a + 0 = a")}, {m("a × 1 = a")}<br>{m("a × 0 = 0")} และ {m("0 ÷ a = 0")} (เมื่อ {m("a ≠ 0")})</p>
                      </div>
                    </div>

                    <div class="warn-strip">
                      <b>จุดที่มักพลาดในห้องสอบ:</b> (1) <b>0 ไม่ใช่จำนวนเต็มบวก</b> และไม่ใช่จำนวนเต็มลบ &nbsp;|&nbsp;
                      (2) <b>ห้ามหารด้วย 0</b> ({m("5 ÷ 0")} ไม่มีนิยาม) &nbsp;|&nbsp;
                      (3) {m("-3² = -(3×3) = -9")} แต่ {m("(-3)² = (-3)×(-3) = 9")} วงเล็บเปลี่ยนเครื่องหมายทันที
                    </div>
                    """,
                },
                {
                    "title": "ลำดับการคำนวณ ทศนิยมซ้ำ และจำนวนตรรกยะ–อตรรกยะ",
                    "toc_title": "1.2 ลำดับการคำนวณ ทศนิยมซ้ำ และตรรกยะ–อตรรกยะ",
                    "toc_desc": "PEMDAS สูตรแปลงทศนิยมซ้ำเป็นเศษส่วน และการแยกประเภทจำนวน",
                    "html": f"""
                    <div class="sub-h3">4. ลำดับการคำนวณ (Order of Operations : PEMDAS)</div>
                    <p class="prose">
                      เมื่อมีหลายเครื่องหมายในข้อเดียวกัน ต้องทำตามลำดับต่อไปนี้เสมอ ห้ามคิดจากซ้ายไปขวาแบบไม่ดูลำดับ
                    </p>
                    <div class="formula-box">
                      <div class="fb-row"><b>ขั้นที่ 1:</b> ในวงเล็บ {m("( ), [ ], { }")} ทำจากวงเล็บชั้นในสุดออกมา &nbsp;→&nbsp; <b>ขั้นที่ 2:</b> เลขยกกำลังและราก</div>
                      <div class="fb-row"><b>ขั้นที่ 3:</b> คูณ ({m("×")}) และ หาร ({m("÷")}) ศักดิ์เท่ากัน ทำจากซ้ายไปขวา &nbsp;→&nbsp; <b>ขั้นที่ 4:</b> บวก ({m("+")}) และ ลบ ({m("-")}) ทำจากซ้ายไปขวา</div>
                    </div>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 1 · ลำดับการคำนวณ</div>
                      <p class="ex-q">จงหาค่าของ {m("24 - 18 ÷ 3 + (-2)³ × 2")}</p>
                      <div class="ex-sol">
                        ทำเลขยกกำลังก่อน: {m("(-2)³ = -8")} &nbsp;→&nbsp; ทำคูณและหารจากซ้ายไปขวา: {m("18 ÷ 3 = 6")} และ {m("(-8) × 2 = -16")}<br>
                        นำมาบวกลบจากซ้ายไปขวา: {m("24 - 6 + (-16) = 18 - 16 = 2")}
                        <div class="ans-highlight">ตอบ {m("2")}</div>
                      </div>
                    </div>

                    <div class="sub-h3">5. จำนวนตรรกยะ vs จำนวนอตรรกยะ (เบื้องต้นระดับ ม.ต้น)</div>
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th style="width:24%;">ประเภทจำนวน</th>
                          <th style="width:38%;">นิยามและลักษณะสำคัญ</th>
                          <th style="width:38%;">ตัวอย่างที่พบบ่อย</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>จำนวนตรรกยะ</b><br>(Rational)</td>
                          <td style="text-align:left;">เขียนในรูปเศษส่วน {frac("a", "b")} ได้ (โดย {m("a, b")} เป็นจำนวนเต็ม และ {m("b ≠ 0")}) ได้แก่ จำนวนเต็ม เศษส่วน ทศนิยมรู้จบ และทศนิยมซ้ำ</td>
                          <td style="text-align:left;">{m("-5, 0, 7")}, {frac("3", "4")}, {m("0.25")}, {m("0.3̇")}, {sqrt("25")} {m("(= 5)")}, {frac("22", "7")}</td>
                        </tr>
                        <tr>
                          <td><b>จำนวนอตรรกยะ</b><br>(Irrational)</td>
                          <td style="text-align:left;">เขียนเป็นเศษส่วนของจำนวนเต็มไม่ได้ เมื่อเขียนเป็นทศนิยมจะเป็น <b>ทศนิยมไม่รู้จบและไม่ซ้ำ</b></td>
                          <td style="text-align:left;">{sqrt("2")}, {sqrt("3")}, {sqrt("12")}, {m("π")} ({m("3.14159...")}), {m("0.1010010001...")}</td>
                        </tr>
                      </tbody>
                    </table>

                    <div class="sub-h3">6. การแปลงทศนิยมซ้ำเป็นเศษส่วนอย่างง่าย</div>
                    <div class="cheat-grid">
                      <div class="cheat-card">
                        <div class="cc-formula">ตัวเศษ = ทั้งหมด − ตัวไม่ซ้ำ<br>ตัวส่วน = 9 (ซ้ำ) ตามด้วย 0 (ไม่ซ้ำ)</div>
                        <div class="cc-explain">
                          • <b>ซ้ำทุกตำแหน่งหลังจุด:</b> ใส่เลข {m("9")} เท่าจำนวนตัวซ้ำ เช่น {m("0.2̇7̇ =")} {frac("27", "99")} {m("=")} {frac("3", "11")}<br>
                          • <b>ซ้ำไม่ครบทุกตำแหน่ง:</b> นำเลขหลังจุดทั้งหมดลบเลขส่วนที่ไม่ซ้ำ แล้วหารด้วย {m("9")} เท่าจำนวนตัวซ้ำ ตามด้วย {m("0")} เท่าจำนวนตัวไม่ซ้ำ
                        </div>
                      </div>
                    </div>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 2 · แปลงทศนิยมซ้ำเป็นเศษส่วนอย่างต่ำ</div>
                      <p class="ex-q">จงเขียน {m("0.16̇")} (หมายถึง {m("0.1666...")}) ในรูปเศษส่วนอย่างต่ำ</p>
                      <div class="ex-sol">
                        เลขหลังจุดทั้งหมดคือ {m("16")}, ส่วนที่ไม่ซ้ำคือ {m("1")} | มีตัวซ้ำ {m("1")} ตัว (ใส่ {m("9")} หนึ่งตัว) และตัวไม่ซ้ำ {m("1")} ตัว (ใส่ {m("0")} หนึ่งตัว)<br>
                        จะได้ {m("0.16̇ =")} {frac("16 - 1", "90")} {m("=")} {frac("15", "90")} {m("=")} {frac("1", "6")} &nbsp;(หากมีจำนวนเต็มหน้าจุด ให้แยกเก็บไว้บวกตอนท้าย)
                        <div class="ans-highlight">ตอบ {frac("1", "6")}</div>
                      </div>
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 1,
                    "tag": "พื้นฐาน · ค่าสัมบูรณ์และจำนวนเต็ม",
                    "body": f"จงหาค่าของ {m('|-18| - (-7) + (-12) - |9 - 15|')}",
                    "short_ans": m("7"),
                    "sol_html": (
                        "<p>หาค่าสัมบูรณ์แต่ละก้อนก่อน: |-18| = 18 และ |9 - 15| = |-6| = 6<br>"
                        "แทนค่าลงในโจทย์: 18 - (-7) + (-12) - 6 = 18 + 7 - 12 - 6 = 25 - 12 - 6 = <b>7</b></p>"
                    ),
                },
                {
                    "num": 2,
                    "tag": "พื้นฐาน · ลำดับการคำนวณ",
                    "body": f"จงหาค่าของ {m('(-4) × [18 - 3 × (-2)] ÷ 6 + (-5)²')}",
                    "short_ans": m("9"),
                    "sol_html": (
                        "<p>1) ทำในวงเล็บใหญ่ (คูณก่อนลบ): 3 × (-2) = -6 ดังนั้น 18 - (-6) = 18 + 6 = 24<br>"
                        "2) ทำเลขยกกำลัง: (-5)² = 25 และคูณ–หารซ้ายไปขวา: (-4) × 24 ÷ 6 = (-96) ÷ 6 = -16<br>"
                        "3) นำมาบวกกัน: -16 + 25 = <b>9</b></p>"
                    ),
                },
                {
                    "num": 3,
                    "tag": "พื้นฐาน · บวกลบเศษส่วนคละ",
                    "body": f"จงหาค่าของ {m('(-2')}{frac('1', '4')}{m(') + 3')}{frac('5', '6')}{m(' - (-1')}{frac('5', '12')}{m(')')}",
                    "short_ans": m("3"),
                    "sol_html": (
                        f"<p>เปลี่ยนเป็นเศษเกินและจัดการลบชนลบ: {frac('-9', '4')} + {frac('23', '6')} + {frac('17', '12')}<br>"
                        f"ทำส่วนเป็น 12: {frac('-27', '12')} + {frac('46', '12')} + {frac('17', '12')} = {frac('36', '12')} = <b>3</b></p>"
                    ),
                },
                {
                    "num": 4,
                    "tag": "มาตรฐาน · เศษส่วนและทศนิยมผสม",
                    "body": f"จงหาค่าของ {m('(0.75 - ')}{frac('1', '3')}{m(') ÷ ')}{frac('5', '6')}{m(' + 1.5 × (-')}{frac('2', '5')}{m(')')}",
                    "short_ans": f"{frac('-1', '10')} ({m('-0.1')})",
                    "sol_html": (
                        f"<p>เปลี่ยน 0.75 = {frac('3', '4')} และ 1.5 = {frac('3', '2')}<br>"
                        f"• ก้อนหน้า: ({frac('3', '4')} - {frac('1', '3')}) ÷ {frac('5', '6')} = {frac('5', '12')} × {frac('6', '5')} = {frac('1', '2')} &nbsp;|&nbsp; "
                        f"• ก้อนหลัง: {frac('3', '2')} × (-{frac('2', '5')}) = -{frac('3', '5')}<br>"
                        f"รวมสองก้อน: {frac('1', '2')} - {frac('3', '5')} = {frac('5 - 6', '10')} = <b>-{frac('1', '10')}</b> (หรือ -0.1)</p>"
                    ),
                },
                {
                    "num": 5,
                    "tag": "มาตรฐาน · บวกลบทศนิยมซ้ำ",
                    "body": f"จงหาค่าของ {m('0.7̇ + 0.23̇ - 0.16̇')} ในรูปเศษส่วนอย่างต่ำ",
                    "short_ans": frac("38", "45"),
                    "sol_html": (
                        f"<p>แปลงแต่ละตัวเป็นเศษส่วนส่วน 90: 0.7̇ = {frac('7', '9')} = {frac('70', '90')}, "
                        f"0.23̇ = {frac('23 - 2', '90')} = {frac('21', '90')}, 0.16̇ = {frac('16 - 1', '90')} = {frac('15', '90')}<br>"
                        f"บวกลบกัน: {frac('70 + 21 - 15', '90')} = {frac('76', '90')} = <b>{frac('38', '45')}</b></p>"
                    ),
                },
                {
                    "num": 6,
                    "tag": "มาตรฐาน · ทศนิยมซ้ำที่มีจำนวนเต็มนำหน้า",
                    "body": f"ถ้าเขียนทศนิยมซ้ำ {m('2.34̇5̇')} (หมายถึง {m('2.3454545...')}) ในรูปเศษส่วนอย่างต่ำ {frac('a', 'b')} จงหาค่าของ {m('a + b')}",
                    "short_ans": m("184"),
                    "sol_html": (
                        f"<p>แยกจำนวนเต็ม: 2.34̇5̇ = 2 + 0.34̇5̇ &nbsp;โดย 0.34̇5̇ = {frac('345 - 3', '990')} = {frac('342', '990')} = {frac('19', '55')} (หารด้วย 18)<br>"
                        f"รวมกับจำนวนเต็ม: 2 + {frac('19', '55')} = {frac('129', '55')} (อย่างต่ำแล้ว) ดังนั้น a = 129, b = 55 และ a + b = <b>184</b></p>"
                    ),
                },
                {
                    "num": 7,
                    "tag": "มาตรฐาน · จำนวนตรรกยะและอตรรกยะ",
                    "body": (
                        f"กำหนดจำนวน 6 จำนวน ได้แก่ {sqrt('16')}, {sqrt('12')}, {frac('22', '7')}, {m('π')}, {m('0.343434...')} และ {m('0.1010010001...')}<br>"
                        f"จงระบุว่ามี <b>จำนวนตรรกยะ</b> กี่จำนวน และ <b>จำนวนอตรรกยะ</b> กี่จำนวน"
                    ),
                    "short_ans": "ตรรกยะ 3, อตรรกยะ 3",
                    "sol_html": (
                        f"<p>• <b>จำนวนตรรกยะ (3 จำนวน):</b> {sqrt('16')} = 4 (จำนวนเต็ม), {frac('22', '7')} (เศษส่วน), 0.343434... = {frac('34', '99')} (ทศนิยมซ้ำ)<br>"
                        f"• <b>จำนวนอตรรกยะ (3 จำนวน):</b> {sqrt('12')} (ถอดรากไม่ลงตัว), π (ไม่รู้จบไม่ซ้ำ), 0.1010010001... (ศูนย์คั่นเพิ่มขึ้นเรื่อยๆ ไม่ซ้ำเป็นคาบ)</p>"
                    ),
                },
                {
                    "num": 8,
                    "tag": "ประยุกต์ · โจทย์ปัญหาอุณหภูมิ",
                    "body": "ห้องเย็นแห่งหนึ่งตั้งอุณหภูมิไว้ที่ -14 °C เมื่อเปิดเครื่องปรับอุณหภูมิให้อุ่นขึ้น อุณหภูมิเพิ่มขึ้นนาทีละ 2.5 °C เป็นเวลา 8 นาที จากนั้นเปิดพัดลมระบายความเย็นทำให้อุณหภูมิลดลงอีก 9 °C อุณหภูมิสุดท้ายในห้องเย็นเป็นกี่องศาเซลเซียส",
                    "short_ans": "-3 °C",
                    "sol_html": (
                        "<p>อุณหภูมิที่เพิ่มขึ้นใน 8 นาที: 2.5 × 8 = 20 °C → อุณหภูมิเพิ่มเป็น -14 + 20 = 6 °C<br>"
                        "จากนั้นลดลงอีก 9 °C: 6 - 9 = <b>-3 °C</b></p>"
                    ),
                },
                {
                    "num": 9,
                    "tag": "ประยุกต์ · โจทย์ปัญหาเศษส่วน",
                    "body": f"ถังน้ำใบหนึ่งมีน้ำอยู่ {frac('2', '5')} ของความจุถัง เมื่อเติมน้ำเพิ่มลงไปอีก 28 ลิตร จะมีน้ำอยู่ {frac('3', '4')} ของความจุถัง ถังใบนี้จุน้ำได้กี่ลิตร",
                    "short_ans": "80 ลิตร",
                    "sol_html": (
                        f"<p>ให้ถังจุน้ำ x ลิตร ส่วนต่างที่เติมเพิ่มคือ {frac('3', '4')} - {frac('2', '5')} = {frac('15 - 8', '20')} = {frac('7', '20')} ของถัง<br>"
                        f"ตั้งสมการ: {frac('7', '20')}x = 28 → x = 28 × {frac('20', '7')} = <b>80 ลิตร</b></p>"
                    ),
                },
                {
                    "num": 10,
                    "tag": "ท้าทาย · เศษส่วนซ้อน",
                    "body": f"จงหาค่าของ {m('1 +')} {frac('1', '2 + ' + frac('1', '3 + ' + frac('1', '2')))} ในรูปเศษส่วนอย่างต่ำ",
                    "short_ans": frac("23", "16"),
                    "sol_html": (
                        f"<p>ทำจากชั้นล่างสุดขึ้นไปทีละขั้น:<br>"
                        f"1) 3 + {frac('1', '2')} = {frac('7', '2')} → กลับเศษส่วนได้ {frac('2', '7')} &nbsp;|&nbsp; "
                        f"2) 2 + {frac('2', '7')} = {frac('16', '7')} → กลับเศษส่วนได้ {frac('7', '16')}<br>"
                        f"3) รวมชั้นบนสุด: 1 + {frac('7', '16')} = <b>{frac('23', '16')}</b></p>"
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
            "title": "ตัวประกอบ ห.ร.ม. ค.ร.น. เลขโรมัน และระบบเลขฐาน",
            "toc_desc": "จำนวนเฉพาะ สูตรนับตัวประกอบ โจทย์ ห.ร.ม.–ค.ร.น. เลขโรมัน และฐาน 2, 5, 10",
            "theory_pages": [
                {
                    "title": "ตัวประกอบ จำนวนเฉพาะ ห.ร.ม. และ ค.ร.น.",
                    "toc_title": "2.1 ตัวประกอบ จำนวนเฉพาะ ห.ร.ม. และ ค.ร.น.",
                    "toc_desc": "การแยกตัวประกอบ สูตรนับตัวประกอบบวก และความสัมพันธ์ ห.ร.ม. × ค.ร.น.",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
                      <h2 class="ch-title">ตัวประกอบ จำนวนเฉพาะ ห.ร.ม. และ ค.ร.น.</h2>
                      <p class="ch-lead">หัวใจสำคัญของการแก้โจทย์แบ่งของและเวลาพร้อมกัน พร้อมสูตรนับจำนวนตัวประกอบที่ใช้บ่อยในข้อสอบ ม.ต้น</p>
                    </div>

                    <div class="sub-h3">1. จำนวนเฉพาะ และการนับจำนวนตัวประกอบบวกทั้งหมด</div>
                    <p class="prose">
                      <b>จำนวนเฉพาะ (Prime Number)</b> คือ จำนวนนับที่มากกว่า {m("1")} และมีตัวประกอบบวกเพียง 2 ตัว คือ {m("1")} กับตัวมันเอง
                      (จำนวนเฉพาะ 1–50 ได้แก่ {m("2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47")} — จำไว้ว่า <b>1 ไม่ใช่จำนวนเฉพาะ</b> และ <b>2 เป็นจำนวนเฉพาะคู่เพียงตัวเดียว</b>)
                    </p>
                    <div class="formula-hero">
                      <div class="fh-eq">ถ้า {m("N = pᵃ · qᵇ · rᶜ")}</div>
                      <div class="fh-meta">
                        จำนวนตัวประกอบบวกทั้งหมดของ {m("N")} เท่ากับ <b>{m("(a + 1)(b + 1)(c + 1)")}</b> ตัว<br>
                        <div class="fh-note">ตัวอย่าง: {m("24 = 2³ × 3¹")} มีตัวประกอบบวกทั้งหมด {m("(3+1)(1+1) = 4 × 2 = 8")} ตัว</div>
                      </div>
                    </div>

                    <div class="sub-h3">2. ห.ร.ม. (ตัวหารร่วมมาก) และ ค.ร.น. (ตัวคูณร่วมน้อย)</div>
                    <div class="example-box">
                      <div class="ex-label">ภาพจำง่ายๆ · เปรียบเทียบ ห.ร.ม. และ ค.ร.น. ของ 24 และ 36</div>
                      <div class="ex-split">
                        <div class="ex-split-svg">{SVG_GCD_LCM}</div>
                        <div class="ex-split-text">
                          • <b>ห.ร.ม. (GCD):</b> เลือกเฉพาะตัวประกอบเฉพาะที่ <b>ซ้ำกันทุกตัว</b> โดยใช้ <b>เลขชี้กำลังน้อยสุด</b><br>
                            → {m("ห.ร.ม.(24, 36) = 2² × 3¹ = 12")}<br>
                          • <b>ค.ร.น. (LCM):</b> เลือกตัวประกอบเฉพาะ <b>ทุกชนิดที่มี</b> โดยใช้ <b>เลขชี้กำลังมากสุด</b><br>
                            → {m("ค.ร.น.(24, 36) = 2³ × 3² = 72")}<br>
                          • <b>ความสัมพันธ์ (ใช้ได้เฉพาะ 2 จำนวน):</b><br>
                            <b>{m("ห.ร.ม.(a, b) × ค.ร.น.(a, b) = a × b")}</b> &nbsp;(เช่น {m("12 × 72 = 864 = 24 × 36")})
                        </div>
                      </div>
                    </div>

                    <div class="sub-h3">3. วิธีสังเกตโจทย์ปัญหา ห.ร.ม. และ ค.ร.น.</div>
                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">แนวโจทย์ ห.ร.ม.</span>
                        <div class="mr-title">แบ่งของให้เท่าๆ กัน / มากที่สุด</div>
                        <p>
                          • จัดของหลายชนิดใส่ถุงให้ได้ <b>มากที่สุด</b> โดยไม่เหลือเศษ<br>
                          • ตัดเชือก/กระเบื้องให้ยาวหรือใหญ่ที่สุดเท่ากัน<br>
                          • <b>แบบเหลือเศษ:</b> นำเศษไป <b>ลบออกก่อน</b> แล้วจึงหา ห.ร.ม.
                        </p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">แนวโจทย์ ค.ร.น.</span>
                        <div class="mr-title">เกิดขึ้นพร้อมกันอีกครั้ง / น้อยที่สุด</div>
                        <p>
                          • ไฟกระพริบ รถออกวิ่ง ตีระฆัง <b>พร้อมกันอีกครั้ง</b><br>
                          • หาจำนวนนับที่ <b>น้อยที่สุด</b> ที่หารด้วยทุกตัวลงตัว<br>
                          • <b>แบบเหลือเศษเท่ากัน r:</b> หา ค.ร.น. ก่อน แล้วค่อย <b>บวกเศษ r</b>
                        </p>
                      </div>
                    </div>
                    """,
                },
                {
                    "title": "เลขโรมัน และระบบเลขฐาน",
                    "toc_title": "2.2 เลขโรมัน และระบบเลขฐาน (ฐานสอง ฐานห้า ฐานสิบ)",
                    "toc_desc": "ตารางสัญลักษณ์ I–M หลักการเขียนแบบบวก/ลบ และการแปลงเลขฐาน",
                    "html": f"""
                    <div class="sub-h3">4. ระบบตัวเลขโรมัน (Roman Numerals)</div>
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th>สัญลักษณ์</th><th>I</th><th>V</th><th>X</th><th>L</th><th>C</th><th>D</th><th>M</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>ค่าในฐานสิบ</b></td><td>1</td><td>5</td><td>10</td><td>50</td><td>100</td><td>500</td><td>1,000</td>
                        </tr>
                      </tbody>
                    </table>
                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">หลักการเขียนแบบบวก &amp; ลบ</span>
                        <div class="mr-title">เรียงมากไปน้อยให้บวก น้อยนำหน้ามากให้ลบ</div>
                        <p>
                          • เขียนตัวซ้ำติดกันได้ไม่เกิน <b>3 ตัว</b> (เช่น {m("III = 3, XXX = 30")})<br>
                          • คู่แบบลบมาตรฐานมี 6 คู่เท่านั้น: <b>{m("IV=4, IX=9, XL=40, XC=90, CD=400, CM=900")}</b>
                        </p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">ตัวอย่างเลขโรมัน</span>
                        <div class="mr-title">แบ่งอ่านทีละหลัก (พัน ร้อย สิบ หน่วย)</div>
                        <p>
                          • {m("CDXLIV = 400 + 40 + 4 = 444")}<br>
                          • {m("1,995 = 1000 + 900 + 90 + 5 = MCMXCV")}
                        </p>
                      </div>
                    </div>

                    <div class="sub-h3">5. ระบบเลขฐาน (Number Bases : ฐานสอง ฐานห้า และฐานสิบ)</div>
                    <p class="prose">
                      เลขในระบบ <b>ฐาน {m("b")}</b> จะใช้เลขโดดตั้งแต่ {m("0")} ถึง {m("b - 1")} เท่านั้น เช่น <b>ฐานสอง</b> ใช้เฉพาะ {m("0, 1")} และ <b>ฐานห้า</b> ใช้เฉพาะ {m("0, 1, 2, 3, 4")}
                    </p>
                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">ฐานอื่น → ฐานสิบ</span>
                        <div class="mr-title">กระจายคูณค่าประจำหลัก ({m("b⁰, b¹, b², ...")})</div>
                        <p>
                          เริ่มนับเลขชี้กำลังจากหลักขวาสุดคือ {m("b⁰ = 1")}<br>
                          <b>ตัวอย่าง:</b> แปลง {m("10110₂")} เป็นฐานสิบ<br>
                          {m("= (1×2⁴) + (0×2³) + (1×2²) + (1×2¹) + (0×2⁰)")}<br>
                          {m("= 16 + 0 + 4 + 2 + 0 = 22")}
                        </p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">ฐานสิบ → ฐานอื่น</span>
                        <div class="mr-title">หารสั้นด้วยฐานนั้น เก็บเศษจากล่างขึ้นบน</div>
                        <p>
                          <b>ตัวอย่าง:</b> แปลง {m("37")} เป็นเลขฐานห้า<br>
                          • {m("37 ÷ 5 = 7")} เศษ <b>2</b><br>
                          • {m("7 ÷ 5 = 1")} เศษ <b>2</b><br>
                          • {m("1 ÷ 5 = 0")} เศษ <b>1</b> → อ่านย้อนขึ้นได้ <b>{m("122₅")}</b>
                        </p>
                      </div>
                    </div>

                    <div class="tip-card">
                      <div class="tip-title">หลักตรวจสอบความถูกต้องของเลขฐาน</div>
                      <p>
                        • เลขโดดทุกหลักต้อง <b>น้อยกว่าเลขฐานเสมอ</b> เช่น {m("253₅")} เขียนไม่ได้ เพราะฐานห้าห้ามมีเลข {m("5")}<br>
                        • เมื่อต้องการบวกหรือเปรียบเทียบเลขต่างฐาน (เช่น ฐานสองกับฐานห้า) วิธีที่ปลอดภัยและผิดพลาดน้อยที่สุดคือ <b>แปลงเป็นฐานสิบทั้งหมดก่อน</b>
                      </p>
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 11,
                    "tag": "พื้นฐาน · แยกตัวประกอบ",
                    "body": "จงแยกตัวประกอบของ 180 ให้อยู่ในรูปเลขยกกำลังของจำนวนเฉพาะ แล้วหาว่า 180 มีตัวประกอบบวกทั้งหมดกี่ตัว",
                    "short_ans": "18 ตัว",
                    "sol_html": (
                        "<p>แยกตัวประกอบ: 180 = 18 × 10 = (2 × 3²) × (2 × 5) = 2² × 3² × 5¹<br>"
                        "จำนวนตัวประกอบบวกทั้งหมด = (2 + 1)(2 + 1)(1 + 1) = 3 × 3 × 2 = <b>18 ตัว</b></p>"
                    ),
                },
                {
                    "num": 12,
                    "tag": "พื้นฐาน · ห.ร.ม. และ ค.ร.น.",
                    "body": "จงหาผลบวกของ ห.ร.ม. และ ค.ร.น. ของ 48, 72 และ 120",
                    "short_ans": m("744"),
                    "sol_html": (
                        "<p>แยกตัวประกอบ: 48 = 2⁴ × 3, &nbsp;72 = 2³ × 3², &nbsp;120 = 2³ × 3 × 5<br>"
                        "• ห.ร.ม. = 2³ × 3 = 24 &nbsp;|&nbsp; • ค.ร.น. = 2⁴ × 3² × 5 = 720<br>"
                        "ผลบวกของ ห.ร.ม. และ ค.ร.น. เท่ากับ 24 + 720 = <b>744</b></p>"
                    ),
                },
                {
                    "num": 13,
                    "tag": "มาตรฐาน · ความสัมพันธ์ ห.ร.ม. × ค.ร.น.",
                    "body": "จำนวนนับสองจำนวนมี ห.ร.ม. เท่ากับ 12 และ ค.ร.น. เท่ากับ 360 ถ้าจำนวนหนึ่งคือ 72 จงหาอีกจำนวนหนึ่ง",
                    "short_ans": m("60"),
                    "sol_html": (
                        f"<p>ใช้ความสัมพันธ์: ห.ร.ม.(a, b) × ค.ร.น.(a, b) = a × b → 12 × 360 = 72 × b<br>"
                        f"แก้สมการ: b = {frac('12 × 360', '72')} = <b>60</b> (ตรวจคำตอบ: ห.ร.ม.(72, 60) = 12 และ ค.ร.น.(72, 60) = 360)</p>"
                    ),
                },
                {
                    "num": 14,
                    "tag": "มาตรฐาน · โจทย์ปัญหา ห.ร.ม.",
                    "body": "ครูมีสมุด 84 เล่ม ดินสอ 126 แท่ง และยางลบ 168 ก้อน ต้องการจัดใส่ถุงของขวัญให้แต่ละถุงมีของแต่ละชนิดจำนวนเท่าๆ กันโดยไม่เหลือเศษ จะจัดได้มากที่สุดกี่ถุง และแต่ละถุงมีของรวมกันทั้งหมดกี่ชิ้น",
                    "short_ans": "42 ถุง, ถุงละ 9 ชิ้น",
                    "sol_html": (
                        "<p>หา ห.ร.ม. ของ 84, 126, 168: 84 = 2²×3×7, 126 = 2×3²×7, 168 = 2³×3×7 → ห.ร.ม. = 2×3×7 = <b>42 ถุง</b><br>"
                        "แต่ละถุงมีสมุด 84÷42 = 2 เล่ม, ดินสอ 126÷42 = 3 แท่ง, ยางลบ 168÷42 = 4 ก้อน รวม 2 + 3 + 4 = <b>9 ชิ้น</b></p>"
                    ),
                },
                {
                    "num": 15,
                    "tag": "มาตรฐาน · โจทย์ปัญหา ค.ร.น.",
                    "body": "หลอดไฟประดับ 3 สี ได้แก่ สีแดง สีฟ้า และสีชมพู กระพริบทุกๆ 12 วินาที, 18 วินาที และ 24 วินาที ตามลำดับ ถ้าหลอดไฟทั้ง 3 สีกระพริบพร้อมกันเวลา 08.00 น. จะกระพริบพร้อมกันอีกครั้งเวลาใด",
                    "short_ans": "08:01:12 น.",
                    "sol_html": (
                        "<p>หา ค.ร.น. ของ 12, 18, 24: 12 = 2²×3, 18 = 2×3², 24 = 2³×3 → ค.ร.น. = 2³ × 3² = 72 วินาที<br>"
                        "แปลง 72 วินาที เป็น 1 นาที 12 วินาที → กระพริบพร้อมกันอีกครั้งเวลา <b>08:01:12 น.</b></p>"
                    ),
                },
                {
                    "num": 16,
                    "tag": "ประยุกต์ · ห.ร.ม. แบบเหลือเศษ",
                    "body": "จงหาจำนวนนับที่มากที่สุดที่นำไปหาร 55, 92 และ 141 แล้วเหลือเศษ 7, 8 และ 9 ตามลำดับ",
                    "short_ans": m("12"),
                    "sol_html": (
                        "<p>นำเศษไปลบออกจากตัวตั้งก่อน: 55 - 7 = 48, &nbsp;92 - 8 = 84, &nbsp;141 - 9 = 132<br>"
                        "หา ห.ร.ม. ของ 48, 84, 132 ได้ <b>12</b> (48 = 12×4, 84 = 12×7, 132 = 12×11 และ 12 > 9 จึงใช้ได้จริง)</p>"
                    ),
                },
                {
                    "num": 17,
                    "tag": "พื้นฐาน · เลขโรมัน",
                    "body": (
                        "จงแปลงตัวเลขต่อไปนี้<div class='sub-list'>"
                        "<div>(1) เขียนเลขโรมัน <b>MCMLXXXIV</b> เป็นเลขอารบิก</div>"
                        "<div>(2) เขียนเลขอารบิก <b>2026</b> เป็นเลขโรมัน</div></div>"
                    ),
                    "short_ans": "(1) 1984, (2) MMXXVI",
                    "sol_html": (
                        "<p>(1) แยกกลุ่มตามหลัก: M(1000) + CM(900) + LXXX(80) + IV(4) = <b>1984</b><br>"
                        "(2) แยก 2026 = 2000 + 20 + 6 → MM + XX + VI = <b>MMXXVI</b></p>"
                    ),
                },
                {
                    "num": 18,
                    "tag": "พื้นฐาน · แปลงเลขฐานเป็นฐานสิบ",
                    "body": f"จงหาค่าของ {m('11011₂ + 234₅')} ในระบบเลขฐานสิบ",
                    "short_ans": m("96"),
                    "sol_html": (
                        "<p>• 11011₂ = (1×2⁴) + (1×2³) + (0×2²) + (1×2¹) + (1×2⁰) = 16 + 8 + 0 + 2 + 1 = 27<br>"
                        "• 234₅ = (2×5²) + (3×5¹) + (4×5⁰) = 50 + 15 + 4 = 69 → รวมในฐานสิบ: 27 + 69 = <b>96</b></p>"
                    ),
                },
                {
                    "num": 19,
                    "tag": "มาตรฐาน · แปลงฐานสิบเป็นฐานสองและฐานห้า",
                    "body": "จงแปลงจำนวน 89 (ในระบบเลขฐานสิบ) ให้เป็น (1) เลขฐานสอง และ (2) เลขฐานห้า",
                    "short_ans": f"{m('1011001₂')}, {m('324₅')}",
                    "sol_html": (
                        "<p>(1) หารด้วย 2 เก็บเศษ: 89→44(1)→22(0)→11(0)→5(1)→2(1)→1(0)→0(1) อ่านย้อนขึ้นได้ <b>1011001₂</b><br>"
                        "(2) หารด้วย 5 เก็บเศษ: 89→17(4)→3(2)→0(3) อ่านย้อนขึ้นได้ <b>324₅</b></p>"
                    ),
                },
                {
                    "num": 20,
                    "tag": "ท้าทาย · สมการเลขฐาน",
                    "body": f"ถ้า {m('2x4₅ = 1000101₂')} โดยที่ {m('x')} เป็นเลขโดดในระบบเลขฐานห้า จงหาค่าของ {m('x')}",
                    "short_ans": m("3"),
                    "sol_html": (
                        "<p>แปลงฝั่งขวาเป็นฐานสิบ: 1000101₂ = 1×2⁶ + 1×2² + 1×2⁰ = 64 + 4 + 1 = 69<br>"
                        "แปลงฝั่งซ้าย: 2x4₅ = (2×5²) + (x×5¹) + (4×5⁰) = 54 + 5x → แก้สมการ 54 + 5x = 69 ได้ <b>x = 3</b> (0 ≤ 3 < 5)</p>"
                    ),
                },
            ],
        },
    ],
}


def verify_tone_clean(spec_obj):
    """Ensure zero forbidden AI-sounding phrases appear anywhere in the spec."""
    forbidden = ["ภาษามนุษย์", "ฉบับปรับปรุงใหม่", "ร้องอ๋อ", "ปอกกล้วย", "ทริคเทพ", "สมบัติเทพ", "เป๊ะ", "✨"]
    text = repr(spec_obj)
    for bad in forbidden:
        assert bad not in text, f"Forbidden phrase found in spec: {bad}"


if __name__ == "__main__":
    verify_all_math()
    verify_tone_clean(SPEC)
    build_handout_pdf(SPEC, OUTPUT_PDF)
