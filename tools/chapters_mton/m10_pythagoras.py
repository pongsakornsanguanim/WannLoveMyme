#!/usr/bin/env python3
"""
WannBreeze Math Handout ม.ต้น บทที่ 10 : ทฤษฎีบทพีทาโกรัส (Pythagorean Theorem)
---------------------------------------------------------------------------------
- ระดับชั้น: คณิตศาสตร์ ม.ต้น (ม.2 สสวท.)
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

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/ม.ต้น/WannBreeze_มต้น_บทที่10_ทฤษฎีบทพีทาโกรัส.pdf"


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL WORKED EXAMPLES + ALL 20 QUESTIONS)
# ==============================================================================
def classify_triangle(a, b, c):
    sides = sorted([a, b, c])
    x, y, z = sides
    if x + y <= z:
        return "invalid"
    lhs = z * z
    rhs = x * x + y * y
    if lhs == rhs:
        return "right"
    if lhs < rhs:
        return "acute"
    return "obtuse"


def verify_all_math():
    # --- Pythagorean Triples in Theory ---
    for a, b, c in [(3, 4, 5), (5, 12, 13), (7, 24, 25), (8, 15, 17), (9, 40, 41), (20, 21, 29)]:
        assert a * a + b * b == c * c

    # --- Worked Examples ---
    # Ex 1: c = 25, a = 15 -> b = 20
    assert 25**2 - 15**2 == 20**2
    # Ex 2: legs 4 and 6 -> c = sqrt(52) = 2*sqrt(13)
    assert 4**2 + 6**2 == 52 and 52 == (2**2) * 13
    # Ex 3: Double right triangle: AB = 15, BC = 8 -> AC = 17; AD = 17? Wait: let's use AB=6, BC=8 -> AC=10; CD=24 -> AD=26
    assert 6**2 + 8**2 == 10**2
    assert 10**2 + 24**2 == 26**2
    # Ex 4: Classify (9,12,15), (6,7,8), (5,7,10), (3,4,8)
    assert classify_triangle(9, 12, 15) == "right"
    assert classify_triangle(6, 7, 8) == "acute"
    assert classify_triangle(5, 7, 10) == "obtuse"
    assert classify_triangle(3, 4, 8) == "invalid"
    # Ex 5: Broken flagpole height 16 m, tip touches 8 m from base -> x^2 + 8^2 = (16 - x)^2 -> x = 6
    x_ex5 = Fraction(16**2 - 8**2, 2 * 16)
    assert x_ex5 == 6
    assert 6**2 + 8**2 == (16 - 6) ** 2

    # --- Part 1: Q1 - Q10 ---
    # Q1: legs 9, 12 -> c = 15
    assert math.isqrt(9**2 + 12**2) == 15 and 9**2 + 12**2 == 15**2

    # Q2: c = 26, a = 10 -> b = 24
    assert math.isqrt(26**2 - 10**2) == 24 and 10**2 + 24**2 == 26**2

    # Q3: c = 2.5, a = 0.7 -> b = 2.4
    c3, a3 = Fraction(25, 10), Fraction(7, 10)
    b3_sq = c3**2 - a3**2
    assert b3_sq == Fraction(24, 10) ** 2

    # Q4: rectangle 6 x 10 -> diagonal = sqrt(136) = 2*sqrt(34)
    d4_sq = 6**2 + 10**2
    assert d4_sq == 136 and d4_sq == (2**2) * 34

    # Q5: square diagonal 10*sqrt(2) -> side s = 10, perimeter = 40, area = 100
    s5_sq = (10**2 * 2) // 2
    s5 = math.isqrt(s5_sq)
    assert s5 == 10 and 4 * s5 == 40 and s5 * s5 == 100

    # Q6: isosceles triangle equal sides 17, base 16 -> half-base = 8, h = 15, area = 120
    h6 = math.isqrt(17**2 - 8**2)
    area6 = Fraction(1, 2) * 16 * h6
    assert h6 == 15 and area6 == 120

    # Q7: rhombus diagonals 14 and 48 -> half diagonals 7, 24 -> side = 25, perimeter = 100
    side7 = math.isqrt(7**2 + 24**2)
    assert side7 == 25 and 4 * side7 == 100

    # Q8: Triangle ABC, AD perp BC, AB = 13, AD = 12, AC = 20 -> BD = 5, DC = 16, BC = 21
    bd8 = math.isqrt(13**2 - 12**2)
    dc8 = math.isqrt(20**2 - 12**2)
    assert bd8 == 5 and dc8 == 16 and bd8 + dc8 == 21

    # Q9: Right trapezoid parallel sides 12, 20, height 15 -> slanted side = 17, perimeter = 64
    diff9 = 20 - 12
    slant9 = math.isqrt(diff9**2 + 15**2)
    assert slant9 == 17 and 12 + 20 + 15 + slant9 == 64

    # Q10: right triangle legs x and x+7, hypotenuse 17 -> x = 8, area = 60
    sols10 = [x for x in range(1, 17) if x**2 + (x + 7) ** 2 == 17**2]
    assert sols10 == [8]
    area10 = Fraction(1, 2) * 8 * (8 + 7)
    assert area10 == 60

    # --- Part 2: Q11 - Q20 ---
    # Q11: 9, 40, 41 -> right triangle
    assert classify_triangle(9, 40, 41) == "right"
    assert 9**2 + 40**2 == 41**2

    # Q12: (1) 7,8,10 -> acute; (2) 6,9,12 -> obtuse; (3) 5,6,12 -> invalid
    assert classify_triangle(7, 8, 10) == "acute"
    assert classify_triangle(6, 9, 12) == "obtuse"
    assert classify_triangle(5, 6, 12) == "invalid"

    # Q13: Ladder 13 m, base 5 m -> height 12 m; move base to 12 m -> height 5 m; drops 7 m
    h13_1 = math.isqrt(13**2 - 5**2)
    h13_2 = math.isqrt(13**2 - 12**2)
    assert h13_1 == 12 and h13_2 == 5 and (h13_1 - h13_2) == 7

    # Q14: Walk E 90, N 120, E 70 -> dx = 160, dy = 120, dist = 200
    dx14, dy14 = 90 + 70, 120
    assert math.isqrt(dx14**2 + dy14**2) == 200 and dx14**2 + dy14**2 == 200**2

    # Q15: PQR with PQ=20, QR=21, PR=29 -> right at Q, area = 210
    assert classify_triangle(20, 21, 29) == "right"
    assert Fraction(1, 2) * 20 * 21 == 210

    # Q16: Broken tree height 18 m, tip touches 12 m from base -> x^2 + 12^2 = (18-x)^2 -> x = 5
    x16 = Fraction(18**2 - 12**2, 2 * 18)
    assert x16 == 5 and 5**2 + 12**2 == (18 - 5) ** 2

    # Q17: Distance between A(-2, 3) and B(6, -3) -> dx = 8, dy = -6 -> d = 10
    d17_sq = (6 - (-2)) ** 2 + (-3 - 3) ** 2
    assert d17_sq == 100 and math.isqrt(d17_sq) == 10

    # Q18: P(1,2), Q(4,6), R(12,0) -> PQ^2=25, QR^2=100, PR^2=125 -> right at Q, area = 25
    pq2 = (4 - 1) ** 2 + (6 - 2) ** 2
    qr2 = (12 - 4) ** 2 + (0 - 6) ** 2
    pr2 = (12 - 1) ** 2 + (0 - 2) ** 2
    assert pq2 == 25 and qr2 == 100 and pr2 == 125 and pq2 + qr2 == pr2
    assert Fraction(1, 2) * math.isqrt(pq2) * math.isqrt(qr2) == 25

    # Q19: Box 6 x 8 x 24 -> base diag = 10, space diag = 26
    base_d19 = math.isqrt(6**2 + 8**2)
    space_d19 = math.isqrt(base_d19**2 + 24**2)
    assert base_d19 == 10 and space_d19 == 26 and 6**2 + 8**2 + 24**2 == 26**2

    # Q20: Two poles 8 m and 18 m, 24 m apart -> top-to-top = 26 m, tall-top-to-short-base = 30 m -> total = 56 m
    w20_1 = math.isqrt(24**2 + (18 - 8) ** 2)
    w20_2 = math.isqrt(24**2 + 18**2)
    assert w20_1 == 26 and w20_2 == 30 and w20_1 + w20_2 == 56


# ==============================================================================
# 2. INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE, ZERO OVERLAPPING LABELS)
# ==============================================================================
# Clean, exact-coordinate SVG_PYTHAGORAS_SQUARES (unit = 17px)
# C = (138, 138)
# A = (138, 87)   [a = 3*17 = 51]
# B = (206, 138)  [b = 4*17 = 68]
# Square a: (87, 87) to (138, 138)
# Square b: (138, 138) to (206, 206)
# Square c: A=(138,87), B=(206,138), B'=(257, 70), A'=(189, 19)
SVG_PYTHAGORAS_SQUARES = """
<svg viewBox="0 0 640 222" width="100%" height="206" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="218" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- Square on side a (3x3, unit=17) -->
  <rect x="87" y="87" width="51" height="51" fill="#FFF0F6" stroke="#E05A9A" stroke-width="1.8"/>
  <g stroke="#F9A8D4" stroke-width="0.9">
    <line x1="104" y1="87" x2="104" y2="138"/>
    <line x1="121" y1="87" x2="121" y2="138"/>
    <line x1="87" y1="104" x2="138" y2="104"/>
    <line x1="87" y1="121" x2="138" y2="121"/>
  </g>
  <rect x="91" y="103" width="43" height="19" rx="5" fill="rgba(255,255,255,0.9)"/>
  <text x="112.5" y="116" text-anchor="middle" font-size="11" font-weight="800" fill="#BE3B78">a² = 9</text>

  <!-- Square on side b (4x4, unit=17) -->
  <rect x="138" y="138" width="68" height="68" fill="#EFF8FF" stroke="#3B9EE3" stroke-width="1.8"/>
  <g stroke="#BAE6FD" stroke-width="0.9">
    <line x1="155" y1="138" x2="155" y2="206"/>
    <line x1="172" y1="138" x2="172" y2="206"/>
    <line x1="189" y1="138" x2="189" y2="206"/>
    <line x1="138" y1="155" x2="206" y2="155"/>
    <line x1="138" y1="172" x2="206" y2="172"/>
    <line x1="138" y1="189" x2="206" y2="189"/>
  </g>
  <rect x="147" y="162" width="50" height="20" rx="5" fill="rgba(255,255,255,0.9)"/>
  <text x="172" y="176" text-anchor="middle" font-size="11" font-weight="800" fill="#1D6FA5">b² = 16</text>

  <!-- Square on hypotenuse c (5x5, unit=17) -->
  <polygon points="138,87 206,138 257,70 189,19" fill="#F3E8FF" stroke="#8B5CF6" stroke-width="1.8"/>
  <rect x="171" y="68" width="53" height="21" rx="6" fill="rgba(255,255,255,0.92)"/>
  <text x="197.5" y="82.5" text-anchor="middle" font-size="11.5" font-weight="800" fill="#6D28D9">c² = 25</text>

  <!-- Central Right Triangle ABC -->
  <polygon points="138,87 138,138 206,138" fill="#FFFFFF" stroke="#1E293B" stroke-width="2.2"/>
  <!-- Right angle symbol at C=(138,138) -->
  <polyline points="138,127 149,127 149,138" fill="none" stroke="#E05A9A" stroke-width="1.8"/>

  <!-- Side labels inside/near triangle -->
  <text x="145" y="121" text-anchor="start" font-size="10.5" font-weight="800" fill="#BE3B78">a=3</text>
  <text x="172" y="151" text-anchor="middle" font-size="11" font-weight="800" fill="#1D6FA5">b=4</text>
  <text x="180" y="110" text-anchor="start" font-size="11" font-weight="800" fill="#6D28D9">c=5</text>

  <!-- Divider -->
  <line x1="296" y1="18" x2="296" y2="204" stroke="#E2E8F0" stroke-width="1.4" stroke-dasharray="4,4"/>

  <!-- Right Side: Summary Diagram & Key Formula -->
  <text x="466" y="34" text-anchor="middle" font-size="13" font-weight="800" fill="#1E293B">ความหมายของทฤษฎีบทพีทาโกรัส</text>

  <rect x="322" y="46" width="288" height="46" rx="10" fill="#FFF0F6" stroke="#F472B6" stroke-width="1.4"/>
  <text x="466" y="66" text-anchor="middle" font-size="14" font-weight="800" fill="#BE3B78">c² = a² + b²</text>
  <text x="466" y="83" text-anchor="middle" font-size="10.8" font-weight="600" fill="#64748B">พื้นที่จัตุรัสบนด้านตรงข้ามมุมฉาก = ผลรวมพื้นที่อีกสองด้าน</text>

  <rect x="322" y="102" width="288" height="46" rx="10" fill="#EFF8FF" stroke="#38BDF8" stroke-width="1.4"/>
  <text x="466" y="121" text-anchor="middle" font-size="11.8" font-weight="800" fill="#1D6FA5">การย้ายข้างหาด้านประกอบมุมฉาก</text>
  <text x="466" y="139" text-anchor="middle" font-size="12" font-weight="700" fill="#0F172A">a² = c² - b²   และ   b² = c² - a²</text>

  <rect x="322" y="158" width="288" height="46" rx="10" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="466" y="177" text-anchor="middle" font-size="11.5" font-weight="800" fill="#334155">ข้อสังเกตสำคัญ</text>
  <text x="466" y="194" text-anchor="middle" font-size="10.8" font-weight="600" fill="#475569">ด้าน c อยู่ตรงข้ามมุมฉาก และยาวที่สุดเสมอ (c &gt; a, c &gt; b)</text>
</svg>
"""

SVG_APPLICATIONS = """
<svg viewBox="0 0 640 184" width="100%" height="172" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="180" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- LEFT PANEL: Broken Flagpole / Ladder against Wall -->
  <text x="158" y="24" text-anchor="middle" font-size="12" font-weight="800" fill="#BE3B78">แบบที่ 1 : เสาธงหัก / บันไดพาดกำแพง</text>

  <!-- Ground line -->
  <line x1="36" y1="150" x2="278" y2="150" stroke="#64748B" stroke-width="2"/>
  <!-- Dashed original top part of pole -->
  <line x1="86" y1="40" x2="86" y2="86" stroke="#CBD5E1" stroke-width="2" stroke-dasharray="4,3"/>
  <circle cx="86" cy="40" r="3.5" fill="#94A3B8"/>
  <text x="95" y="44" font-size="10" font-weight="600" fill="#64748B">ยอดเดิม (สูง H)</text>

  <!-- Standing part of pole (height x) -->
  <line x1="86" y1="86" x2="86" y2="150" stroke="#3B9EE3" stroke-width="3.2"/>
  <!-- Broken/slanted part (length H - x) -->
  <line x1="86" y1="86" x2="216" y2="150" stroke="#E05A9A" stroke-width="3.2"/>
  <!-- Break point dot -->
  <circle cx="86" cy="86" r="4.5" fill="#BE3B78"/>
  <!-- Right angle mark -->
  <polyline points="86,138 98,138 98,150" fill="none" stroke="#3B9EE3" stroke-width="1.6"/>

  <!-- Labels -->
  <text x="76" y="122" text-anchor="end" font-size="11.5" font-weight="800" fill="#1D6FA5">x</text>
  <text x="151" y="166" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">ระยะห่างจากโคนเสา (b)</text>
  <text x="164" y="109" text-anchor="start" font-size="11.5" font-weight="800" fill="#BE3B78">H - x</text>

  <!-- Divider -->
  <line x1="316" y1="16" x2="316" y2="168" stroke="#E2E8F0" stroke-width="1.4" stroke-dasharray="4,4"/>

  <!-- RIGHT PANEL: Distance on Coordinate Plane -->
  <text x="478" y="24" text-anchor="middle" font-size="12" font-weight="800" fill="#1D6FA5">แบบที่ 2 : ระยะห่างบนระนาบพิกัดฉาก</text>

  <!-- Axes -->
  <line x1="354" y1="146" x2="606" y2="146" stroke="#94A3B8" stroke-width="1.5"/>
  <line x1="372" y1="38" x2="372" y2="160" stroke="#94A3B8" stroke-width="1.5"/>
  <text x="612" y="150" font-size="10.5" font-weight="700" fill="#64748B">X</text>
  <text x="369" y="34" text-anchor="middle" font-size="10.5" font-weight="700" fill="#64748B">Y</text>

  <!-- Points A=(412, 124) and B=(548, 58) -->
  <!-- Right triangle helper lines -->
  <line x1="412" y1="124" x2="548" y2="124" stroke="#3B9EE3" stroke-width="2" stroke-dasharray="5,3"/>
  <line x1="548" y1="124" x2="548" y2="58" stroke="#3B9EE3" stroke-width="2" stroke-dasharray="5,3"/>
  <polyline points="537,124 537,113 548,113" fill="none" stroke="#3B9EE3" stroke-width="1.5"/>

  <!-- Hypotenuse d -->
  <line x1="412" y1="124" x2="548" y2="58" stroke="#E05A9A" stroke-width="2.8"/>

  <!-- Point circles -->
  <circle cx="412" cy="124" r="4.5" fill="#1D6FA5"/>
  <circle cx="548" cy="58" r="4.5" fill="#BE3B78"/>

  <!-- Labels -->
  <text x="408" y="139" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1D6FA5">A(x₁, y₁)</text>
  <text x="556" y="51" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">B(x₂, y₂)</text>
  <text x="480" y="139" text-anchor="middle" font-size="10.8" font-weight="800" fill="#1D6FA5">|x₂ - x₁|</text>
  <text x="556" y="95" text-anchor="start" font-size="10.8" font-weight="800" fill="#1D6FA5">|y₂ - y₁|</text>
  <rect x="448" y="69" width="24" height="19" rx="5" fill="#FFF0F6" stroke="#F472B6" stroke-width="1"/>
  <text x="460" y="82.5" text-anchor="middle" font-size="11.5" font-weight="800" fill="#BE3B78">d</text>

  <!-- Formula caption at bottom right -->
  <text x="488" y="170" text-anchor="middle" font-size="10.8" font-weight="700" fill="#334155">d² = (x₂ - x₁)² + (y₂ - y₁)²</text>
</svg>
"""


# ==============================================================================
# 3. CHAPTER SPECIFICATION
# ==============================================================================
SPEC = {
    "chapter_no": "10",
    "kicker": "คณิตศาสตร์ ม.ต้น · บทที่ 10",
    "title_main": "ทฤษฎีบทพีทาโกรัส",
    "title_accent": "(Pythagorean Theorem)",
    "subtitle": "เข้าใจความสัมพันธ์ของด้านสามเหลี่ยมมุมฉาก c² = a² + b² ชุดตัวเลขพีทาโกรัส การหาความยาวด้านและเส้นทแยงมุม บทกลับทฤษฎีบทพีทาโกรัส และการแก้โจทย์ปัญหาประยุกต์ในชีวิตจริง พร้อมแบบฝึกหัด 20 ข้อและเฉลยละเอียด",
    "parts": [
        # ======================================================================
        # PART 1
        # ======================================================================
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "ทฤษฎีบทพีทาโกรัส (c² = a² + b²) และชุดตัวเลขพีทาโกรัส",
            "toc_desc": "ความหมายเชิงพื้นที่ ชุดตัวเลขที่พบบ่อย การหาความยาวด้าน และเส้นทแยงมุม",
            "theory_pages": [
                {
                    "title": "ทฤษฎีบทพีทาโกรัส และชุดตัวเลขพีทาโกรัส",
                    "toc_title": "1.1 ทฤษฎีบทพีทาโกรัส และชุดตัวเลขพีทาโกรัส",
                    "toc_desc": "ความสัมพันธ์ c² = a² + b² ภาพจัตุรัสบนด้านทั้งสาม และชุดเลข 3-4-5, 5-12-13, 7-24-25, 8-15-17",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
                      <h2 class="ch-title">ทฤษฎีบทพีทาโกรัส และชุดตัวเลขพีทาโกรัส</h2>
                      <p class="ch-lead">เรียนรู้ความสัมพันธ์ระหว่างความยาวด้านทั้งสามของรูปสามเหลี่ยมมุมฉาก และชุดตัวเลขยอดนิยมที่ช่วยให้คิดเลขได้ไวขึ้นในห้องสอบ</p>
                    </div>

                    <div class="sub-h3">1. รูปสามเหลี่ยมมุมฉากและทฤษฎีบทพีทาโกรัส</div>
                    <p class="prose">
                      ในรูปสามเหลี่ยมมุมฉากใดๆ ด้านที่อยู่ติดมุมฉากทั้งสองด้านเรียกว่า <b>ด้านประกอบมุมฉาก</b> ({m("a")} และ {m("b")})
                      ส่วนด้านที่อยู่ตรงข้ามมุมฉากเรียกว่า <b>ด้านตรงข้ามมุมฉาก</b> ({m("c")}) ซึ่งเป็นด้านที่ยาวที่สุดเสมอ
                      ทฤษฎีบทพีทาโกรัสกล่าวว่า <b>กำลังสองของด้านตรงข้ามมุมฉาก เท่ากับ ผลบวกของกำลังสองของด้านประกอบมุมฉากทั้งสอง</b>
                    </p>
                    {SVG_PYTHAGORAS_SQUARES}

                    <div class="sub-h3">2. ชุดตัวเลขพีทาโกรัส (Pythagorean Triples) ที่ควรจำให้คล่อง</div>
                    <p class="prose">
                      ชุดตัวเลขจำนวนเต็มบวก {m("(a, b, c)")} ที่สอดคล้องกับ {m("a² + b² = c²")} เมื่อนำจำนวนบวกใดๆ มาคูณตลอดทั้งสามตัว
                      จะได้ชุดสามเหลี่ยมมุมฉากชุดใหม่ทันที ช่วยประหยัดเวลายกกำลังสองในห้องสอบได้มาก
                    </p>
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th style="width:22%;">ชุดหลัก (a, b, c)</th>
                          <th style="width:46%;">พหุคูณและทศนิยมที่ออกสอบบ่อย</th>
                          <th style="width:32%;">ตรวจสอบ a² + b² = c²</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>3, 4, 5</b></td>
                          <td>(6, 8, 10), (9, 12, 15), (12, 16, 20), (15, 20, 25), (0.3, 0.4, 0.5)</td>
                          <td>{m("9 + 16 = 25")}</td>
                        </tr>
                        <tr>
                          <td><b>5, 12, 13</b></td>
                          <td>(10, 24, 26), (15, 36, 39), (0.5, 1.2, 1.3)</td>
                          <td>{m("25 + 144 = 169")}</td>
                        </tr>
                        <tr>
                          <td><b>7, 24, 25</b></td>
                          <td>(14, 48, 50), (0.7, 2.4, 2.5)</td>
                          <td>{m("49 + 576 = 625")}</td>
                        </tr>
                        <tr>
                          <td><b>8, 15, 17</b></td>
                          <td>(16, 30, 34), (24, 45, 51)</td>
                          <td>{m("64 + 225 = 289")}</td>
                        </tr>
                      </tbody>
                    </table>

                    <div class="warn-strip">
                      <b>จุดที่มักพลาดในห้องสอบ:</b> (1) หาได้ {m("c² = 169")} แล้ว <b>อย่าลืมถอดรากที่สอง</b> เป็น {m("c = 13")} &nbsp;|&nbsp;
                      (2) ต้องดูให้แน่ใจว่า {m("c")} อยู่ตรงข้ามมุมฉากเสมอ &nbsp;|&nbsp;
                      (3) {m(sqrt("a² + b²") + " ≠ a + b")} ห้ามถอดรากแยกทีละพจน์เมื่อคั่นด้วยเครื่องหมายบวกหรือลบ
                    </div>
                    """,
                },
                {
                    "title": "การหาความยาวด้าน เส้นทแยงมุม และรูปเรขาคณิตประกอบ",
                    "toc_title": "1.2 การหาความยาวด้าน เส้นทแยงมุม และรูปเรขาคณิตประกอบ",
                    "toc_desc": "วิธีคิดทั้งกรณีลงตัวและติดรากที่สอง เส้นทแยงมุมสี่เหลี่ยม และสามเหลี่ยมซ้อนกัน",
                    "html": f"""
                    <div class="sub-h3">3. ตัวอย่างการหาความยาวด้าน (ทั้งแบบลงตัวและติดรากที่สอง)</div>
                    <div class="two-col">
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 1 · หาด้านประกอบมุมฉาก</div>
                        <p class="ex-q">สามเหลี่ยมมุมฉากมีด้านตรงข้ามมุมฉากยาว 25 ซม. ด้านประกอบมุมฉากด้านหนึ่งยาว 15 ซม. จงหาอีกด้านหนึ่ง</p>
                        <div class="ex-sol">
                          ตั้งสมการ {m("b² = c² - a² = 25² - 15²")}<br>
                          {m("b² = 625 - 225 = 400")} → {m("b = " + sqrt("400") + " = 20")}<br>
                          <i>วิธีลัด:</i> หารด้วย 5 เหลือ {m("(3, ?, 5)")} → ได้ {m("4 × 5 = 20")}
                          <div class="ans-highlight">ตอบ 20 ซม.</div>
                        </div>
                      </div>
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 2 · คำตอบติดรากที่สอง</div>
                        <p class="ex-q">สามเหลี่ยมมุมฉากมีด้านประกอบมุมฉากยาว 4 ซม. และ 6 ซม. จงหาความยาวด้านตรงข้ามมุมฉากในรูปอย่างง่าย</p>
                        <div class="ex-sol">
                          ตั้งสมการ {m("c² = 4² + 6² = 16 + 36 = 52")}<br>
                          ถอดรากที่สอง: {m("c = " + sqrt("52") + " = " + sqrt("4 × 13") + " = 2" + sqrt("13"))}<br>
                          (ดึงตัวประกอบที่เป็นกำลังสองสมบูรณ์ออกมา)
                          <div class="ans-highlight">ตอบ {m("2" + sqrt("13"))} ซม.</div>
                        </div>
                      </div>
                    </div>

                    <div class="sub-h3">4. การประยุกต์หาเส้นทแยงมุมและความสูงของรูปเรขาคณิต</div>
                    <div class="three-col">
                      <div class="mini-rule">
                        <span class="mr-badge">สี่เหลี่ยมผืนผ้า / จัตุรัส</span>
                        <div class="mr-title">เส้นทแยงมุม</div>
                        <p>
                          • ผืนผ้ากว้าง {m("w")} ยาว {m("l")}: {m("d = " + sqrt("w² + l²"))}<br>
                          • จัตุรัสด้านละ {m("s")}: {m("d = s" + sqrt("2"))}
                        </p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">สามเหลี่ยมหน้าจั่ว</span>
                        <div class="mr-title">ลากส่วนสูงแบ่งครึ่งฐาน</div>
                        <p>
                          ลากเส้นจากยอดมาตั้งฉากฐาน จะแบ่งครึ่งฐานเป็น {m(frac("ฐาน", "2"))} แล้วใช้พีทาโกรัสหาความสูง {m("h")}
                        </p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">ขนมเปียกปูน / คางหมู</span>
                        <div class="mr-title">แยกเป็นมุมฉากย่อย</div>
                        <p>
                          • ขนมเปียกปูน: เส้นทแยงมุมตัดกันตั้งฉากและแบ่งครึ่งกันและกัน<br>
                          • คางหมู: ลากเส้นตั้งฉากตัดส่วนต่างฐาน
                        </p>
                      </div>
                    </div>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 3 · รูปสามเหลี่ยมมุมฉากต่อกัน 2 รูป</div>
                      <p class="ex-q">กำหนดรูปสามเหลี่ยมมุมฉาก {m("ABC")} (มุมฉากที่ {m("B")}) มี {m("AB = 6")} ซม., {m("BC = 8")} ซม. และต่อรูปสามเหลี่ยมมุมฉาก {m("ACD")} (มุมฉากที่ {m("C")}) โดยมี {m("CD = 24")} ซม. จงหาความยาวด้าน {m("AD")}</p>
                      <div class="ex-sol">
                        <b>ขั้นที่ 1:</b> หาด้านร่วม {m("AC")} จาก {m("△ABC")} → {m("AC² = 6² + 8² = 36 + 64 = 100")} จะได้ {m("AC = 10")} ซม.<br>
                        <b>ขั้นที่ 2:</b> หา {m("AD")} จาก {m("△ACD")} → {m("AD² = AC² + CD² = 10² + 24² = 100 + 576 = 676")} จะได้ {m("AD = 26")} ซม. (ชุด 5-12-13 คูณ 2)
                        <div class="ans-highlight">ตอบ 26 ซม.</div>
                      </div>
                    </div>

                    <div class="tip-card">
                      <div class="tip-title">เทคนิคช่วยคิดไวเมื่อตัวเลขมีค่ามาก</div>
                      <p>
                        • <b>ดึงตัวร่วมออกก่อน:</b> หากด้านสองด้านมี ห.ร.ม. ร่วม เช่น {m("18")} กับ {m("24")} ให้หารด้วย {m("6")} เหลือ {m("3")} กับ {m("4")} → ด้านตรงข้ามมุมฉากคือ {m("5 × 6 = 30")}<br>
                        • <b>ใช้ผลต่างกำลังสอง:</b> เมื่อหาด้านประกอบมุมฉาก {m("b² = c² - a² = (c - a)(c + a)")} เช่น {m("25² - 24² = (25 - 24)(25 + 24) = 1 × 49 = 49")} → {m("b = 7")}
                      </p>
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 1,
                    "tag": "พื้นฐาน · หาด้านตรงข้ามมุมฉาก",
                    "body": "รูปสามเหลี่ยมมุมฉากรูปหนึ่งมีด้านประกอบมุมฉากยาว 9 เซนติเมตร และ 12 เซนติเมตร ด้านตรงข้ามมุมฉากยาวกี่เซนติเมตร",
                    "short_ans": "15 ซม.",
                    "sol_html": (
                        "<p>ให้ด้านตรงข้ามมุมฉากยาว c ซม. จะได้ c² = 9² + 12² = 81 + 144 = 225<br>"
                        f"ดังนั้น c = {sqrt('225')} = <b>15 เซนติเมตร</b> (หรือเทียบชุด 3-4-5 คูณด้วย 3)</p>"
                    ),
                },
                {
                    "num": 2,
                    "tag": "พื้นฐาน · หาด้านประกอบมุมฉาก",
                    "body": "รูปสามเหลี่ยมมุมฉากมีด้านตรงข้ามมุมฉากยาว 26 เซนติเมตร และด้านประกอบมุมฉากด้านหนึ่งยาว 10 เซนติเมตร จงหาความยาวของด้านประกอบมุมฉากอีกด้านหนึ่ง",
                    "short_ans": "24 ซม.",
                    "sol_html": (
                        "<p>ให้ด้านที่ต้องการหายาว b ซม. จะได้ b² = 26² - 10² = 676 - 100 = 576<br>"
                        f"ดังนั้น b = {sqrt('576')} = <b>24 เซนติเมตร</b> (หรือเทียบชุด 5-12-13 คูณด้วย 2)</p>"
                    ),
                },
                {
                    "num": 3,
                    "tag": "พื้นฐาน · พีทาโกรัสกับทศนิยม",
                    "body": "รูปสามเหลี่ยมมุมฉากรูปหนึ่งมีด้านตรงข้ามมุมฉากยาว 2.5 เมตร และด้านประกอบมุมฉากด้านหนึ่งยาว 0.7 เมตร ด้านประกอบมุมฉากอีกด้านหนึ่งยาวกี่เมตร",
                    "short_ans": "2.4 เมตร",
                    "sol_html": (
                        "<p>ให้ด้านที่เหลือยาว b เมตร จะได้ b² = 2.5² - 0.7² = 6.25 - 0.49 = 5.76<br>"
                        f"ดังนั้น b = {sqrt('5.76')} = <b>2.4 เมตร</b> (เทียบชุด 7-24-25 หารด้วย 10)</p>"
                    ),
                },
                {
                    "num": 4,
                    "tag": "มาตรฐาน · เส้นทแยงมุม (ติดรากที่สอง)",
                    "body": "สนามหญ้ารูปสี่เหลี่ยมผืนผ้ากว้าง 6 เมตร ยาว 10 เมตร เส้นทแยงมุมของสนามหญ้านี้ยาวกี่เมตร (ตอบในรูปอย่างง่าย)",
                    "short_ans": f"{m('2' + sqrt('34'))} เมตร",
                    "sol_html": (
                        "<p>เส้นทแยงมุมแบ่งสี่เหลี่ยมผืนผ้าเป็นสามเหลี่ยมมุมฉาก: d² = 6² + 10² = 36 + 100 = 136<br>"
                        f"ถอดรากที่สอง: d = {sqrt('136')} = {sqrt('4 × 34')} = <b>2{sqrt('34')} เมตร</b></p>"
                    ),
                },
                {
                    "num": 5,
                    "tag": "มาตรฐาน · สี่เหลี่ยมจัตุรัส",
                    "body": f"รูปสี่เหลี่ยมจัตุรัสรูปหนึ่งมีเส้นทแยงมุมยาว {m('10' + sqrt('2'))} เซนติเมตร จงหาความยาวรอบรูปและพื้นที่ของรูปสี่เหลี่ยมจัตุรัสนี้",
                    "short_ans": "รอบรูป 40 ซม., พื้นที่ 100 ตร.ซม.",
                    "sol_html": (
                        f"<p>ให้ด้านของสี่เหลี่ยมจัตุรัสยาว s ซม. จะได้ s² + s² = (10{sqrt('2')})² → 2s² = 200 → s² = 100 → s = 10 ซม.<br>"
                        "• ความยาวรอบรูป = 4 × 10 = <b>40 ซม.</b> &nbsp;|&nbsp; • พื้นที่ = 10 × 10 = <b>100 ตร.ซม.</b></p>"
                    ),
                },
                {
                    "num": 6,
                    "tag": "มาตรฐาน · สามเหลี่ยมหน้าจั่ว",
                    "body": "รูปสามเหลี่ยมหน้าจั่วมีด้านประกอบมุมยอดยาวด้านละ 17 เซนติเมตร และฐานยาว 16 เซนติเมตร จงหาความสูงและพื้นที่ของรูปสามเหลี่ยมนี้",
                    "short_ans": "สูง 15 ซม., พื้นที่ 120 ตร.ซม.",
                    "sol_html": (
                        "<p>ลากส่วนสูง h จากยอดมาตั้งฉากฐาน จะแบ่งครึ่งฐานออกเป็นด้านละ 16 ÷ 2 = 8 ซม.<br>"
                        "หาความสูง: h² = 17² - 8² = 289 - 64 = 225 → h = <b>15 ซม.</b> (ชุด 8-15-17)<br>"
                        f"พื้นที่สามเหลี่ยม = {frac('1', '2')} × 16 × 15 = <b>120 ตร.ซม.</b></p>"
                    ),
                },
                {
                    "num": 7,
                    "tag": "มาตรฐาน · สี่เหลี่ยมขนมเปียกปูน",
                    "body": "รูปสี่เหลี่ยมขนมเปียกปูนมีเส้นทแยงมุมยาว 14 เซนติเมตร และ 48 เซนติเมตร จงหาความยาวรอบรูปของรูปสี่เหลี่ยมขนมเปียกปูนนี้",
                    "short_ans": "100 ซม.",
                    "sol_html": (
                        "<p>เส้นทแยงมุมของสี่เหลี่ยมขนมเปียกปูนตัดกันเป็นมุมฉากและแบ่งครึ่งกันและกัน ได้ครึ่งเส้นยาว 7 ซม. และ 24 ซม.<br>"
                        "ความยาวด้านแต่ละด้าน: s² = 7² + 24² = 49 + 576 = 625 → s = 25 ซม.<br>"
                        "ความยาวรอบรูป = 4 × 25 = <b>100 เซนติเมตร</b></p>"
                    ),
                },
                {
                    "num": 8,
                    "tag": "ประยุกต์ · สามเหลี่ยมมุมฉากซ้อนกัน",
                    "body": "ในรูปสามเหลี่ยม ABC ลากส่วนสูง AD มาตั้งฉากกับด้าน BC ที่จุด D (โดยจุด D อยู่ระหว่าง B และ C) ถ้า AB = 13 ซม., AD = 12 ซม. และ AC = 20 ซม. จงหาความยาวของด้าน BC",
                    "short_ans": "21 ซม.",
                    "sol_html": (
                        "<p>• จาก △ABD: BD² = AB² - AD² = 13² - 12² = 169 - 144 = 25 → BD = 5 ซม.<br>"
                        "• จาก △ACD: DC² = AC² - AD² = 20² - 12² = 400 - 144 = 256 → DC = 16 ซม.<br>"
                        "ดังนั้น BC = BD + DC = 5 + 16 = <b>21 เซนติเมตร</b></p>"
                    ),
                },
                {
                    "num": 9,
                    "tag": "ประยุกต์ · สี่เหลี่ยมคางหมูมุมฉาก",
                    "body": "รูปสี่เหลี่ยมคางหมูมุมฉากมีด้านคู่ขนานยาว 12 เซนติเมตร และ 20 เซนติเมตร โดยมีด้านที่ตั้งฉากกับด้านคู่ขนานยาว 15 เซนติเมตร จงหาความยาวรอบรูปของรูปสี่เหลี่ยมคางหมูนี้",
                    "short_ans": "64 ซม.",
                    "sol_html": (
                        "<p>ลากเส้นตั้งฉากจากมุมด้านบนลงมายังฐานล่าง จะเกิดสามเหลี่ยมมุมฉากที่มีฐาน = 20 - 12 = 8 ซม. และสูง 15 ซม.<br>"
                        "หาด้านเอียง: c² = 8² + 15² = 64 + 225 = 289 → c = 17 ซม.<br>"
                        "ความยาวรอบรูป = 12 + 20 + 15 + 17 = <b>64 เซนติเมตร</b></p>"
                    ),
                },
                {
                    "num": 10,
                    "tag": "ท้าทาย · สมการพีทาโกรัส",
                    "body": "รูปสามเหลี่ยมมุมฉากรูปหนึ่งมีด้านประกอบมุมฉากยาว x เซนติเมตร และ x + 7 เซนติเมตร และมีด้านตรงข้ามมุมฉากยาว 17 เซนติเมตร จงหาค่า x และพื้นที่ของรูปสามเหลี่ยมนี้",
                    "short_ans": "x = 8 ซม., พื้นที่ 60 ตร.ซม.",
                    "sol_html": (
                        "<p>ตั้งสมการ: x² + (x + 7)² = 17² → x² + x² + 14x + 49 = 289 → 2x² + 14x - 240 = 0<br>"
                        "หารด้วย 2 ตลอด: x² + 7x - 120 = 0 → (x + 15)(x - 8) = 0 เนื่องจากความยาวเป็นบวกจึงได้ <b>x = 8 ซม.</b><br>"
                        f"ด้านประกอบมุมฉากคือ 8 ซม. และ 15 ซม. → พื้นที่ = {frac('1', '2')} × 8 × 15 = <b>60 ตร.ซม.</b></p>"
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
            "title": "บทกลับทฤษฎีบทพีทาโกรัส และการนำไปใช้",
            "toc_desc": "การจำแนกสามเหลี่ยมมุมฉาก/มุมแหลม/มุมป้าน โจทย์บันได เสาธงหัก ทิศทาง และพิกัดฉาก",
            "theory_pages": [
                {
                    "title": "บทกลับทฤษฎีบทพีทาโกรัส และการจำแนกชนิดรูปสามเหลี่ยม",
                    "toc_title": "2.1 บทกลับทฤษฎีบทพีทาโกรัส และการจำแนกชนิดรูปสามเหลี่ยม",
                    "toc_desc": "เงื่อนไข c² เทียบกับ a² + b² และอสมการสามเหลี่ยม a + b > c",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
                      <h2 class="ch-title">บทกลับทฤษฎีบทพีทาโกรัส และการจำแนกชนิดรูปสามเหลี่ยม</h2>
                      <p class="ch-lead">เมื่อรู้ความยาวด้านทั้งสามของรูปสามเหลี่ยม เราสามารถตรวจสอบได้ทันทีว่าเป็นสามเหลี่ยมมุมฉาก มุมแหลม หรือมุมป้าน</p>
                    </div>

                    <div class="sub-h3">1. บทกลับทฤษฎีบทพีทาโกรัส (Converse of the Pythagorean Theorem)</div>
                    <p class="prose">
                      สำหรับรูปสามเหลี่ยมใดๆ ที่มีความยาวด้านทั้งสามเป็น {m("a, b")} และ {m("c")} โดยที่ {m("c")} เป็นด้านที่ยาวที่สุด
                      ถ้าพบว่า <b>{m("c² = a² + b²")}</b> แล้วสามารถสรุปได้ทันทีว่า <b>รูปสามเหลี่ยมนั้นเป็นรูปสามเหลี่ยมมุมฉาก</b> และมุมฉากจะอยู่ตรงข้ามด้าน {m("c")} เสมอ
                    </p>

                    <div class="sub-h3">2. การจำแนกชนิดของรูปสามเหลี่ยมจากความยาวด้านทั้งสาม</div>
                    <p class="prose">
                      ก่อนเปรียบเทียบกำลังสอง ต้องตรวจสอบ <b>เงื่อนไขการสร้างรูปสามเหลี่ยม</b> ก่อนเสมอว่า <b>ผลบวกของสองด้านที่สั้นกว่าต้องมากกว่าด้านที่ยาวที่สุด</b> ({m("a + b > c")}) จากนั้นจึงเทียบ {m("c²")} กับ {m("a² + b²")} ดังนี้
                    </p>
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th style="width:28%;">เงื่อนไข (ให้ c ยาวที่สุด)</th>
                          <th style="width:28%;">ชนิดของรูปสามเหลี่ยม</th>
                          <th style="width:44%;">ความหมายและตัวอย่าง</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>{m("c² = a² + b²")}</b></td>
                          <td><b>รูปสามเหลี่ยมมุมฉาก</b></td>
                          <td>มุมตรงข้ามด้าน {m("c")} เท่ากับ 90° เช่น (9, 12, 15)</td>
                        </tr>
                        <tr>
                          <td><b>{m("c² < a² + b²")}</b></td>
                          <td><b>รูปสามเหลี่ยมมุมแหลม</b></td>
                          <td>มุมภายในทั้งสามมุมน้อยกว่า 90° เช่น (6, 7, 8)</td>
                        </tr>
                        <tr>
                          <td><b>{m("c² > a² + b²")}</b></td>
                          <td><b>รูปสามเหลี่ยมมุมป้าน</b></td>
                          <td>มุมตรงข้ามด้าน {m("c")} มากกว่า 90° เช่น (5, 7, 10)</td>
                        </tr>
                        <tr>
                          <td><b>{m("a + b ≤ c")}</b></td>
                          <td><b>สร้างสามเหลี่ยมไม่ได้</b></td>
                          <td>ด้านสองด้านต่อกันไม่ถึงด้านที่สาม เช่น (3, 4, 8)</td>
                        </tr>
                      </tbody>
                    </table>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 4 · ตรวจสอบและจำแนกชนิดรูปสามเหลี่ยม</div>
                      <p class="ex-q">จงตรวจสอบว่าความยาวด้านในแต่ละข้อต่อไปนี้ประกอบเป็นรูปสามเหลี่ยมชนิดใด<br>
                      (1) 9, 12, 15 &nbsp;&nbsp; (2) 6, 7, 8 &nbsp;&nbsp; (3) 5, 7, 10 &nbsp;&nbsp; (4) 3, 4, 8</p>
                      <div class="ex-sol">
                        • <b>(1) 9, 12, 15:</b> {m("9 + 12 > 15")} และ {m("15² = 225")}, {m("9² + 12² = 81 + 144 = 225")} → {m("c² = a² + b²")} เป็น <b>สามเหลี่ยมมุมฉาก</b><br>
                        • <b>(2) 6, 7, 8:</b> {m("6 + 7 > 8")} และ {m("8² = 64")}, {m("6² + 7² = 36 + 49 = 85")} → {m("64 < 85")} เป็น <b>สามเหลี่ยมมุมแหลม</b><br>
                        • <b>(3) 5, 7, 10:</b> {m("5 + 7 > 10")} และ {m("10² = 100")}, {m("5² + 7² = 25 + 49 = 74")} → {m("100 > 74")} เป็น <b>สามเหลี่ยมมุมป้าน</b><br>
                        • <b>(4) 3, 4, 8:</b> ตรวจอสมการสามเหลี่ยม {m("3 + 4 = 7 ≤ 8")} → <b>สร้างเป็นรูปสามเหลี่ยมไม่ได้</b>
                      </div>
                    </div>

                    <div class="warn-strip">
                      <b>ข้อควรระวังก่อนตอบ:</b> อย่าลืมเรียงลำดับความยาวด้านจากน้อยไปมากก่อนเสมอ เพื่อให้ {m("c")} เป็นด้านที่ยาวที่สุดจริงๆ
                      และเช็ก {m("a + b > c")} ทุกครั้งก่อนสรุปว่าเป็นมุมป้าน เพราะถ้าสร้างรูปไม่ได้ ก็จะไม่ใช่สามเหลี่ยมมุมป้าน
                    </div>
                    """,
                },
                {
                    "title": "การประยุกต์ทฤษฎีบทพีทาโกรัสในชีวิตจริงและระบบพิกัดฉาก",
                    "toc_title": "2.2 การประยุกต์ในชีวิตจริงและระบบพิกัดฉาก",
                    "toc_desc": "โจทย์บันไดพาดกำแพง เสาธงหัก การเดินทางตามทิศ ระยะทางบนพิกัดฉาก และกล่อง 3 มิติ",
                    "html": f"""
                    <div class="sub-h3">3. รูปแบบโจทย์ประยุกต์ที่พบบ่อยในข้อสอบ ม.ต้น</div>
                    <p class="prose">
                      หัวใจของโจทย์ปัญหาพีทาโกรัสคือ <b>การมองหารูปสามเหลี่ยมมุมฉากที่ซ่อนอยู่ในสถานการณ์</b>
                      แล้วระบุความยาวด้านทั้งสามให้ถูกต้อง (อาจติดตัวแปร {m("x")} ในกรณีที่ยังไม่รู้ความยาวสองด้านพร้อมกัน)
                    </p>
                    {SVG_APPLICATIONS}

                    <div class="three-col">
                      <div class="mini-rule">
                        <span class="mr-badge">เสาหัก &amp; บันได</span>
                        <div class="mr-title">ความยาวรวมคงที่</div>
                        <p>
                          • เสาสูง {m("H")} หักที่ความสูง {m("x")}: ส่วนเอียงยาว {m("H - x")}<br>
                          • บันไดเลื่อนเข้า–ออก: ความยาวบันได ({m("c")}) คงที่เสมอ
                        </p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">ทิศทาง &amp; พิกัดฉาก</span>
                        <div class="mr-title">แยกแกนตั้งและแกนนอน</div>
                        <p>
                          รวมระยะแนวนอน ({m("Δx")}) และแนวตั้ง ({m("Δy")}) ก่อน แล้วหาระยะตรงจาก {m("d = " + sqrt("Δx² + Δy²"))}
                        </p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">ทรงสี่เหลี่ยมมุมฉาก</span>
                        <div class="mr-title">ใช้พีทาโกรัส 2 รอบ</div>
                        <p>
                          กล่องกว้าง {m("a")} ยาว {m("b")} สูง {m("c")} เส้นทแยงมุมทะลุกล่องยาว {m("d = " + sqrt("a² + b² + c²"))}
                        </p>
                      </div>
                    </div>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 5 · โจทย์เสาธงหัก</div>
                      <p class="ex-q">เสาธงต้นหนึ่งสูง 16 เมตร ถูกลมพัดหักพับลงมาโดยโคนเสายังติดพื้น และยอดเสาแตะพื้นห่างจากโคนเสา 8 เมตร จุดที่เสาธงหักอยู่สูงจากพื้นกี่เมตร</p>
                      <div class="ex-sol">
                        ให้จุดที่หักอยู่สูงจากพื้น {m("x")} เมตร จะได้ส่วนที่หักเอียงลงมายาว {m("16 - x")} เมตร (เป็นด้านตรงข้ามมุมฉาก)<br>
                        ตั้งสมการพีทาโกรัส: {m("x² + 8² = (16 - x)²")} → {m("x² + 64 = 256 - 32x + x²")}<br>
                        ตัด {m("x²")} ทั้งสองข้าง: {m("32x = 256 - 64 = 192")} → {m("x = " + frac("192", "32") + " = 6")}
                        <div class="ans-highlight">ตอบ 6 เมตร</div>
                      </div>
                    </div>

                    <div class="tip-card">
                      <div class="tip-title">หลัก 3 ขั้นในการแก้โจทย์ปัญหาพีทาโกรัส</div>
                      <p>
                        • <b>ขั้นที่ 1:</b> วาดภาพประกอบคร่าวๆ พร้อมใส่สัญลักษณ์มุมฉาก (เช่น กำแพงตั้งฉากกับพื้น, ทิศเหนือตั้งฉากกับทิศตะวันออก)<br>
                        • <b>ขั้นที่ 2:</b> กำหนดตัวแปร {m("x")} แทนสิ่งที่โจทย์ถาม และเขียนด้านที่เหลือให้อยู่ในรูปของ {m("x")}<br>
                        • <b>ขั้นที่ 3:</b> ตั้งสมการ {m("c² = a² + b²")} แก้สมการ แล้วทวนคำถามอีกครั้งว่าโจทย์ถามความยาวเดี่ยว ผลต่าง หรือผลรวม
                      </p>
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 11,
                    "tag": "พื้นฐาน · บทกลับพีทาโกรัส",
                    "body": "รูปสามเหลี่ยมที่มีความยาวด้าน 9 เซนติเมตร, 40 เซนติเมตร และ 41 เซนติเมตร เป็นรูปสามเหลี่ยมมุมฉากหรือไม่ เพราะเหตุใด",
                    "short_ans": "เป็นรูปสามเหลี่ยมมุมฉาก",
                    "sol_html": (
                        "<p>ด้านที่ยาวที่สุดคือ 41 ซม. ตรวจสอบกำลังสอง: 41² = 1,681<br>"
                        "ผลบวกกำลังสองของอีกสองด้าน: 9² + 40² = 81 + 1,600 = 1,681<br>"
                        "เนื่องจาก 41² = 9² + 40² โดยบทกลับทฤษฎีบทพีทาโกรัสจึง <b>เป็นรูปสามเหลี่ยมมุมฉาก</b></p>"
                    ),
                },
                {
                    "num": 12,
                    "tag": "พื้นฐาน · จำแนกชนิดรูปสามเหลี่ยม",
                    "body": (
                        "จงระบุว่าความยาวด้านในแต่ละข้อประกอบเป็นรูปสามเหลี่ยมชนิดใด (มุมฉาก / มุมแหลม / มุมป้าน / สร้างไม่ได้)"
                        "<div class='sub-list'>"
                        "<div>(1) 7, 8, 10 &nbsp;&nbsp;&nbsp; (2) 6, 9, 12 &nbsp;&nbsp;&nbsp; (3) 5, 6, 12</div></div>"
                    ),
                    "short_ans": "(1) แหลม, (2) ป้าน, (3) สร้างไม่ได้",
                    "sol_html": (
                        "<p>(1) 7 + 8 > 10 และ 10² = 100 &lt; 7² + 8² = 113 → <b>สามเหลี่ยมมุมแหลม</b><br>"
                        "(2) 6 + 9 > 12 และ 12² = 144 &gt; 6² + 9² = 117 → <b>สามเหลี่ยมมุมป้าน</b><br>"
                        "(3) 5 + 6 = 11 ≤ 12 (ไม่ผ่านอสมการสามเหลี่ยม) → <b>สร้างรูปสามเหลี่ยมไม่ได้</b></p>"
                    ),
                },
                {
                    "num": 13,
                    "tag": "มาตรฐาน · บันไดพาดกำแพง",
                    "body": "บันไดยาว 13 เมตร พาดกับกำแพงที่ตั้งฉากกับพื้น โดยโคนบันไดอยู่ห่างจากกำแพง 5 เมตร ปลายบันไดอยู่สูงจากพื้นกี่เมตร และหากเลื่อนโคนบันไดออกห่างจากกำแพงเป็น 12 เมตร ปลายบันไดจะเลื่อนต่ำลงมาจากเดิมกี่เมตร",
                    "short_ans": "สูงเดิม 12 ม., ต่ำลง 7 ม.",
                    "sol_html": (
                        "<p>• ตำแหน่งเดิม: h₁² = 13² - 5² = 169 - 25 = 144 → h₁ = <b>12 เมตร</b><br>"
                        "• ตำแหน่งใหม่ (บันไดยาว 13 ม. เท่าเดิม): h₂² = 13² - 12² = 169 - 144 = 25 → h₂ = 5 เมตร<br>"
                        "ดังนั้นปลายบันไดเลื่อนต่ำลงมาจากเดิม 12 - 5 = <b>7 เมตร</b></p>"
                    ),
                },
                {
                    "num": 14,
                    "tag": "มาตรฐาน · การเดินทางตามทิศ",
                    "body": "กานดาเดินออกจากบ้านไปทางทิศตะวันออก 90 เมตร แล้วเลี้ยวขึ้นไปทางทิศเหนือ 120 เมตร จากนั้นเดินต่อไปทางทิศตะวันออกอีก 70 เมตร ขณะนี้กานดาอยู่ห่างจากบ้านเป็นระยะทางตรงกี่เมตร",
                    "short_ans": "200 เมตร",
                    "sol_html": (
                        "<p>รวมระยะทางตามแกนนอน (ทิศตะวันออก): Δx = 90 + 70 = 160 เมตร และแกนตั้ง (ทิศเหนือ): Δy = 120 เมตร<br>"
                        "ระยะทางตรงจากบ้าน: d² = 160² + 120² = 25,600 + 14,400 = 40,000 → d = <b>200 เมตร</b> (ชุด 3-4-5 คูณ 40)</p>"
                    ),
                },
                {
                    "num": 15,
                    "tag": "มาตรฐาน · บทกลับและพื้นที่สามเหลี่ยม",
                    "body": "รูปสามเหลี่ยม PQR มีความยาวด้าน PQ = 20 ซม., QR = 21 ซม. และ PR = 29 ซม. จงตรวจสอบว่ารูปสามเหลี่ยม PQR เป็นรูปสามเหลี่ยมมุมฉากหรือไม่ และหาพื้นที่ของรูปสามเหลี่ยมนี้",
                    "short_ans": "เป็นมุมฉากที่ Q, พื้นที่ 210 ตร.ซม.",
                    "sol_html": (
                        "<p>ตรวจบทกลับ: PR² = 29² = 841 และ PQ² + QR² = 20² + 21² = 400 + 441 = 841<br>"
                        "เนื่องจาก PR² = PQ² + QR² จึง <b>เป็นรูปสามเหลี่ยมมุมฉากที่มีมุมฉากที่จุด Q</b><br>"
                        f"พื้นที่ △PQR = {frac('1', '2')} × PQ × QR = {frac('1', '2')} × 20 × 21 = <b>210 ตร.ซม.</b></p>"
                    ),
                },
                {
                    "num": 16,
                    "tag": "มาตรฐาน · โจทย์ต้นไม้หัก",
                    "body": "ต้นไม้ต้นหนึ่งสูง 18 เมตร ถูกลมพายุพัดหักพับลงมาโดยโคนต้นยังติดดินและยอดไม้แตะพื้นห่างจากโคนต้น 12 เมตร จุดที่ต้นไม้หักอยู่สูงจากพื้นดินกี่เมตร",
                    "short_ans": "5 เมตร",
                    "sol_html": (
                        "<p>ให้จุดที่หักสูงจากพื้น x เมตร จะได้ส่วนที่หักเอียงยาว 18 - x เมตร<br>"
                        "ตั้งสมการ: x² + 12² = (18 - x)² → x² + 144 = 324 - 36x + x²<br>"
                        "แก้สมการ: 36x = 324 - 144 = 180 → x = <b>5 เมตร</b> (ตรวจ: 5² + 12² = 169 = 13²)</p>"
                    ),
                },
                {
                    "num": 17,
                    "tag": "มาตรฐาน · ระยะห่างบนพิกัดฉาก",
                    "body": "จงหาระยะห่างระหว่างจุด A(-2, 3) และจุด B(6, -3) บนระนาบพิกัดฉาก",
                    "short_ans": "10 หน่วย",
                    "sol_html": (
                        "<p>หาระยะต่างตามแกน X และแกน Y: Δx = 6 - (-2) = 8 และ Δy = -3 - 3 = -6<br>"
                        f"ระยะห่าง d = {sqrt('8² + (-6)²')} = {sqrt('64 + 36')} = {sqrt('100')} = <b>10 หน่วย</b></p>"
                    ),
                },
                {
                    "num": 18,
                    "tag": "ประยุกต์ · พิสูจน์มุมฉากบนพิกัดฉาก",
                    "body": "กำหนดจุด P(1, 2), Q(4, 6) และ R(12, 0) บนระนาบพิกัดฉาก จงตรวจสอบว่ารูปสามเหลี่ยม PQR เป็นรูปสามเหลี่ยมมุมฉากหรือไม่ และหาพื้นที่ของรูปสามเหลี่ยมนี้",
                    "short_ans": "เป็นมุมฉากที่ Q, พื้นที่ 25 ตร.หน่วย",
                    "sol_html": (
                        "<p>หากำลังสองความยาวด้านทั้งสาม: PQ² = (4-1)² + (6-2)² = 9 + 16 = 25 (PQ = 5)<br>"
                        "QR² = (12-4)² + (0-6)² = 64 + 36 = 100 (QR = 10) และ PR² = (12-1)² + (0-2)² = 121 + 4 = 125<br>"
                        f"พบว่า PQ² + QR² = 25 + 100 = 125 = PR² จึง <b>เป็นมุมฉากที่จุด Q</b> และพื้นที่ = {frac('1', '2')} × 5 × 10 = <b>25 ตร.หน่วย</b></p>"
                    ),
                },
                {
                    "num": 19,
                    "tag": "ประยุกต์ · กล่องทรงสี่เหลี่ยมมุมฉาก",
                    "body": "กล่องทรงสี่เหลี่ยมมุมฉากใบหนึ่งกว้าง 6 ซม. ยาว 8 ซม. และสูง 24 ซม. หากวางแท่งไม้ตรงให้ยาวที่สุดภายในกล่องนี้ (จากมุมล่างหนึ่งไปยังมุมบนฝั่งตรงข้าม) แท่งไม้จะยาวได้มากที่สุดกี่เซนติเมตร",
                    "short_ans": "26 ซม.",
                    "sol_html": (
                        "<p><b>ขั้นที่ 1:</b> หาเส้นทแยงมุมของฐานกล่อง: d₁² = 6² + 8² = 36 + 64 = 100 → d₁ = 10 ซม.<br>"
                        "<b>ขั้นที่ 2:</b> หาเส้นทแยงมุมทะลุกล่อง: d² = d₁² + 24² = 10² + 24² = 100 + 576 = 676 → d = <b>26 เซนติเมตร</b></p>"
                    ),
                },
                {
                    "num": 20,
                    "tag": "ท้าทาย · โจทย์ขึงสายไฟระหว่างเสาสองต้น",
                    "body": "เสาไฟสองต้นตั้งตรงบนพื้นราบห่างกัน 24 เมตร เสาต้นแรกสูง 8 เมตร เสาต้นที่สองสูง 18 เมตร ต้องการขึงสายไฟตรงจากยอดเสาต้นแรกไปยังยอดเสาต้นที่สอง และอีกเส้นจากยอดเสาต้นที่สองลงมายังโคนเสาต้นแรก จงหาความยาวสายไฟทั้งสองเส้นรวมกัน",
                    "short_ans": "56 เมตร",
                    "sol_html": (
                        "<p>• <b>เส้นที่ 1 (ยอดถึงยอด):</b> ผลต่างความสูง = 18 - 8 = 10 เมตร, ระยะห่าง 24 เมตร<br>"
                        "จะได้ความยาวเส้นที่ 1 = 26 เมตร (จาก 10² + 24² = 100 + 576 = 676 = 26²)<br>"
                        "• <b>เส้นที่ 2 (ยอดเสาต้นที่สองถึงโคนเสาต้นแรก):</b> สูง 18 เมตร, ฐาน 24 เมตร<br>"
                        "จะได้ความยาวเส้นที่ 2 = 30 เมตร (จาก 18² + 24² = 324 + 576 = 900 = 30²)<br>"
                        "ความยาวสายไฟทั้งสองเส้นรวมกัน = 26 + 30 = <b>56 เมตร</b></p>"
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
