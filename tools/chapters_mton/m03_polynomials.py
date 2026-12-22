#!/usr/bin/env python3
"""
WannBreeze Junior High School (คณิตศาสตร์ ม.ต้น)
บทที่ 03 : เอกนาม พหุนาม และเศษส่วนพหุนาม
"""
import os
import sys
from fractions import Fraction

sys.path.insert(0, "/Users/pongsakron/Documents/WannBreeze/tools")
from wannbreeze_handout_engine import build_handout_pdf, frac, m

# ==============================================================================
# 1. PYTHON VERIFICATION FOR ALL EXAMPLES AND 20 EXERCISES
# ==============================================================================
def verify_all_math():
    # --- Part 1 Examples ---
    # Ex 1: (4x^2 - 3x + 5) - (x^2 - 5x + 2) = 3x^2 + 2x + 3
    for x in [-3, -1, 0, 2, 5]:
        lhs = (4 * x**2 - 3 * x + 5) - (x**2 - 5 * x + 2)
        rhs = 3 * x**2 + 2 * x + 3
        assert lhs == rhs

    # Ex 2: (12x^3y^2 - 8x^2y^3 + 4x^2y) / (4x^2y) = 3xy - 2y^2 + 1
    for x, y in [(1, 2), (-2, 3), (3, -1)]:
        lhs = Fraction(12 * x**3 * y**2 - 8 * x**2 * y**3 + 4 * x**2 * y, 4 * x**2 * y)
        rhs = 3 * x * y - 2 * y**2 + 1
        assert lhs == rhs

    # Ex 3: (2x^2 + 5x - 12) / (x + 4) = 2x - 3
    for x in [-2, 0, 1, 5]:
        assert (2 * x**2 + 5 * x - 12) == (x + 4) * (2 * x - 3)

    # SVG 2: (2x + 3)(x - 4) = 2x^2 - 5x - 12
    for x in [-3, 0, 2, 7]:
        assert (2 * x + 3) * (x - 4) == 2 * x**2 - 5 * x - 12

    # --- Part 1 Exercises (10 questions) ---
    # Q1: -9 x^4 y^3 z -> coeff = -9, deg = 4+3+1 = 8, sum = -1
    coeff_1 = -9
    deg_1 = 4 + 3 + 1
    assert coeff_1 == -9 and deg_1 == 8 and (coeff_1 + deg_1) == -1

    # Q2: 5x^2y - 8xy^2 + 3x^2y + 2xy^2 - 6x^2y = 2x^2y - 6xy^2
    for x, y in [(2, 3), (-1, 4), (3, -2)]:
        lhs = 5 * x**2 * y - 8 * x * y**2 + 3 * x**2 * y + 2 * x * y**2 - 6 * x**2 * y
        rhs = 2 * x**2 * y - 6 * x * y**2
        assert lhs == rhs

    # Q3: P(x) = 3x^2 - 4x + 7, Q(x) = x^2 + 5x - 2 -> P(x) - 2Q(x) = x^2 - 14x + 11
    for x in [-4, 0, 1, 3, 6]:
        p_val = 3 * x**2 - 4 * x + 7
        q_val = x**2 + 5 * x - 2
        assert p_val - 2 * q_val == x**2 - 14 * x + 11

    # Q4: (2x^3 - 5x^2 + 4x - 1) - (2x^3 - 3x^2 + x + 6) = -2x^2 + 3x - 7 (degree 2)
    for x in [-2, 0, 1, 4]:
        lhs = (2 * x**3 - 5 * x**2 + 4 * x - 1) - (2 * x**3 - 3 * x**2 + x + 6)
        rhs = -2 * x**2 + 3 * x - 7
        assert lhs == rhs

    # Q5: (3x - 2)(2x + 5) = 6x^2 + 11x - 10
    for x in [-3, 0, 2, 5]:
        assert (3 * x - 2) * (2 * x + 5) == 6 * x**2 + 11 * x - 10

    # Q6: (x - 3)(2x^2 + 5x - 4) = 2x^3 - x^2 - 19x + 12 -> coeff of x^2 is -1
    for x in [-2, 0, 1, 4]:
        assert (x - 3) * (2 * x**2 + 5 * x - 4) == 2 * x**3 - x**2 - 19 * x + 12

    # Q7: (15a^4b^2 - 10a^3b^3 + 5a^2b^2) / (5a^2b^2) = 3a^2 - 2ab + 1
    for a, b in [(2, 3), (-3, 2), (4, -1)]:
        lhs = Fraction(15 * a**4 * b**2 - 10 * a**3 * b**3 + 5 * a**2 * b**2, 5 * a**2 * b**2)
        rhs = 3 * a**2 - 2 * a * b + 1
        assert lhs == rhs

    # Q8: 2x^2 + 7x + 10 = (x + 2)(2x + 3) + 4
    for x in [-5, 0, 1, 6]:
        assert 2 * x**2 + 7 * x + 10 == (x + 2) * (2 * x + 3) + 4

    # Q9: (2x + 1)(3x + 4) - (x + 2)^2 = 5x^2 + 7x
    for x in [1, 2, 5, 10]:
        assert (2 * x + 1) * (3 * x + 4) - (x + 2) ** 2 == 5 * x**2 + 7 * x

    # Q10: x^3 - 4x^2 + kx + 6 divisible by (x - 3) -> 27 - 36 + 3k + 6 = 0 -> k = 1
    k = 1
    for x in [-2, 0, 1, 5]:
        assert x**3 - 4 * x**2 + k * x + 6 == (x - 3) * (x**2 - x - 2)

    # --- Part 2 Examples ---
    # Ex 1: (x^2 - 9)/(x^2 + 5x + 6) = (x - 3)/(x + 2)
    for x in [-5, 0, 1, 4]:
        assert Fraction(x**2 - 9, x**2 + 5 * x + 6) == Fraction(x - 3, x + 2)

    # Ex 2: (2x + 6)/(x - 1) ÷ (x + 3)/(x^2 - 1) = 2(x + 1)
    for x in [-4, 0, 2, 5]:
        lhs = Fraction(2 * x + 6, x - 1) / Fraction(x + 3, x**2 - 1)
        assert lhs == 2 * (x + 1)

    # Ex 3: 3/(x - 2) - 2/(x + 1) = (x + 7)/((x - 2)(x + 1))
    for x in [-3, 0, 1, 5]:
        lhs = Fraction(3, x - 2) - Fraction(2, x + 1)
        rhs = Fraction(x + 7, (x - 2) * (x + 1))
        assert lhs == rhs

    # Ex 4: 4/(x - 1) = 3/(x - 2) -> x = 5
    x_ex4 = 5
    assert Fraction(4, x_ex4 - 1) == Fraction(3, x_ex4 - 2)

    # --- Part 2 Exercises (10 questions) ---
    # Q1: 18x^3y^2 / (12x^2y^4) = 3x / (2y^2)
    for x, y in [(2, 3), (-4, 5), (7, -2)]:
        assert Fraction(18 * x**3 * y**2, 12 * x**2 * y**4) == Fraction(3 * x, 2 * y**2)

    # Q2: (3x + 12)/(x^2 - 16) = 3/(x - 4)
    for x in [-2, 0, 1, 6]:
        assert Fraction(3 * x + 12, x**2 - 16) == Fraction(3, x - 4)

    # Q3: (x^2 - 5x + 6)/(x^2 - 9) = (x - 2)/(x + 3)
    for x in [-4, 0, 2, 5]:
        assert Fraction(x**2 - 5 * x + 6, x**2 - 9) == Fraction(x - 2, x + 3)

    # Q4: (x^2 - 4)/(x + 5) * (x^2 + 5x)/(x - 2) = x^2 + 2x
    for x in [-3, 0, 1, 4]:
        assert Fraction(x**2 - 4, x + 5) * Fraction(x**2 + 5 * x, x - 2) == x**2 + 2 * x

    # Q5: (4x - 8)/(x + 3) ÷ (x^2 - 4)/(x^2 + 3x) = 4x/(x + 2)
    for x in [-5, 1, 3, 6]:
        lhs = Fraction(4 * x - 8, x + 3) / Fraction(x**2 - 4, x**2 + 3 * x)
        assert lhs == Fraction(4 * x, x + 2)

    # Q6: (3x + 1)/(x - 4) + (x - 17)/(x - 4) = 4
    for x in [-2, 0, 3, 7]:
        assert Fraction(3 * x + 1, x - 4) + Fraction(x - 17, x - 4) == 4

    # Q7: 5/(x + 2) - 3/(x - 1) = (2x - 11)/((x + 2)(x - 1))
    for x in [-4, 0, 2, 5]:
        lhs = Fraction(5, x + 2) - Fraction(3, x - 1)
        rhs = Fraction(2 * x - 11, (x + 2) * (x - 1))
        assert lhs == rhs

    # Q8: 2/(x - 3) - 12/(x^2 - 9) = 2/(x + 3)
    for x in [-5, 0, 2, 6]:
        lhs = Fraction(2, x - 3) - Fraction(12, x**2 - 9)
        rhs = Fraction(2, x + 3)
        assert lhs == rhs

    # Q9: 5/(x + 1) = 3/(x - 3) -> x = 9
    x_q9 = 9
    assert Fraction(5, x_q9 + 1) == Fraction(3, x_q9 - 3)

    # Q10: x/(x - 2) + 1 = 2/(x - 2) -> algebraic candidate x = 2 makes denominator 0 -> no solution
    for x in range(-20, 21):
        if x == 2:
            continue
        assert Fraction(x, x - 2) + 1 != Fraction(2, x - 2)

    print("ALL 20 EXERCISES AND WORKED EXAMPLES VERIFIED BY PYTHON ASSERT!")


# ==============================================================================
# 2. INLINE SVG DIAGRAMS (Pastel Pink & Pastel Sky-Blue, Zero Overlap)
# ==============================================================================

SVG_MONOMIAL_ANATOMY = """
<div style="text-align:center; margin:6px 0 8px 0;">
<svg width="520" height="158" viewBox="0 0 520 158" xmlns="http://www.w3.org/2000/svg" style="max-width:100%; height:auto;">
  <defs>
    <linearGradient id="bgBox" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#FFF4F9"/>
      <stop offset="100%" stop-color="#F0F8FF"/>
    </linearGradient>
    <marker id="arrPink" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto">
      <path d="M0,0 L7,3.5 L0,7 Z" fill="#E05A9A"/>
    </marker>
    <marker id="arrBlue" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto">
      <path d="M0,0 L7,3.5 L0,7 Z" fill="#3B9EE3"/>
    </marker>
  </defs>

  <!-- Outer soft card -->
  <rect x="4" y="4" width="512" height="150" rx="12" fill="url(#bgBox)" stroke="#DCE7F5" stroke-width="1.5"/>

  <!-- Top label: เลขชี้กำลัง -->
  <rect x="292" y="12" width="194" height="28" rx="8" fill="#EFF8FF" stroke="#38BDF8" stroke-width="1.4"/>
  <text x="389" y="30" text-anchor="middle" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="11.5" font-weight="700" fill="#1D6FA8">เลขชี้กำลัง (ต้องเป็น 0, 1, 2, ...)</text>

  <!-- Central Monomial Highlight Pill -->
  <rect x="178" y="48" width="164" height="58" rx="12" fill="#FFFFFF" stroke="#E8C6DC" stroke-width="1.8"/>
  <!-- -7 (Coefficient - Pink) -->
  <text x="216" y="88" text-anchor="middle" font-family="STIX Two Text, Times New Roman, serif" font-size="34" font-weight="700" fill="#E05A9A">−7</text>
  <!-- x (Variable - Navy) -->
  <text x="255" y="88" text-anchor="middle" font-family="STIX Two Text, Times New Roman, serif" font-size="34" font-weight="700" fill="#254B73">x</text>
  <!-- 3 (Exponent - Blue) -->
  <text x="271" y="71" text-anchor="middle" font-family="STIX Two Text, Times New Roman, serif" font-size="19" font-weight="700" fill="#3B9EE3">3</text>
  <!-- y (Variable - Navy) -->
  <text x="298" y="88" text-anchor="middle" font-family="STIX Two Text, Times New Roman, serif" font-size="34" font-weight="700" fill="#254B73">y</text>
  <!-- 2 (Exponent - Blue) -->
  <text x="315" y="71" text-anchor="middle" font-family="STIX Two Text, Times New Roman, serif" font-size="19" font-weight="700" fill="#3B9EE3">2</text>

  <!-- Arrows from exponents box to 3 and 2 (drawn on top of central pill) -->
  <path d="M336,40 L280,58" stroke="#3B9EE3" stroke-width="1.5" fill="none" marker-end="url(#arrBlue)"/>
  <path d="M366,40 L324,58" stroke="#3B9EE3" stroke-width="1.5" fill="none" marker-end="url(#arrBlue)"/>

  <!-- Left label: สัมประสิทธิ์ -->
  <rect x="18" y="54" width="128" height="44" rx="8" fill="#FFF0F6" stroke="#F472B6" stroke-width="1.4"/>
  <text x="82" y="73" text-anchor="middle" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="12" font-weight="700" fill="#BE3B78">สัมประสิทธิ์ = −7</text>
  <text x="82" y="89" text-anchor="middle" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="10.2" fill="#7D234D">(รวมเครื่องหมายหน้าตัวเลข)</text>
  <path d="M146,76 L186,76" stroke="#E05A9A" stroke-width="1.6" fill="none" marker-end="url(#arrPink)"/>

  <!-- Bottom Left-Center: ตัวแปร -->
  <rect x="112" y="118" width="144" height="28" rx="8" fill="#FFFFFF" stroke="#93C5FD" stroke-width="1.4"/>
  <text x="184" y="136" text-anchor="middle" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="11.5" font-weight="700" fill="#254B73">ตัวแปร : x และ y</text>
  <path d="M214,118 L248,98" stroke="#3B9EE3" stroke-width="1.4" fill="none" marker-end="url(#arrBlue)"/>
  <path d="M236,118 L292,98" stroke="#3B9EE3" stroke-width="1.4" fill="none" marker-end="url(#arrBlue)"/>

  <!-- Bottom Right: ดีกรีของเอกนาม -->
  <rect x="278" y="116" width="224" height="32" rx="8" fill="#FFF0F6" stroke="#E05A9A" stroke-width="1.5"/>
  <text x="390" y="136" text-anchor="middle" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="11.8" font-weight="700" fill="#BE3B78">ดีกรีของเอกนาม = 3 + 2 = 5</text>
</svg>
</div>
"""

SVG_DISTRIBUTIVE_MULT = """
<div style="text-align:center; margin:4px 0 7px 0;">
<svg width="520" height="122" viewBox="0 0 520 122" xmlns="http://www.w3.org/2000/svg" style="max-width:100%; height:auto;">
  <defs>
    <marker id="mPink" markerWidth="6" markerHeight="6" refX="4.5" refY="3" orient="auto">
      <path d="M0,0 L6,3 L0,6 Z" fill="#E05A9A"/>
    </marker>
    <marker id="mBlue" markerWidth="6" markerHeight="6" refX="4.5" refY="3" orient="auto">
      <path d="M0,0 L6,3 L0,6 Z" fill="#3B9EE3"/>
    </marker>
  </defs>

  <rect x="4" y="4" width="512" height="114" rx="11" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.4"/>

  <!-- Top arcs (2x * x and 2x * -4) in Pink -->
  <path d="M52,44 Q98,10 144,44" stroke="#E05A9A" stroke-width="1.6" fill="none" marker-end="url(#mPink)"/>
  <path d="M52,44 Q122,4 192,44" stroke="#E05A9A" stroke-width="1.6" fill="none" marker-end="url(#mPink)"/>

  <!-- Bottom arcs (+3 * x and +3 * -4) in Blue -->
  <path d="M100,74 Q122,102 144,74" stroke="#3B9EE3" stroke-width="1.6" fill="none" marker-end="url(#mBlue)"/>
  <path d="M100,74 Q146,112 192,74" stroke="#3B9EE3" stroke-width="1.6" fill="none" marker-end="url(#mBlue)"/>

  <!-- Expression (2x + 3)(x - 4) -->
  <text x="122" y="66" text-anchor="middle" font-family="STIX Two Text, Times New Roman, serif" font-size="22" font-weight="700" fill="#254B73">(2x + 3)(x − 4)</text>

  <!-- Equals arrow -->
  <text x="234" y="66" text-anchor="middle" font-family="STIX Two Text, Times New Roman, serif" font-size="22" font-weight="700" fill="#64748B">=</text>

  <!-- Expanded 4 terms -->
  <rect x="252" y="16" width="250" height="36" rx="8" fill="#FFF4F9" stroke="#F6C8DE" stroke-width="1.2"/>
  <text x="377" y="39" text-anchor="middle" font-family="STIX Two Text, Times New Roman, serif" font-size="16" font-weight="700" fill="#254B73">
    <tspan fill="#E05A9A">2x² − 8x</tspan>
    <tspan fill="#3B9EE3"> + 3x − 12</tspan>
  </text>

  <!-- Combined Result -->
  <text x="377" y="66" text-anchor="middle" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="11" font-weight="600" fill="#64748B">รวมเอกนามคล้าย (−8x + 3x = −5x)</text>
  <rect x="292" y="74" width="170" height="34" rx="8" fill="#EFF8FF" stroke="#5BB6F0" stroke-width="1.4"/>
  <text x="377" y="96" text-anchor="middle" font-family="STIX Two Text, Times New Roman, serif" font-size="18" font-weight="700" fill="#1E4E79">2x² − 5x − 12</text>
</svg>
</div>
"""

SVG_FRACTION_ADD_FLOW = """
<div style="text-align:center; margin:5px 0 8px 0;">
<svg width="520" height="86" viewBox="0 0 520 86" xmlns="http://www.w3.org/2000/svg" style="max-width:100%; height:auto;">
  <defs>
    <marker id="fArr" markerWidth="6" markerHeight="6" refX="4.5" refY="3" orient="auto">
      <path d="M0,0 L6,3 L0,6 Z" fill="#64748B"/>
    </marker>
  </defs>

  <!-- Step 1 -->
  <rect x="4" y="10" width="114" height="66" rx="10" fill="#FFF0F6" stroke="#F472B6" stroke-width="1.4"/>
  <text x="61" y="29" text-anchor="middle" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="10.5" font-weight="700" fill="#BE3B78">ขั้นที่ 1</text>
  <text x="61" y="47" text-anchor="middle" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="11.2" font-weight="700" fill="#254B73">แยกตัวประกอบ</text>
  <text x="61" y="63" text-anchor="middle" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="10.5" fill="#475569">ตัวส่วนทุกตัว</text>

  <line x1="118" y1="43" x2="134" y2="43" stroke="#64748B" stroke-width="1.6" marker-end="url(#fArr)"/>

  <!-- Step 2 -->
  <rect x="138" y="10" width="114" height="66" rx="10" fill="#EFF8FF" stroke="#38BDF8" stroke-width="1.4"/>
  <text x="195" y="29" text-anchor="middle" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="10.5" font-weight="700" fill="#1D6FA8">ขั้นที่ 2</text>
  <text x="195" y="47" text-anchor="middle" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="11.2" font-weight="700" fill="#254B73">หา ค.ร.น.</text>
  <text x="195" y="63" text-anchor="middle" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="10.5" fill="#475569">ของตัวส่วนทั้งหมด</text>

  <line x1="252" y1="43" x2="268" y2="43" stroke="#64748B" stroke-width="1.6" marker-end="url(#fArr)"/>

  <!-- Step 3 -->
  <rect x="272" y="10" width="114" height="66" rx="10" fill="#FFF0F6" stroke="#F472B6" stroke-width="1.4"/>
  <text x="329" y="29" text-anchor="middle" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="10.5" font-weight="700" fill="#BE3B78">ขั้นที่ 3</text>
  <text x="329" y="47" text-anchor="middle" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="11.2" font-weight="700" fill="#254B73">ทำส่วนให้เท่ากัน</text>
  <text x="329" y="63" text-anchor="middle" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="10.5" fill="#475569">คูณทั้งเศษและส่วน</text>

  <line x1="386" y1="43" x2="402" y2="43" stroke="#64748B" stroke-width="1.6" marker-end="url(#fArr)"/>

  <!-- Step 4 -->
  <rect x="406" y="10" width="110" height="66" rx="10" fill="#EFF8FF" stroke="#38BDF8" stroke-width="1.4"/>
  <text x="461" y="29" text-anchor="middle" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="10.5" font-weight="700" fill="#1D6FA8">ขั้นที่ 4</text>
  <text x="461" y="47" text-anchor="middle" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="11.2" font-weight="700" fill="#254B73">บวก-ลบตัวเศษ</text>
  <text x="461" y="63" text-anchor="middle" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="10.5" fill="#475569">แล้วทอนอย่างต่ำ</text>
</svg>
</div>
"""

# ==============================================================================
# 3. CHAPTER SPECIFICATION
# ==============================================================================

P1_THEORY_1 = f"""
<div class="chapter-hero">
  <span class="ch-tag">ส่วนที่ 1 · เอกนามและพหุนาม</span>
  <h2 class="ch-title">เอกนาม ดีกรี เอกนามคล้าย และการบวก–ลบพหุนาม</h2>
  <p class="ch-lead">ปูพื้นฐานนิพจน์พีชคณิตให้แม่น ทั้งการดูสัมประสิทธิ์ ดีกรี การรวมพจน์คล้าย และการจัดรูปพหุนาม</p>
</div>

<h3 class="sub-h3">1. เอกนาม (Monomial) และองค์ประกอบสำคัญ</h3>
<p class="prose">
  <b>เอกนาม</b> คือนิพจน์ที่เขียนอยู่ในรูป<b>การคูณ</b>ของค่าคงตัวกับตัวแปรตั้งแต่หนึ่งตัวขึ้นไป โดย<b>เลขชี้กำลังของตัวแปรแต่ละตัวต้องเป็นจำนวนเต็มบวกหรือศูนย์</b> (0, 1, 2, 3, …)
</p>
{SVG_MONOMIAL_ANATOMY}

<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">เช็กให้ชัวร์</span>
    <div class="mr-title">แบบไหนเป็นเอกนาม / ไม่เป็นเอกนาม</div>
    <p>
      • <b>เป็นเอกนาม:</b> {m("5x")}, {m("−3a²b")}, {m("8")} (เพราะ {m("8 = 8x⁰")} ดีกรี 0), {m("0")} (เอกนามศูนย์ ไม่กล่าวถึงดีกรี)<br>
      • <b>ไม่เป็นเอกนาม:</b> {m(frac("5", "x"))} (เพราะ {m("5x⁻¹")} เลขชี้กำลังติดลบ), {m("3x + 1")} (มีการบวกคั่น)
    </p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">รวมพจน์ได้เมื่อคล้ายกัน</span>
    <div class="mr-title">เอกนามคล้าย และการบวก–ลบ</div>
    <p>
      เอกนามสองเอกนามจะคล้ายกันเมื่อมี<b>ตัวแปรชุดเดียวกัน</b> และ<b>เลขชี้กำลังของตัวแปรแต่ละตัวเท่ากัน</b> (สัมประสิทธิ์ต่างกันได้)<br>
      • บวก–ลบกันได้โดยนำสัมประสิทธิ์มาบวก–ลบกัน เช่น {m("4x²y − 7x²y = −3x²y")}
    </p>
  </div>
</div>

<h3 class="sub-h3">2. พหุนามในรูปผลสำเร็จ และดีกรีของพหุนาม</h3>
<p class="prose">
  <b>พหุนาม</b> คือนิพจน์ที่เขียนในรูปเอกนาม หรือการบวกกันของเอกนามตั้งแต่สองเอกนามขึ้นไป เมื่อรวมพจน์คล้ายทั้งหมดแล้วเรียกว่า <b>พหุนามในรูปผลสำเร็จ</b> โดย<b>ดีกรีของพหุนาม</b> คือ <b>ดีกรีสูงสุดของพจน์</b>ในพหุนามรูปผลสำเร็จนั้น
</p>

<div class="warn-strip">
  <b>จุดที่มักพลาด:</b> เมื่อมีเครื่องหมายลบอยู่หน้าวงเล็บ ต้องกระจายเครื่องหมายลบเข้าทุกพจน์ในวงเล็บเสมอ เช่น {m("A − (B − C) = A − B + C")}
</div>

<div class="example-box">
  <span class="ex-label">ตัวอย่างที่ 1 · การลบพหุนามและหาดีกรี</span>
  <p class="ex-q">จงหาผลลัพธ์ของ {m("(4x² − 3x + 5) − (x² − 5x + 2)")} ในรูปผลสำเร็จ พร้อมบอกดีกรีของพหุนามผลลัพธ์</p>
  <div class="ex-sol">
    <b>วิธีทำ:</b> กระจายเครื่องหมายลบเข้าวงเล็บหลัง จะได้ {m("4x² − 3x + 5 − x² + 5x − 2")}<br>
    จัดกลุ่มเอกนามคล้าย: {m("(4x² − x²) + (−3x + 5x) + (5 − 2) = 3x² + 2x + 3")}<br>
    พจน์ที่มีดีกรีสูงสุดคือ {m("3x²")} (ดีกรี 2)<br>
    <span class="ans-highlight">ตอบ: {m("3x² + 2x + 3")} และมีดีกรีเท่ากับ 2</span>
  </div>
</div>
"""

P1_THEORY_2 = f"""
<h3 class="sub-h3">3. การคูณพหุนาม (ใช้สมบัติการแจกแจง)</h3>
<p class="prose">
  การคูณพหุนามกับพหุนาม ทำได้โดยนำ<b>ทุกพจน์ของพหุนามตัวหน้า</b>ไปคูณกับ<b>ทุกพจน์ของพหุนามตัวหลัง</b> แล้วนำผลคูณที่ได้มารวมพจน์คล้ายให้เป็นรูปผลสำเร็จ (อย่าลืมใช้กฎเลขยกกำลัง {m("xᵐ · xⁿ = xᵐ⁺ⁿ")})
</p>
{SVG_DISTRIBUTIVE_MULT}

<h3 class="sub-h3">4. การหารพหุนามด้วยเอกนาม และด้วยพหุนาม</h3>
<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">แบบที่ 1</span>
    <div class="mr-title">หารพหุนามด้วยเอกนาม</div>
    <p>
      แยกเอาตัวหารไปหาร<b>ทีละพจน์</b>ของตัวตั้ง แล้วนำผลหารมาบวก–ลบกัน<br>
      {m(frac("A + B", "C") + " = " + frac("A", "C") + " + " + frac("B", "C"))} (เมื่อ {m("C ≠ 0")})<br>
      ใช้กฎเลขยกกำลัง {m(frac("xᵐ", "xⁿ") + " = xᵐ⁻ⁿ")}
    </p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">แบบที่ 2</span>
    <div class="mr-title">ตั้งหารยาวพหุนามด้วยพหุนาม</div>
    <p>
      1) เรียงดีกรีจากมากไปน้อย (พจน์ไหนหายเติม {m("0xⁿ")})<br>
      2) หารพจน์หน้าของตัวตั้งด้วยพจน์หน้าของตัวหาร<br>
      3) คูณผลหารกลับกับตัวหาร แล้วนำมาลบออกจากตัวตั้ง<br>
      4) ทำซ้ำจนดีกรีของเศษน้อยกว่าดีกรีของตัวหาร
    </p>
  </div>
</div>

<div class="formula-box">
  <div class="fb-row"><b>ความสัมพันธ์ของการหารพหุนาม:</b> &nbsp; {m("ตัวตั้ง = (ตัวหาร × ผลหาร) + เศษเหลือ")} &nbsp; (ถ้าเศษเหลือเป็น 0 เรียกว่า <b>หารลงตัว</b>)</div>
</div>

<div class="example-box">
  <span class="ex-label">ตัวอย่างที่ 2 · การหารพหุนามด้วยเอกนาม</span>
  <p class="ex-q">จงหาผลหารของ {m("(12x³y² − 8x²y³ + 4x²y) ÷ (4x²y)")} เมื่อ {m("x ≠ 0")} และ {m("y ≠ 0")}</p>
  <div class="ex-sol">
    <b>วิธีทำ:</b> แยกหารทีละพจน์ {m(frac("12x³y²", "4x²y") + " − " + frac("8x²y³", "4x²y") + " + " + frac("4x²y", "4x²y") + " = 3xy − 2y² + 1")}<br>
    <span class="ans-highlight">ตอบ: {m("3xy − 2y² + 1")}</span>
  </div>
</div>

<div class="example-box">
  <span class="ex-label">ตัวอย่างที่ 3 · การหารพหุนามด้วยพหุนาม</span>
  <p class="ex-q">จงหาผลหารของ {m("(2x² + 5x − 12) ÷ (x + 4)")}</p>
  <div class="ex-sol">
    <b>วิธีทำ:</b> ตั้งหารยาว เรียงดีกรีแล้ว:<br>
    • ขั้น 1: นำ {m("2x² ÷ x = 2x")} คูณกลับได้ {m("2x(x + 4) = 2x² + 8x")} นำไปลบจาก {m("2x² + 5x")} เหลือ {m("−3x")} ดึง {m("−12")} ลงมาเป็น {m("−3x − 12")}<br>
    • ขั้น 2: นำ {m("(−3x) ÷ x = −3")} คูณกลับได้ {m("−3(x + 4) = −3x − 12")} นำไปลบกันเหลือเศษ {m("0")}<br>
    <span class="ans-highlight">ตอบ: ผลหารคือ {m("2x − 3")} (หารลงตัว)</span>
  </div>
</div>

<div class="warn-strip">
  <b>ข้อควรระวัง:</b> ห้ามตัดทอนแค่พจน์เดียวเวลาหารพหุนามด้วยเอกนาม เช่น {m(frac("x² + 3x", "x"))} ต้องหารทั้งสองพจน์ได้ {m("x + 3")} ไม่ใช่ {m("x² + 3")}
</div>
"""

P1_QUESTIONS = [
    {
        "num": 1,
        "tag": "พื้นฐาน · เอกนามและดีกรี",
        "body": f"กำหนดเอกนาม {m('−9x⁴y³z')} จงหา (1) สัมประสิทธิ์ (2) ดีกรีของเอกนาม และ (3) ผลบวกของสัมประสิทธิ์กับดีกรี",
        "short_ans": m("−9, 8, −1"),
        "sol_html": (
            f"<p>พิจารณาเอกนาม {m('−9x⁴y³z = −9x⁴y³z¹')}<br>"
            f"(1) สัมประสิทธิ์คือค่าคงตัวที่คูณอยู่ด้านหน้า (รวมเครื่องหมาย) = <b>−9</b><br>"
            f"(2) ดีกรีของเอกนามคือผลบวกของเลขชี้กำลังของตัวแปรทุกตัว = 4 + 3 + 1 = <b>8</b><br>"
            f"(3) ผลบวกของสัมประสิทธิ์กับดีกรี = −9 + 8 = <b>−1</b></p>"
        ),
    },
    {
        "num": 2,
        "tag": "พื้นฐาน · เอกนามคล้าย",
        "body": f"จงหาผลลัพธ์ของ {m('5x²y − 8xy² + 3x²y + 2xy² − 6x²y')} ในรูปผลสำเร็จ",
        "short_ans": m("2x²y − 6xy²"),
        "sol_html": (
            f"<p>จัดกลุ่มเอกนามคล้าย (กลุ่ม x²y กับกลุ่ม xy² — สองกลุ่มนี้ไม่คล้ายกันเพราะเลขชี้กำลังต่างกัน):<br>"
            f"{m('= (5 + 3 − 6)x²y + (−8 + 2)xy² = 2x²y − 6xy²')}</p>"
        ),
    },
    {
        "num": 3,
        "tag": "พื้นฐาน · การบวกลบพหุนาม",
        "body": f"กำหนด {m('P(x) = 3x² − 4x + 7')} และ {m('Q(x) = x² + 5x − 2')} จงหา {m('P(x) − 2Q(x)')} ในรูปผลสำเร็จ",
        "short_ans": m("x² − 14x + 11"),
        "sol_html": (
            f"<p>แทนพหุนาม: {m('P(x) − 2Q(x) = (3x² − 4x + 7) − 2(x² + 5x − 2)')}<br>"
            f"กระจาย −2 เข้าวงเล็บหลัง: {m('= 3x² − 4x + 7 − 2x² − 10x + 4')}<br>"
            f"รวมพจน์คล้าย: <b>{m('x² − 14x + 11')}</b></p>"
        ),
    },
    {
        "num": 4,
        "tag": "มาตรฐาน · ดีกรีของพหุนาม",
        "body": f"จงจัดรูปพหุนาม {m('(2x³ − 5x² + 4x − 1) − (2x³ − 3x² + x + 6)')} ให้อยู่ในรูปผลสำเร็จ แล้วบอกดีกรีของพหุนามผลลัพธ์",
        "short_ans": f"{m('−2x² + 3x − 7')} (ดีกรี 2)",
        "sol_html": (
            f"<p>เปิดวงเล็บโดยกระจายเครื่องหมายลบเข้าวงเล็บหลัง:<br>"
            f"{m('= 2x³ − 5x² + 4x − 1 − 2x³ + 3x² − x − 6 = −2x² + 3x − 7')}<br>"
            f"พจน์ x³ หักล้างกันหมด พจน์ที่มีดีกรีสูงสุดคือ −2x² ดังนั้นดีกรีเท่ากับ <b>2</b></p>"
        ),
    },
    {
        "num": 5,
        "tag": "มาตรฐาน · การคูณพหุนาม",
        "body": f"จงหาผลคูณของ {m('(3x − 2)(2x + 5)')} ในรูปผลสำเร็จ",
        "short_ans": m("6x² + 11x − 10"),
        "sol_html": (
            f"<p>ใช้สมบัติการแจกแจงคูณทุกคู่:<br>"
            f"{m('(3x − 2)(2x + 5) = 3x(2x) + 3x(5) − 2(2x) − 2(5)')}<br>"
            f"{m('= 6x² + 15x − 4x − 10')} = <b>{m('6x² + 11x − 10')}</b></p>"
        ),
    },
    {
        "num": 6,
        "tag": "มาตรฐาน · หาสัมประสิทธิ์จากการคูณ",
        "body": f"จงหาสัมประสิทธิ์ของพจน์ {m('x²')} จากผลคูณของ {m('(x − 3)(2x² + 5x − 4)')}",
        "short_ans": m("−1"),
        "sol_html": (
            f"<p>เลือกคูณเฉพาะคู่ที่ทำให้ได้พจน์ x²:<br>"
            f"• {m('x · (5x) = 5x²')} และ {m('(−3) · (2x²) = −6x²')}<br>"
            f"รวมกันได้ {m('5x² − 6x² = −x² = (−1)x²')} ดังนั้นสัมประสิทธิ์ของ x² คือ <b>−1</b></p>"
        ),
    },
    {
        "num": 7,
        "tag": "มาตรฐาน · หารพหุนามด้วยเอกนาม",
        "body": f"จงหาผลหารของ {m('(15a⁴b² − 10a³b³ + 5a²b²) ÷ (5a²b²)')} เมื่อ {m('a ≠ 0')} และ {m('b ≠ 0')}",
        "short_ans": m("3a² − 2ab + 1"),
        "sol_html": (
            f"<p>แยกหารด้วย 5a²b² ทีละพจน์:<br>"
            f"{m(frac('15a⁴b²', '5a²b²') + ' − ' + frac('10a³b³', '5a²b²') + ' + ' + frac('5a²b²', '5a²b²') + ' = 3a² − 2ab + 1')}<br>"
            f"(ข้อควรระวัง: พจน์สุดท้าย 5a²b² ÷ 5a²b² = 1 ไม่ใช่ 0)</p>"
        ),
    },
    {
        "num": 8,
        "tag": "มาตรฐาน · หารพหุนามด้วยพหุนาม",
        "body": f"จงหาผลหารและเศษเหลือจากการหาร {m('2x² + 7x + 10')} ด้วย {m('x + 2')}",
        "short_ans": f"ผลหาร {m('2x + 3')}, เศษ 4",
        "sol_html": (
            f"<p>ตั้งหารยาว {m('(2x² + 7x + 10) ÷ (x + 2)')}:<br>"
            f"• ขั้น 1: 2x² ÷ x = 2x คูณกลับได้ 2x² + 4x ลบออกจาก 2x² + 7x เหลือ 3x + 10<br>"
            f"• ขั้น 2: 3x ÷ x = 3 คูณกลับได้ 3x + 6 ลบออกจาก 3x + 10 เหลือเศษ 4<br>"
            f"ดังนั้น <b>ผลหารคือ 2x + 3</b> และ <b>เศษเหลือคือ 4</b></p>"
        ),
    },
    {
        "num": 9,
        "tag": "ประยุกต์ · พื้นที่กับพหุนาม",
        "body": f"สนามหญ้ารูปสี่เหลี่ยมผืนผ้ากว้าง {m('2x + 1')} เมตร ยาว {m('3x + 4')} เมตร ภายในมีบ่อน้ำรูปสี่เหลี่ยมจัตุรัสยาวด้านละ {m('x + 2')} เมตร จงเขียนพหุนามแสดงพื้นที่ส่วนที่เป็นหญ้า (ตารางเมตร) ในรูปผลสำเร็จ",
        "short_ans": f"{m('5x² + 7x')} ตร.ม.",
        "sol_html": (
            f"<p>พื้นที่สนามทั้งหมด = {m('(2x + 1)(3x + 4) = 6x² + 11x + 4')}<br>"
            f"พื้นที่บ่อน้ำ = {m('(x + 2)² = x² + 4x + 4')}<br>"
            f"พื้นที่ส่วนที่เป็นหญ้า = {m('(6x² + 11x + 4) − (x² + 4x + 4)')} = <b>{m('5x² + 7x')} ตารางเมตร</b></p>"
        ),
    },
    {
        "num": 10,
        "tag": "สอบเข้า ม.4 · หาค่าคงตัวจากการหารลงตัว",
        "body": f"ถ้าพหุนาม {m('x³ − 4x² + kx + 6')} หารด้วย {m('x − 3')} ลงตัว จงหาค่าของ {m('k')}",
        "short_ans": m("k = 1"),
        "sol_html": (
            f"<p>ตั้งหารยาว {m('(x³ − 4x² + kx + 6) ÷ (x − 3)')}:<br>"
            f"• ขั้น 1: x²(x − 3) = x³ − 3x² นำไปลบเหลือ −x² + kx + 6<br>"
            f"• ขั้น 2: −x(x − 3) = −x² + 3x นำไปลบเหลือ (k − 3)x + 6<br>"
            f"• ขั้น 3: (k − 3)(x − 3) นำไปลบได้เศษเหลือ 6 + 3(k − 3) = 3k − 3<br>"
            f"หารลงตัวแสดงว่าเศษเป็น 0 จะได้ 3k − 3 = 0 ดังนั้น <b>k = 1</b></p>"
        ),
    },
]

P2_THEORY_1 = f"""
<div class="chapter-hero">
  <span class="ch-tag">ส่วนที่ 2 · เศษส่วนพหุนาม</span>
  <h2 class="ch-title">เศษส่วนพหุนาม การทอนอย่างต่ำ และการคูณ–หาร</h2>
  <p class="ch-lead">นำความรู้เรื่องการแยกตัวประกอบมาประยุกต์ใช้ทอนเศษส่วนพหุนามให้สั้นและคิดเลขได้แม่นยำ</p>
</div>

<div class="formula-hero">
  <div class="fh-eq">{m(frac("P", "Q"))}</div>
  <div class="fh-meta">
    <b>เศษส่วนพหุนาม</b> คือ นิพจน์ที่เขียนในรูปเศษส่วนโดยที่ {m("P")} และ {m("Q")} เป็นพหุนาม
    <div class="fh-note">เงื่อนไขสำคัญ: ตัวส่วนต้องไม่เป็นศูนย์เสมอ (Q ≠ 0)</div>
  </div>
</div>

<h3 class="sub-h3">1. การทอนเป็นเศษส่วนพหุนามในรูปผลสำเร็จ (เศษส่วนอย่างต่ำ)</h3>
<div class="three-col">
  <div class="mini-rule">
    <span class="mr-badge">ขั้นที่ 1</span>
    <div class="mr-title">แยกตัวประกอบ</div>
    <p>แยกตัวประกอบทั้งตัวเศษและตัวส่วนให้สมบูรณ์ (ดึงตัวร่วม, ผลต่างกำลังสอง, แยกสองวงเล็บ)</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">ขั้นที่ 2</span>
    <div class="mr-title">หาตัวประกอบร่วม</div>
    <p>สังเกตวงเล็บหรือเอกนามที่<b>คูณอยู่</b>เหมือนกันทั้งด้านบนและด้านล่าง</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">ขั้นที่ 3</span>
    <div class="mr-title">ตัดทอนและระบุเงื่อนไข</div>
    <p>หารทั้งเศษและส่วนด้วยตัวประกอบร่วม พร้อมระบุค่าตัวแปรที่ทำให้ส่วนไม่เป็น 0</p>
  </div>
</div>

<div class="warn-strip">
  <b>ข้อควรระวังที่พบบ่อย:</b> ห้ามตัดทอนพจน์ที่เชื่อมด้วยเครื่องหมายบวกหรือลบโดยเด็ดขาด ต้องแยกตัวประกอบให้อยู่ในรูปการคูณก่อน เช่น {m(frac("x + 4", "x + 2"))} ไม่สามารถตัด {m("x")} ทิ้งแล้วตอบ {m("2")} ได้
</div>

<h3 class="sub-h3">2. การคูณและการหารเศษส่วนพหุนาม</h3>
<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">การคูณ</span>
    <div class="mr-title">{m(frac("P", "Q") + " × " + frac("R", "S") + " = " + frac("P · R", "Q · S"))}</div>
    <p>แนะนำให้<b>แยกตัวประกอบก่อนแล้วค่อยตัดทอน</b>ทั้งแนวตั้งและแนวไขว้ จะง่ายกว่าคูณกระจายก่อน</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">การหาร</span>
    <div class="mr-title">{m(frac("P", "Q") + " ÷ " + frac("R", "S") + " = " + frac("P", "Q") + " × " + frac("S", "R"))}</div>
    <p>เปลี่ยนเครื่องหมายหารเป็นคูณ แล้ว<b>กลับเศษเป็นส่วน</b>ของตัวหาร (เมื่อ {m("Q, R, S ≠ 0")})</p>
  </div>
</div>

<div class="example-box">
  <span class="ex-label">ตัวอย่างที่ 1 · การทอนเป็นเศษส่วนอย่างต่ำ</span>
  <p class="ex-q">จงทำ {m(frac("x² − 9", "x² + 5x + 6"))} ให้อยู่ในรูปเศษส่วนอย่างต่ำ (เมื่อ {m("x ≠ −2, −3")})</p>
  <div class="ex-sol">
    <b>วิธีทำ:</b> แยกตัวประกอบตัวเศษด้วยผลต่างกำลังสอง และแยกสองวงเล็บที่ตัวส่วน:<br>
    {m(frac("x² − 9", "x² + 5x + 6") + " = " + frac("(x − 3)(x + 3)", "(x + 2)(x + 3)") + " = " + frac("x − 3", "x + 2"))} &nbsp; (ตัดตัวประกอบร่วม {m("(x + 3)")} ออก)<br>
    <span class="ans-highlight">ตอบ: {m(frac("x − 3", "x + 2"))}</span>
  </div>
</div>

<div class="example-box">
  <span class="ex-label">ตัวอย่างที่ 2 · การหารเศษส่วนพหุนาม</span>
  <p class="ex-q">จงหาผลหารของ {m(frac("2x + 6", "x − 1") + " ÷ " + frac("x + 3", "x² − 1"))} (เมื่อ {m("x ≠ 1, −1, −3")})</p>
  <div class="ex-sol">
    <b>วิธีทำ:</b> เปลี่ยนหารเป็นคูณกลับเศษเป็นส่วน แล้วแยกตัวประกอบ:<br>
    {m("= " + frac("2(x + 3)", "x − 1") + " × " + frac("(x − 1)(x + 1)", "x + 3") + " = 2(x + 1) = 2x + 2")}<br>
    <span class="ans-highlight">ตอบ: {m("2x + 2")}</span>
  </div>
</div>
"""

P2_THEORY_2 = f"""
<h3 class="sub-h3">3. การบวกและการลบเศษส่วนพหุนาม</h3>
<p class="prose">
  หลักการเดียวกับการบวก–ลบเศษส่วนของจำนวนจริง คือ <b>ต้องทำให้ตัวส่วนเท่ากันก่อน</b> แล้วจึงนำตัวเศษมาบวกหรือลบกัน โดยใช้ตัวส่วนร่วมเดิม (ถ้าตัวส่วนเท่ากันอยู่แล้ว สามารถบวก–ลบตัวเศษได้ทันที)
</p>
{SVG_FRACTION_ADD_FLOW}

<div class="example-box">
  <span class="ex-label">ตัวอย่างที่ 3 · การลบเศษส่วนพหุนามเมื่อตัวส่วนไม่เท่ากัน</span>
  <p class="ex-q">จงหาผลลัพธ์ของ {m(frac("3", "x − 2") + " − " + frac("2", "x + 1"))} ในรูปเศษส่วนอย่างต่ำ (เมื่อ {m("x ≠ 2, −1")})</p>
  <div class="ex-sol">
    <b>วิธีทำ:</b> ค.ร.น. ของตัวส่วนคือ {m("(x − 2)(x + 1)")} ปรับเศษและส่วนให้มีส่วนเท่ากัน:<br>
    {m("= " + frac("3(x + 1) − 2(x − 2)", "(x − 2)(x + 1)") + " = " + frac("3x + 3 − 2x + 4", "(x − 2)(x + 1)") + " = " + frac("x + 7", "(x − 2)(x + 1)"))}<br>
    <span class="ans-highlight">ตอบ: {m(frac("x + 7", "(x − 2)(x + 1)"))}</span>
  </div>
</div>

<h3 class="sub-h3">4. การแก้สมการเศษส่วนพหุนามอย่างง่าย</h3>
<p class="prose">
  <b>สมการเศษส่วนพหุนาม</b> คือสมการที่มีตัวแปรอยู่ในตัวส่วน แนวทางแก้สมการระดับ ม.ต้น มี 2 วิธีหลักที่ใช้บ่อย:
</p>
<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">วิธีที่ 1 · คูณไขว้</span>
    <div class="mr-title">เมื่อมีเศษส่วนข้างละ 1 พจน์</div>
    <p>
      จาก {m(frac("A", "B") + " = " + frac("C", "D"))} (เมื่อ {m("B, D ≠ 0")})<br>
      จะได้ {m("A · D = B · C")} แล้วแก้สมการหาค่าตัวแปรตามปกติ
    </p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">วิธีที่ 2 · คูณด้วย ค.ร.น.</span>
    <div class="mr-title">เมื่อมีหลายพจน์บวก–ลบกัน</div>
    <p>
      นำ <b>ค.ร.น. ของตัวส่วนทุกตัว</b>คูณตลอดทั้งสองข้างของสมการ เพื่อกำจัดตัวส่วนให้หมดไปก่อน แล้วจึงแก้สมการพหุนาม
    </p>
  </div>
</div>

<div class="warn-strip">
  <b>ขั้นตอนที่ห้ามลืมเด็ดขาด:</b> หลังจากได้ค่าตัวแปรแล้ว <b>ต้องนำไปตรวจกับตัวส่วนของสมการตั้งต้นทุกครั้ง</b> ถ้าค่าใดทำให้ตัวส่วนเป็น 0 ต้องตัดค่านั้นทิ้ง (ไม่ถือเป็นคำตอบของสมการ)
</div>

<div class="example-box">
  <span class="ex-label">ตัวอย่างที่ 4 · การแก้สมการเศษส่วนพหุนาม</span>
  <p class="ex-q">จงแก้สมการ {m(frac("4", "x − 1") + " = " + frac("3", "x − 2"))}</p>
  <div class="ex-sol">
    <b>วิธีทำ:</b> เงื่อนไขตัวส่วนคือ {m("x ≠ 1")} และ {m("x ≠ 2")}<br>
    คูณไขว้จะได้ {m("4(x − 2) = 3(x − 1)")} → {m("4x − 8 = 3x − 3")} → {m("x = 5")}<br>
    <b>ตรวจคำตอบ:</b> เมื่อ {m("x = 5")} ตัวส่วนคือ {m("5 − 1 = 4 ≠ 0")} และ {m("5 − 2 = 3 ≠ 0")} และ {m(frac("4", "4") + " = " + frac("3", "3") + " = 1")} เป็นจริง<br>
    <span class="ans-highlight">ตอบ: {m("x = 5")}</span>
  </div>
</div>
"""

P2_QUESTIONS = [
    {
        "num": 1,
        "tag": "พื้นฐาน · เศษส่วนอย่างต่ำ",
        "body": f"จงทอนเศษส่วนพหุนาม {m(frac('18x³y²', '12x²y⁴'))} ให้อยู่ในรูปเศษส่วนอย่างต่ำ (เมื่อ {m('x ≠ 0')} และ {m('y ≠ 0')})",
        "short_ans": m(frac("3x", "2y²")),
        "sol_html": (
            f"<p>แยกทอนค่าคงตัวและตัวแปรแต่ละตัว:<br>"
            f"• 18 ÷ 12 = 3/2, &nbsp; x³ ÷ x² = x, &nbsp; y² ÷ y⁴ = 1/y²<br>"
            f"นำมารวมกันได้ <b>{m(frac('3x', '2y²'))}</b></p>"
        ),
    },
    {
        "num": 2,
        "tag": "พื้นฐาน · ดึงตัวร่วมและผลต่างกำลังสอง",
        "body": f"จงทำเศษส่วนพหุนาม {m(frac('3x + 12', 'x² − 16'))} ให้อยู่ในรูปเศษส่วนอย่างต่ำ (เมื่อ {m('x ≠ 4, −4')})",
        "short_ans": m(frac("3", "x − 4")),
        "sol_html": (
            f"<p>ดึงตัวร่วม 3 ที่ตัวเศษ และใช้ผลต่างกำลังสอง x² − 4² ที่ตัวส่วน:<br>"
            f"{m(frac('3(x + 4)', '(x − 4)(x + 4)') + ' = ' + frac('3', 'x − 4'))}</p>"
        ),
    },
    {
        "num": 3,
        "tag": "มาตรฐาน · แยกตัวประกอบพหุนามดีกรีสอง",
        "body": f"จงทำเศษส่วนพหุนาม {m(frac('x² − 5x + 6', 'x² − 9'))} ให้อยู่ในรูปเศษส่วนอย่างต่ำ (เมื่อ {m('x ≠ 3, −3')})",
        "short_ans": m(frac("x − 2", "x + 3")),
        "sol_html": (
            f"<p>แยกตัวประกอบตัวเศษได้ (x − 2)(x − 3) และตัวส่วนได้ (x − 3)(x + 3)<br>"
            f"ตัดทอนตัวประกอบร่วม (x − 3) ออก จะได้ <b>{m(frac('x − 2', 'x + 3'))}</b></p>"
        ),
    },
    {
        "num": 4,
        "tag": "มาตรฐาน · การคูณเศษส่วนพหุนาม",
        "body": f"จงหาผลคูณของ {m(frac('x² − 4', 'x + 5') + ' × ' + frac('x² + 5x', 'x − 2'))} ในรูปผลสำเร็จ (เมื่อ {m('x ≠ 2, −5')})",
        "short_ans": m("x² + 2x"),
        "sol_html": (
            f"<p>แยกตัวประกอบทุกพหุนามก่อนตัดทอน:<br>"
            f"{m('= ' + frac('(x − 2)(x + 2)', 'x + 5') + ' × ' + frac('x(x + 5)', 'x − 2'))}<br>"
            f"ตัดทอน (x − 2) และ (x + 5) ออก เหลือ x(x + 2) = <b>{m('x² + 2x')}</b></p>"
        ),
    },
    {
        "num": 5,
        "tag": "มาตรฐาน · การหารเศษส่วนพหุนาม",
        "body": f"จงหาผลหารของ {m(frac('4x − 8', 'x + 3') + ' ÷ ' + frac('x² − 4', 'x² + 3x'))} ในรูปเศษส่วนอย่างต่ำ (เมื่อ {m('x ≠ 0, 2, −2, −3')})",
        "short_ans": m(frac("4x", "x + 2")),
        "sol_html": (
            f"<p>เปลี่ยนหารเป็นคูณแล้วกลับเศษเป็นส่วนของตัวหาร พร้อมแยกตัวประกอบ:<br>"
            f"{m('= ' + frac('4(x − 2)', 'x + 3') + ' × ' + frac('x(x + 3)', '(x − 2)(x + 2)'))}<br>"
            f"ตัดทอน (x − 2) และ (x + 3) ออก จะได้ <b>{m(frac('4x', 'x + 2'))}</b></p>"
        ),
    },
    {
        "num": 6,
        "tag": "มาตรฐาน · การบวกเมื่อตัวส่วนเท่ากัน",
        "body": f"จงหาผลบวกของ {m(frac('3x + 1', 'x − 4') + ' + ' + frac('x − 17', 'x − 4'))} ในรูปผลสำเร็จ (เมื่อ {m('x ≠ 4')})",
        "short_ans": m("4"),
        "sol_html": (
            f"<p>ตัวส่วนเท่ากันอยู่แล้ว นำตัวเศษมาบวกกันได้เลย:<br>"
            f"{m('= ' + frac('(3x + 1) + (x − 17)', 'x − 4') + ' = ' + frac('4x − 16', 'x − 4') + ' = ' + frac('4(x − 4)', 'x − 4') + ' = 4')}</p>"
        ),
    },
    {
        "num": 7,
        "tag": "มาตรฐาน · การลบเมื่อตัวส่วนไม่เท่ากัน",
        "body": f"จงหาผลลัพธ์ของ {m(frac('5', 'x + 2') + ' − ' + frac('3', 'x − 1'))} ในรูปเศษส่วนอย่างต่ำ (เมื่อ {m('x ≠ −2, 1')})",
        "short_ans": m(frac("2x − 11", "(x + 2)(x − 1)")),
        "sol_html": (
            f"<p>ค.ร.น. ของตัวส่วนคือ (x + 2)(x − 1) ปรับเศษและส่วนให้เท่ากัน:<br>"
            f"{m('= ' + frac('5(x − 1) − 3(x + 2)', '(x + 2)(x − 1)') + ' = ' + frac('5x − 5 − 3x − 6', '(x + 2)(x − 1)') + ' = ' + frac('2x − 11', '(x + 2)(x − 1)'))}</p>"
        ),
    },
    {
        "num": 8,
        "tag": "มาตรฐาน · หา ค.ร.น. ของตัวส่วนแล้วทอน",
        "body": f"จงหาผลลัพธ์ของ {m(frac('2', 'x − 3') + ' − ' + frac('12', 'x² − 9'))} ในรูปเศษส่วนอย่างต่ำ (เมื่อ {m('x ≠ 3, −3')})",
        "short_ans": m(frac("2", "x + 3")),
        "sol_html": (
            f"<p>แยกตัวประกอบ x² − 9 = (x − 3)(x + 3) ดังนั้น ค.ร.น. คือ (x − 3)(x + 3)<br>"
            f"{m('= ' + frac('2(x + 3) − 12', '(x − 3)(x + 3)') + ' = ' + frac('2x − 6', '(x − 3)(x + 3)') + ' = ' + frac('2(x − 3)', '(x − 3)(x + 3)') + ' = ' + frac('2', 'x + 3'))}</p>"
        ),
    },
    {
        "num": 9,
        "tag": "มาตรฐาน · สมการเศษส่วนพหุนาม",
        "body": f"จงแก้สมการ {m(frac('5', 'x + 1') + ' = ' + frac('3', 'x − 3'))}",
        "short_ans": m("x = 9"),
        "sol_html": (
            f"<p>เงื่อนไขตัวส่วนห้ามเป็นศูนย์: x ≠ −1 และ x ≠ 3<br>"
            f"คูณไขว้จะได้ 5(x − 3) = 3(x + 1) → 5x − 15 = 3x + 3 → 2x = 18 → <b>x = 9</b><br>"
            f"ตรวจคำตอบ: ตัวส่วนไม่เป็นศูนย์ และ 5/10 = 3/6 = 1/2 เป็นจริง</p>"
        ),
    },
    {
        "num": 10,
        "tag": "สอบเข้า ม.4 · สมการและเงื่อนไขตัวส่วน",
        "body": f"จงแก้สมการ {m(frac('x', 'x − 2') + ' + 1 = ' + frac('2', 'x − 2'))} พร้อมตรวจสอบเงื่อนไขตัวส่วน",
        "short_ans": "ไม่มีคำตอบ",
        "sol_html": (
            f"<p>เงื่อนไขตัวส่วนห้ามเป็นศูนย์: x − 2 ≠ 0 นั่นคือ <b>x ≠ 2</b><br>"
            f"นำ (x − 2) คูณตลอดทั้งสองข้าง: x + (x − 2) = 2 → 2x − 2 = 2 → x = 2<br>"
            f"<b>ตรวจคำตอบ:</b> ค่า x = 2 ทำให้ตัวส่วนเป็น 0 (หาค่าไม่ได้) ดังนั้นสมการนี้ <b>ไม่มีคำตอบ</b></p>"
        ),
    },
]

SPEC = {
    "chapter_no": "03",
    "kicker": "คณิตศาสตร์ ม.ต้น · บทที่ 03",
    "title_main": "เอกนาม พหุนาม",
    "title_accent": "และเศษส่วนพหุนาม",
    "subtitle": "สรุปเนื้อหาเอกนาม พหุนาม การบวก ลบ คูณ หารพหุนาม และเศษส่วนพหุนาม ระดับ ม.1–ม.3 พร้อมตัวอย่างทีละขั้นและแบบฝึกหัด 20 ข้อ",
    "parts": [
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "เอกนามและพหุนาม",
            "toc_desc": "ดีกรี เอกนามคล้าย การบวก ลบ คูณ และหารพหุนาม",
            "theory_pages": [
                {
                    "title": "เอกนาม ดีกรี เอกนามคล้าย และการบวก–ลบพหุนาม",
                    "toc_title": "เอกนาม ดีกรี เอกนามคล้าย และการบวก–ลบพหุนาม",
                    "toc_desc": "องค์ประกอบของเอกนาม การจัดรูปผลสำเร็จ และจุดควรระวังเครื่องหมายลบ",
                    "html": P1_THEORY_1,
                },
                {
                    "title": "การคูณและหารพหุนาม",
                    "toc_title": "การคูณและหารพหุนาม",
                    "toc_desc": "สมบัติการแจกแจง การหารพหุนามด้วยเอกนาม และการตั้งหารยาวพหุนาม",
                    "html": P1_THEORY_2,
                },
            ],
            "questions": P1_QUESTIONS,
            "ex_per_page": 3,
        },
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "เศษส่วนพหุนาม",
            "toc_desc": "การทอนเป็นเศษส่วนอย่างต่ำ บวก ลบ คูณ หาร และสมการเศษส่วนพหุนาม",
            "theory_pages": [
                {
                    "title": "เศษส่วนพหุนาม การทอนอย่างต่ำ และการคูณ–หาร",
                    "toc_title": "เศษส่วนพหุนาม การทอนอย่างต่ำ และการคูณ–หาร",
                    "toc_desc": "แยกตัวประกอบก่อนตัดทอน เงื่อนไขตัวส่วนไม่เป็น 0 และการคูณ–หาร",
                    "html": P2_THEORY_1,
                },
                {
                    "title": "การบวก–ลบเศษส่วนพหุนาม และสมการเศษส่วนพหุนาม",
                    "toc_title": "การบวก–ลบเศษส่วนพหุนาม และสมการเศษส่วนพหุนาม",
                    "toc_desc": "ขั้นตอนทำส่วนให้เท่ากัน การแก้สมการ และการตรวจคำตอบ",
                    "html": P2_THEORY_2,
                },
            ],
            "questions": P2_QUESTIONS,
            "ex_per_page": 3,
        },
    ],
}

if __name__ == "__main__":
    verify_all_math()
    out_pdf = "/Users/pongsakron/Documents/WannBreeze/handouts/ม.ต้น/WannBreeze_มต้น_บทที่03_เอกนามพหุนามและเศษส่วนพหุนาม.pdf"
    result = build_handout_pdf(SPEC, out_pdf)
    print("BUILD RESULT:", result)
