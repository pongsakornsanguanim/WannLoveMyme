#!/usr/bin/env python3
"""
WannBreeze Math Handout ม.ต้น บทที่ 07 : อสมการเชิงเส้นตัวแปรเดียว (Linear Inequalities)
----------------------------------------------------------------------------------------
- ระดับชั้น: คณิตศาสตร์ ม.ต้น (ม.3 สสวท.)
- 2 ส่วน (4 หน้าเนื้อหา + แบบฝึกหัด 20 ข้อ + เฉลยคำตอบย่อ + เฉลยแบบละเอียด)
- ตรวจคำตอบทุกข้อและตัวอย่างด้วย Python assert (Fraction) 100%
- โทนสี Pastel Pink & Sky-Blue ผ่าน wannbreeze_handout_engine.py
"""
import math
import os
import sys
from fractions import Fraction

TOOLS_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from wannbreeze_handout_engine import build_handout_pdf, frac, m

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/ม.ต้น/WannBreeze_มต้น_บทที่07_อสมการเชิงเส้นตัวแปรเดียว.pdf"


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL WORKED EXAMPLES + ALL 20 QUESTIONS)
# ==============================================================================
def verify_all_math():
    # --- Worked Examples ---
    # Ex 1: 3(2 - x) - 1 <= 2x + 15  -->  x >= -2
    ex1_bound = Fraction(15 - 5, -5)
    assert ex1_bound == -2
    for x in [-2, -1, 0, 5]:
        assert 3 * (2 - x) - 1 <= 2 * x + 15
    assert not (3 * (2 - (-3)) - 1 <= 2 * (-3) + 15)

    # Ex 2: -3 < (2x - 1)/3 <= 5  -->  -4 < x <= 8 (12 integers: -3..8)
    ex2_lo = Fraction(-3 * 3 + 1, 2)
    ex2_hi = Fraction(5 * 3 + 1, 2)
    assert ex2_lo == -4 and ex2_hi == 8
    ex2_ints = [x for x in range(-20, 20) if -3 < Fraction(2 * x - 1, 3) <= 5]
    assert ex2_ints == list(range(-3, 9)) and len(ex2_ints) == 12

    # Ex 3: 38x + 45 <= 500  -->  x <= 455/38  --> max int = 11
    ex3_bound = Fraction(500 - 45, 38)
    assert ex3_bound == Fraction(455, 38)
    assert math.floor(ex3_bound) == 11
    assert 38 * 11 + 45 <= 500 < 38 * 12 + 45

    # Ex 4: (76 + 82 + 79 + x)/4 >= 80  -->  x >= 83
    ex4_min = 80 * 4 - (76 + 82 + 79)
    assert ex4_min == 83
    assert Fraction(76 + 82 + 79 + 83, 4) >= 80
    assert Fraction(76 + 82 + 79 + 82, 4) < 80

    # --- Part 1: Q1 - Q10 ---
    # Q1: 5x - 7 > 18  -->  x > 5
    q1 = Fraction(18 + 7, 5)
    assert q1 == 5
    assert 5 * Fraction(51, 10) - 7 > 18 and not (5 * 5 - 7 > 18)

    # Q2: 9 - 4x <= 29  -->  x >= -5
    q2 = Fraction(29 - 9, -4)
    assert q2 == -5
    assert 9 - 4 * (-5) <= 29 and not (9 - 4 * (-6) <= 29)

    # Q3: 7x + 4 < 3x - 12  -->  x < -4
    q3 = Fraction(-12 - 4, 7 - 3)
    assert q3 == -4
    assert 7 * (-5) + 4 < 3 * (-5) - 12 and not (7 * (-4) + 4 < 3 * (-4) - 12)

    # Q4: 2(3x - 5) >= 8x - 4  -->  6x - 10 >= 8x - 4  -->  -2x >= 6  -->  x <= -3
    q4 = Fraction(-4 + 10, 6 - 8)
    assert q4 == -3
    assert 2 * (3 * (-3) - 5) >= 8 * (-3) - 4
    assert not (2 * (3 * (-2) - 5) >= 8 * (-2) - 4)

    # Q5: (x + 2)/3 - (x - 1)/4 < 2  -->  4(x+2) - 3(x-1) < 24  -->  x < 13
    q5 = Fraction(24 - 8 - 3, 4 - 3)
    assert q5 == 13
    assert Fraction(12 + 2, 3) - Fraction(12 - 1, 4) < 2
    assert not (Fraction(13 + 2, 3) - Fraction(13 - 1, 4) < 2)

    # Q6: (2x - 1)/2 - (3x + 2)/5 >= 1  -->  10x - 5 - 6x - 4 >= 10  -->  4x >= 19  -->  x >= 19/4
    q6 = Fraction(10 + 5 + 4, 10 - 6)
    assert q6 == Fraction(19, 4)
    assert Fraction(2 * q6 - 1, 2) - Fraction(3 * q6 + 2, 5) == 1
    assert Fraction(2 * 5 - 1, 2) - Fraction(3 * 5 + 2, 5) >= 1
    assert not (Fraction(2 * 4 - 1, 2) - Fraction(3 * 4 + 2, 5) >= 1)

    # Q7: 0.4(x - 5) + 1.2 > 0.7x - 3.5  -->  4x - 8 > 7x - 35  -->  -3x > -27  -->  x < 9
    q7 = Fraction(-35 + 8, 4 - 7)
    assert q7 == 9
    assert Fraction(4, 10) * (8 - 5) + Fraction(12, 10) > Fraction(7, 10) * 8 - Fraction(35, 10)
    assert not (Fraction(4, 10) * (9 - 5) + Fraction(12, 10) > Fraction(7, 10) * 9 - Fraction(35, 10))

    # Q8: -5 <= 2x + 3 < 11  -->  -4 <= x < 4  (8 integers)
    q8_lo = Fraction(-5 - 3, 2)
    q8_hi = Fraction(11 - 3, 2)
    assert q8_lo == -4 and q8_hi == 4
    q8_ints = [x for x in range(-20, 20) if -5 <= 2 * x + 3 < 11]
    assert q8_ints == [-4, -3, -2, -1, 0, 1, 2, 3] and len(q8_ints) == 8

    # Q9: -10 < 5 - 3x <= 14  -->  -3 <= x < 5  (sum of integers = 4)
    q9_lo = Fraction(14 - 5, -3)
    q9_hi = Fraction(-10 - 5, -3)
    assert q9_lo == -3 and q9_hi == 5
    q9_ints = [x for x in range(-20, 20) if -10 < 5 - 3 * x <= 14]
    assert q9_ints == [-3, -2, -1, 0, 1, 2, 3, 4] and sum(q9_ints) == 4

    # Q10: 2(ax - 3) <= 4x + 6 has solution x >= -6  -->  (2a - 4)x <= 12  -->  12/(2a-4) = -6  -->  a = 1
    # Check 2a - 4 < 0
    a10 = Fraction(12 // (-6) + 4, 2)
    assert a10 == 1 and (2 * a10 - 4) < 0
    assert 2 * (a10 * (-6) - 3) == 4 * (-6) + 6
    assert 2 * (a10 * (-5) - 3) <= 4 * (-5) + 6
    assert not (2 * (a10 * (-7) - 3) <= 4 * (-7) + 6)

    # --- Part 2: Q11 - Q20 ---
    # Q11: 3x + 7 < 40  -->  x < 11  -->  max int = 10
    q11_bound = Fraction(40 - 7, 3)
    assert q11_bound == 11
    q11_ans = max(x for x in range(-50, 50) if 3 * x + 7 < 40)
    assert q11_ans == 10

    # Q12: 145 + 28x <= 600  -->  x <= 455/28 = 16.25  -->  max int = 16
    q12_bound = Fraction(600 - 145, 28)
    assert q12_bound == Fraction(65, 4)
    q12_ans = math.floor(q12_bound)
    assert q12_ans == 16 and 145 + 28 * 16 <= 600 < 145 + 28 * 17

    # Q13: x + (x+1) + (x+2) >= 84  -->  3x + 3 >= 84  -->  x >= 27
    q13_ans = min(x for x in range(0, 100) if x + (x + 1) + (x + 2) >= 84)
    assert q13_ans == 27

    # Q14: (74 + 81 + 69 + 85 + x)/5 > 80  -->  309 + x > 400  -->  x > 91  -->  min int = 92
    q14_sum = 74 + 81 + 69 + 85
    assert q14_sum == 309
    q14_ans = min(x for x in range(0, 101) if Fraction(q14_sum + x, 5) > 80)
    assert q14_ans == 92

    # Q15: width = x, length = 2x + 3; 2(x + 2x + 3) <= 54  -->  6x + 6 <= 54  -->  x <= 8
    q15_ans = max(x for x in range(1, 50) if 2 * (x + (2 * x + 3)) <= 54)
    assert q15_ans == 8

    # Q16: Plan B < Plan A: 450 + 75x < 120x  -->  450 < 45x  -->  x > 10  -->  min int = 11
    q16_ans = min(x for x in range(1, 50) if 450 + 75 * x < 120 * x)
    assert q16_ans == 11 and (450 + 75 * 10 == 120 * 10)

    # Q17: 40x - (320 + 24x) >= 500  -->  16x >= 820  -->  x >= 51.25  -->  min int = 52
    q17_bound = Fraction(500 + 320, 40 - 24)
    assert q17_bound == Fraction(205, 4)
    q17_ans = math.ceil(q17_bound)
    assert q17_ans == 52 and (16 * 51 - 320 < 500 <= 16 * 52 - 320)

    # Q18: 10x + 5(30 - x) < 215  -->  5x + 150 < 215  -->  x < 13  -->  max int = 12
    q18_ans = max(x for x in range(0, 31) if 10 * x + 5 * (30 - x) < 215)
    assert q18_ans == 12

    # Q19: son = x, father = x + 26; in 4 years: 60 < (x+4) + (x+30) < 72  -->  13 < x < 19  (5 values)
    q19_vals = [x for x in range(1, 100) if 60 < (x + 4) + (x + 26 + 4) < 72]
    assert q19_vals == [14, 15, 16, 17, 18] and len(q19_vals) == 5

    # Q20: 40 questions, 4 skipped -> 36 answered; 3x - 1(36 - x) >= 78 -> 4x >= 114 -> x >= 28.5 -> 29
    q20_bound = Fraction(78 + 36, 4)
    assert q20_bound == Fraction(57, 2)
    q20_ans = min(x for x in range(0, 37) if 3 * x - (36 - x) >= 78)
    assert q20_ans == 29


# ==============================================================================
# 2. INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE, ZERO OVERLAPPING LABELS)
# ==============================================================================
SVG_INEQUALITY_LINES = """
<svg viewBox="0 0 640 206" width="100%" height="196" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <defs>
    <marker id="arrBlueR" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto">
      <path d="M0,1 L7,4 L0,7 Z" fill="#3B9EE3"/>
    </marker>
    <marker id="arrPinkL" markerWidth="8" markerHeight="8" refX="2" refY="4" orient="auto">
      <path d="M8,1 L1,4 L8,7 Z" fill="#E05A9A"/>
    </marker>
    <marker id="arrGrayR" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto">
      <path d="M0,1 L6,3.5 L0,6 Z" fill="#94A3B8"/>
    </marker>
    <marker id="arrGrayL" markerWidth="7" markerHeight="7" refX="2" refY="3.5" orient="auto">
      <path d="M7,1 L1,3.5 L7,6 Z" fill="#94A3B8"/>
    </marker>
  </defs>

  <!-- Outer card -->
  <rect x="2" y="2" width="636" height="202" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- ================= ROW 1: x > 2 (Open circle, right) ================= -->
  <rect x="16" y="18" width="142" height="30" rx="8" fill="#EFF8FF" stroke="#38BDF8" stroke-width="1.2"/>
  <text x="87" y="37" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1D6FA5">x &gt; 2  (จุดโปร่ง)</text>

  <!-- Base axis y=36, ticks -3..4 at x = 215 + (k+3)*52 -->
  <!-- -3:215, -2:267, -1:319, 0:371, 1:423, 2:475, 3:527, 4:579 -->
  <line x1="184" y1="36" x2="612" y2="36" stroke="#94A3B8" stroke-width="1.6" marker-start="url(#arrGrayL)" marker-end="url(#arrGrayR)"/>
  <g stroke="#94A3B8" stroke-width="1.3">
    <line x1="215" y1="31" x2="215" y2="41"/><line x1="267" y1="31" x2="267" y2="41"/>
    <line x1="319" y1="31" x2="319" y2="41"/><line x1="371" y1="31" x2="371" y2="41"/>
    <line x1="423" y1="31" x2="423" y2="41"/><line x1="475" y1="31" x2="475" y2="41"/>
    <line x1="527" y1="31" x2="527" y2="41"/><line x1="579" y1="31" x2="579" y2="41"/>
  </g>
  <!-- Highlight ray x > 2 -->
  <line x1="481" y1="36" x2="610" y2="36" stroke="#3B9EE3" stroke-width="4" marker-end="url(#arrBlueR)"/>
  <circle cx="475" cy="36" r="5.5" fill="#FFFFFF" stroke="#3B9EE3" stroke-width="2.6"/>
  <g font-size="11" font-weight="600" text-anchor="middle" fill="#475569">
    <text x="215" y="55">-3</text><text x="267" y="55">-2</text><text x="319" y="55">-1</text>
    <text x="371" y="55">0</text><text x="423" y="55">1</text>
    <text x="475" y="55" fill="#1D6FA5" font-weight="800">2</text>
    <text x="527" y="55">3</text><text x="579" y="55">4</text>
  </g>

  <!-- Subtle divider -->
  <line x1="18" y1="69" x2="622" y2="69" stroke="#E2E8F0" stroke-width="1" stroke-dasharray="4,4"/>

  <!-- ================= ROW 2: x <= -1 (Closed circle, left) ================= -->
  <rect x="16" y="84" width="142" height="30" rx="8" fill="#FFF0F6" stroke="#F472B6" stroke-width="1.2"/>
  <text x="87" y="103" text-anchor="middle" font-size="12.5" font-weight="800" fill="#BE3B78">x ≤ -1  (จุดทึบ)</text>

  <line x1="184" y1="102" x2="612" y2="102" stroke="#94A3B8" stroke-width="1.6" marker-start="url(#arrGrayL)" marker-end="url(#arrGrayR)"/>
  <g stroke="#94A3B8" stroke-width="1.3">
    <line x1="215" y1="97" x2="215" y2="107"/><line x1="267" y1="97" x2="267" y2="107"/>
    <line x1="319" y1="97" x2="319" y2="107"/><line x1="371" y1="97" x2="371" y2="107"/>
    <line x1="423" y1="97" x2="423" y2="107"/><line x1="475" y1="97" x2="475" y2="107"/>
    <line x1="527" y1="97" x2="527" y2="107"/><line x1="579" y1="97" x2="579" y2="107"/>
  </g>
  <!-- Highlight ray x <= -1 -->
  <line x1="186" y1="102" x2="319" y2="102" stroke="#E05A9A" stroke-width="4" marker-start="url(#arrPinkL)"/>
  <circle cx="319" cy="102" r="5.5" fill="#E05A9A" stroke="#BE3B78" stroke-width="1.8"/>
  <g font-size="11" font-weight="600" text-anchor="middle" fill="#475569">
    <text x="215" y="121">-3</text><text x="267" y="121">-2</text>
    <text x="319" y="121" fill="#BE3B78" font-weight="800">-1</text>
    <text x="371" y="121">0</text><text x="423" y="121">1</text><text x="475" y="121">2</text>
    <text x="527" y="121">3</text><text x="579" y="121">4</text>
  </g>

  <!-- Subtle divider -->
  <line x1="18" y1="135" x2="622" y2="135" stroke="#E2E8F0" stroke-width="1" stroke-dasharray="4,4"/>

  <!-- ================= ROW 3: -2 < x <= 3 (Compound interval) ================= -->
  <rect x="16" y="150" width="142" height="30" rx="8" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.2"/>
  <text x="87" y="169" text-anchor="middle" font-size="12" font-weight="800" fill="#254B73">-2 &lt; x ≤ 3  (ช่วง)</text>

  <line x1="184" y1="168" x2="612" y2="168" stroke="#94A3B8" stroke-width="1.6" marker-start="url(#arrGrayL)" marker-end="url(#arrGrayR)"/>
  <g stroke="#94A3B8" stroke-width="1.3">
    <line x1="215" y1="163" x2="215" y2="173"/><line x1="267" y1="163" x2="267" y2="173"/>
    <line x1="319" y1="163" x2="319" y2="173"/><line x1="371" y1="163" x2="371" y2="173"/>
    <line x1="423" y1="163" x2="423" y2="173"/><line x1="475" y1="163" x2="475" y2="173"/>
    <line x1="527" y1="163" x2="527" y2="173"/><line x1="579" y1="163" x2="579" y2="173"/>
  </g>
  <!-- Highlight segment -2 < x <= 3 -->
  <line x1="273" y1="168" x2="527" y2="168" stroke="#3B9EE3" stroke-width="4.2"/>
  <circle cx="267" cy="168" r="5.5" fill="#FFFFFF" stroke="#E05A9A" stroke-width="2.6"/>
  <circle cx="527" cy="168" r="5.5" fill="#3B9EE3" stroke="#1D6FA5" stroke-width="1.8"/>
  <g font-size="11" font-weight="600" text-anchor="middle" fill="#475569">
    <text x="215" y="187">-3</text>
    <text x="267" y="187" fill="#BE3B78" font-weight="800">-2</text>
    <text x="319" y="187">-1</text><text x="371" y="187">0</text><text x="423" y="187">1</text>
    <text x="475" y="187">2</text>
    <text x="527" y="187" fill="#1D6FA5" font-weight="800">3</text>
    <text x="579" y="187">4</text>
  </g>
</svg>
"""

SVG_INTEGER_ROUNDING = """
<svg viewBox="0 0 640 124" width="100%" height="118" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <defs>
    <marker id="arrPinkL2" markerWidth="7" markerHeight="7" refX="2" refY="3.5" orient="auto">
      <path d="M7,1 L1,3.5 L7,6 Z" fill="#E05A9A"/>
    </marker>
    <marker id="arrBlueR2" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto">
      <path d="M0,1 L6,3.5 L0,6 Z" fill="#3B9EE3"/>
    </marker>
  </defs>

  <!-- Left card: x <= 11.97 -> max int 11 -->
  <rect x="2" y="2" width="310" height="120" rx="12" fill="#FFF8FB" stroke="#F472B6" stroke-width="1.3"/>
  <text x="157" y="22" text-anchor="middle" font-size="12" font-weight="800" fill="#BE3B78">หาจำนวนเต็ม "มากที่สุด" (เช่น x ≤ 11.97)</text>
  <line x1="26" y1="62" x2="288" y2="62" stroke="#CBD5E1" stroke-width="1.8"/>
  <line x1="30" y1="62" x2="218" y2="62" stroke="#E05A9A" stroke-width="4" marker-start="url(#arrPinkL2)"/>
  <!-- ticks: 10(74), 11(152), 12(230) -->
  <line x1="74" y1="56" x2="74" y2="68" stroke="#64748B" stroke-width="1.5"/>
  <line x1="152" y1="56" x2="152" y2="68" stroke="#BE3B78" stroke-width="2.2"/>
  <line x1="230" y1="56" x2="230" y2="68" stroke="#94A3B8" stroke-width="1.5"/>
  <!-- 11.97 dot -->
  <circle cx="218" cy="62" r="4.5" fill="#E05A9A"/>
  <text x="218" y="48" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">11.97</text>
  <!-- Highlight circle around 11 -->
  <circle cx="152" cy="83" r="11" fill="#FCE7F3" stroke="#E05A9A" stroke-width="1.5"/>
  <text x="74" y="87" text-anchor="middle" font-size="11.5" font-weight="600" fill="#475569">10</text>
  <text x="152" y="87" text-anchor="middle" font-size="12" font-weight="800" fill="#BE3B78">11</text>
  <text x="230" y="87" text-anchor="middle" font-size="11.5" font-weight="600" fill="#94A3B8">12</text>
  <text x="157" y="112" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">ต้องปัดลงเป็น 11 (ห้ามปัดเป็น 12 เพราะเกิน)</text>

  <!-- Right card: x >= 7.25 -> min int 8 -->
  <rect x="328" y="2" width="310" height="120" rx="12" fill="#F4FAFF" stroke="#38BDF8" stroke-width="1.3"/>
  <text x="483" y="22" text-anchor="middle" font-size="12" font-weight="800" fill="#1D6FA5">หาจำนวนเต็ม "น้อยที่สุด" (เช่น x ≥ 7.25)</text>
  <line x1="352" y1="62" x2="614" y2="62" stroke="#CBD5E1" stroke-width="1.8"/>
  <line x1="422" y1="62" x2="610" y2="62" stroke="#3B9EE3" stroke-width="4" marker-end="url(#arrBlueR2)"/>
  <!-- ticks: 7(402), 8(480), 9(558) -->
  <line x1="402" y1="56" x2="402" y2="68" stroke="#94A3B8" stroke-width="1.5"/>
  <line x1="480" y1="56" x2="480" y2="68" stroke="#1D6FA5" stroke-width="2.2"/>
  <line x1="558" y1="56" x2="558" y2="68" stroke="#64748B" stroke-width="1.5"/>
  <!-- 7.25 dot -->
  <circle cx="422" cy="62" r="4.5" fill="#3B9EE3"/>
  <text x="422" y="48" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1D6FA5">7.25</text>
  <!-- Highlight circle around 8 -->
  <circle cx="480" cy="83" r="11" fill="#E0F2FE" stroke="#3B9EE3" stroke-width="1.5"/>
  <text x="402" y="87" text-anchor="middle" font-size="11.5" font-weight="600" fill="#94A3B8">7</text>
  <text x="480" y="87" text-anchor="middle" font-size="12" font-weight="800" fill="#1D6FA5">8</text>
  <text x="558" y="87" text-anchor="middle" font-size="11.5" font-weight="600" fill="#475569">9</text>
  <text x="483" y="112" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">ต้องปัดขึ้นเป็น 8 (ห้ามใช้ 7 เพราะยังไม่ถึง)</text>
</svg>
"""


# ==============================================================================
# 3. CHAPTER SPECIFICATION
# ==============================================================================
SPEC = {
    "chapter_no": "07",
    "kicker": "คณิตศาสตร์ ม.ต้น · บทที่ 07",
    "title_main": "อสมการเชิงเส้นตัวแปรเดียว",
    "title_accent": "(Linear Inequalities)",
    "subtitle": "เข้าใจสัญลักษณ์อสมการ กราฟเส้นจำนวน กฎการคูณหรือหารด้วยจำนวนลบ อสมการช่วง และการแก้โจทย์ปัญหาอสมการระดับ ม.3 พร้อมแบบฝึกหัด 20 ข้อและเฉลยละเอียด",
    "parts": [
        # ======================================================================
        # PART 1
        # ======================================================================
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "สัญลักษณ์อสมการ กราฟเส้นจำนวน และการแก้อสมการเชิงเส้น",
            "toc_desc": "เครื่องหมายอสมการ จุดโปร่ง–จุดทึบ สมบัติการไม่เท่ากัน กฎหารลบ และอสมการช่วง",
            "theory_pages": [
                {
                    "title": "สัญลักษณ์อสมการ และกราฟคำตอบบนเส้นจำนวน",
                    "toc_title": "1.1 สัญลักษณ์อสมการ และกราฟคำตอบบนเส้นจำนวน",
                    "toc_desc": "เครื่องหมาย 5 แบบ จุดโปร่ง–จุดทึบ และวิธีเขียนกราฟอสมการช่วง",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
                      <h2 class="ch-title">สัญลักษณ์อสมการ และกราฟคำตอบบนเส้นจำนวน</h2>
                      <p class="ch-lead">ปูพื้นฐานการอ่านเครื่องหมายแสดงความไม่เท่ากัน และการแทนเซตคำตอบด้วยจุดโปร่ง จุดทึบ และช่วงบนเส้นจำนวน</p>
                    </div>

                    <div class="sub-h3">1. อสมการเชิงเส้นตัวแปรเดียว และสัญลักษณ์แสดงความไม่เท่ากัน</div>
                    <p class="prose">
                      <b>อสมการเชิงเส้นตัวแปรเดียว</b> คือ ประโยคสัญลักษณ์ที่แสดงความสัมพันธ์ของการไม่เท่ากัน โดยมีตัวแปรเพียงตัวเดียวและเลขชี้กำลังของตัวแปรเป็น {m("1")}
                      เช่น {m("2x - 5 > 7")} หรือ {m("3 - x ≤ 10")} โดยใช้เครื่องหมายต่อไปนี้
                    </p>
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th style="width:14%;">สัญลักษณ์</th>
                          <th style="width:22%;">คำอ่าน</th>
                          <th style="width:36%;">ความหมายและตัวอย่าง</th>
                          <th style="width:28%;">จุดบนเส้นจำนวน</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>{m("<")}</b></td>
                          <td>น้อยกว่า</td>
                          <td style="text-align:left;">{m("x < 4")} (ไม่รวม {m("4")}, ไปทางซ้าย)</td>
                          <td><b>จุดโปร่ง (○)</b> ลากไปซ้าย</td>
                        </tr>
                        <tr>
                          <td><b>{m(">")}</b></td>
                          <td>มากกว่า</td>
                          <td style="text-align:left;">{m("x > 2")} (ไม่รวม {m("2")}, ไปทางขวา)</td>
                          <td><b>จุดโปร่ง (○)</b> ลากไปขวา</td>
                        </tr>
                        <tr>
                          <td><b>{m("≤")}</b></td>
                          <td>น้อยกว่าหรือเท่ากับ</td>
                          <td style="text-align:left;">{m("x ≤ -1")} (รวม {m("-1")}, ไปทางซ้าย)</td>
                          <td><b>จุดทึบ (●)</b> ลากไปซ้าย</td>
                        </tr>
                        <tr>
                          <td><b>{m("≥")}</b></td>
                          <td>มากกว่าหรือเท่ากับ</td>
                          <td style="text-align:left;">{m("x ≥ 0")} (รวม {m("0")}, ไปทางขวา)</td>
                          <td><b>จุดทึบ (●)</b> ลากไปขวา</td>
                        </tr>
                        <tr>
                          <td><b>{m("≠")}</b></td>
                          <td>ไม่เท่ากับ</td>
                          <td style="text-align:left;">{m("x ≠ 3")} (เอาทุกจำนวนยกเว้น {m("3")})</td>
                          <td><b>จุดโปร่ง (○)</b> ลากทั้งซ้ายและขวา</td>
                        </tr>
                      </tbody>
                    </table>

                    <div class="sub-h3">2. การเขียนกราฟคำตอบบนเส้นจำนวน (จุดโปร่ง จุดทึบ และช่วง)</div>
                    {SVG_INEQUALITY_LINES}

                    <div class="warn-strip">
                      <b>ข้อควรระวังเมื่อวาดเส้นจำนวน:</b> (1) <b>มีขีดเท่ากับ ({m("≤, ≥")}) ใช้จุดทึบ ●</b> ส่วน <b>ไม่มีขีดเท่ากับ ({m("<, >")}) ใช้จุดโปร่ง ○</b> &nbsp;|&nbsp;
                      (2) หากตัวแปรอยู่ฝั่งขวา เช่น {m("5 > x")} ให้พลิกอ่านจากตัวแปรเป็น {m("x < 5")} ก่อน แล้วค่อยลากลูกศรไปทางซ้าย จะช่วยลดโอกาสวาดผิดทิศได้มาก
                    </div>
                    """,
                },
                {
                    "title": "สมบัติการไม่เท่ากัน การแก้อสมการ และอสมการช่วง",
                    "toc_title": "1.2 สมบัติการไม่เท่ากัน กฎการคูณหารด้วยลบ และอสมการช่วง",
                    "toc_desc": "หลักย้ายข้าง กฎกลับเครื่องหมาย อสมการเศษส่วน และอสมการช่วง a < x ≤ b",
                    "html": f"""
                    <div class="sub-h3">3. สมบัติการไม่เท่ากัน และกฎเหล็กเมื่อคูณหรือหารด้วยจำนวนลบ</div>
                    <p class="prose">
                      การแก้อสมการทำคล้ายการแก้สมการทุกขั้นตอน ยกเว้น <b>กฎสำคัญเพียงข้อเดียว</b> คือเมื่อคูณหรือหารทั้งสองข้างด้วย <b>จำนวนลบ</b> ต้องกลับเครื่องหมายอสมการทันที
                    </p>
                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">เครื่องหมายคงเดิม</span>
                        <div class="mr-title">บวก ลบ หรือคูณ–หารด้วยจำนวนบวก</div>
                        <p>
                          • <b>บวกหรือลบ</b> ด้วยจำนวนจริงใดๆ ทั้งสองข้าง เครื่องหมายเหมือนเดิม<br>
                          • <b>คูณหรือหารด้วยจำนวนบวก ({m("c > 0")})</b> เครื่องหมายเหมือนเดิม<br>
                          • เช่น {m("3x ≤ 12")} → หารด้วย {m("3")} ได้ {m("x ≤ 4")}
                        </p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">กฎเหล็ก · ต้องกลับเครื่องหมาย</span>
                        <div class="mr-title">คูณหรือหารด้วยจำนวนลบ ({m("c < 0")})</div>
                        <p>
                          • {m("<")} เปลี่ยนเป็น {m(">")} &nbsp;และ&nbsp; {m("≤")} เปลี่ยนเป็น {m("≥")}<br>
                          • ตัวอย่างชัดเจน: {m("2 < 5")} แต่เมื่อคูณ {m("-1")} จะได้ {m("-2 > -5")}<br>
                          • เช่น {m("-4x < 12")} → หารด้วย {m("-4")} ได้ {m("x > -3")}
                        </p>
                      </div>
                    </div>

                    <div class="sub-h3">4. แนวทางแก้อสมการเชิงเส้น อสมการเศษส่วน และอสมการช่วง</div>
                    <div class="formula-box">
                      <div class="fb-row"><b>อสมการมีเศษส่วน:</b> นำ ค.ร.น. ของตัวส่วน (ที่เป็นบวก) คูณทุกพจน์ทั้งสองข้างเพื่อล้างตัวส่วนก่อนจัดรูป</div>
                      <div class="fb-row"><b>อสมการช่วง ({m("a < mx + c ≤ b")}):</b> ทำการบวก ลบ คูณ หรือหารให้เหมือนกัน <b>ทั้ง 3 ส่วนพร้อมกัน</b> เพื่อเหลือ {m("x")} ตรงกลาง</div>
                    </div>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 1 · แก้อสมการที่มีวงเล็บและต้องหารด้วยจำนวนลบ</div>
                      <p class="ex-q">จงหาคำตอบของอสมการ {m("3(2 - x) - 1 ≤ 2x + 15")}</p>
                      <div class="ex-sol">
                        กระจายวงเล็บและรวมพจน์ฝั่งซ้าย: {m("6 - 3x - 1 ≤ 2x + 15")} &nbsp;→&nbsp; {m("5 - 3x ≤ 2x + 15")}<br>
                        ย้ายพจน์ตัวแปรไปฝั่งซ้ายและตัวเลขไปฝั่งขวา: {m("-3x - 2x ≤ 15 - 5")} &nbsp;→&nbsp; {m("-5x ≤ 10")}<br>
                        นำ {m("-5")} หารทั้งสองข้าง <b>(ต้องกลับเครื่องหมาย {m("≤")} เป็น {m("≥")})</b> จะได้ {m("x ≥ -2")}
                        <div class="ans-highlight">ตอบ {m("x ≥ -2")} (จำนวนจริงทุกจำนวนที่มากกว่าหรือเท่ากับ {m("-2")})</div>
                      </div>
                    </div>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 2 · แก้อสมการช่วงที่มีเศษส่วน</div>
                      <p class="ex-q">จงหาคำตอบของอสมการ {m("-3 <")} {frac("2x - 1", "3")} {m("≤ 5")} และหาว่ามีจำนวนเต็มที่เป็นคำตอบกี่จำนวน</p>
                      <div class="ex-sol">
                        1) คูณ {m("3")} ตลอดทั้ง 3 ส่วน (จำนวนบวก เครื่องหมายคงเดิม): {m("-9 < 2x - 1 ≤ 15")}<br>
                        2) บวก {m("1")} ตลอดทั้ง 3 ส่วน: {m("-8 < 2x ≤ 16")} &nbsp;→&nbsp; หาร {m("2")} ตลอด: {m("-4 < x ≤ 8")}<br>
                        3) จำนวนเต็มที่เป็นคำตอบคือ {m("-3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8")} รวม {m("8 - (-3) + 1 = 12")} จำนวน
                        <div class="ans-highlight">ตอบ {m("-4 < x ≤ 8")} และมีจำนวนเต็มที่เป็นคำตอบ {m("12")} จำนวน</div>
                      </div>
                    </div>

                    <div class="warn-strip">
                      <b>จุดที่มักพลาดในห้องสอบ:</b> (1) การย้ายพจน์ไปบวกหรือลบ <b>ไม่ทำให้เครื่องหมายกลับ</b> เครื่องหมายจะกลับเฉพาะตอนคูณหรือหารด้วยจำนวนลบเท่านั้น &nbsp;|&nbsp;
                      (2) เมื่อมีลบหน้าเศษส่วน เช่น {m("-")}{frac("x - 1", "4")} ต้องใส่วงเล็บ {m("-3(x - 1) = -3x + 3")} เสมอ
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 1,
                    "tag": "พื้นฐาน · แก้อสมการเบื้องต้น",
                    "body": f"จงหาคำตอบของอสมการ {m('5x - 7 > 18')}",
                    "short_ans": m("x > 5"),
                    "sol_html": (
                        "<p>บวก 7 ทั้งสองข้าง: 5x > 18 + 7 → 5x > 25<br>"
                        "หารด้วย 5 (จำนวนบวก เครื่องหมายคงเดิม): <b>x > 5</b></p>"
                    ),
                },
                {
                    "num": 2,
                    "tag": "พื้นฐาน · หารด้วยจำนวนลบ",
                    "body": f"จงหาคำตอบของอสมการ {m('9 - 4x ≤ 29')}",
                    "short_ans": m("x ≥ -5"),
                    "sol_html": (
                        "<p>ลบ 9 ทั้งสองข้าง: -4x ≤ 29 - 9 → -4x ≤ 20<br>"
                        "หารด้วย -4 ทั้งสองข้าง (เป็นจำนวนลบ ต้องกลับเครื่องหมาย ≤ เป็น ≥): <b>x ≥ -5</b></p>"
                    ),
                },
                {
                    "num": 3,
                    "tag": "พื้นฐาน · ตัวแปรสองฝั่ง",
                    "body": f"จงหาคำตอบของอสมการ {m('7x + 4 < 3x - 12')}",
                    "short_ans": m("x < -4"),
                    "sol_html": (
                        "<p>ย้ายพจน์ตัวแปรไปฝั่งซ้ายและตัวเลขไปฝั่งขวา: 7x - 3x < -12 - 4 → 4x < -16<br>"
                        "หารด้วย 4 (จำนวนบวก เครื่องหมายคงเดิม): <b>x < -4</b></p>"
                    ),
                },
                {
                    "num": 4,
                    "tag": "มาตรฐาน · แจกแจงวงเล็บ",
                    "body": f"จงหาคำตอบของอสมการ {m('2(3x - 5) ≥ 8x - 4')}",
                    "short_ans": m("x ≤ -3"),
                    "sol_html": (
                        "<p>กระจายวงเล็บฝั่งซ้าย: 6x - 10 ≥ 8x - 4<br>"
                        "ย้ายข้างจัดรูป: 6x - 8x ≥ -4 + 10 → -2x ≥ 6<br>"
                        "หารด้วย -2 ทั้งสองข้าง (กลับเครื่องหมาย ≥ เป็น ≤): <b>x ≤ -3</b></p>"
                    ),
                },
                {
                    "num": 5,
                    "tag": "มาตรฐาน · อสมการเศษส่วน",
                    "body": f"จงหาคำตอบของอสมการ {frac('x + 2', '3')} {m('-')} {frac('x - 1', '4')} {m('< 2')}",
                    "short_ans": m("x < 13"),
                    "sol_html": (
                        "<p>นำ ค.ร.น. ของ 3 และ 4 คือ 12 คูณตลอดทั้งสองข้าง:<br>"
                        "4(x + 2) - 3(x - 1) < 24 → 4x + 8 - 3x + 3 < 24 (ระวัง -3 × (-1) = +3)<br>"
                        "รวมพจน์: x + 11 < 24 → <b>x < 13</b></p>"
                    ),
                },
                {
                    "num": 6,
                    "tag": "มาตรฐาน · อสมการเศษส่วน",
                    "body": f"จงหาคำตอบของอสมการ {frac('2x - 1', '2')} {m('-')} {frac('3x + 2', '5')} {m('≥ 1')}",
                    "short_ans": f"{m('x ≥')} {frac('19', '4')}",
                    "sol_html": (
                        f"<p>นำ ค.ร.น. ของ 2 และ 5 คือ 10 คูณตลอดทั้งสองข้าง:<br>"
                        f"5(2x - 1) - 2(3x + 2) ≥ 10 → 10x - 5 - 6x - 4 ≥ 10<br>"
                        f"รวมพจน์: 4x - 9 ≥ 10 → 4x ≥ 19 → <b>x ≥ {frac('19', '4')}</b> (หรือ 4.75)</p>"
                    ),
                },
                {
                    "num": 7,
                    "tag": "มาตรฐาน · อสมการทศนิยม",
                    "body": f"จงหาคำตอบของอสมการ {m('0.4(x - 5) + 1.2 > 0.7x - 3.5')}",
                    "short_ans": m("x < 9"),
                    "sol_html": (
                        "<p>คูณ 10 ตลอดทั้งสองข้างเพื่อกำจัดทศนิยม: 4(x - 5) + 12 > 7x - 35<br>"
                        "กระจายวงเล็บ: 4x - 20 + 12 > 7x - 35 → 4x - 8 > 7x - 35<br>"
                        "ย้ายข้าง: 4x - 7x > -35 + 8 → -3x > -27 → หารด้วย -3 (กลับเครื่องหมาย): <b>x < 9</b></p>"
                    ),
                },
                {
                    "num": 8,
                    "tag": "ประยุกต์ · อสมการช่วง",
                    "body": f"จงแก้อสมการ {m('-5 ≤ 2x + 3 < 11')} และหาว่ามีจำนวนเต็มที่เป็นคำตอบทั้งหมดกี่จำนวน",
                    "short_ans": m("-4 ≤ x < 4 (8 จำนวน)"),
                    "sol_html": (
                        "<p>1) ลบ 3 ตลอดทั้ง 3 ส่วน: -8 ≤ 2x < 8<br>"
                        "2) หาร 2 ตลอดทั้ง 3 ส่วน: <b>-4 ≤ x < 4</b><br>"
                        "3) จำนวนเต็มที่เป็นคำตอบคือ -4, -3, -2, -1, 0, 1, 2, 3 รวมทั้งหมด <b>8 จำนวน</b></p>"
                    ),
                },
                {
                    "num": 9,
                    "tag": "ประยุกต์ · อสมการช่วงหารลบ",
                    "body": f"จงหาผลบวกของจำนวนเต็มทั้งหมดที่สอดคล้องกับอสมการ {m('-10 < 5 - 3x ≤ 14')}",
                    "short_ans": m("4"),
                    "sol_html": (
                        "<p>1) ลบ 5 ตลอดทั้ง 3 ส่วน: -15 < -3x ≤ 9<br>"
                        "2) หารด้วย -3 ตลอด (กลับเครื่องหมายทั้งสองตัว): 5 > x ≥ -3 เขียนเรียงจากน้อยไปมากได้ -3 ≤ x < 5<br>"
                        "3) จำนวนเต็มที่เป็นคำตอบคือ -3, -2, -1, 0, 1, 2, 3, 4<br>"
                        "ผลบวก = (-3 + 3) + (-2 + 2) + (-1 + 1) + 0 + 4 = <b>4</b></p>"
                    ),
                },
                {
                    "num": 10,
                    "tag": "สอบเข้า ม.4 · หาค่าพารามิเตอร์",
                    "body": f"กำหนดให้อสมการ {m('2(ax - 3) ≤ 4x + 6')} มีเซตคำตอบคือ {m('x ≥ -6')} จงหาค่าของ {m('a')}",
                    "short_ans": m("a = 1"),
                    "sol_html": (
                        "<p>กระจายวงเล็บและจัดรูป: 2ax - 6 ≤ 4x + 6 → (2a - 4)x ≤ 12<br>"
                        "สังเกตว่าคำตอบที่ได้คือ x ≥ -6 ซึ่งเครื่องหมายกลับจาก ≤ เป็น ≥ แสดงว่าสัมประสิทธิ์หน้า x ต้องติดลบ (2a - 4 < 0)<br>"
                        f"เมื่อหารด้วย 2a - 4 จะได้ x ≥ {frac('12', '2a - 4')} เทียบกับ x ≥ -6 จะได้ {frac('12', '2a - 4')} = -6<br>"
                        "แก้สมการ: 2a - 4 = -2 → 2a = 2 → <b>a = 1</b> (ตรวจเงื่อนไข: 2(1) - 4 = -2 < 0 ถูกต้อง)</p>"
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
            "title": "โจทย์ปัญหาอสมการเชิงเส้นตัวแปรเดียว",
            "toc_desc": "ตารางแปลคำสำคัญ งบประมาณ คะแนนสอบ จำนวนเต็มมากสุด–น้อยสุด และการเปรียบเทียบ",
            "theory_pages": [
                {
                    "title": "ตารางแปลคำสำคัญ และขั้นตอนตั้งอสมการจากโจทย์ปัญหา",
                    "toc_title": "2.1 ตารางแปลคำสำคัญ และ 4 ขั้นตอนแก้โจทย์ปัญหาอสมการ",
                    "toc_desc": "แยกแยะคำว่า อย่างน้อย ไม่เกิน มากกว่า น้อยกว่า พร้อมตัวอย่างโจทย์งบประมาณ",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
                      <h2 class="ch-title">ตารางแปลคำสำคัญ และขั้นตอนตั้งอสมการจากโจทย์ปัญหา</h2>
                      <p class="ch-lead">หัวใจของโจทย์ปัญหาอสมการคือการตีความคำภาษาไทยให้ตรงเครื่องหมาย และเลือกคำตอบจำนวนเต็มให้เหมาะกับบริบทจริง</p>
                    </div>

                    <div class="sub-h3">1. ตารางแปลคำสำคัญภาษาไทยเป็นเครื่องหมายอสมการ</div>
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th style="width:16%;">เครื่องหมาย</th>
                          <th style="width:46%;">คำสำคัญที่พบบ่อยในโจทย์</th>
                          <th style="width:38%;">ตัวอย่างการแปลประโยค</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>{m("≥")}</b></td>
                          <td style="text-align:left;"><b>อย่างน้อย</b>, <b>ไม่น้อยกว่า</b>, ตั้งแต่ ... ขึ้นไป, ไม่ต่ำกว่า</td>
                          <td style="text-align:left;">ได้คะแนนอย่างน้อย 80 → {m("x ≥ 80")}</td>
                        </tr>
                        <tr>
                          <td><b>{m("≤")}</b></td>
                          <td style="text-align:left;"><b>ไม่เกิน</b>, <b>อย่างมาก</b>, ไม่มากกว่า, สูงสุดไม่เกิน</td>
                          <td style="text-align:left;">จ่ายเงินไม่เกิน 500 บาท → {m("C ≤ 500")}</td>
                        </tr>
                        <tr>
                          <td><b>{m("<")}</b></td>
                          <td style="text-align:left;"><b>น้อยกว่า</b>, ไม่ถึง, ต่ำกว่า</td>
                          <td style="text-align:left;">เงินรวมไม่ถึง 200 บาท → {m("M < 200")}</td>
                        </tr>
                        <tr>
                          <td><b>{m(">")}</b></td>
                          <td style="text-align:left;"><b>มากกว่า</b>, เกิน, สูงกว่า</td>
                          <td style="text-align:left;">กำไรมากกว่า 1,000 บาท → {m("P > 1,000")}</td>
                        </tr>
                      </tbody>
                    </table>

                    <div class="sub-h3">2. ขั้นตอนการแก้โจทย์ปัญหาอสมการ 4 ขั้น</div>
                    <div class="formula-box">
                      <div class="fb-row"><b>ขั้นที่ 1:</b> กำหนดตัวแปร {m("x")} แทนสิ่งที่โจทย์ถาม &nbsp;→&nbsp; <b>ขั้นที่ 2:</b> แปลเงื่อนไขและคำสำคัญเป็นอสมการ</div>
                      <div class="fb-row"><b>ขั้นที่ 3:</b> แก้อสมการหาช่วงคำตอบของ {m("x")} &nbsp;→&nbsp; <b>ขั้นที่ 4:</b> ตรวจเงื่อนไขจริง (เช่น จำนวนชิ้น/คน/เหรียญ ต้องเป็นจำนวนเต็มไม่ติดลบ)</div>
                    </div>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 3 · โจทย์งบประมาณและจำนวนเต็มมากที่สุด</div>
                      <p class="ex-q">พิมพ์มีเงินอยู่ {m("500")} บาท ต้องการซื้อปากกา {m("1")} ด้ามราคา {m("45")} บาท และนำเงินที่เหลือไปซื้อสมุดราคาเล่มละ {m("38")} บาท พิมพ์จะซื้อสมุดได้มากที่สุดกี่เล่ม</p>
                      <div class="ex-sol">
                        ให้จำนวนสมุดที่ซื้อคือ {m("x")} เล่ม จะเสียเงินทั้งหมด {m("38x + 45")} บาท<br>
                        มีเงินอยู่ {m("500")} บาท แปลว่าเงินที่จ่ายต้อง <b>ไม่เกิน</b> {m("500")} บาท: {m("38x + 45 ≤ 500")}<br>
                        แก้อสมการ: {m("38x ≤ 455")} &nbsp;→&nbsp; {m("x ≤")} {frac("455", "38")} {m("≈ 11.97")}<br>
                        เนื่องจากจำนวนสมุดต้องเป็นจำนวนเต็ม และหากซื้อ {m("12")} เล่มจะต้องจ่าย {m("38(12) + 45 = 501")} บาท (เกินเงินที่มี) จึงซื้อได้มากที่สุด {m("11")} เล่ม
                        <div class="ans-highlight">ตอบ {m("11")} เล่ม</div>
                      </div>
                    </div>
                    """,
                },
                {
                    "title": "การเลือกจำนวนเต็มมากสุด–น้อยสุด และโจทย์ยอดฮิตระดับ ม.3",
                    "toc_title": "2.2 การเลือกจำนวนเต็มมากสุด–น้อยสุด และโจทย์คะแนนสอบ–การเปรียบเทียบ",
                    "toc_desc": "หลักปัดจำนวนเต็มตามทิศทางอสมการ ตัวอย่างคะแนนเฉลี่ย และ 3 แนวโจทย์ยอดฮิต",
                    "html": f"""
                    <div class="sub-h3">3. หลักเลือกจำนวนเต็ม "มากที่สุด" และ "น้อยที่สุด" จากคำตอบทศนิยม</div>
                    <p class="prose">
                      เมื่อแก้อสมการได้ขอบเขตเป็นเศษส่วนหรือทศนิยม <b>ห้ามใช้หลักปัดเลขทศนิยมทั่วไป (0.5 ปัดขึ้น)</b> แต่ต้องดูทิศทางเครื่องหมายอสมการเสมอว่าค่าใดยังอยู่ในช่วงคำตอบ
                    </p>
                    {SVG_INTEGER_ROUNDING}

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 4 · โจทย์คะแนนเฉลี่ยการสอบ</div>
                      <p class="ex-q">นนท์สอบเก็บคะแนนวิชาคณิตศาสตร์ไปแล้ว {m("3")} ครั้ง ได้คะแนน {m("76, 82")} และ {m("79")} คะแนน (เต็มครั้งละ {m("100")} คะแนน) หากต้องการให้คะแนนเฉลี่ยทั้ง {m("4")} ครั้ง <b>ไม่น้อยกว่า {m("80")} คะแนน</b> การสอบครั้งที่ {m("4")} นนท์ต้องทำคะแนนอย่างน้อยกี่คะแนน</p>
                      <div class="ex-sol">
                        ให้คะแนนสอบครั้งที่ {m("4")} คือ {m("x")} คะแนน จะได้คะแนนเฉลี่ยคือ {frac("76 + 82 + 79 + x", "4")}<br>
                        ตั้งอสมการจากคำว่า "ไม่น้อยกว่า 80": {frac("237 + x", "4")} {m("≥ 80")}<br>
                        คูณ {m("4")} ทั้งสองข้าง: {m("237 + x ≥ 320")} &nbsp;→&nbsp; {m("x ≥ 83")} (ไม่เกินคะแนนเต็ม {m("100")} จึงทำได้จริง)
                        <div class="ans-highlight">ตอบ อย่างน้อย {m("83")} คะแนน</div>
                      </div>
                    </div>

                    <div class="sub-h3">4. แนวโจทย์ปัญหาอสมการที่ออกสอบบ่อยในระดับ ม.3</div>
                    <div class="three-col">
                      <div class="mini-rule">
                        <span class="mr-badge">จำนวนเรียงกัน</span>
                        <div class="mr-title">ตั้งตัวแปรให้สอดคล้อง</div>
                        <p>
                          • จำนวนเต็มเรียงติดกัน:<br>{m("x, x+1, x+2")}<br>
                          • จำนวนคู่หรือคี่เรียงกัน:<br>{m("x, x+2, x+4")}
                        </p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">กำไร &amp; โปรโมชัน</span>
                        <div class="mr-title">เทียบต้นทุนกับรายรับ</div>
                        <p>
                          • กำไร = รายรับ − ต้นทุนรวม<br>
                          • คุ้มกว่าเมื่อค่าใช้จ่ายแบบใหม่ <b>น้อยกว่า ({m("<")})</b> แบบเดิม
                        </p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">เหรียญ &amp; เรขาคณิต</span>
                        <div class="mr-title">เขียนสองสิ่งด้วยตัวแปรเดียว</div>
                        <p>
                          • มีเหรียญรวม {m("N")} เหรียญ: ชนิดแรก {m("x")} ชนิดสอง {m("N - x")}<br>
                          • รอบรูปสี่เหลี่ยมผืนผ้า = {m("2(กว้าง + ยาว)")}
                        </p>
                      </div>
                    </div>

                    <div class="warn-strip">
                      <b>จุดที่มักพลาดในโจทย์ปัญหา:</b> ระวังความต่างระหว่าง <b>{m("<")}</b> กับ <b>{m("≤")}</b> เมื่อคำตอบเป็นจำนวนเต็มลงตัว เช่น {m("x < 11")} จำนวนเต็มมากที่สุดคือ <b>{m("10")}</b> (ไม่รวม 11) และ {m("x > 10")} จำนวนเต็มน้อยที่สุดคือ <b>{m("11")}</b> (ไม่รวม 10)
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 11,
                    "tag": "พื้นฐาน · แปลประโยคหาจำนวนเต็ม",
                    "body": f"สามเท่าของจำนวนเต็มจำนวนหนึ่งบวกกับ {m('7')} มีค่าน้อยกว่า {m('40')} จงหาจำนวนเต็มที่มากที่สุดที่สอดคล้องกับเงื่อนไขนี้",
                    "short_ans": m("10"),
                    "sol_html": (
                        "<p>ให้จำนวนเต็มนั้นคือ x ตั้งอสมการได้ 3x + 7 < 40<br>"
                        "แก้อสมการ: 3x < 33 → x < 11<br>"
                        "เนื่องจากเป็นเครื่องหมายน้อยกว่า (<) ไม่รวม 11 ดังนั้นจำนวนเต็มที่มากที่สุดคือ <b>10</b></p>"
                    ),
                },
                {
                    "num": 12,
                    "tag": "พื้นฐาน · งบประมาณซื้อของ",
                    "body": f"กิ่งมีเงิน {m('600')} บาท ซื้อหนังสือไปแล้ว {m('1')} เล่มราคา {m('145')} บาท เงินที่เหลือต้องการนำไปซื้อปากกาแท่งละ {m('28')} บาท กิ่งจะซื้อปากกาได้มากที่สุดกี่แท่ง",
                    "short_ans": m("16 แท่ง"),
                    "sol_html": (
                        f"<p>ให้ซื้อปากกาได้ x แท่ง ตั้งอสมการ: 145 + 28x ≤ 600<br>"
                        f"แก้อสมการ: 28x ≤ 455 → x ≤ {frac('455', '28')} = 16.25<br>"
                        f"จำนวนปากกาต้องเป็นจำนวนเต็มและไม่เกินงบ จึงปัดลงได้มากที่สุด <b>16 แท่ง</b></p>"
                    ),
                },
                {
                    "num": 13,
                    "tag": "พื้นฐาน · จำนวนเต็มเรียงติดกัน",
                    "body": f"ผลบวกของจำนวนเต็ม {m('3')} จำนวนที่เรียงติดกันมีค่า <b>ไม่น้อยกว่า {m('84')}</b> จงหาจำนวนที่น้อยที่สุดในกลุ่มนี้ที่เป็นไปได้น้อยที่สุด",
                    "short_ans": m("27"),
                    "sol_html": (
                        "<p>ให้จำนวนเต็ม 3 จำนวนที่เรียงติดกันคือ x, x + 1 และ x + 2<br>"
                        "ตั้งอสมการ: x + (x + 1) + (x + 2) ≥ 84 → 3x + 3 ≥ 84 → 3x ≥ 81 → x ≥ 27<br>"
                        "ดังนั้นจำนวนที่น้อยที่สุดในกลุ่มนี้มีค่าได้น้อยที่สุดคือ <b>27</b> (ได้ชุด 27, 28, 29)</p>"
                    ),
                },
                {
                    "num": 14,
                    "tag": "มาตรฐาน · คะแนนเฉลี่ยการสอบ",
                    "body": f"ฟ้าสอบคณิตศาสตร์ {m('4')} ครั้งแรกได้คะแนน {m('74, 81, 69')} และ {m('85')} คะแนน (เต็มครั้งละ {m('100')} คะแนน) ถ้าฟ้าต้องการให้คะแนนเฉลี่ยทั้ง {m('5')} ครั้ง <b>มากกว่า {m('80')} คะแนน</b> การสอบครั้งที่ {m('5')} ฟ้าต้องทำคะแนนอย่างน้อยกี่คะแนน (คะแนนเป็นจำนวนเต็ม)",
                    "short_ans": m("92 คะแนน"),
                    "sol_html": (
                        f"<p>ให้คะแนนสอบครั้งที่ 5 คือ x คะแนน (ผลรวม 4 ครั้งแรก = 74 + 81 + 69 + 85 = 309)<br>"
                        f"ตั้งอสมการ: {frac('309 + x', '5')} > 80 → 309 + x > 400 → x > 91<br>"
                        f"เนื่องจากต้อง <b>มากกว่า</b> 91 และคะแนนเป็นจำนวนเต็ม จึงต้องได้อย่างน้อย <b>92 คะแนน</b></p>"
                    ),
                },
                {
                    "num": 15,
                    "tag": "มาตรฐาน · เส้นรอบรูปสี่เหลี่ยม",
                    "body": f"รูปสี่เหลี่ยมผืนผ้ารูปหนึ่งมีด้านยาว ยาวกว่าสองเท่าของด้านกว้างอยู่ {m('3')} เซนติเมตร ถ้าความยาวรอบรูปของสี่เหลี่ยมผืนผ้านี้ <b>ไม่เกิน {m('54')} เซนติเมตร</b> และด้านกว้างเป็นจำนวนเต็ม จงหาความยาวด้านกว้างที่มากที่สุดที่เป็นไปได้",
                    "short_ans": m("8 เซนติเมตร"),
                    "sol_html": (
                        "<p>ให้ด้านกว้างยาว x ซม. จะได้ด้านยาวยาว 2x + 3 ซม.<br>"
                        "ความยาวรอบรูปไม่เกิน 54 ซม.: 2[x + (2x + 3)] ≤ 54 → 2(3x + 3) ≤ 54<br>"
                        "หาร 2 ทั้งสองข้าง: 3x + 3 ≤ 27 → 3x ≤ 24 → x ≤ 8<br>"
                        "ดังนั้นด้านกว้างยาวได้มากที่สุด <b>8 เซนติเมตร</b></p>"
                    ),
                },
                {
                    "num": 16,
                    "tag": "มาตรฐาน · เปรียบเทียบแพ็กเกจ",
                    "body": f"ฟิตเนสแห่งหนึ่งมีค่าบริการ {m('2')} แบบ คือ <b>แบบ A</b> จ่ายครั้งละ {m('120')} บาท (ไม่มีค่าสมาชิก) และ <b>แบบ B</b> เสียค่าสมาชิกรายเดือน {m('450')} บาท แล้วจ่ายเพิ่มครั้งละ {m('75')} บาท ในหนึ่งเดือนต้องเข้าใช้งานอย่างน้อยกี่ครั้ง แบบ B จึงจะจ่ายเงินน้อยกว่าแบบ A",
                    "short_ans": m("11 ครั้ง"),
                    "sol_html": (
                        "<p>ให้จำนวนครั้งที่เข้าใช้งานใน 1 เดือนคือ x ครั้ง<br>"
                        "แบบ B จ่ายน้อยกว่าแบบ A: 450 + 75x < 120x<br>"
                        "แก้อสมการ: 450 < 45x → x > 10 (ถ้าใช้ 10 ครั้ง จะจ่ายเท่ากันที่ 1,200 บาท)<br>"
                        "ดังนั้นต้องเข้าใช้งานอย่างน้อย <b>11 ครั้ง</b> แบบ B จึงจะจ่ายน้อยกว่า</p>"
                    ),
                },
                {
                    "num": 17,
                    "tag": "มาตรฐาน · กำไรและต้นทุน",
                    "body": f"แม่ค้าทำขนมกล่องขาย มีต้นทุนคงที่วันละ {m('320')} บาท และต้นทุนค่าวัตถุดิบกล่องละ {m('24')} บาท หากขายกล่องละ {m('40')} บาท แม่ค้าต้องขายขนมอย่างน้อยกี่กล่องจึงจะได้กำไร <b>ไม่น้อยกว่า {m('500')} บาท</b>",
                    "short_ans": m("52 กล่อง"),
                    "sol_html": (
                        f"<p>ให้ขายขนมได้ x กล่อง จะได้รายรับ 40x บาท และต้นทุนรวม 320 + 24x บาท<br>"
                        f"กำไรไม่น้อยกว่า 500 บาท: 40x - (320 + 24x) ≥ 500 → 16x - 320 ≥ 500<br>"
                        f"16x ≥ 820 → x ≥ {frac('820', '16')} = 51.25<br>"
                        f"ต้องขายเป็นจำนวนเต็มกล่องและให้ถึงเป้า จึงปัดขึ้นเป็น <b>52 กล่อง</b></p>"
                    ),
                },
                {
                    "num": 18,
                    "tag": "ประยุกต์ · เหรียญสองชนิด",
                    "body": f"กระปุกออมสินใบหนึ่งมีเหรียญ {m('5')} บาท และเหรียญ {m('10')} บาท รวมกันทั้งหมด {m('30')} เหรียญ หากมูลค่าเงินรวมในกระปุก <b>ไม่ถึง {m('215')} บาท</b> จงหาว่าในกระปุกมีเหรียญ {m('10')} บาทได้มากที่สุดกี่เหรียญ",
                    "short_ans": m("12 เหรียญ"),
                    "sol_html": (
                        "<p>ให้มีเหรียญ 10 บาทจำนวน x เหรียญ จะมีเหรียญ 5 บาทจำนวน 30 - x เหรียญ<br>"
                        "มูลค่าเงินรวมไม่ถึง 215 บาท: 10x + 5(30 - x) < 215<br>"
                        "กระจายและรวมพจน์: 10x + 150 - 5x < 215 → 5x < 65 → x < 13<br>"
                        "ดังนั้นมีเหรียญ 10 บาทได้มากที่สุด <b>12 เหรียญ</b></p>"
                    ),
                },
                {
                    "num": 19,
                    "tag": "ประยุกต์ · โจทย์อายุและอสมการช่วง",
                    "body": f"ปัจจุบันพ่ออายุมากกว่าลูกชาย {m('26')} ปี อีก {m('4')} ปีข้างหน้า ผลรวมอายุของพ่อและลูกชายจะอยู่ระหว่าง {m('60')} ปี ถึง {m('72')} ปี (ไม่รวม {m('60')} และ {m('72')}) จงหาว่าปัจจุบันลูกชายมีอายุที่เป็นไปได้ทั้งหมดกี่ค่า (อายุเป็นจำนวนเต็มปี)",
                    "short_ans": m("5 ค่า"),
                    "sol_html": (
                        "<p>ให้ปัจจุบันลูกชายอายุ x ปี พ่อจะอายุ x + 26 ปี<br>"
                        "อีก 4 ปีข้างหน้า: ลูกชายอายุ x + 4 ปี และพ่ออายุ x + 30 ปี รวมกันได้ 2x + 34 ปี<br>"
                        "ตั้งอสมการช่วง: 60 < 2x + 34 < 72 → ลบ 34 ตลอด: 26 < 2x < 38 → หาร 2 ตลอด: 13 < x < 19<br>"
                        "อายุที่เป็นจำนวนเต็มที่เป็นไปได้คือ 14, 15, 16, 17, 18 ปี รวมทั้งหมด <b>5 ค่า</b></p>"
                    ),
                },
                {
                    "num": 20,
                    "tag": "สอบเข้า ม.4 · คะแนนสอบแบบหักคะแนน",
                    "body": f"ข้อสอบชุดหนึ่งมี {m('40')} ข้อ ตอบถูกได้ข้อละ {m('3')} คะแนน ตอบผิดถูกหักข้อละ {m('1')} คะแนน และไม่ตอบได้ {m('0')} คะแนน นักเรียนคนหนึ่งเว้นไม่ตอบ {m('4')} ข้อ และทำข้อที่เหลือครบทุกข้อ หากเขาต้องการได้คะแนนรวม <b>อย่างน้อย {m('78')} คะแนน</b> เขาต้องตอบถูกอย่างน้อยกี่ข้อ",
                    "short_ans": m("29 ข้อ"),
                    "sol_html": (
                        f"<p>จำนวนข้อที่ทำทั้งหมดคือ 40 - 4 = 36 ข้อ ให้ตอบถูก x ข้อ จะตอบผิด 36 - x ข้อ<br>"
                        f"คะแนนรวมอย่างน้อย 78 คะแนน: 3x - 1(36 - x) ≥ 78<br>"
                        f"แก้อสมการ: 3x - 36 + x ≥ 78 → 4x ≥ 114 → x ≥ {frac('114', '4')} = 28.5<br>"
                        f"จำนวนข้อที่ตอบถูกต้องเป็นจำนวนเต็ม จึงต้องตอบถูกอย่างน้อย <b>29 ข้อ</b></p>"
                    ),
                },
            ],
        },
    ],
}


def check_no_banned_phrases(spec):
    banned = ["ภาษามนุษย์", "ฉบับปรับปรุงใหม่", "ร้องอ๋อ", "ปอกกล้วย", "ทริคเทพ", "สมบัติเทพ", "เป๊ะ", "✨"]
    text_blob = str(spec)
    for phrase in banned:
        assert phrase not in text_blob, f"Found banned phrase in SPEC: {phrase}"


if __name__ == "__main__":
    verify_all_math()
    check_no_banned_phrases(SPEC)
    print("All 4 worked examples + 20 questions mathematically verified via Python assert!")
    info = build_handout_pdf(SPEC, OUTPUT_PDF)
    print("Build result:", info)
