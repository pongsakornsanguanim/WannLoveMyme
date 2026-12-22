#!/usr/bin/env python3
"""
WannBreeze คณิตศาสตร์ ม.ต้น — บทที่ 06 : สมการเชิงเส้นตัวแปรเดียว
----------------------------------------------------------------
ระดับ ม.1–ม.3 (สสวท.)
- ส่วนที่ 1: สมบัติการเท่ากันและการแก้สมการเชิงเส้นตัวแปรเดียว (2 หน้าเนื้อหา + 10 ข้อ)
- ส่วนที่ 2: โจทย์ปัญหาสมการเชิงเส้นตัวแปรเดียว (2 หน้าเนื้อหา + 10 ข้อ)
ทุกตัวอย่างและแบบฝึกหัดทั้ง 20 ข้อ ตรวจความถูกต้องด้วย Python assert (Fraction) ก่อนสร้าง PDF
"""
import os
import sys
from fractions import Fraction

TOOLS_DIR = "/Users/pongsakron/Documents/WannBreeze/tools"
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from wannbreeze_handout_engine import build_handout_pdf, frac, m

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/ม.ต้น/WannBreeze_มต้น_บทที่06_สมการเชิงเส้นตัวแปรเดียว.pdf"


# ==============================================================================
# 1. PYTHON VERIFICATION (ALL WORKED EXAMPLES + ALL 20 EXERCISES)
# ==============================================================================
def verify_all_math():
    # --- Worked Examples Part 1 ---
    # SVG Example: 2x + 3 = 11 -> x = 4
    x_svg = Fraction(11 - 3, 2)
    assert x_svg == 4 and 2 * x_svg + 3 == 11

    # Ex 1.1: 5x - 7 = 2x + 11 -> 3x = 18 -> x = 6
    x1_1 = Fraction(11 + 7, 5 - 2)
    assert x1_1 == 6 and 5 * x1_1 - 7 == 2 * x1_1 + 11

    # Ex 1.2: (2x + 2)/3 - (x - 1)/4 = 3 -> 4(2x+2) - 3(x-1) = 36 -> 5x + 11 = 36 -> x = 5
    x1_2 = Fraction(36 - 11, 5)
    assert x1_2 == 5 and Fraction(2 * x1_2 + 2, 3) - Fraction(x1_2 - 1, 4) == 3

    # Ex 1.3a: 2(x + 3) = 2x + 5 -> 6 = 5 (no solution)
    for test_x in [-5, 0, 1, 7]:
        assert 2 * (test_x + 3) != 2 * test_x + 5

    # Ex 1.3b: 3(x - 2) = 3x - 6 -> identity (infinitely many solutions)
    for test_x in [-5, 0, Fraction(3, 7), 12]:
        assert 3 * (test_x - 2) == 3 * test_x - 6

    # --- Worked Examples Part 2 ---
    # Ex 2.1: 3 consecutive odd integers sum to 81 -> x + (x+2) + (x+4) = 81 -> x = 25, max = 29
    x2_1 = Fraction(81 - 6, 3)
    assert x2_1 == 25 and x2_1 + (x2_1 + 2) + (x2_1 + 4) == 81 and x2_1 + 4 == 29

    # Ex 2.2: Father = 3x, Son = x; in 10 years: 3x + 10 = 2(x + 10) -> x = 10
    x2_2 = Fraction(20 - 10, 3 - 2)
    assert x2_2 == 10 and 3 * x2_2 + 10 == 2 * (x2_2 + 10)

    # Ex 2.3: 5-baht & 10-baht coins, total 22 coins, value 165 -> 10x + 5(22-x) = 165 -> x = 11
    x2_3 = Fraction(165 - 110, 5)
    assert x2_3 == 11 and 10 * x2_3 + 5 * (22 - x2_3) == 165

    # Ex 2.4: Opposite directions 60 km/h and 75 km/h, distance 270 km -> 135t = 270 -> t = 2
    t2_4 = Fraction(270, 60 + 75)
    assert t2_4 == 2 and 60 * t2_4 + 75 * t2_4 == 270

    # Ex 2.5: 10% salt in 400g -> add x g pure salt -> 20% salt: (40 + x)/(400 + x) = 1/5 -> x = 50
    salt_init = Fraction(10, 100) * 400
    x2_5 = Fraction(400 - 5 * salt_init, 5 - 1)
    assert x2_5 == 50 and Fraction(salt_init + x2_5, 400 + x2_5) == Fraction(20, 100)

    # --- Exercises Part 1 (Q1–Q10) ---
    # Q1: 4x - 9 = 19 -> x = 7
    q1 = Fraction(19 + 9, 4)
    assert q1 == 7 and 4 * q1 - 9 == 19

    # Q2: 7x - 5 = 3x + 15 -> 4x = 20 -> x = 5
    q2 = Fraction(15 + 5, 7 - 3)
    assert q2 == 5 and 7 * q2 - 5 == 3 * q2 + 15

    # Q3: 3(2x - 4) - (x - 5) = 18 -> 5x - 7 = 18 -> x = 5
    q3 = Fraction(18 + 7, 5)
    assert q3 == 5 and 3 * (2 * q3 - 4) - (q3 - 5) == 18

    # Q4: 5(x + 2) = 2(x - 4) - 6 -> 5x + 10 = 2x - 14 -> 3x = -24 -> x = -8
    q4 = Fraction(-14 - 10, 5 - 2)
    assert q4 == -8 and 5 * (q4 + 2) == 2 * (q4 - 4) - 6

    # Q5: x/3 + x/4 = 14 -> 7x/12 = 14 -> x = 24
    q5 = Fraction(14) / (Fraction(1, 3) + Fraction(1, 4))
    assert q5 == 24 and Fraction(q5, 3) + Fraction(q5, 4) == 14

    # Q6: (2x + 1)/3 - (x - 2)/2 = 3 -> 2(2x+1) - 3(x-2) = 18 -> x + 8 = 18 -> x = 10
    q6 = Fraction(18 - 8, 1)
    assert q6 == 10 and Fraction(2 * q6 + 1, 3) - Fraction(q6 - 2, 2) == 3

    # Q7: 0.4x - 1.5 = 0.15x + 1 -> 0.25x = 2.5 -> x = 10
    q7 = (Fraction(1) + Fraction(15, 10)) / (Fraction(4, 10) - Fraction(15, 100))
    assert q7 == 10 and Fraction(4, 10) * q7 - Fraction(15, 10) == Fraction(15, 100) * q7 + 1

    # Q8: (3x - 2)/5 - (x - 4)/2 = 3/10 -> 2(3x-2) - 5(x-4) = 3 -> x + 16 = 3 -> x = -13
    q8 = Fraction(3 - 16, 1)
    assert q8 == -13 and Fraction(3 * q8 - 2, 5) - Fraction(q8 - 4, 2) == Fraction(3, 10)

    # Q9: 2(kx - 3) = 8x + 5 has no solution -> (2k - 8)x = 11 -> 2k - 8 = 0 -> k = 4
    q9 = Fraction(8, 2)
    assert q9 == 4 and (2 * q9 - 8 == 0)

    # Q10: x = 4 is a solution of (ax - 1)/3 + (x + a)/2 = 9 -> (4a-1)/3 + (4+a)/2 = 9
    # -> 2(4a-1) + 3(4+a) = 54 -> 11a + 10 = 54 -> a = 4
    q10 = Fraction(54 - 10, 11)
    assert q10 == 4 and Fraction(q10 * 4 - 1, 3) + Fraction(4 + q10, 2) == 9

    # --- Exercises Part 2 (Q11–Q20) ---
    # Q11: 2x + 15 = 43 -> x = 14
    q11 = Fraction(43 - 15, 2)
    assert q11 == 14 and 2 * q11 + 15 == 43

    # Q12: 3 consecutive even integers sum to 108 -> x + (x+2) + (x+4) = 108 -> x = 34
    q12 = Fraction(108 - 6, 3)
    assert q12 == 34 and q12 + (q12 + 2) + (q12 + 4) == 108

    # Q13: Rectangle l = w + 7, perimeter 2(w + w + 7) = 54 -> 4w + 14 = 54 -> w = 10
    q13 = Fraction(54 - 14, 4)
    assert q13 == 10 and 2 * (q13 + (q13 + 7)) == 54

    # Q14: Older = x + 6, Younger = x; 4 yrs ago: (x + 6 - 4) = 2(x - 4) -> x = 10, Older now = 16
    younger14 = Fraction(8 + 2, 2 - 1)
    q14 = younger14 + 6
    assert younger14 == 10 and q14 == 16 and (q14 - 4) == 2 * (younger14 - 4)

    # Q15: 2-baht & 5-baht coins, total 30 coins, value 114 -> 5x + 2(30-x) = 114 -> 3x = 54 -> x = 18
    q15 = Fraction(114 - 60, 3)
    assert q15 == 18 and 5 * q15 + 2 * (30 - q15) == 114

    # Q16: Spent 1/3 and 1/4 of original money, left 250 -> x - x/3 - x/4 = 250 -> 5x/12 = 250 -> x = 600
    q16 = Fraction(250) / (1 - Fraction(1, 3) - Fraction(1, 4))
    assert q16 == 600 and q16 - q16 / 3 - q16 / 4 == 250

    # Q17: Towns 330 km apart, 60 km/h and 50 km/h towards each other -> 110t = 330 -> t = 3 hr
    q17 = Fraction(330, 60 + 50)
    assert q17 == 3 and 60 * q17 + 50 * q17 == 330

    # Q18: Bike 15 km/h leaves 1 hr earlier, motorcycle 25 km/h catches up: 25t = 15(t + 1) -> t = 1.5 hr
    q18 = Fraction(15, 25 - 15)
    assert q18 == Fraction(3, 2) and 25 * q18 == 15 * (q18 + 1)

    # Q19: 30% syrup 200 mL, add x mL water -> 20% syrup: 60/(200 + x) = 20/100 -> x = 100 mL
    sugar19 = Fraction(30, 100) * 200
    q19 = sugar19 / Fraction(20, 100) - 200
    assert sugar19 == 60 and q19 == 100 and Fraction(sugar19, 200 + q19) == Fraction(20, 100)

    # Q20: Mix 70% alcohol (x mL) + 40% alcohol (300 - x mL) -> 50% alcohol 300 mL
    # 0.70x + 0.40(300 - x) = 0.50(300) -> 0.30x = 30 -> x = 100 mL
    q20 = (Fraction(50, 100) * 300 - Fraction(40, 100) * 300) / (Fraction(70, 100) - Fraction(40, 100))
    assert q20 == 100 and Fraction(70, 100) * q20 + Fraction(40, 100) * (300 - q20) == Fraction(50, 100) * 300


# ==============================================================================
# 2. INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE, ZERO OVERLAPPING LABELS)
# ==============================================================================
SVG_BALANCE_SCALE = """
<svg viewBox="0 0 640 166" width="100%" style="max-height:158px; display:block; margin:4px auto 8px auto;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arrEq" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#E05A9A"/>
    </marker>
  </defs>

  <!-- Step 1 Panel: 2x + 3 = 11 -->
  <rect x="4" y="4" width="194" height="158" rx="12" fill="#F5FAFF" stroke="#BAE0FA" stroke-width="1.5"/>
  <rect x="34" y="13" width="134" height="22" rx="11" fill="#3B9EE3"/>
  <text x="101" y="28" text-anchor="middle" font-size="11.5" font-weight="700" fill="#FFFFFF">ขั้นที่ 1 : 2x + 3 = 11</text>

  <!-- Scale 1 Beam & Fulcrum -->
  <polygon points="101,112 88,136 114,136" fill="#94A3B8"/>
  <rect x="76" y="136" width="50" height="6" rx="3" fill="#64748B"/>
  <line x1="26" y1="112" x2="176" y2="112" stroke="#254B73" stroke-width="3" stroke-linecap="round"/>
  <!-- Left Pan 1 -->
  <rect x="20" y="106" width="66" height="5" rx="2.5" fill="#3B9EE3"/>
  <rect x="24" y="82" width="22" height="22" rx="5" fill="#38BDF8"/>
  <text x="35" y="97" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">x</text>
  <rect x="48" y="82" width="22" height="22" rx="5" fill="#38BDF8"/>
  <text x="59" y="97" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">x</text>
  <rect x="31" y="61" width="32" height="18" rx="4" fill="#F472B6"/>
  <text x="47" y="74" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FFFFFF">+3</text>
  <!-- Right Pan 1 -->
  <rect x="116" y="106" width="66" height="5" rx="2.5" fill="#E05A9A"/>
  <rect x="128" y="80" width="42" height="24" rx="5" fill="#FCE7F3" stroke="#E05A9A" stroke-width="1.4"/>
  <text x="149" y="96" text-anchor="middle" font-size="11.5" font-weight="700" fill="#BE3B78">11</text>
  <text x="101" y="154" text-anchor="middle" font-size="10.2" fill="#475569">สองข้างสมดุลเท่ากัน</text>

  <!-- Arrow 1 -> 2 -->
  <line x1="201" y1="84" x2="225" y2="84" stroke="#E05A9A" stroke-width="2" marker-end="url(#arrEq)"/>
  <text x="213" y="74" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">−3</text>
  <text x="213" y="100" text-anchor="middle" font-size="9.2" fill="#64748B">ทั้งสองข้าง</text>

  <!-- Step 2 Panel: 2x = 8 -->
  <rect x="230" y="4" width="186" height="158" rx="12" fill="#FFF7FB" stroke="#F7C2DA" stroke-width="1.5"/>
  <rect x="256" y="13" width="134" height="22" rx="11" fill="#E05A9A"/>
  <text x="323" y="28" text-anchor="middle" font-size="11.5" font-weight="700" fill="#FFFFFF">ขั้นที่ 2 : 2x = 8</text>

  <!-- Scale 2 Beam & Fulcrum -->
  <polygon points="323,112 310,136 336,136" fill="#94A3B8"/>
  <rect x="298" y="136" width="50" height="6" rx="3" fill="#64748B"/>
  <line x1="250" y1="112" x2="396" y2="112" stroke="#254B73" stroke-width="3" stroke-linecap="round"/>
  <!-- Left Pan 2 -->
  <rect x="245" y="106" width="64" height="5" rx="2.5" fill="#3B9EE3"/>
  <rect x="251" y="82" width="22" height="22" rx="5" fill="#38BDF8"/>
  <text x="262" y="97" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">x</text>
  <rect x="277" y="82" width="22" height="22" rx="5" fill="#38BDF8"/>
  <text x="288" y="97" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">x</text>
  <!-- Right Pan 2 -->
  <rect x="337" y="106" width="64" height="5" rx="2.5" fill="#E05A9A"/>
  <rect x="348" y="80" width="42" height="24" rx="5" fill="#FCE7F3" stroke="#E05A9A" stroke-width="1.4"/>
  <text x="369" y="96" text-anchor="middle" font-size="11.5" font-weight="700" fill="#BE3B78">8</text>
  <text x="323" y="154" text-anchor="middle" font-size="10.2" fill="#475569">เหลือเฉพาะพจน์ที่มี x</text>

  <!-- Arrow 2 -> 3 -->
  <line x1="419" y1="84" x2="443" y2="84" stroke="#E05A9A" stroke-width="2" marker-end="url(#arrEq)"/>
  <text x="431" y="74" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">÷2</text>
  <text x="431" y="100" text-anchor="middle" font-size="9.2" fill="#64748B">ทั้งสองข้าง</text>

  <!-- Step 3 Panel: x = 4 -->
  <rect x="448" y="4" width="188" height="158" rx="12" fill="#F5FAFF" stroke="#BAE0FA" stroke-width="1.5"/>
  <rect x="478" y="13" width="128" height="22" rx="11" fill="#3B9EE3"/>
  <text x="542" y="28" text-anchor="middle" font-size="11.5" font-weight="700" fill="#FFFFFF">ขั้นที่ 3 : x = 4</text>

  <!-- Scale 3 Beam & Fulcrum -->
  <polygon points="542,112 529,136 555,136" fill="#94A3B8"/>
  <rect x="517" y="136" width="50" height="6" rx="3" fill="#64748B"/>
  <line x1="468" y1="112" x2="616" y2="112" stroke="#254B73" stroke-width="3" stroke-linecap="round"/>
  <!-- Left Pan 3 -->
  <rect x="464" y="106" width="60" height="5" rx="2.5" fill="#3B9EE3"/>
  <rect x="480" y="80" width="28" height="24" rx="5" fill="#38BDF8"/>
  <text x="494" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">x</text>
  <!-- Right Pan 3 -->
  <rect x="560" y="106" width="60" height="5" rx="2.5" fill="#E05A9A"/>
  <rect x="572" y="80" width="36" height="24" rx="5" fill="#E05A9A"/>
  <text x="590" y="96" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">4</text>
  <text x="542" y="154" text-anchor="middle" font-size="10.2" font-weight="700" fill="#256BA8">ตรวจ: 2(4) + 3 = 11 ✓</text>
</svg>
"""

SVG_WORD_STEPS = """
<svg viewBox="0 0 640 106" width="100%" style="max-height:102px; display:block; margin:4px auto 8px auto;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="arrStep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#64748B"/>
    </marker>
  </defs>

  <!-- Box 1 -->
  <rect x="4" y="8" width="142" height="90" rx="11" fill="#F5FAFF" stroke="#BAE0FA" stroke-width="1.5"/>
  <rect x="14" y="16" width="54" height="20" rx="10" fill="#3B9EE3"/>
  <text x="41" y="30" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FFFFFF">ขั้นที่ 1</text>
  <text x="75" y="54" text-anchor="middle" font-size="12" font-weight="700" fill="#254B73">สมมติตัวแปร x</text>
  <text x="75" y="72" text-anchor="middle" font-size="10.2" fill="#475569">เลือกสิ่งที่โจทย์ถาม</text>
  <text x="75" y="86" text-anchor="middle" font-size="10.2" fill="#475569">หรือตัวฐานเป็น x</text>

  <line x1="148" y1="53" x2="164" y2="53" stroke="#64748B" stroke-width="1.8" marker-end="url(#arrStep)"/>

  <!-- Box 2 -->
  <rect x="168" y="8" width="142" height="90" rx="11" fill="#FFF7FB" stroke="#F7C2DA" stroke-width="1.5"/>
  <rect x="178" y="16" width="54" height="20" rx="10" fill="#E05A9A"/>
  <text x="205" y="30" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FFFFFF">ขั้นที่ 2</text>
  <text x="239" y="54" text-anchor="middle" font-size="12" font-weight="700" fill="#254B73">แปลเป็นนิพจน์</text>
  <text x="239" y="72" text-anchor="middle" font-size="10.2" fill="#475569">เขียนความสัมพันธ์อื่น</text>
  <text x="239" y="86" text-anchor="middle" font-size="10.2" fill="#475569">ให้อยู่ในรูปตัวแปร x</text>

  <line x1="312" y1="53" x2="328" y2="53" stroke="#64748B" stroke-width="1.8" marker-end="url(#arrStep)"/>

  <!-- Box 3 -->
  <rect x="332" y="8" width="142" height="90" rx="11" fill="#F5FAFF" stroke="#BAE0FA" stroke-width="1.5"/>
  <rect x="342" y="16" width="54" height="20" rx="10" fill="#3B9EE3"/>
  <text x="369" y="30" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FFFFFF">ขั้นที่ 3</text>
  <text x="403" y="54" text-anchor="middle" font-size="12" font-weight="700" fill="#254B73">ตั้งสมการและแก้</text>
  <text x="403" y="72" text-anchor="middle" font-size="10.2" fill="#475569">จับเงื่อนไขที่เท่ากัน</text>
  <text x="403" y="86" text-anchor="middle" font-size="10.2" fill="#475569">มาเชื่อมด้วยเครื่องหมาย =</text>

  <line x1="476" y1="53" x2="492" y2="53" stroke="#64748B" stroke-width="1.8" marker-end="url(#arrStep)"/>

  <!-- Box 4 -->
  <rect x="496" y="8" width="140" height="90" rx="11" fill="#FFF7FB" stroke="#F7C2DA" stroke-width="1.5"/>
  <rect x="506" y="16" width="54" height="20" rx="10" fill="#E05A9A"/>
  <text x="533" y="30" text-anchor="middle" font-size="10.5" font-weight="700" fill="#FFFFFF">ขั้นที่ 4</text>
  <text x="566" y="54" text-anchor="middle" font-size="12" font-weight="700" fill="#254B73">ตรวจคำตอบ</text>
  <text x="566" y="72" text-anchor="middle" font-size="10.2" fill="#475569">เช็กสิ่งที่โจทย์ถามจริง</text>
  <text x="566" y="86" text-anchor="middle" font-size="10.2" fill="#475569">และหน่วยให้ครบถ้วน</text>
</svg>
"""


# ==============================================================================
# 3. CHAPTER SPEC (THEORY + 20 EXERCISES + DETAILED SOLUTIONS)
# ==============================================================================
SPEC = {
    "chapter_no": "06",
    "kicker": "คณิตศาสตร์ ม.ต้น · บทที่ 06",
    "title_main": "สมการเชิงเส้นตัวแปรเดียว",
    "title_accent": "(Linear Equations)",
    "subtitle": "ปูพื้นฐานตั้งแต่สมบัติการเท่ากัน การย้ายข้างด้วยภาพตาชั่ง การแก้สมการที่มีวงเล็บ เศษส่วน และกรณีพิเศษของคำตอบ ไปจนถึง 4 ขั้นตอนตั้งสมการจากโจทย์ปัญหาอายุ เงินเหรียญ จำนวนเรียงติดกัน ระยะทาง–อัตราเร็ว และของผสม พร้อมแบบฝึกหัด 20 ข้อและเฉลยละเอียด",
    "parts": [
        # ======================================================================
        # PART 1: PROPERTIES OF EQUALITY & SOLVING LINEAR EQUATIONS
        # ======================================================================
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "สมบัติการเท่ากันและการแก้สมการเชิงเส้นตัวแปรเดียว",
            "toc_desc": "รูปมาตรฐาน ax + b = 0 สมบัติการเท่ากัน ตาชั่งสมดุล สมการวงเล็บ–เศษส่วน และ 3 กรณีคำตอบ",
            "ex_per_page": 3,
            "theory_pages": [
                {
                    "title": "สมบัติการเท่ากันและหลักการย้ายข้าง",
                    "toc_title": "1.1 สมบัติการเท่ากันและหลักการย้ายข้างสมการ",
                    "toc_desc": "ความหมายของสมการเชิงเส้นตัวแปรเดียว แผนภาพตาชั่งสมดุล และวิธีตรวจคำตอบ",
                    "html": f"""
                      <div class="chapter-hero">
                        <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
                        <h2 class="ch-title">สมบัติการเท่ากันและหลักการย้ายข้างสมการ</h2>
                        <p class="ch-lead">สมการเชิงเส้นตัวแปรเดียวคือสมการที่มีตัวแปรเพียงตัวเดียวและมีเลขชี้กำลังของตัวแปรเป็น 1 การแก้สมการคือการหาค่าตัวแปรที่ทำให้ทั้งสองข้างของเครื่องหมายเท่ากับมีค่าเท่ากัน</p>
                      </div>

                      <div class="formula-hero">
                        <div class="fh-eq">{m("ax + b = 0")}</div>
                        <div class="fh-meta">
                          <b>รูปมาตรฐานของสมการเชิงเส้นตัวแปรเดียว</b> เมื่อ {m("a, b")} เป็นค่าคงตัว และ {m("a ≠ 0")}<br>
                          เป้าหมายของการแก้สมการคือจัดรูปให้เหลือตัวแปร {m("x")} เพียงลำพังข้างหนึ่ง และตัวเลขอยู่อีกข้างหนึ่ง
                          <div class="fh-note">แนวคิดหลัก: มองสมการเหมือน “ตาชั่งสองแขน” ทำสิ่งใดกับข้างซ้าย ต้องทำสิ่งเดียวกันกับข้างขวาเสมอ</div>
                        </div>
                      </div>

                      {SVG_BALANCE_SCALE}

                      <div class="two-col">
                        <div class="mini-rule">
                          <span class="mr-badge">สมบัติการเท่ากัน</span>
                          <div class="mr-title">4 สมบัติพื้นฐานที่ใช้รักษาสมดุล</div>
                          <p>ถ้า {m("A = B")} แล้วสำหรับจำนวนจริง {m("c")} ใดๆ:<br>
                          • {m("A + c = B + c")} และ {m("A − c = B − c")}<br>
                          • {m("A × c = B × c")} และ {frac("A", "c")}{m(" = ")}{frac("B", "c")} (เมื่อ {m("c ≠ 0")})</p>
                        </div>
                        <div class="mini-rule">
                          <span class="mr-badge">หลักการย้ายข้าง</span>
                          <div class="mr-title">ย้ายข้ามเครื่องหมาย = ให้กลับการดำเนินการ</div>
                          <p>• จาก <b>บวก (+)</b> ย้ายข้างเป็น <b>ลบ (−)</b> (และกลับกัน)<br>
                          • จาก <b>คูณ (×)</b> ย้ายข้างเป็น <b>หาร (÷)</b> (และกลับกัน)<br>
                          • ควรรวมพจน์ที่มีตัวแปรไว้ข้างเดียวกัน และตัวเลขไว้อีกข้างหนึ่ง</p>
                        </div>
                      </div>

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่าง 1.1 · แก้สมการที่มีตัวแปรทั้งสองข้างพร้อมตรวจคำตอบ</div>
                        <p class="ex-q">จงหาคำตอบของสมการ {m("5x − 7 = 2x + 11")}</p>
                        <div class="ex-sol">
                          • ย้าย {m("2x")} มาลบฝั่งซ้าย และย้าย {m("−7")} มาบวกฝั่งขวา: {m("5x − 2x = 11 + 7")}<br>
                          • รวมพจน์คล้าย: {m("3x = 18")} → หารด้วย 3 ทั้งสองข้าง จะได้ {m("x = ")}{frac("18", "3")}{m(" = 6")}<br>
                          • <b>ตรวจคำตอบ:</b> ซ้าย {m("= 5(6) − 7 = 23")}, ขวา {m("= 2(6) + 11 = 23")} (เท่ากันจริง)
                          <br><span class="ans-highlight">ตอบ x = 6</span>
                        </div>
                      </div>

                      <div class="warn-strip">
                        <b>จุดที่มักพลาดบ่อย:</b> เมื่อสัมประสิทธิ์หน้า {m("x")} ติดลบ เช่น {m("−3x = 12")} การย้าย {m("−3")} จากการคูณไปเป็นการหารต้องคงเครื่องหมายลบไว้ด้วย คือ {m("x = ")}{frac("12", "−3")}{m(" = −4")} ห้ามเปลี่ยน {m("−3")} เป็น {m("+3")}
                      </div>
                    """,
                },
                {
                    "title": "สมการที่มีวงเล็บ เศษส่วน และกรณีพิเศษของคำตอบ",
                    "toc_title": "1.2 สมการที่มีวงเล็บ เศษส่วน และ 3 กรณีของคำตอบ",
                    "toc_desc": "การแจกแจงวงเล็บ การคูณ ค.ร.น. กำจัดส่วน และกรณีไม่มีคำตอบ/คำตอบอนันต์",
                    "html": f"""
                      <div class="chapter-hero">
                        <div class="ch-tag">ส่วนที่ 1 · หน้า 2/2</div>
                        <h2 class="ch-title">สมการที่มีวงเล็บ เศษส่วน และกรณีพิเศษของคำตอบ</h2>
                        <p class="ch-lead">หากสมการมีวงเล็บหรือเศษส่วนซ้อนอยู่ ให้เคลียร์วงเล็บและกำจัดตัวส่วนก่อนทุกครั้ง จะทำให้สมการกลับมาอยู่ในรูปง่ายที่คิดเลขผิดยากขึ้นมาก</p>
                      </div>

                      <div class="two-col">
                        <div class="mini-rule">
                          <span class="mr-badge">วิธีที่ 1 · วงเล็บ</span>
                          <div class="mr-title">คูณแจกแจงเข้าทุกพจน์ในวงเล็บ</div>
                          <p>ใช้สมบัติแจกแจง {m("a(b + c) = ab + ac")}<br>
                          <b>ระวังเครื่องหมายลบหน้าวงเล็บ:</b> ต้องกลับเครื่องหมายทุกพจน์ข้างใน เช่น {m("−(2x − 5) = −2x + 5")}</p>
                        </div>
                        <div class="mini-rule">
                          <span class="mr-badge">วิธีที่ 2 · เศษส่วน/ทศนิยม</span>
                          <div class="mr-title">คูณตลอดทั้งสมการด้วย ค.ร.น. ของตัวส่วน</div>
                          <p>หา ค.ร.น. ของตัวส่วนทุกตัวแล้วคูณ <b>ทุกพจน์ทั้งสองข้าง</b> เพื่อตัดตัวส่วนทิ้งในบรรทัดเดียว (ถ้าเป็นทศนิยมให้คูณ 10 หรือ 100 ตลอด)</p>
                        </div>
                      </div>

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่าง 1.2 · แก้สมการที่มีเศษส่วนและเครื่องหมายลบหน้าเศษส่วน</div>
                        <p class="ex-q">จงหาคำตอบของสมการ {frac("2x + 2", "3")}{m(" − ")}{frac("x − 1", "4")}{m(" = 3")}</p>
                        <div class="ex-sol">
                          • ตัวส่วนคือ 3 และ 4 มี ค.ร.น. เท่ากับ <b>12</b> → นำ 12 คูณทุกพจน์ทั้งสองข้าง (อย่าลืมใส่วงเล็บที่ตัวเศษ)<br>
                          • จะได้ {m("4(2x + 2) − 3(x − 1) = 12 × 3")} → กระจายวงเล็บ: {m("8x + 8 − 3x + 3 = 36")}<br>
                          • รวมพจน์คล้าย: {m("5x + 11 = 36")} → {m("5x = 25")} → {m("x = 5")}
                          <br><span class="ans-highlight">ตอบ x = 5</span>
                        </div>
                      </div>

                      <h3 class="sub-h3">3 กรณีของคำตอบสมการเชิงเส้นตัวแปรเดียว</h3>
                      <table class="clean-table">
                        <thead>
                          <tr>
                            <th style="width:24%;">กรณีของคำตอบ</th>
                            <th style="width:30%;">ผลลัพธ์หลังจัดรูป</th>
                            <th style="width:46%;">ตัวอย่างและข้อสรุป</th>
                          </tr>
                        </thead>
                        <tbody>
                          <tr>
                            <td><b>1. มีคำตอบเดียว</b></td>
                            <td>{m("ax = c")} (เมื่อ {m("a ≠ 0")})</td>
                            <td style="text-align:left;">{m("3x = 12")} → ได้ค่าเดียวคือ {m("x = 4")}</td>
                          </tr>
                          <tr>
                            <td><b>2. ไม่มีคำตอบ</b></td>
                            <td>{m("0·x = c")} (เมื่อ {m("c ≠ 0")})</td>
                            <td style="text-align:left;">ตัวแปรหมด เหลือประโยคเท็จ เช่น {m("6 = 5")} → ไม่มีจำนวนใดแทนแล้วเป็นจริง</td>
                          </tr>
                          <tr>
                            <td><b>3. มีคำตอบอนันต์</b></td>
                            <td>{m("0·x = 0")}</td>
                            <td style="text-align:left;">ตัวแปรหมด เหลือประโยคจริงเสมอ เช่น {m("−6 = −6")} → เป็นจริงทุกจำนวนจริง</td>
                          </tr>
                        </tbody>
                      </table>

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่าง 1.3 · ตรวจสอบกรณีพิเศษของสมการ</div>
                        <p class="ex-q">จงระบุลักษณะคำตอบของ (ก) {m("2(x + 3) = 2x + 5")} &nbsp;และ&nbsp; (ข) {m("3(x − 2) = 3x − 6")}</p>
                        <div class="ex-sol">
                          • <b>(ก)</b> กระจายได้ {m("2x + 6 = 2x + 5")} → ลบ {m("2x")} ทั้งสองข้าง เหลือ {m("6 = 5")} (เท็จ) → <b>สมการไม่มีคำตอบ</b><br>
                          • <b>(ข)</b> กระจายได้ {m("3x − 6 = 3x − 6")} → ลบ {m("3x")} ทั้งสองข้าง เหลือ {m("−6 = −6")} (จริงเสมอ) → <b>มีคำตอบทุกจำนวนจริง (มากมายไม่จำกัด)</b>
                        </div>
                      </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 1,
                    "tag": "ย้ายข้างพื้นฐาน",
                    "body": f"จงหาคำตอบของสมการ {m('4x − 9 = 19')}",
                    "short_ans": "x = 7",
                    "sol_html": (
                        f"<p>ย้าย −9 ไปบวกฝั่งขวา: {m('4x = 19 + 9 = 28')}<br>"
                        f"หารด้วย 4 ทั้งสองข้าง: {m('x = ')}{frac('28', '4')}{m(' = ')}<b>7</b></p>"
                    ),
                },
                {
                    "num": 2,
                    "tag": "ตัวแปรทั้งสองข้าง",
                    "body": f"จงหาคำตอบของสมการ {m('7x − 5 = 3x + 15')}",
                    "short_ans": "x = 5",
                    "sol_html": (
                        f"<p>ย้าย {m('3x')} มาลบฝั่งซ้าย และย้าย −5 ไปบวกฝั่งขวา: {m('7x − 3x = 15 + 5')}<br>"
                        f"จะได้ {m('4x = 20')} → {m('x = ')}{frac('20', '4')}{m(' = ')}<b>5</b></p>"
                    ),
                },
                {
                    "num": 3,
                    "tag": "วงเล็บและเครื่องหมายลบ",
                    "body": f"จงหาคำตอบของสมการ {m('3(2x − 4) − (x − 5) = 18')}",
                    "short_ans": "x = 5",
                    "sol_html": (
                        f"<p>กระจายวงเล็บ (ระวังเครื่องหมายลบหน้าวงเล็บหลัง): {m('6x − 12 − x + 5 = 18')}<br>"
                        f"รวมพจน์คล้ายได้ {m('5x − 7 = 18')} → {m('5x = 25')} → {m('x = ')}<b>5</b></p>"
                    ),
                },
                {
                    "num": 4,
                    "tag": "คำตอบเป็นจำนวนลบ",
                    "body": f"จงหาคำตอบของสมการ {m('5(x + 2) = 2(x − 4) − 6')}",
                    "short_ans": "x = −8",
                    "sol_html": (
                        f"<p>กระจายวงเล็บทั้งสองข้าง: {m('5x + 10 = 2x − 8 − 6')} → {m('5x + 10 = 2x − 14')}<br>"
                        f"ย้ายข้างได้ {m('5x − 2x = −14 − 10')} → {m('3x = −24')} → {m('x = ')}<b>−8</b></p>"
                    ),
                },
                {
                    "num": 5,
                    "tag": "สมการเศษส่วนพื้นฐาน",
                    "body": f"จงหาคำตอบของสมการ {frac('x', '3')}{m(' + ')}{frac('x', '4')}{m(' = 14')}",
                    "short_ans": "x = 24",
                    "sol_html": (
                        f"<p>ค.ร.น. ของ 3 และ 4 คือ 12 → นำ 12 คูณตลอดทั้งสมการ: {m('4x + 3x = 14 × 12')}<br>"
                        f"จะได้ {m('7x = 168')} → {m('x = ')}{frac('168', '7')}{m(' = ')}<b>24</b></p>"
                    ),
                },
                {
                    "num": 6,
                    "tag": "เศษส่วนพหุนาม",
                    "body": f"จงหาคำตอบของสมการ {frac('2x + 1', '3')}{m(' − ')}{frac('x − 2', '2')}{m(' = 3')}",
                    "short_ans": "x = 10",
                    "sol_html": (
                        f"<p>นำ ค.ร.น. ของ 3 และ 2 คือ 6 คูณตลอด: {m('2(2x + 1) − 3(x − 2) = 18')}<br>"
                        f"กระจายวงเล็บได้ {m('4x + 2 − 3x + 6 = 18')} → {m('x + 8 = 18')} → {m('x = ')}<b>10</b></p>"
                    ),
                },
                {
                    "num": 7,
                    "tag": "สมการทศนิยม",
                    "body": f"จงหาคำตอบของสมการ {m('0.4x − 1.5 = 0.15x + 1')}",
                    "short_ans": "x = 10",
                    "sol_html": (
                        f"<p>มีทศนิยมมากสุด 2 ตำแหน่ง จึงนำ 100 คูณตลอดทั้งสมการ: {m('40x − 150 = 15x + 100')}<br>"
                        f"ย้ายข้างได้ {m('40x − 15x = 100 + 150')} → {m('25x = 250')} → {m('x = ')}<b>10</b></p>"
                    ),
                },
                {
                    "num": 8,
                    "tag": "เศษส่วนทั้งสองข้าง",
                    "body": f"จงหาคำตอบของสมการ {frac('3x − 2', '5')}{m(' − ')}{frac('x − 4', '2')}{m(' = ')}{frac('3', '10')}",
                    "short_ans": "x = −13",
                    "sol_html": (
                        f"<p>ค.ร.น. ของ 5, 2 และ 10 คือ 10 → คูณ 10 ตลอด: {m('2(3x − 2) − 5(x − 4) = 3')}<br>"
                        f"กระจายวงเล็บได้ {m('6x − 4 − 5x + 20 = 3')} → {m('x + 16 = 3')} → {m('x = ')}<b>−13</b></p>"
                    ),
                },
                {
                    "num": 9,
                    "tag": "กรณีไม่มีคำตอบ",
                    "body": f"กำหนดสมการ {m('2(kx − 3) = 8x + 5')} จงหาค่าของ {m('k')} ที่ทำให้สมการนี้ <b>ไม่มีคำตอบ</b>",
                    "short_ans": "k = 4",
                    "sol_html": (
                        f"<p>กระจายและจัดรูป: {m('2kx − 6 = 8x + 5')} → {m('(2k − 8)x = 11')}<br>"
                        f"สมการจะไม่มีคำตอบเมื่อสัมประสิทธิ์หน้า {m('x')} เป็น 0 (ได้ {m('0·x = 11')} ซึ่งเป็นเท็จ)<br>"
                        f"ดังนั้น {m('2k − 8 = 0')} → {m('2k = 8')} → {m('k = ')}<b>4</b></p>"
                    ),
                },
                {
                    "num": 10,
                    "tag": "แทนค่าคำตอบย้อนกลับ",
                    "body": f"ถ้า {m('x = 4')} เป็นคำตอบของสมการ {frac('ax − 1', '3')}{m(' + ')}{frac('x + a', '2')}{m(' = 9')} จงหาค่าของ {m('a')}",
                    "short_ans": "a = 4",
                    "sol_html": (
                        f"<p>แทน {m('x = 4')} ลงในสมการ: {frac('4a − 1', '3')}{m(' + ')}{frac('4 + a', '2')}{m(' = 9')}<br>"
                        f"คูณ 6 ตลอดทั้งสมการ: {m('2(4a − 1) + 3(4 + a) = 54')} → {m('8a − 2 + 12 + 3a = 54')}<br>"
                        f"รวมพจน์คล้ายได้ {m('11a + 10 = 54')} → {m('11a = 44')} → {m('a = ')}<b>4</b></p>"
                    ),
                },
            ],
        },
        # ======================================================================
        # PART 2: WORD PROBLEMS WITH LINEAR EQUATIONS
        # ======================================================================
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "โจทย์ปัญหาสมการเชิงเส้นตัวแปรเดียว",
            "toc_desc": "4 ขั้นตอนแปลงโจทย์คำพูด โจทย์จำนวนเรียงติดกัน อายุ เงินเหรียญ ระยะทาง–อัตราเร็ว และของผสม",
            "ex_per_page": 3,
            "theory_pages": [
                {
                    "title": "4 ขั้นตอนตั้งสมการ โจทย์จำนวนเรียงติดกัน และโจทย์อายุ",
                    "toc_title": "2.1 4 ขั้นตอนตั้งสมการ โจทย์จำนวนเรียงติดกัน และโจทย์อายุ",
                    "toc_desc": "การแปลข้อความภาษาไทยเป็นนิพจน์พีชคณิต ตารางคำศัพท์ และตัวอย่างโจทย์อายุ",
                    "html": f"""
                      <div class="chapter-hero">
                        <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
                        <h2 class="ch-title">4 ขั้นตอนตั้งสมการ โจทย์จำนวนเรียงติดกัน และโจทย์อายุ</h2>
                        <p class="ch-lead">หัวใจของโจทย์ปัญหาไม่ได้อยู่ที่การคิดเลขยาก แต่อยู่ที่การ “แปลภาษาไทยให้เป็นประโยคสัญลักษณ์” อย่างเป็นระบบทีละขั้น</p>
                      </div>

                      {SVG_WORD_STEPS}

                      <h3 class="sub-h3">คู่มือแปลข้อความที่พบบ่อยในข้อสอบ ม.ต้น</h3>
                      <table class="clean-table">
                        <thead>
                          <tr>
                            <th style="width:44%;">ข้อความในโจทย์</th>
                            <th style="width:24%;">นิพจน์พีชคณิต</th>
                            <th style="width:32%;">ข้อสังเกตสำคัญ</th>
                          </tr>
                        </thead>
                        <tbody>
                          <tr>
                            <td style="text-align:left;">มากกว่า {m("x")} อยู่ 5 &nbsp;/&nbsp; น้อยกว่า {m("x")} อยู่ 5</td>
                            <td>{m("x + 5")} &nbsp;/&nbsp; {m("x − 5")}</td>
                            <td style="text-align:left;">ระวังคำว่า “น้อยกว่า” ต้องเอาตัวตั้งขึ้นก่อน</td>
                          </tr>
                          <tr>
                            <td style="text-align:left;">จำนวนเต็ม 3 จำนวนเรียงติดกัน</td>
                            <td>{m("x, x + 1, x + 2")}</td>
                            <td style="text-align:left;">เพิ่มทีละ 1</td>
                          </tr>
                          <tr>
                            <td style="text-align:left;">จำนวนคู่ (หรือจำนวนคี่) 3 จำนวนเรียงติดกัน</td>
                            <td>{m("x, x + 2, x + 4")}</td>
                            <td style="text-align:left;">ทั้งคู่และคี่เรียงติดกันต่างเพิ่มทีละ 2 เหมือนกัน</td>
                          </tr>
                          <tr>
                            <td style="text-align:left;">อีก {m("k")} ปีข้างหน้า &nbsp;/&nbsp; เมื่อ {m("k")} ปีที่แล้ว</td>
                            <td>{m("อายุ + k")} &nbsp;/&nbsp; {m("อายุ − k")}</td>
                            <td style="text-align:left;">เวลาผ่านไปทุกคนอายุเพิ่มหรือลดเท่ากันหมด</td>
                          </tr>
                        </tbody>
                      </table>

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่าง 2.1 · โจทย์จำนวนเต็มคี่เรียงติดกัน</div>
                        <p class="ex-q">ผลบวกของจำนวนเต็มคี่ 3 จำนวนที่เรียงติดกันเท่ากับ 81 จงหาจำนวนที่มากที่สุด</p>
                        <div class="ex-sol">
                          • สมมติจำนวนคี่ทั้งสามคือ {m("x, x + 2, x + 4")} → ตั้งสมการ {m("x + (x + 2) + (x + 4) = 81")}<br>
                          • จะได้ {m("3x + 6 = 81")} → {m("3x = 75")} → {m("x = 25")} (นี่คือจำนวนที่น้อยที่สุด)<br>
                          • โจทย์ถาม <b>จำนวนที่มากที่สุด</b> คือ {m("x + 4 = 25 + 4 = 29")} (ตรวจ: {m("25 + 27 + 29 = 81")})
                          <br><span class="ans-highlight">ตอบ 29</span>
                        </div>
                      </div>

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่าง 2.2 · โจทย์อายุ (ปัจจุบันกับอนาคต)</div>
                        <p class="ex-q">ปัจจุบันพ่ออายุเป็น 3 เท่าของลูก อีก 10 ปีข้างหน้า พ่อจะมีอายุเป็น 2 เท่าของลูก ปัจจุบันลูกอายุกี่ปี</p>
                        <div class="ex-sol">
                          • ปัจจุบัน: ให้ลูกอายุ {m("x")} ปี → พ่ออายุ {m("3x")} ปี &nbsp;|&nbsp; อีก 10 ปีข้างหน้า: ลูก {m("x + 10")} ปี, พ่อ {m("3x + 10")} ปี<br>
                          • ตั้งสมการตามเงื่อนไขอายุอีก 10 ปี: {m("3x + 10 = 2(x + 10)")} → {m("3x + 10 = 2x + 20")} → {m("x = 10")}
                          <br><span class="ans-highlight">ตอบ 10 ปี</span>
                        </div>
                      </div>
                    """,
                },
                {
                    "title": "โจทย์เงินเหรียญ ระยะทาง–อัตราเร็ว และโจทย์ของผสม ม.ต้น",
                    "toc_title": "2.2 โจทย์เงินเหรียญ ระยะทาง–อัตราเร็ว และของผสม",
                    "toc_desc": "หลักการตั้งสมการมูลค่าเหรียญ สูตร s = v × t และสมการความเข้มข้นของผสม",
                    "html": f"""
                      <div class="chapter-hero">
                        <div class="ch-tag">ส่วนที่ 2 · หน้า 2/2</div>
                        <h2 class="ch-title">โจทย์เงินเหรียญ ระยะทาง–อัตราเร็ว และโจทย์ของผสม</h2>
                        <p class="ch-lead">สามแนวโจทย์ยอดนิยมในข้อสอบกลางภาค ปลายภาค และสอบเข้า ม.4 ซึ่งต่างอาศัยสูตรความสัมพันธ์หลักเพียงบรรทัดเดียว</p>
                      </div>

                      <div class="three-col">
                        <div class="mini-rule">
                          <span class="mr-badge">1. เงินเหรียญ</span>
                          <div class="mr-title">มูลค่ารวม = ค่า × จำนวน</div>
                          <p>มีเหรียญสองชนิดรวม {m("N")} เหรียญ ให้ชนิดแรกเป็น {m("x")} เหรียญ อีกชนิดจะเป็น {m("N − x")} เหรียญ แล้วคูณมูลค่าของแต่ละชนิดนำมาบวกกัน</p>
                        </div>
                        <div class="mini-rule">
                          <span class="mr-badge">2. ระยะทาง–อัตราเร็ว</span>
                          <div class="mr-title">{m("s = v × t")}</div>
                          <p><b>สวนทาง/ตรงข้าม:</b> ระยะรวม = {m("s₁ + s₂")}<br>
                          <b>วิ่งตามทัน:</b> ระยะทางของทั้งสองฝ่ายเท่ากัน ({m("s₁ = s₂")}) โดยต้องใช้หน่วยเวลาให้ตรงกัน</p>
                        </div>
                        <div class="mini-rule">
                          <span class="mr-badge">3. ของผสม ม.ต้น</span>
                          <div class="mr-title">เนื้อสาร = ความเข้มข้น × ปริมาณ</div>
                          <p><b>เติมสารบริสุทธิ์:</b> เพิ่มทั้งเนื้อสารและปริมาณรวม<br>
                          <b>เติมน้ำเปล่า:</b> เนื้อสารคงเดิม เพิ่มเฉพาะปริมาณรวม</p>
                        </div>
                      </div>

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่าง 2.3 · โจทย์เงินเหรียญ</div>
                        <p class="ex-q">มีเหรียญ 5 บาทและเหรียญ 10 บาทรวมกัน 22 เหรียญ คิดเป็นเงินทั้งหมด 165 บาท มีเหรียญ 10 บาทกี่เหรียญ</p>
                        <div class="ex-sol">
                          • ให้มีเหรียญ 10 บาทจำนวน {m("x")} เหรียญ → จะมีเหรียญ 5 บาทจำนวน {m("22 − x")} เหรียญ<br>
                          • มูลค่ารวม: {m("10x + 5(22 − x) = 165")} → {m("10x + 110 − 5x = 165")} → {m("5x = 55")} → {m("x = 11")}
                          <br><span class="ans-highlight">ตอบ 11 เหรียญ</span>
                        </div>
                      </div>

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่าง 2.4 · โจทย์ระยะทาง–อัตราเร็ว (เคลื่อนที่ทิศตรงข้าม)</div>
                        <p class="ex-q">รถยนต์สองคันออกจากจุดเดียวกันไปในทิศทางตรงข้ามกัน คันแรกวิ่ง 60 กม./ชม. คันที่สองวิ่ง 75 กม./ชม. นานกี่ชั่วโมงทั้งสองคันจึงจะอยู่ห่างกัน 270 กิโลเมตร</p>
                        <div class="ex-sol">
                          • ให้เวลาที่ผ่านไปเป็น {m("t")} ชั่วโมง → คันแรกได้ระยะ {m("60t")} กม., คันที่สองได้ระยะ {m("75t")} กม.<br>
                          • วิ่งแยกทิศตรงข้ามกัน ระยะห่างคือผลบวก: {m("60t + 75t = 270")} → {m("135t = 270")} → {m("t = 2")} ชั่วโมง
                          <br><span class="ans-highlight">ตอบ 2 ชั่วโมง</span>
                        </div>
                      </div>

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่าง 2.5 · โจทย์ของผสม ม.ต้น (เติมสารบริสุทธิ์)</div>
                        <p class="ex-q">น้ำเกลือเข้มข้น 10% จำนวน 400 กรัม ต้องเติมเกลือบริสุทธิ์ลงไปกี่กรัม เพื่อให้ได้น้ำเกลือเข้มข้น 20%</p>
                        <div class="ex-sol">
                          • เกลือเดิม = {frac("10", "100")}{m(" × 400 = 40")} กรัม • เติมเกลือบริสุทธิ์ {m("x")} กรัม → เกลือใหม่ {m("40 + x")} กรัม, น้ำเกลือรวม {m("400 + x")} กรัม<br>
                          • ตั้งสมการความเข้มข้นใหม่: {frac("40 + x", "400 + x")}{m(" = ")}{frac("20", "100")}{m(" = ")}{frac("1", "5")} → คูณไขว้ได้ {m("5(40 + x) = 400 + x")} → {m("4x = 200")} → {m("x = 50")}
                          <br><span class="ans-highlight">ตอบ 50 กรัม</span>
                        </div>
                      </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 11,
                    "tag": "แปลประโยคคำพูด",
                    "body": "สองเท่าของจำนวนหนึ่งรวมกับ <b>15</b> เท่ากับ <b>43</b> จงหาจำนวนนั้น",
                    "short_ans": "14",
                    "sol_html": (
                        f"<p>ให้จำนวนนั้นคือ {m('x')} → ตั้งสมการได้ {m('2x + 15 = 43')}<br>"
                        f"ย้ายข้างได้ {m('2x = 43 − 15 = 28')} → {m('x = ')}<b>14</b></p>"
                    ),
                },
                {
                    "num": 12,
                    "tag": "จำนวนคู่เรียงติดกัน",
                    "body": "ผลบวกของจำนวนเต็มคู่ 3 จำนวนที่เรียงติดกันเท่ากับ <b>108</b> จงหาจำนวนที่น้อยที่สุด",
                    "short_ans": "34",
                    "sol_html": (
                        f"<p>ให้จำนวนคู่ 3 จำนวนเรียงติดกันคือ {m('x, x + 2, x + 4')}<br>"
                        f"ตั้งสมการ: {m('x + (x + 2) + (x + 4) = 108')} → {m('3x + 6 = 108')} → {m('3x = 102')} → {m('x = ')}<b>34</b></p>"
                    ),
                },
                {
                    "num": 13,
                    "tag": "ความยาวรอบรูปเรขาคณิต",
                    "body": "รูปสี่เหลี่ยมผืนผ้ารูปหนึ่งมีด้านยาวยาวกว่าด้านกว้าง <b>7 เซนติเมตร</b> และมีความยาวรอบรูป <b>54 เซนติเมตร</b> จงหาความกว้างของรูปสี่เหลี่ยมผืนผ้านี้",
                    "short_ans": "10 เซนติเมตร",
                    "sol_html": (
                        f"<p>ให้ความกว้างเป็น {m('w')} ซม. → ความยาวคือ {m('w + 7')} ซม.<br>"
                        f"ความยาวรอบรูป = {m('2(w + w + 7) = 54')} → {m('4w + 14 = 54')} → {m('4w = 40')} → {m('w = ')}<b>10 เซนติเมตร</b></p>"
                    ),
                },
                {
                    "num": 14,
                    "tag": "โจทย์อายุ (อดีต–ปัจจุบัน)",
                    "body": "ปัจจุบันพี่อายุมากกว่าน้อง <b>6 ปี</b> เมื่อ <b>4 ปีที่แล้ว</b> พี่มีอายุเป็น <b>2 เท่า</b> ของน้อง ปัจจุบันพี่อายุกี่ปี",
                    "short_ans": "16 ปี",
                    "sol_html": (
                        f"<p>ให้ปัจจุบันน้องอายุ {m('x')} ปี → พี่อายุ {m('x + 6')} ปี<br>"
                        f"เมื่อ 4 ปีที่แล้ว: น้องอายุ {m('x − 4')} ปี, พี่อายุ {m('(x + 6) − 4 = x + 2')} ปี<br>"
                        f"ตั้งสมการ: {m('x + 2 = 2(x − 4)')} → {m('x + 2 = 2x − 8')} → {m('x = 10')} ปี → ปัจจุบันพี่อายุ {m('10 + 6 = ')}<b>16 ปี</b></p>"
                    ),
                },
                {
                    "num": 15,
                    "tag": "โจทย์เงินเหรียญ",
                    "body": "กระปุกออมสินมีเหรียญ 2 บาทและเหรียญ 5 บาทรวมกัน <b>30 เหรียญ</b> นับเป็นเงินทั้งหมด <b>114 บาท</b> ในกระปุกออมสินมีเหรียญ 5 บาทกี่เหรียญ",
                    "short_ans": "18 เหรียญ",
                    "sol_html": (
                        f"<p>ให้มีเหรียญ 5 บาทจำนวน {m('x')} เหรียญ → เหรียญ 2 บาทจำนวน {m('30 − x')} เหรียญ<br>"
                        f"ตั้งสมการมูลค่ารวม: {m('5x + 2(30 − x) = 114')} → {m('3x + 60 = 114')} → {m('3x = 54')} → {m('x = ')}<b>18 เหรียญ</b></p>"
                    ),
                },
                {
                    "num": 16,
                    "tag": "โจทย์เศษส่วนของจำนวน",
                    "body": f"แนนใช้เงินไป {frac('1', '3')} ของเงินที่มีอยู่ซื้อหนังสือ และใช้ไปอีก {frac('1', '4')} ของเงินที่มีอยู่เดิมซื้ออุปกรณ์การเรียน แล้วเหลือเงินอยู่ <b>250 บาท</b> เดิมแนนมีเงินกี่บาท",
                    "short_ans": "600 บาท",
                    "sol_html": (
                        f"<p>ให้เดิมแนนมีเงิน {m('x')} บาท → ตั้งสมการ: {m('x − ')}{frac('x', '3')}{m(' − ')}{frac('x', '4')}{m(' = 250')}<br>"
                        f"คูณ 12 ตลอด: {m('12x − 4x − 3x = 3,000')} → {m('5x = 3,000')} → {m('x = ')}<b>600 บาท</b></p>"
                    ),
                },
                {
                    "num": 17,
                    "tag": "ระยะทาง (วิ่งสวนทางกัน)",
                    "body": "เมือง A และเมือง B อยู่ห่างกัน <b>330 กิโลเมตร</b> รถเก๋งออกจากเมือง A ด้วยอัตราเร็ว <b>60 กม./ชม.</b> พร้อมกับรถตู้ที่ออกจากเมือง B วิ่งสวนทางมาด้วยอัตราเร็ว <b>50 กม./ชม.</b> ทั้งสองคันจะวิ่งมาพบกันเมื่อเวลาผ่านไปกี่ชั่วโมง",
                    "short_ans": "3 ชั่วโมง",
                    "sol_html": (
                        f"<p>ให้ทั้งสองคันพบกันเมื่อเวลาผ่านไป {m('t')} ชั่วโมง → รถเก๋งวิ่งได้ {m('60t')} กม., รถตู้วิ่งได้ {m('50t')} กม.<br>"
                        f"ระยะทางรวมเท่ากับระยะห่างระหว่างเมือง: {m('60t + 50t = 330')} → {m('110t = 330')} → {m('t = ')}<b>3 ชั่วโมง</b></p>"
                    ),
                },
                {
                    "num": 18,
                    "tag": "ระยะทาง (วิ่งตามทัน)",
                    "body": "ปอขี่จักรยานออกจากบ้านด้วยอัตราเร็ว <b>15 กม./ชม.</b> หลังจากนั้น <b>1 ชั่วโมง</b> พี่ชายขี่รถจักรยานยนต์ออกจากบ้านตามไปในเส้นทางเดียวกันด้วยอัตราเร็ว <b>25 กม./ชม.</b> พี่ชายต้องใช้เวลากี่ชั่วโมงจึงจะตามปอทัน",
                    "short_ans": "1.5 ชั่วโมง",
                    "sol_html": (
                        f"<p>ให้พี่ชายใช้เวลา {m('t')} ชั่วโมง → ปอออกก่อน 1 ชั่วโมง จึงใช้เวลา {m('t + 1')} ชั่วโมง<br>"
                        f"เมื่อตามทัน ระยะทางจากบ้านของทั้งสองคนเท่ากัน: {m('25t = 15(t + 1)')} → {m('25t = 15t + 15')}<br>"
                        f"จะได้ {m('10t = 15')} → {m('t = ')}{frac('15', '10')}{m(' = ')}<b>1.5 ชั่วโมง</b> (หรือ 1 ชั่วโมง 30 นาที)</p>"
                    ),
                },
                {
                    "num": 19,
                    "tag": "ของผสม (เติมน้ำเจือจาง)",
                    "body": "มีน้ำเชื่อมเข้มข้น <b>30%</b> จำนวน <b>200 มิลลิลิตร</b> ต้องเติมน้ำเปล่าลงไปกี่มิลลิลิตร เพื่อให้น้ำเชื่อมเจือจางลงเหลือความเข้มข้น <b>20%</b>",
                    "short_ans": "100 มิลลิลิตร",
                    "sol_html": (
                        f"<p>เนื้อน้ำตาลเดิม = {frac('30', '100')}{m(' × 200 = 60')} มล. • เติมน้ำเปล่า {m('x')} มล. (น้ำตาลคงเดิม ปริมาณรวมเป็น {m('200 + x')} มล.)<br>"
                        f"ตั้งสมการ: {frac('60', '200 + x')}{m(' = ')}{frac('20', '100')}{m(' = ')}{frac('1', '5')} → คูณไขว้ได้ {m('300 = 200 + x')} → {m('x = ')}<b>100 มิลลิลิตร</b></p>"
                    ),
                },
                {
                    "num": 20,
                    "tag": "ของผสมสองความเข้มข้น",
                    "body": "มีแอลกอฮอล์ความเข้มข้น <b>40%</b> และ <b>70%</b> ต้องการนำมาผสมกันให้ได้แอลกอฮอล์ความเข้มข้น <b>50%</b> จำนวน <b>300 มิลลิลิตร</b> จะต้องใช้แอลกอฮอล์ความเข้มข้น 70% กี่มิลลิลิตร",
                    "short_ans": "100 มิลลิลิตร",
                    "sol_html": (
                        f"<p>ให้ใช้แบบ 70% จำนวน {m('x')} มล. → ใช้แบบ 40% จำนวน {m('300 − x')} มล.<br>"
                        f"เนื้อแอลกอฮอล์รวม: {m('0.70x + 0.40(300 − x) = 0.50(300)')}<br>"
                        f"จะได้ {m('0.70x + 120 − 0.40x = 150')} → {m('0.30x = 30')} → {m('x = ')}<b>100 มิลลิลิตร</b></p>"
                    ),
                },
            ],
        },
    ],
}


if __name__ == "__main__":
    verify_all_math()
    print("ALL 20 EXERCISES + WORKED EXAMPLES VERIFIED BY PYTHON ASSERT.")
    info = build_handout_pdf(SPEC, OUTPUT_PDF)
    print("BUILD COMPLETE:", info)
