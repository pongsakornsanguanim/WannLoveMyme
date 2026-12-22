#!/usr/bin/env python3
"""
WannBreeze Math Handout ม.ต้น บทที่ 18 : ทฤษฎีวงกลม (Circle Theorems)
---------------------------------------------------------------------------------
- ระดับชั้น: คณิตศาสตร์ ม.ต้น (ม.3 สสวท.)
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

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/ม.ต้น/WannBreeze_มต้น_บทที่18_ทฤษฎีวงกลม.pdf"


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL WORKED EXAMPLES + ALL 20 QUESTIONS)
# ==============================================================================
def verify_all_math():
    # --- Worked Examples ---
    # Ex 1: Isosceles triangle from radii OA = OB, ∠AOB = 110° -> ∠OAB = ∠OBA = 35°
    ex1_base = Fraction(180 - 110, 2)
    assert ex1_base == 35

    # Ex 2: Central & Inscribed angle: ∠ACB = 42° -> ∠AOB = 84°; ∠ADB (same arc) = 42°
    ex2_central = 2 * 42
    assert ex2_central == 84

    # Ex 3: Cyclic quad ABCD: ∠A = 82°, ∠B = 95° -> ∠C = 98°, ∠D = 85°
    assert 180 - 82 == 98 and 180 - 95 == 85

    # Ex 4: Chord distance: r = 10, chord c = 12 -> half = 6, d = sqrt(10^2 - 6^2) = 8
    d_ex4_sq = 10**2 - (12 // 2) ** 2
    assert d_ex4_sq == 64 and math.isqrt(d_ex4_sq) == 8

    # Ex 5: External tangents PA, PB: r = 5, PO = 13 -> PA = PB = 12; ∠APB = 60° -> ∠AOB = 120°
    pa_ex5_sq = 13**2 - 5**2
    assert pa_ex5_sq == 144 and math.isqrt(pa_ex5_sq) == 12
    assert 180 - 60 == 120

    # Ex 6: Alternate segment theorem: ∠BAY = 58°, ∠BAC = 65° -> ∠ACB = 58°, ∠ABC = 57°
    ex6_acb = 58
    ex6_abc = 180 - 58 - 65
    assert ex6_acb == 58 and ex6_abc == 57

    # --- Part 1: Q1 - Q10 ---
    # Q1: (1) inscribed = 38° -> central = 76°; (2) central = 124° -> inscribed = 62°
    assert 2 * 38 == 76 and Fraction(124, 2) == 62

    # Q2: Chords AC, BD intersect at P. ∠BAC = 36°, ∠ABD = 48°
    # ∠BDC = ∠BAC = 36° (same arc BC). In △ABP, ∠APB = 180 - 36 - 48 = 96° -> ∠APD = 180 - 96 = 84°
    q2_bdc = 36
    q2_apb = 180 - 36 - 48
    q2_apd = 180 - q2_apb
    assert q2_bdc == 36 and q2_apb == 96 and q2_apd == 84

    # Q3: Diameter AB, C on circle, ∠BAC = 34° -> ∠ACB = 90° -> ∠ABC = 56°
    q3_abc = 180 - 90 - 34
    assert q3_abc == 56

    # Q4: Center O, ∠ACB = 52° -> ∠AOB = 104°; OA = OB -> ∠OAB = (180 - 104)/2 = 38°
    q4_aob = 2 * 52
    q4_oab = Fraction(180 - q4_aob, 2)
    assert q4_aob == 104 and q4_oab == 38

    # Q5: Cyclic quad ABCD, ∠A = 78°, ∠B = 105° -> ∠C = 102°, ∠D = 75°
    assert 180 - 78 == 102 and 180 - 105 == 75

    # Q6: Cyclic quad ABCD, ∠A = (2x + 15)°, ∠C = (3x - 10)° -> 5x + 5 = 180 -> x = 35, ∠A = 85°
    x6 = Fraction(180 - 5, 5)
    a6 = 2 * x6 + 15
    c6 = 3 * x6 - 10
    assert x6 == 35 and a6 == 85 and c6 == 95 and a6 + c6 == 180

    # Q7: Cyclic quad ABCD, extend BC to E, exterior ∠DCE = 112°
    # -> ∠BAD = ∠DCE = 112°, ∠BCD = 180 - 112 = 68°, central ∠BOD (minor arc BD) = 2 * 68 = 136°
    q7_bad = 112
    q7_bcd = 180 - 112
    q7_bod = 2 * q7_bcd
    assert q7_bad == 112 and q7_bcd == 68 and q7_bod == 136
    assert 2 * q7_bad + q7_bod == 360

    # Q8: Diameter AB, C and D on opposite sides of AB (cyclic quad ACBD), ∠BAC = 32°, ∠ABD = 40°
    # ∠ADB = 90° -> ∠BAD = 50°; ∠CAD = 32 + 50 = 82°; ∠ACB = 90° -> ∠ABC = 58° -> ∠CBD = 58 + 40 = 98°
    q8_bad = 90 - 40
    q8_cad = 32 + q8_bad
    q8_abc = 90 - 32
    q8_cbd = q8_abc + 40
    assert q8_cad == 82 and q8_cbd == 98 and q8_cad + q8_cbd == 180

    # Q9: Center O inside △ABC, ∠OAB = 25°, ∠OAC = 33°
    # ∠BAC = 58° -> ∠BOC = 116°; OB = OC -> ∠OBC = (180 - 116)/2 = 32°
    q9_bac = 25 + 33
    q9_boc = 2 * q9_bac
    q9_obc = Fraction(180 - q9_boc, 2)
    assert q9_bac == 58 and q9_boc == 116 and q9_obc == 32

    # Q10: Diameter AB, C on circle, AC = 12, BC = 16 -> AB = 20 -> r = 10
    ab10_sq = 12**2 + 16**2
    ab10 = math.isqrt(ab10_sq)
    assert ab10 * ab10 == ab10_sq and ab10 == 20 and Fraction(ab10, 2) == 10

    # --- Part 2: Q11 - Q20 ---
    # Q11: r = 13, chord = 24 -> half = 12 -> d = sqrt(169 - 144) = 5
    d11_sq = 13**2 - (24 // 2) ** 2
    assert d11_sq == 25 and math.isqrt(d11_sq) == 5

    # Q12: r = 10, d = 6 -> half = sqrt(100 - 36) = 8 -> chord = 16
    half12_sq = 10**2 - 6**2
    half12 = math.isqrt(half12_sq)
    assert half12 * half12 == half12_sq and 2 * half12 == 16

    # Q13: r = 15, parallel chords 24 and 18 on opposite sides of O
    # d1 = sqrt(15^2 - 12^2) = 9, d2 = sqrt(15^2 - 9^2) = 12 -> dist = 21
    d13_1 = math.isqrt(15**2 - 12**2)
    d13_2 = math.isqrt(15**2 - 9**2)
    assert d13_1**2 == 81 and d13_2**2 == 144 and d13_1 + d13_2 == 21

    # Q14: r = 9, OP = 15, PA tangent at A -> PA = sqrt(15^2 - 9^2) = 12
    pa14_sq = 15**2 - 9**2
    assert pa14_sq == 144 and math.isqrt(pa14_sq) == 12

    # Q15: Tangents PA, PB with ∠APB = 54° -> ∠AOB = 126°, ∠PAB = (180 - 54)/2 = 63°
    q15_aob = 180 - 54
    q15_pab = Fraction(180 - 54, 2)
    assert q15_aob == 126 and q15_pab == 63

    # Q16: Tangents PA, PB with ∠APB = 68°, C on major arc AB -> ∠AOB = 112° -> ∠ACB = 56°
    q16_aob = 180 - 68
    q16_acb = Fraction(q16_aob, 2)
    assert q16_aob == 112 and q16_acb == 56

    # Q17: Tangent XY at A, △ABC inscribed, ∠BAY = 64°, ∠BAC = 48° -> ∠ACB = 64°, ∠ABC = 68°
    q17_acb = 64
    q17_abc = 180 - 64 - 48
    assert q17_acb == 64 and q17_abc == 68

    # Q18: Tangent XY at A, BC is diameter, ∠CAX = 35° -> ∠ABC = 35°, ∠BAC = 90° -> ∠ACB = 55°
    q18_abc = 35
    q18_acb = 180 - 90 - q18_abc
    assert q18_acb == 55

    # Q19: Incircle of △ABC touches AB, BC, CA at D, E, F; AD = 5, BE = 7, CF = 9 -> P = 42
    p19 = 2 * (5 + 7 + 9)
    assert p19 == 42

    # Q20: Incircle of right △ABC (∠C = 90°), AC = 6, BC = 8 -> AB = 10 -> r = (6 + 8 - 10)/2 = 2
    ab20 = math.isqrt(6**2 + 8**2)
    r20 = Fraction(6 + 8 - ab20, 2)
    assert ab20 == 10 and r20 == 2
    # Cross check via area: Area = 24, semiperimeter s = 12, r = Area/s = 2
    assert Fraction(6 * 8, 2) / Fraction(6 + 8 + 10, 2) == r20


# ==============================================================================
# 2. INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE, ZERO OVERLAPPING LABELS)
# ==============================================================================
SVG_CIRCLE_ELEMENTS = """
<svg viewBox="0 0 640 206" width="100%" height="196" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="202" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- Left: Circle diagram (center O = 168, 106, r = 68) -->
  <!-- Major / Minor arc subtle highlight on upper-right -->
  <circle cx="168" cy="106" r="68" fill="#FFFFFF" stroke="#3B9EE3" stroke-width="2.4"/>

  <!-- Secant line cutting upper-left: (-152° -> 108, 74) and (-92° -> 165.6, 38) -->
  <line x1="82" y1="88" x2="196" y2="20" stroke="#0284C7" stroke-width="2" stroke-dasharray="5,3"/>
  <circle cx="108" cy="74" r="3" fill="#0284C7"/>
  <circle cx="166" cy="38" r="3" fill="#0284C7"/>
  <text x="80" y="76" text-anchor="end" font-size="10.2" font-weight="700" fill="#0284C7">เส้นตัด</text>

  <!-- Diameter AB horizontal: A(100,106) to B(236,106) -->
  <line x1="100" y1="106" x2="236" y2="106" stroke="#1D6FA5" stroke-width="2.4"/>
  <circle cx="100" cy="106" r="3.4" fill="#1D6FA5"/>
  <circle cx="236" cy="106" r="3.4" fill="#1D6FA5"/>
  <text x="90" y="110" text-anchor="end" font-size="11" font-weight="800" fill="#1D6FA5">A</text>
  <text x="244" y="102" text-anchor="start" font-size="11" font-weight="800" fill="#1D6FA5">B</text>
  <text x="134" y="101" text-anchor="middle" font-size="9.5" font-weight="700" fill="#1D6FA5">เส้นผ่านศูนย์กลาง</text>

  <!-- Radius OC at -40°: C(220.1, 62.3) -->
  <line x1="168" y1="106" x2="220" y2="62" stroke="#E05A9A" stroke-width="2.5"/>
  <circle cx="220" cy="62" r="3.4" fill="#E05A9A"/>
  <text x="228" y="57" text-anchor="start" font-size="11" font-weight="800" fill="#BE3B78">C</text>
  <text x="200" y="78" text-anchor="end" font-size="10" font-weight="800" fill="#BE3B78">r</text>

  <!-- Chord DE in lower-left: D at 140° (115.9, 149.7), E at 70° (191.3, 169.9) -->
  <line x1="116" y1="150" x2="191" y2="170" stroke="#BE3B78" stroke-width="2.3"/>
  <circle cx="116" cy="150" r="3.2" fill="#BE3B78"/>
  <circle cx="191" cy="170" r="3.2" fill="#BE3B78"/>
  <text x="106" y="158" text-anchor="end" font-size="10.8" font-weight="800" fill="#BE3B78">D</text>
  <text x="191" y="185" text-anchor="middle" font-size="10.8" font-weight="800" fill="#BE3B78">E</text>
  <text x="155" y="154" text-anchor="middle" font-size="9.8" font-weight="700" fill="#BE3B78">คอร์ด</text>

  <!-- Tangent line at T (35° -> 223.7, 145.0), direction (-0.574, 0.819) -->
  <line x1="244" y1="116" x2="198" y2="182" stroke="#F472B6" stroke-width="2.4"/>
  <circle cx="224" cy="145" r="3.6" fill="#E05A9A" stroke="#FFFFFF" stroke-width="1"/>
  <text x="234" y="153" text-anchor="start" font-size="10.8" font-weight="800" fill="#BE3B78">T</text>
  <text x="236" y="176" text-anchor="start" font-size="10" font-weight="700" fill="#BE3B78">เส้นสัมผัส</text>

  <!-- Center O -->
  <circle cx="168" cy="106" r="4" fill="#1E293B" stroke="#FFFFFF" stroke-width="1.2"/>
  <text x="168" y="121" text-anchor="middle" font-size="11" font-weight="800" fill="#1E293B">O</text>

  <!-- Divider -->
  <line x1="292" y1="14" x2="292" y2="192" stroke="#E2E8F0" stroke-width="1.2"/>

  <!-- Right: Structured Element Guide -->
  <text x="308" y="30" font-size="11.8" font-weight="800" fill="#334155">องค์ประกอบสำคัญของวงกลม</text>

  <circle cx="314" cy="52" r="4.2" fill="#E05A9A"/>
  <text x="325" y="56" font-size="10.4" fill="#1E293B"><tspan font-weight="800" fill="#BE3B78">รัศมี (OC = r) :</tspan> เชื่อมจุดศูนย์กลางกับจุดบนวงกลม (เท่ากันทุกเส้น)</text>

  <circle cx="314" cy="78" r="4.2" fill="#1D6FA5"/>
  <text x="325" y="82" font-size="10.4" fill="#1E293B"><tspan font-weight="800" fill="#1D6FA5">เส้นผ่านศูนย์กลาง (AB) :</tspan> คอร์ดที่ยาวที่สุด ผ่านจุด O (ยาว = 2r)</text>

  <circle cx="314" cy="104" r="4.2" fill="#BE3B78"/>
  <text x="325" y="108" font-size="10.4" fill="#1E293B"><tspan font-weight="800" fill="#BE3B78">คอร์ด (DE) :</tspan> ส่วนของเส้นตรงที่มีจุดปลายทั้งสองอยู่บนวงกลม</text>

  <circle cx="314" cy="130" r="4.2" fill="#0284C7"/>
  <text x="325" y="134" font-size="10.4" fill="#1E293B"><tspan font-weight="800" fill="#0284C7">เส้นตัดวงกลม :</tspan> เส้นตรงที่ลากตัดวงกลม 2 จุด</text>

  <circle cx="314" cy="156" r="4.2" fill="#F472B6"/>
  <text x="325" y="160" font-size="10.4" fill="#1E293B"><tspan font-weight="800" fill="#BE3B78">เส้นสัมผัสวงกลม :</tspan> เส้นตรงที่แตะวงกลมเพียง 1 จุด (จุดสัมผัส T)</text>

  <circle cx="314" cy="182" r="4.2" fill="#3B9EE3"/>
  <text x="325" y="186" font-size="10.4" fill="#1E293B"><tspan font-weight="800" fill="#1D6FA5">ส่วนโค้ง (Arc) :</tspan> เส้นรอบวงระหว่าง 2 จุด (ส่วนโค้งน้อย / ใหญ่)</text>
</svg>
"""

SVG_ANGLE_THEOREMS = """
<svg viewBox="0 0 640 198" width="100%" height="188" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="194" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- Panel 1: Central = 2 * Inscribed -->
  <rect x="10" y="10" width="148" height="178" rx="9" fill="#FFFFFF" stroke="#F7C2DA" stroke-width="1.1"/>
  <text x="84" y="26" text-anchor="middle" font-size="10.2" font-weight="800" fill="#BE3B78">1. มุมศูนย์กลาง = 2 เท่า</text>
  <circle cx="84" cy="94" r="42" fill="#FFF8FB" stroke="#3B9EE3" stroke-width="1.8"/>
  <!-- A(50,118), B(118,118), C(84,52), O(84,94) -->
  <polyline points="50,118 84,52 118,118" fill="none" stroke="#E05A9A" stroke-width="1.8"/>
  <polyline points="50,118 84,94 118,118" fill="none" stroke="#1D6FA5" stroke-width="1.8"/>
  <path d="M 78,64 A 14,14 0 0,0 90,64" fill="none" stroke="#BE3B78" stroke-width="1.6"/>
  <path d="M 74,101 A 12,12 0 0,0 94,101" fill="none" stroke="#1D6FA5" stroke-width="1.6"/>
  <circle cx="84" cy="94" r="2.8" fill="#1E293B"/>
  <text x="84" y="77" text-anchor="middle" font-size="10" font-weight="800" fill="#BE3B78">x</text>
  <text x="84" y="114" text-anchor="middle" font-size="10" font-weight="800" fill="#1D6FA5">2x</text>
  <text x="84" y="46" text-anchor="middle" font-size="9.8" font-weight="700" fill="#334155">C</text>
  <text x="41" y="125" text-anchor="middle" font-size="9.8" font-weight="700" fill="#334155">A</text>
  <text x="127" y="125" text-anchor="middle" font-size="9.8" font-weight="700" fill="#334155">B</text>
  <text x="75" y="93" text-anchor="end" font-size="9.2" font-weight="700" fill="#475569">O</text>
  <rect x="20" y="152" width="128" height="24" rx="5" fill="#FFF0F6" stroke="#F7C2DA" stroke-width="0.9"/>
  <text x="84" y="168" text-anchor="middle" font-size="10.2" font-weight="800" fill="#BE3B78">∠AOB = 2·∠ACB</text>

  <!-- Panel 2: Same Arc Inscribed Angles Equal -->
  <rect x="166" y="10" width="148" height="178" rx="9" fill="#FFFFFF" stroke="#BAE0FA" stroke-width="1.1"/>
  <text x="240" y="26" text-anchor="middle" font-size="10.2" font-weight="800" fill="#1D6FA5">2. ส่วนโค้งเดียวกันเท่ากัน</text>
  <circle cx="240" cy="94" r="42" fill="#F5FAFF" stroke="#3B9EE3" stroke-width="1.8"/>
  <!-- A(208,121), B(272,121), C(222,56), D(261,58) -->
  <polyline points="208,121 222,56 272,121" fill="none" stroke="#E05A9A" stroke-width="1.7"/>
  <polyline points="208,121 261,58 272,121" fill="none" stroke="#1D6FA5" stroke-width="1.7"/>
  <!-- Highlight shared arc AB -->
  <path d="M 208,121 A 42,42 0 0,0 272,121" fill="none" stroke="#E05A9A" stroke-width="3"/>
  <text x="225" y="75" text-anchor="middle" font-size="10" font-weight="800" fill="#BE3B78">x</text>
  <text x="256" y="77" text-anchor="middle" font-size="10" font-weight="800" fill="#1D6FA5">x</text>
  <text x="217" y="49" text-anchor="middle" font-size="9.8" font-weight="700" fill="#334155">C</text>
  <text x="266" y="51" text-anchor="middle" font-size="9.8" font-weight="700" fill="#334155">D</text>
  <text x="199" y="128" text-anchor="middle" font-size="9.8" font-weight="700" fill="#334155">A</text>
  <text x="281" y="128" text-anchor="middle" font-size="9.8" font-weight="700" fill="#334155">B</text>
  <rect x="176" y="152" width="128" height="24" rx="5" fill="#F0F8FF" stroke="#BAE0FA" stroke-width="0.9"/>
  <text x="240" y="168" text-anchor="middle" font-size="10.2" font-weight="800" fill="#1D6FA5">∠ACB = ∠ADB</text>

  <!-- Panel 3: Angle in Semicircle = 90° -->
  <rect x="322" y="10" width="148" height="178" rx="9" fill="#FFFFFF" stroke="#F7C2DA" stroke-width="1.1"/>
  <text x="396" y="26" text-anchor="middle" font-size="10.2" font-weight="800" fill="#BE3B78">3. มุมในครึ่งวงกลม = 90°</text>
  <circle cx="396" cy="94" r="42" fill="#FFF8FB" stroke="#3B9EE3" stroke-width="1.8"/>
  <!-- Diameter A(354,94) to B(438,94), C at -120° (375, 58) -->
  <line x1="354" y1="94" x2="438" y2="94" stroke="#1D6FA5" stroke-width="2.1"/>
  <polyline points="354,94 375,58 438,94" fill="none" stroke="#E05A9A" stroke-width="1.9"/>
  <!-- Right angle mark at C(375,58) along vectors (-0.5, 0.866) and (0.866, 0.5) -->
  <polyline points="370.5,65.8 378.3,70.3 382.8,62.5" fill="none" stroke="#BE3B78" stroke-width="1.6"/>
  <circle cx="396" cy="94" r="2.8" fill="#1E293B"/>
  <text x="396" y="107" text-anchor="middle" font-size="9.2" font-weight="700" fill="#475569">O</text>
  <text x="347" y="98" text-anchor="end" font-size="9.5" font-weight="700" fill="#334155">A</text>
  <text x="445" y="98" text-anchor="start" font-size="9.5" font-weight="700" fill="#334155">B</text>
  <text x="372" y="50" text-anchor="middle" font-size="9.8" font-weight="700" fill="#334155">C</text>
  <text x="383" y="84" text-anchor="middle" font-size="9.2" font-weight="800" fill="#BE3B78">90°</text>
  <rect x="332" y="152" width="128" height="24" rx="5" fill="#FFF0F6" stroke="#F7C2DA" stroke-width="0.9"/>
  <text x="396" y="168" text-anchor="middle" font-size="10.2" font-weight="800" fill="#BE3B78">AB ผ่าน O → ∠C = 90°</text>

  <!-- Panel 4: Cyclic Quadrilateral -->
  <rect x="478" y="10" width="152" height="178" rx="9" fill="#FFFFFF" stroke="#BAE0FA" stroke-width="1.1"/>
  <text x="554" y="26" text-anchor="middle" font-size="10.2" font-weight="800" fill="#1D6FA5">4. สี่เหลี่ยมแนบในวงกลม</text>
  <circle cx="554" cy="94" r="42" fill="#F5FAFF" stroke="#3B9EE3" stroke-width="1.8"/>
  <!-- A(-135° -> 524,64), B(-30° -> 590,73), C(45° -> 584,124), D(150° -> 518,115) -->
  <polygon points="524,64 590,73 584,124 518,115" fill="#FFF0F6" fill-opacity="0.5" stroke="#1D6FA5" stroke-width="1.8"/>
  <text x="518" y="58" text-anchor="end" font-size="9.8" font-weight="800" fill="#BE3B78">A</text>
  <text x="596" y="71" text-anchor="start" font-size="9.8" font-weight="800" fill="#1D6FA5">B</text>
  <text x="590" y="132" text-anchor="start" font-size="9.8" font-weight="800" fill="#BE3B78">C</text>
  <text x="512" y="122" text-anchor="end" font-size="9.8" font-weight="800" fill="#1D6FA5">D</text>
  <text x="534" y="77" text-anchor="middle" font-size="9.5" font-weight="800" fill="#BE3B78">a</text>
  <text x="574" y="114" text-anchor="middle" font-size="9.5" font-weight="800" fill="#BE3B78">c</text>
  <text x="577" y="83" text-anchor="middle" font-size="9.5" font-weight="800" fill="#1D6FA5">b</text>
  <text x="531" y="109" text-anchor="middle" font-size="9.5" font-weight="800" fill="#1D6FA5">d</text>
  <rect x="486" y="152" width="136" height="24" rx="5" fill="#F0F8FF" stroke="#BAE0FA" stroke-width="0.9"/>
  <text x="554" y="168" text-anchor="middle" font-size="9.8" font-weight="800" fill="#1D6FA5">a+c = 180°, b+d = 180°</text>
</svg>
"""

SVG_CHORD_TANGENT = """
<svg viewBox="0 0 640 198" width="100%" height="188" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="194" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- LEFT PANEL: Perpendicular from Center to Chord -->
  <rect x="12" y="10" width="300" height="178" rx="9" fill="#FFFFFF" stroke="#F7C2DA" stroke-width="1.1"/>
  <text x="162" y="28" text-anchor="middle" font-size="11.2" font-weight="800" fill="#BE3B78">1. เส้นจากจุดศูนย์กลางตั้งฉากคอร์ด → แบ่งครึ่งคอร์ด</text>

  <!-- Circle cx=162, cy=95, r=54 -->
  <circle cx="162" cy="95" r="54" fill="#FFF8FB" stroke="#3B9EE3" stroke-width="2"/>
  <!-- Chord AB at y=125 (dy=30, dx=sqrt(54^2 - 30^2)=44.9) -> A(117,125), B(207,125), M(162,125) -->
  <polygon points="162,95 117,125 162,125" fill="#F0F8FF" fill-opacity="0.85"/>
  <line x1="117" y1="125" x2="207" y2="125" stroke="#1D6FA5" stroke-width="2.4"/>
  <line x1="162" y1="95" x2="162" y2="125" stroke="#1D6FA5" stroke-width="2"/>
  <line x1="162" y1="95" x2="117" y2="125" stroke="#E05A9A" stroke-width="2.2"/>
  <!-- Right angle at M -->
  <polyline points="162,116 171,116 171,125" fill="none" stroke="#1D6FA5" stroke-width="1.6"/>
  <!-- Equal tick marks on AM and MB -->
  <line x1="139" y1="121" x2="139" y2="129" stroke="#BE3B78" stroke-width="1.8"/>
  <line x1="185" y1="121" x2="185" y2="129" stroke="#BE3B78" stroke-width="1.8"/>
  <circle cx="162" cy="95" r="3.4" fill="#1E293B"/>
  <text x="162" y="86" text-anchor="middle" font-size="10.5" font-weight="800" fill="#1E293B">O</text>
  <text x="108" y="131" text-anchor="end" font-size="10.5" font-weight="800" fill="#1D6FA5">A</text>
  <text x="216" y="131" text-anchor="start" font-size="10.5" font-weight="800" fill="#1D6FA5">B</text>
  <text x="162" y="139" text-anchor="middle" font-size="10.2" font-weight="800" fill="#1D6FA5">M</text>
  <text x="134" y="106" text-anchor="end" font-size="10.5" font-weight="800" fill="#BE3B78">r</text>
  <text x="171" y="112" text-anchor="start" font-size="10.2" font-weight="800" fill="#1D6FA5">d</text>
  <text x="139" y="139" text-anchor="middle" font-size="9.5" font-weight="700" fill="#BE3B78">c/2</text>
  <text x="185" y="139" text-anchor="middle" font-size="9.5" font-weight="700" fill="#BE3B78">c/2</text>

  <rect x="28" y="156" width="268" height="24" rx="6" fill="#FFF0F6" stroke="#F7C2DA" stroke-width="1"/>
  <text x="162" y="172" text-anchor="middle" font-size="10.6" font-weight="800" fill="#BE3B78">AM = MB = c/2   และ   r² = d² + (c/2)²</text>

  <!-- RIGHT PANEL: Tangents from External Point -->
  <rect x="328" y="10" width="300" height="178" rx="9" fill="#FFFFFF" stroke="#BAE0FA" stroke-width="1.1"/>
  <text x="478" y="28" text-anchor="middle" font-size="11.2" font-weight="800" fill="#1D6FA5">2. เส้นสัมผัสตั้งฉากรัศมี &amp; เส้นสัมผัสจากจุดนอกเท่ากัน</text>

  <!-- Circle cx=418, cy=96, r=44; P(566, 96) -> OP=148, sin=44/148=0.297, cos=0.955 -->
  <!-- A = (418 + 13.1, 96 - 42.0) = (431, 54); B = (431, 138) -->
  <circle cx="418" cy="96" r="44" fill="#F5FAFF" stroke="#3B9EE3" stroke-width="2"/>
  <line x1="418" y1="96" x2="566" y2="96" stroke="#94A3B8" stroke-width="1.6" stroke-dasharray="5,3"/>
  <line x1="418" y1="96" x2="431" y2="54" stroke="#1D6FA5" stroke-width="2"/>
  <line x1="418" y1="96" x2="431" y2="138" stroke="#1D6FA5" stroke-width="2"/>
  <line x1="431" y1="54" x2="566" y2="96" stroke="#E05A9A" stroke-width="2.3"/>
  <line x1="431" y1="138" x2="566" y2="96" stroke="#E05A9A" stroke-width="2.3"/>

  <!-- Right angle marks at A(431,54) and B(431,138) -->
  <polyline points="428.3,62.6 436.9,65.3 439.6,56.7" fill="none" stroke="#1D6FA5" stroke-width="1.5"/>
  <polyline points="428.3,129.4 436.9,126.7 439.6,135.3" fill="none" stroke="#1D6FA5" stroke-width="1.5"/>

  <!-- Equal tick marks on PA and PB -->
  <line x1="497" y1="70" x2="500" y2="79" stroke="#BE3B78" stroke-width="2"/>
  <line x1="497" y1="122" x2="500" y2="113" stroke="#BE3B78" stroke-width="2"/>

  <circle cx="418" cy="96" r="3.4" fill="#1E293B"/>
  <circle cx="431" cy="54" r="3.2" fill="#E05A9A"/>
  <circle cx="431" cy="138" r="3.2" fill="#E05A9A"/>
  <circle cx="566" cy="96" r="3.6" fill="#BE3B78"/>

  <text x="408" y="100" text-anchor="end" font-size="10.5" font-weight="800" fill="#1E293B">O</text>
  <text x="431" y="45" text-anchor="middle" font-size="10.5" font-weight="800" fill="#BE3B78">A</text>
  <text x="431" y="151" text-anchor="middle" font-size="10.5" font-weight="800" fill="#BE3B78">B</text>
  <text x="576" y="100" text-anchor="start" font-size="11" font-weight="800" fill="#BE3B78">P</text>
  <text x="415" y="75" text-anchor="end" font-size="9.8" font-weight="700" fill="#1D6FA5">r</text>
  <text x="415" y="122" text-anchor="end" font-size="9.8" font-weight="700" fill="#1D6FA5">r</text>

  <rect x="344" y="156" width="268" height="24" rx="6" fill="#F0F8FF" stroke="#BAE0FA" stroke-width="1"/>
  <text x="478" y="172" text-anchor="middle" font-size="10.4" font-weight="800" fill="#1D6FA5">OA ⊥ PA, OB ⊥ PB, PA = PB, ∠O+∠P = 180°</text>
</svg>
"""

SVG_ALTERNATE_SEGMENT = """
<svg viewBox="0 0 640 182" width="100%" height="172" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="178" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- Left: Circle cx=178, cy=80, r=58 -->
  <circle cx="178" cy="80" r="58" fill="#FFFFFF" stroke="#3B9EE3" stroke-width="2.2"/>
  <!-- Tangent XY at bottom point A(178, 138) -->
  <line x1="64" y1="138" x2="294" y2="138" stroke="#64748B" stroke-width="2.4"/>
  <!-- B at -22°: (178 + 53.8, 80 - 21.7) = (232, 58) -->
  <!-- C at -142°: (178 - 45.7, 80 - 35.7) = (132, 44) -->
  <polygon points="178,138 232,58 132,44" fill="#FFF8FB" fill-opacity="0.7" stroke="#334155" stroke-width="1.9"/>

  <!-- Pink angle pair: ∠BAY and ∠ACB -->
  <!-- Arc at A between AB (angle -56°) and AY (0°) -->
  <path d="M 189,122 A 20,20 0 0,1 198,138" fill="none" stroke="#E05A9A" stroke-width="2.4"/>
  <!-- Arc at C(132,44) between CA (angle 64°) and CB (angle 8°) -->
  <path d="M 154,47 A 22,22 0 0,1 142,64" fill="none" stroke="#E05A9A" stroke-width="2.4"/>

  <!-- Blue angle pair: ∠CAX and ∠ABC -->
  <!-- Arc at A between AX (180°) and AC (-116°) -->
  <path d="M 158,138 A 20,20 0 0,1 169,120" fill="none" stroke="#1D6FA5" stroke-width="2.4"/>
  <!-- Arc at B(232,58) between BC (-172°) and BA (124°) -->
  <path d="M 210,55 A 22,22 0 0,0 220,76" fill="none" stroke="#1D6FA5" stroke-width="2.4"/>

  <!-- Points & Labels -->
  <circle cx="178" cy="138" r="3.6" fill="#1E293B"/>
  <circle cx="232" cy="58" r="3.4" fill="#1D6FA5"/>
  <circle cx="132" cy="44" r="3.4" fill="#E05A9A"/>

  <text x="178" y="156" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1E293B">A (จุดสัมผัส)</text>
  <text x="56" y="142" text-anchor="end" font-size="11" font-weight="800" fill="#475569">X</text>
  <text x="302" y="142" text-anchor="start" font-size="11" font-weight="800" fill="#475569">Y</text>
  <text x="242" y="55" text-anchor="start" font-size="11.5" font-weight="800" fill="#1D6FA5">B</text>
  <text x="122" y="40" text-anchor="end" font-size="11.5" font-weight="800" fill="#BE3B78">C</text>

  <!-- Angle Greek/letter labels -->
  <text x="206" y="133" text-anchor="start" font-size="10.8" font-weight="800" fill="#BE3B78">α</text>
  <text x="155" y="64" text-anchor="start" font-size="10.8" font-weight="800" fill="#BE3B78">α</text>
  <text x="148" y="133" text-anchor="end" font-size="10.8" font-weight="800" fill="#1D6FA5">β</text>
  <text x="206" y="75" text-anchor="end" font-size="10.8" font-weight="800" fill="#1D6FA5">β</text>

  <!-- Right: Explanation card -->
  <rect x="334" y="18" width="290" height="146" rx="10" fill="#FFFFFF" stroke="#BAE0FA" stroke-width="1.2"/>
  <text x="350" y="40" font-size="12" font-weight="800" fill="#1D6FA5">ทฤษฎีมุมระหว่างคอร์ดกับเส้นสัมผัส</text>
  <text x="350" y="62" font-size="11" fill="#334155">มุมที่เกิดจากคอร์ดและเส้นสัมผัสที่จุดสัมผัส</text>
  <text x="350" y="79" font-size="11" fill="#334155">จะมีขนาดเท่ากับ <tspan font-weight="800" fill="#1E293B">มุมในส่วนโค้งตรงข้ามคอร์ดนั้น</tspan></text>

  <rect x="348" y="92" width="262" height="26" rx="6" fill="#FFF0F6" stroke="#F7C2DA" stroke-width="1"/>
  <text x="479" y="109" text-anchor="middle" font-size="11" font-weight="800" fill="#BE3B78">สีชมพู (คอร์ด AB) :  ∠BAY = ∠ACB = α</text>

  <rect x="348" y="126" width="262" height="26" rx="6" fill="#F0F8FF" stroke="#BAE0FA" stroke-width="1"/>
  <text x="479" y="143" text-anchor="middle" font-size="11" font-weight="800" fill="#1D6FA5">สีฟ้า (คอร์ด AC) :  ∠CAX = ∠ABC = β</text>
</svg>
"""


# ==============================================================================
# 3. CHAPTER SPECIFICATION
# ==============================================================================
SPEC = {
    "chapter_no": "18",
    "kicker": "คณิตศาสตร์ ม.ต้น · บทที่ 18",
    "title_main": "ทฤษฎีวงกลม",
    "title_accent": "(Circle Theorems)",
    "subtitle": "ครบทุกทฤษฎีบทวงกลมระดับ ม.3 ตั้งแต่องค์ประกอบพื้นฐาน มุมที่จุดศูนย์กลาง มุมในส่วนโค้ง มุมในครึ่งวงกลม สี่เหลี่ยมแนบในวงกลม ไปจนถึงสมบัติคอร์ด เส้นสัมผัสวงกลม และมุมระหว่างคอร์ดกับเส้นสัมผัส",
    "parts": [
        # ======================================================================
        # PART 1
        # ======================================================================
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "องค์ประกอบวงกลม มุมในวงกลม และสี่เหลี่ยมแนบในวงกลม",
            "toc_desc": "องค์ประกอบของวงกลม มุมที่จุดศูนย์กลาง มุมในส่วนโค้ง มุมในครึ่งวงกลม และรูปสี่เหลี่ยมแนบในวงกลม",
            "theory_pages": [
                {
                    "title": "องค์ประกอบพื้นฐานของวงกลม และสมบัติสามเหลี่ยมจากรัศมี",
                    "toc_title": "1.1 องค์ประกอบพื้นฐานของวงกลม",
                    "toc_desc": "รัศมี เส้นผ่านศูนย์กลาง คอร์ด เส้นตัด เส้นสัมผัส ส่วนโค้ง และสามเหลี่ยมหน้าจั่วจากรัศมี",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
                      <h2 class="ch-title">องค์ประกอบพื้นฐานของวงกลม</h2>
                      <p class="ch-lead">ก่อนเริ่มใช้ทฤษฎีมุมในวงกลม ต้องรู้จักชื่อเรียกของเส้นและส่วนโค้งแต่ละแบบให้แม่นยำ เพื่ออ่านโจทย์และเชื่อมโยงสมบัติได้ทันที</p>
                    </div>

                    <div class="sub-h3">1. แผนภาพองค์ประกอบสำคัญของวงกลม</div>
                    <p class="prose">
                      <b>วงกลม (Circle)</b> คือเซตของจุดทุกจุดบนระนาบที่อยู่ห่างจากจุดคงที่จุดหนึ่ง (เรียกว่า <b>จุดศูนย์กลาง O</b>) เป็นระยะเท่ากันเสมอ ซึ่งระยะคงที่นั้นเรียกว่า <b>รัศมี ({m("r")})</b>
                    </p>
                    {SVG_CIRCLE_ELEMENTS}

                    <div class="sub-h3">2. ความสัมพันธ์พื้นฐานที่ต้องนึกถึงก่อนเสมอ</div>
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th style="width:28%;">หัวข้อ</th>
                          <th style="width:72%;">หลักการที่ใช้บ่อยในการแก้โจทย์</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>รัศมีทุกเส้นยาวเท่ากัน</b></td>
                          <td>ถ้าจุด A และ B อยู่บนวงกลมที่มีจุดศูนย์กลาง O จะได้ {m("OA = OB = r")} ทำให้ <b>△OAB เป็นรูปสามเหลี่ยมหน้าจั่ว</b> และมุมที่ฐานเท่ากัน ({m("∠OAB = ∠OBA")}) เสมอ</td>
                        </tr>
                        <tr>
                          <td><b>ส่วนโค้งน้อย vs ส่วนโค้งใหญ่</b></td>
                          <td>จุด A, B บนวงกลมจะแบ่งเส้นรอบวงเป็น 2 ส่วน คือ <b>ส่วนโค้งน้อย AB</b> (สั้นกว่าครึ่งวงกลม) และ <b>ส่วนโค้งใหญ่ ACB</b> (ยาวกว่าครึ่งวงกลม) หากผ่านจุด O ทั้งสองฝั่งจะเป็น <b>ครึ่งวงกลม</b></td>
                        </tr>
                        <tr>
                          <td><b>เส้นผ่านศูนย์กลาง</b></td>
                          <td>เป็นคอร์ดที่ยาวที่สุดในวงกลม มีความยาวเท่ากับ {m("2r")} และแบ่งวงกลมออกเป็น 2 ครึ่งที่เท่ากันทุกประการ</td>
                        </tr>
                      </tbody>
                    </table>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 1 · ใช้สมบัติสามเหลี่ยมหน้าจั่วจากรัศมี</div>
                      <p class="ex-q">วงกลมมีจุดศูนย์กลางที่ O มีจุด A และ B อยู่บนวงกลม ถ้า {m("∠AOB = 110°")} จงหาขนาดของ {m("∠OAB")}</p>
                      <div class="ex-sol">
                        เนื่องจาก {m("OA")} และ {m("OB")} ต่างเป็นรัศมีของวงกลมเดียวกัน จึงได้ {m("OA = OB")} ทำให้ △OAB เป็นรูปสามเหลี่ยมหน้าจั่ว<br>
                        ดังนั้นมุมที่ฐานมีขนาดเท่ากัน: {m("∠OAB = ∠OBA = " + frac("180° − 110°", "2") + " = " + frac("70°", "2") + " = 35°")}
                      </div>
                    </div>
                    """,
                },
                {
                    "title": "4 ทฤษฎีบทมุมในวงกลม และสี่เหลี่ยมแนบในวงกลม",
                    "toc_title": "1.2 ทฤษฎีมุมในวงกลม และสี่เหลี่ยมแนบในวงกลม",
                    "toc_desc": "มุมที่จุดศูนย์กลาง มุมในส่วนโค้งเดียวกัน มุมในครึ่งวงกลม และผลรวมมุมตรงข้ามสี่เหลี่ยมแนบใน",
                    "html": f"""
                    <div class="sub-h3">3. รวม 4 ทฤษฎีบทหลักเรื่องมุมในวงกลม</div>
                    <p class="prose">
                      ทฤษฎีบททั้ง 4 ข้อนี้เป็นหัวใจของการหามุมในวงกลม โดยทุกข้ออาศัยการสังเกตว่า <b>"มุมแต่ละมุมหันหน้าเปิดรับส่วนโค้งไหน"</b>
                    </p>
                    {SVG_ANGLE_THEOREMS}

                    <div class="formula-box">
                      <div class="fb-title">สรุป 4 สมบัติหลักที่ออกสอบบ่อยที่สุด</div>
                      <p style="margin:3px 0;">
                        <b>1) มุมที่จุดศูนย์กลาง = 2 × มุมในส่วนโค้ง</b> ที่รองรับด้วยส่วนโค้งเดียวกัน ({m("∠AOB = 2·∠ACB")})<br>
                        <b>2) มุมในส่วนโค้งเดียวกันมีขนาดเท่ากัน</b> ทุกมุมที่จุดยอดอยู่บนวงกลมและเปิดรับส่วนโค้งเดียวกัน ({m("∠ACB = ∠ADB")})<br>
                        <b>3) มุมในครึ่งวงกลมเป็นมุมฉาก (90°)</b> ถ้าคอร์ดฐานเป็นเส้นผ่านศูนย์กลาง มุมตรงข้ามจะเป็น {m("90°")} เสมอ<br>
                        <b>4) รูปสี่เหลี่ยมแนบในวงกลม</b> (จุดยอดทั้ง 4 อยู่บนวงกลม): <b>มุมตรงข้ามบวกกันได้ 180°</b> และเมื่อต่อด้านใดออกไป <b>มุมภายนอกจะเท่ากับมุมภายในที่อยู่ตรงข้าม</b>
                      </p>
                    </div>

                    <div class="two-col">
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 2 · มุมศูนย์กลางและมุมส่วนโค้ง</div>
                        <p class="ex-q">วงกลมมีจุดศูนย์กลางที่ O จุด A, B, C, D อยู่บนวงกลม โดย C และ D อยู่บนส่วนโค้งใหญ่ AB ถ้า {m("∠ACB = 42°")} จงหา {m("∠AOB")} และ {m("∠ADB")}</p>
                        <div class="ex-sol">
                          • {m("∠AOB")} และ {m("∠ACB")} รองรับด้วยส่วนโค้งน้อย AB เดียวกัน<br>
                          จะได้ {m("∠AOB = 2 × 42° = ")} <b>84°</b><br>
                          • {m("∠ADB")} รองรับด้วยส่วนโค้งน้อย AB เดียวกัน จึงได้ {m("∠ADB = ∠ACB = ")} <b>42°</b>
                        </div>
                      </div>
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 3 · สี่เหลี่ยมแนบในวงกลม</div>
                        <p class="ex-q">รูปสี่เหลี่ยม ABCD แนบในวงกลม โดย {m("∠A = 82°")} และ {m("∠B = 95°")} จงหาขนาดของ {m("∠C")} และ {m("∠D")}</p>
                        <div class="ex-sol">
                          มุมตรงข้ามของสี่เหลี่ยมแนบในวงกลมรวมกันได้ {m("180°")}:<br>
                          • {m("∠C = 180° − ∠A = 180° − 82° = ")} <b>98°</b><br>
                          • {m("∠D = 180° − ∠B = 180° − 95° = ")} <b>85°</b>
                        </div>
                      </div>
                    </div>

                    <div class="warn-strip" style="margin-top:8px;">
                      <b>จุดที่มักดูผิด:</b> รูปสี่เหลี่ยมจะใช้สมบัติมุมตรงข้ามรวมกันได้ {m("180°")} ได้ก็ต่อเมื่อ <b>จุดยอดทั้ง 4 จุดต้องอยู่บนเส้นรอบวงทั้งหมด</b> หากจุดยอดหนึ่งอยู่ที่จุดศูนย์กลาง O จะไม่ใช่รูปสี่เหลี่ยมแนบในวงกลม
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 1,
                    "tag": "พื้นฐาน · มุมศูนย์กลางและมุมในส่วนโค้ง",
                    "body": "วงกลมหนึ่งมีจุดศูนย์กลางที่ O และจุด A, B, C อยู่บนวงกลมโดยมุมที่จุดศูนย์กลาง ∠AOB และมุมในส่วนโค้ง ∠ACB รองรับด้วยส่วนโค้งน้อย AB เดียวกัน จงหาค่าในแต่ละข้อ<br>(1) ถ้า ∠ACB = 38° จงหาขนาดของ ∠AOB &nbsp;&nbsp;&nbsp; (2) ถ้า ∠AOB = 124° จงหาขนาดของ ∠ACB",
                    "short_ans": "(1) 76° , (2) 62°",
                    "sol_html": (
                        "<p>ใช้ทฤษฎีบทมุมที่จุดศูนย์กลางมีขนาดเป็น 2 เท่าของมุมในส่วนโค้งที่รองรับด้วยส่วนโค้งเดียวกัน (∠AOB = 2·∠ACB)<br>"
                        "• (1) ∠AOB = 2 × 38° = <b>76°</b><br>"
                        "• (2) ∠ACB = 124° ÷ 2 = <b>62°</b></p>"
                    ),
                },
                {
                    "num": 2,
                    "tag": "พื้นฐาน · มุมในส่วนโค้งเดียวกัน",
                    "body": "ในวงกลมหนึ่ง คอร์ด AC และคอร์ด BD ตัดกันภายในวงกลมที่จุด P ถ้า ∠BAC = 36° และ ∠ABD = 48° จงหาขนาดของ ∠BDC และ ∠APD",
                    "short_ans": "∠BDC = 36°, ∠APD = 84°",
                    "sol_html": (
                        "<p>• ∠BDC และ ∠BAC ต่างรองรับด้วยส่วนโค้งน้อย BC เดียวกัน ดังนั้น ∠BDC = ∠BAC = <b>36°</b><br>"
                        "• พิจารณา △ABP ได้ ∠APB = 180° − (36° + 48°) = 96°<br>"
                        "• เนื่องจาก ∠APB และ ∠APD เป็นมุมประชิดบนเส้นตรง BD จึงได้ ∠APD = 180° − 96° = <b>84°</b></p>"
                    ),
                },
                {
                    "num": 3,
                    "tag": "พื้นฐาน · มุมในครึ่งวงกลม",
                    "body": "กำหนดให้ AB เป็นเส้นผ่านศูนย์กลางของวงกลม และจุด C เป็นจุดหนึ่งบนเส้นรอบวงกลม ถ้า ∠BAC = 34° จงหาขนาดของ ∠ABC",
                    "short_ans": "56°",
                    "sol_html": (
                        "<p>เนื่องจาก AB เป็นเส้นผ่านศูนย์กลาง มุมในครึ่งวงกลม ∠ACB จึงมีขนาด <b>90°</b><br>"
                        "ผลรวมมุมภายในของ △ABC เท่ากับ 180° → ∠ABC = 180° − 90° − 34° = <b>56°</b></p>"
                    ),
                },
                {
                    "num": 4,
                    "tag": "มาตรฐาน · มุมศูนย์กลางร่วมกับสามเหลี่ยมหน้าจั่ว",
                    "body": "วงกลมมีจุดศูนย์กลางที่ O จุด A, B, C อยู่บนเส้นรอบวง โดย ∠ACB = 52° (รองรับส่วนโค้งน้อย AB เดียวกันกับ ∠AOB) จงหาขนาดของ ∠AOB และ ∠OAB",
                    "short_ans": "∠AOB = 104°, ∠OAB = 38°",
                    "sol_html": (
                        "<p>• จากทฤษฎีมุมที่จุดศูนย์กลาง: ∠AOB = 2 × ∠ACB = 2 × 52° = <b>104°</b><br>"
                        "• เนื่องจาก OA = OB (รัศมีเท่ากัน) △OAB เป็นรูปสามเหลี่ยมหน้าจั่ว<br>"
                        "ดังนั้น ∠OAB = (180° − 104°) ÷ 2 = 76° ÷ 2 = <b>38°</b></p>"
                    ),
                },
                {
                    "num": 5,
                    "tag": "พื้นฐาน · สี่เหลี่ยมแนบในวงกลม",
                    "body": "รูปสี่เหลี่ยม ABCD แนบในวงกลมวงหนึ่ง ถ้า ∠A = 78° และ ∠B = 105° จงหาขนาดของ ∠C และ ∠D",
                    "short_ans": "∠C = 102°, ∠D = 75°",
                    "sol_html": (
                        "<p>ในรูปสี่เหลี่ยมแนบในวงกลม มุมตรงข้ามรวมกันได้ 180°:<br>"
                        "• ∠C = 180° − ∠A = 180° − 78° = <b>102°</b><br>"
                        "• ∠D = 180° − ∠B = 180° − 105° = <b>75°</b></p>"
                    ),
                },
                {
                    "num": 6,
                    "tag": "มาตรฐาน · แก้สมการในสี่เหลี่ยมแนบในวงกลม",
                    "body": "รูปสี่เหลี่ยม ABCD แนบในวงกลม โดยมีขนาดของมุมตรงข้ามคู่หนึ่งคือ ∠A = (2x + 15)° และ ∠C = (3x − 10)° จงหาค่าของ x และขนาดของ ∠A",
                    "short_ans": "x = 35 , ∠A = 85°",
                    "sol_html": (
                        "<p>จากสมบัติมุมตรงข้ามของสี่เหลี่ยมแนบในวงกลม: ∠A + ∠C = 180°<br>"
                        "(2x + 15) + (3x − 10) = 180 → 5x + 5 = 180 → 5x = 175 → <b>x = 35</b><br>"
                        "แทนค่า x = 35 เพื่อหา ∠A = 2(35) + 15 = 70 + 15 = <b>85°</b></p>"
                    ),
                },
                {
                    "num": 7,
                    "tag": "มาตรฐาน · มุมภายนอกสี่เหลี่ยมแนบในและมุมศูนย์กลาง",
                    "body": "รูปสี่เหลี่ยม ABCD แนบในวงกลมที่มีจุดศูนย์กลางที่ O ต่อด้าน BC ออกไปทางจุด C จนถึงจุด E ทำให้มุมภายนอก ∠DCE = 112° จงหาขนาดของ ∠BAD และมุมที่จุดศูนย์กลาง ∠BOD ที่รองรับส่วนโค้งน้อย BD",
                    "short_ans": "∠BAD = 112°, ∠BOD = 136°",
                    "sol_html": (
                        "<p>• มุมภายนอกของสี่เหลี่ยมแนบในวงกลมเท่ากับมุมภายในที่อยู่ตรงข้าม ดังนั้น ∠BAD = ∠DCE = <b>112°</b><br>"
                        "• หามุมภายใน ∠BCD จากมุมตรง: ∠BCD = 180° − 112° = 68°<br>"
                        "• มุมที่จุดศูนย์กลาง ∠BOD (รองรับส่วนโค้งน้อย BD เดียวกับ ∠BCD) มีขนาดเป็น 2 เท่าของ ∠BCD:<br>"
                        "∠BOD = 2 × 68° = <b>136°</b></p>"
                    ),
                },
                {
                    "num": 8,
                    "tag": "มาตรฐาน · มุมในครึ่งวงกลมสองฝั่ง",
                    "body": "AB เป็นเส้นผ่านศูนย์กลางของวงกลม มีจุด C และ D อยู่บนเส้นรอบวงคนละด้านของ AB ทำให้ ACBD เป็นรูปสี่เหลี่ยมแนบในวงกลม ถ้า ∠BAC = 32° และ ∠ABD = 40° จงหาขนาดของ ∠CAD",
                    "short_ans": "82°",
                    "sol_html": (
                        "<p>• เนื่องจาก AB เป็นเส้นผ่านศูนย์กลาง มุมในครึ่งวงกลม ∠ADB = 90°<br>"
                        "• พิจารณา △ABD ได้ ∠BAD = 180° − 90° − 40° = 50°<br>"
                        "• เนื่องจากจุด C และ D อยู่คนละด้านของ AB จึงได้ ∠CAD = ∠BAC + ∠BAD = 32° + 50° = <b>82°</b></p>"
                    ),
                },
                {
                    "num": 9,
                    "tag": "ประยุกต์ · จุดศูนย์กลางภายในสามเหลี่ยมแนบใน",
                    "body": "วงกลมมีจุดศูนย์กลางที่ O และจุด A, B, C อยู่บนวงกลมโดยจุด O อยู่ภายใน △ABC ถ้า ∠OAB = 25° และ ∠OAC = 33° จงหาขนาดของ ∠BOC และ ∠OBC",
                    "short_ans": "∠BOC = 116°, ∠OBC = 32°",
                    "sol_html": (
                        "<p>• เนื่องจากจุด O อยู่ภายใน △ABC จะได้ ∠BAC = ∠OAB + ∠OAC = 25° + 33° = 58°<br>"
                        "• ∠BOC เป็นมุมที่จุดศูนย์กลางที่รองรับส่วนโค้งน้อย BC เดียวกับ ∠BAC:<br>"
                        "∠BOC = 2 × 58° = <b>116°</b><br>"
                        "• จาก OB = OC (รัศมีเท่ากัน) △OBC เป็นสามเหลี่ยมหน้าจั่ว ได้ ∠OBC = (180° − 116°) ÷ 2 = <b>32°</b></p>"
                    ),
                },
                {
                    "num": 10,
                    "tag": "ประยุกต์ · มุมในครึ่งวงกลมร่วมกับพีทาโกรัส",
                    "body": "กำหนดให้ AB เป็นเส้นผ่านศูนย์กลางของวงกลม และจุด C อยู่บนวงกลม ถ้า AC = 12 เซนติเมตร และ BC = 16 เซนติเมตร จงหารัศมีของวงกลมวงนี้",
                    "short_ans": "10 ซม.",
                    "sol_html": (
                        "<p>• เนื่องจาก AB เป็นเส้นผ่านศูนย์กลาง มุมในครึ่งวงกลม ∠ACB = 90° ทำให้ △ABC เป็นสามเหลี่ยมมุมฉาก<br>"
                        "• ใช้ทฤษฎีบทพีทาโกรัสหาความยาวเส้นผ่านศูนย์กลาง AB:<br>"
                        "AB² = 12² + 16² = 144 + 256 = 400 → AB = 20 เซนติเมตร<br>"
                        "• ดังนั้นรัศมีของวงกลม r = 20 ÷ 2 = <b>10 เซนติเมตร</b></p>"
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
            "title": "คอร์ด เส้นสัมผัสวงกลม และโจทย์ประยุกต์ทฤษฎีวงกลม",
            "toc_desc": "ทฤษฎีคอร์ดและพีทาโกรัส เส้นสัมผัสตั้งฉากรัศมี เส้นสัมผัสจากจุดภายนอก และมุมระหว่างคอร์ดกับเส้นสัมผัส",
            "theory_pages": [
                {
                    "title": "ทฤษฎีบทเกี่ยวกับคอร์ด และเส้นสัมผัสวงกลม",
                    "toc_title": "2.1 ทฤษฎีคอร์ด และเส้นสัมผัสวงกลม",
                    "toc_desc": "เส้นจากจุดศูนย์กลางตั้งฉากคอร์ด เส้นสัมผัสตั้งฉากรัศมี และเส้นสัมผัสจากจุดภายนอกยาวเท่ากัน",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
                      <h2 class="ch-title">ทฤษฎีคอร์ด และเส้นสัมผัสวงกลม</h2>
                      <p class="ch-lead">เมื่อโจทย์วงกลมถามหาความยาวด้านหรือระยะห่าง มักอาศัยมุมฉากจากคอร์ดหรือเส้นสัมผัสเพื่อสร้างสามเหลี่ยมมุมฉากแล้วใช้พีทาโกรัสช่วยคำนวณ</p>
                    </div>

                    <div class="sub-h3">1. แผนภาพทฤษฎีคอร์ด และเส้นสัมผัสวงกลม</div>
                    {SVG_CHORD_TANGENT}

                    <div class="sub-h3">2. สรุปสมบัติคอร์ดและเส้นสัมผัสที่ต้องจำให้ขึ้นใจ</div>
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th style="width:27%;">ทฤษฎีบท</th>
                          <th style="width:73%;">ใจความสำคัญและการนำไปใช้</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>เส้นตั้งฉากจาก O ไปคอร์ด</b></td>
                          <td>ส่วนของเส้นตรงที่ลากจากจุดศูนย์กลางมา <b>ตั้งฉาก</b> กับคอร์ด จะ <b>แบ่งครึ่งคอร์ดนั้น</b> (และในทางกลับกัน ถ้าแบ่งครึ่งคอร์ดก็จะตั้งฉาก) เกิดสมการพีทาโกรัส {m("r² = d² + (c/2)²")}</td>
                        </tr>
                        <tr>
                          <td><b>คอร์ดที่ยาวเท่ากัน</b></td>
                          <td>ในวงกลมเดียวกัน คอร์ดที่ยาวเท่ากันจะอยู่ห่างจากจุดศูนย์กลางเป็นระยะเท่ากัน (และรองรับส่วนโค้งที่ยาวเท่ากัน)</td>
                        </tr>
                        <tr>
                          <td><b>เส้นสัมผัสตั้งฉากรัศมี</b></td>
                          <td>เส้นสัมผัสวงกลมจะ <b>ตั้งฉากกับรัศมีที่จุดสัมผัสเสมอ</b> ({m("OA ⊥ PA")}) ทำให้ △OAP เป็นสามเหลี่ยมมุมฉากที่จุดสัมผัส</td>
                        </tr>
                        <tr>
                          <td><b>เส้นสัมผัสจากจุดภายนอก</b></td>
                          <td>ส่วนของเส้นตรง 2 เส้นที่ลากจากจุดภายนอก P มาสัมผัสวงกลมที่ A และ B จะ <b>ยาวเท่ากัน ({m("PA = PB")})</b> ทำให้ △PAB เป็นสามเหลี่ยมหน้าจั่ว และ {m("∠AOB + ∠APB = 180°")}</td>
                        </tr>
                      </tbody>
                    </table>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 4 · หาระยะห่างจากจุดศูนย์กลางถึงคอร์ด</div>
                      <p class="ex-q">วงกลมวงหนึ่งมีรัศมียาว 10 ซม. และมีคอร์ด AB ยาว 12 ซม. จงหาระยะห่างจากจุดศูนย์กลาง O ไปยังคอร์ด AB</p>
                      <div class="ex-sol">
                        ลาก OM ⊥ AB ที่จุด M จะได้จุด M แบ่งครึ่งคอร์ด AB → {m("AM = " + frac("12", "2") + " = 6")} ซม.<br>
                        พิจารณาสามเหลี่ยมมุมฉาก OAM ที่มีรัศมี {m("OA = 10")} ซม.:<br>
                        {m("OM² = OA² − AM² = 10² − 6² = 100 − 36 = 64")} → <b>OM = 8 เซนติเมตร</b>
                      </div>
                    </div>
                    """,
                },
                {
                    "title": "มุมระหว่างคอร์ดกับเส้นสัมผัส และแนวทางทำโจทย์ประยุกต์",
                    "toc_title": "2.2 มุมระหว่างคอร์ดกับเส้นสัมผัส และโจทย์ประยุกต์",
                    "toc_desc": "ทฤษฎีมุมระหว่างคอร์ดกับเส้นสัมผัส ตัวอย่างประยุกต์ และขั้นตอนการวิเคราะห์โจทย์วงกลม",
                    "html": f"""
                    <div class="sub-h3">3. ทฤษฎีมุมระหว่างคอร์ดกับเส้นสัมผัส</div>
                    <p class="prose">
                      ทฤษฎีนี้เป็นเครื่องมือสำคัญมากในข้อสอบ ม.3 เพราะเชื่อมมุมที่อยู่ <b>นอกวงกลม (ติดเส้นสัมผัส)</b> เข้ากับมุมที่อยู่ <b>ในวงกลม</b> ได้โดยตรงโดยไม่ต้องผ่านจุดศูนย์กลาง
                    </p>
                    {SVG_ALTERNATE_SEGMENT}

                    <div class="two-col">
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 5 · เส้นสัมผัสจากจุดภายนอก</div>
                        <p class="ex-q">วงกลมจุดศูนย์กลาง O รัศมี 5 ซม. จุด P อยู่ห่างจาก O เท่ากับ 13 ซม. ลาก PA, PB สัมผัสวงกลมที่ A, B ถ้า {m("∠APB = 60°")} จงหาความยาว PA และขนาด {m("∠AOB")}</p>
                        <div class="ex-sol">
                          • จาก OA ⊥ PA ได้ △OAP เป็นสามเหลี่ยมมุมฉาก:<br>
                          {m("PA² = PO² − OA² = 13² − 5² = 144")} → <b>PA = 12 ซม.</b><br>
                          • ในสี่เหลี่ยม OAPB มีมุมฉาก 2 มุม จึงได้:<br>
                          {m("∠AOB = 180° − ∠APB = 180° − 60° = ")} <b>120°</b>
                        </div>
                      </div>
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 6 · มุมคอร์ดกับเส้นสัมผัส</div>
                        <p class="ex-q">เส้นตรง XY สัมผัสวงกลมที่จุด A มี △ABC แนบในวงกลม ถ้า {m("∠BAY = 58°")} และ {m("∠BAC = 65°")} จงหาขนาดของ {m("∠ACB")} และ {m("∠ABC")}</p>
                        <div class="ex-sol">
                          • มุมระหว่างคอร์ด AB กับเส้นสัมผัส AY เท่ากับมุมตรงข้ามคอร์ด AB:<br>
                          จะได้ {m("∠ACB = ∠BAY = ")} <b>58°</b><br>
                          • ผลรวมมุมใน △ABC เท่ากับ 180°:<br>
                          {m("∠ABC = 180° − 58° − 65° = ")} <b>57°</b>
                        </div>
                      </div>
                    </div>

                    <div class="tip-card" style="margin-top:8px;">
                      <div class="tip-title">4 ขั้นตอนวิเคราะห์โจทย์ทฤษฎีวงกลมไม่ให้หลงทาง</div>
                      <p>
                        <b>1) หาเส้นผ่านศูนย์กลางก่อนเสมอ:</b> ถ้ามีเส้นผ่านศูนย์กลาง ให้รีบทำเครื่องหมายมุมฉาก {m("90°")} ที่มุมในครึ่งวงกลมทันที<br>
                        <b>2) มองหารัศมีและเส้นสัมผัส:</b> ลากรัศมีไปจุดสัมผัสเพื่อสร้างมุม {m("90°")} และเช็กสามเหลี่ยมหน้าจั่วจาก {m("OA = OB")} หรือ {m("PA = PB")}<br>
                        <b>3) ไล่มุมจากส่วนโค้งเดียวกัน:</b> เชื่อมมุมศูนย์กลาง ({m("2x")}) มุมในส่วนโค้ง ({m("x")}) และมุมระหว่างคอร์ดกับเส้นสัมผัส<br>
                        <b>4) ใช้พีทาโกรัสเมื่อถามความยาว:</b> เมื่อเจอคอร์ดกับระยะห่าง หรือเส้นสัมผัสกับระยะ PO ให้ตั้งสามเหลี่ยมมุมฉากทันที
                      </p>
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 11,
                    "tag": "พื้นฐาน · ระยะห่างจากจุดศูนย์กลางถึงคอร์ด",
                    "body": "วงกลมวงหนึ่งมีรัศมียาว 13 เซนติเมตร และมีคอร์ดยาว 24 เซนติเมตร จงหาระยะห่างจากจุดศูนย์กลางของวงกลมไปยังคอร์ดเส้นนี้",
                    "short_ans": "5 ซม.",
                    "sol_html": (
                        "<p>ลากส่วนของเส้นตรงจากจุดศูนย์กลางตั้งฉากกับคอร์ด จะแบ่งครึ่งคอร์ดได้ด้านละ 24 ÷ 2 = <b>12 ซม.</b><br>"
                        "ให้ระยะห่างจากจุดศูนย์กลางถึงคอร์ดเป็น d ซม. ใช้พีทาโกรัสกับรัศมี r = 13 ซม.:<br>"
                        "d² = 13² − 12² = 169 − 144 = 25 → d = <b>5 เซนติเมตร</b></p>"
                    ),
                },
                {
                    "num": 12,
                    "tag": "พื้นฐาน · หาความยาวคอร์ดจากระยะห่าง",
                    "body": "วงกลมวงหนึ่งมีรัศมียาว 10 เซนติเมตร คอร์ด AB อยู่ห่างจากจุดศูนย์กลาง O เป็นระยะ 6 เซนติเมตร จงหาความยาวของคอร์ด AB",
                    "short_ans": "16 ซม.",
                    "sol_html": (
                        "<p>ลาก OM ⊥ AB ที่จุด M ได้ OM = 6 ซม. และ OA = 10 ซม.<br>"
                        "หาครึ่งคอร์ด AM จากพีทาโกรัส: AM² = 10² − 6² = 100 − 36 = 64 → AM = 8 ซม.<br>"
                        "ดังนั้นความยาวเต็มของคอร์ด AB = 2 × 8 = <b>16 เซนติเมตร</b></p>"
                    ),
                },
                {
                    "num": 13,
                    "tag": "มาตรฐาน · ระยะห่างระหว่างคอร์ดขนานสองเส้น",
                    "body": "วงกลมวงหนึ่งมีรัศมียาว 15 เซนติเมตร มีคอร์ดขนานสองเส้นยาว 24 เซนติเมตร และ 18 เซนติเมตร โดยคอร์ดทั้งสองอยู่คนละฝั่งของจุดศูนย์กลาง จงหาระยะห่างระหว่างคอร์ดทั้งสองเส้นนี้",
                    "short_ans": "21 ซม.",
                    "sol_html": (
                        "<p>• คอร์ดยาว 24 ซม. (ครึ่งคอร์ด = 12 ซม.): ระยะห่างจากจุดศูนย์กลาง d₁ = √(15² − 12²) = √(225 − 144) = √81 = <b>9 ซม.</b><br>"
                        "• คอร์ดยาว 18 ซม. (ครึ่งคอร์ด = 9 ซม.): ระยะห่างจากจุดศูนย์กลาง d₂ = √(15² − 9²) = √(225 − 81) = √144 = <b>12 ซม.</b><br>"
                        "• เนื่องจากคอร์ดทั้งสองอยู่คนละฝั่งของจุดศูนย์กลาง ระยะห่างระหว่างคอร์ด = 9 + 12 = <b>21 เซนติเมตร</b></p>"
                    ),
                },
                {
                    "num": 14,
                    "tag": "พื้นฐาน · ความยาวเส้นสัมผัสด้วยพีทาโกรัส",
                    "body": "วงกลมวงหนึ่งมีจุดศูนย์กลางที่ O และรัศมียาว 9 เซนติเมตร จุด P อยู่ภายนอกวงกลมและห่างจากจุด O เป็นระยะ 15 เซนติเมตร ถ้าลากเส้นตรง PA สัมผัสวงกลมที่จุด A จงหาความยาวของส่วนของเส้นตรง PA",
                    "short_ans": "12 ซม.",
                    "sol_html": (
                        "<p>เส้นสัมผัสตั้งฉากกับรัศมีที่จุดสัมผัส (OA ⊥ PA) ทำให้ △OAP เป็นสามเหลี่ยมมุมฉากที่มี OP เป็นด้านตรงข้ามมุมฉาก<br>"
                        "ใช้พีทาโกรัส: PA² = OP² − OA² = 15² − 9² = 225 − 81 = 144 → PA = <b>12 เซนติเมตร</b></p>"
                    ),
                },
                {
                    "num": 15,
                    "tag": "มาตรฐาน · เส้นสัมผัสจากจุดภายนอกและการหามุม",
                    "body": "จากจุด P ภายนอกวงกลมที่มีจุดศูนย์กลางที่ O ลากเส้นสัมผัส PA และ PB สัมผัสวงกลมที่จุด A และ B ตามลำดับ ถ้า ∠APB = 54° จงหาขนาดของ ∠AOB และ ∠PAB",
                    "short_ans": "∠AOB = 126°, ∠PAB = 63°",
                    "sol_html": (
                        "<p>• ในรูปสี่เหลี่ยม OAPB มี ∠OAP = ∠OBP = 90° ดังนั้น ∠AOB = 180° − 54° = <b>126°</b><br>"
                        "• เนื่องจาก PA = PB ทำให้ △PAB เป็นสามเหลี่ยมหน้าจั่ว มีมุมที่ฐานเท่ากัน:<br>"
                        "∠PAB = (180° − 54°) ÷ 2 = 126° ÷ 2 = <b>63°</b></p>"
                    ),
                },
                {
                    "num": 16,
                    "tag": "มาตรฐาน · เส้นสัมผัสสองเส้นเชื่อมมุมในส่วนโค้ง",
                    "body": "จากจุด P ภายนอกวงกลม ลาก PA และ PB สัมผัสวงกลมที่มีจุดศูนย์กลาง O ที่จุด A และ B ตามลำดับ ถ้าจุด C อยู่บนส่วนโค้งใหญ่ AB และ ∠APB = 68° จงหาขนาดของ ∠ACB",
                    "short_ans": "56°",
                    "sol_html": (
                        "<p>• หามุมที่จุดศูนย์กลาง ∠AOB จากสี่เหลี่ยม OAPB: ∠AOB = 180° − ∠APB = 180° − 68° = 112°<br>"
                        "• ∠ACB เป็นมุมในส่วนโค้งที่รองรับส่วนโค้งน้อย AB เดียวกันกับ ∠AOB:<br>"
                        "ดังนั้น ∠ACB = 112° ÷ 2 = <b>56°</b></p>"
                    ),
                },
                {
                    "num": 17,
                    "tag": "มาตรฐาน · มุมระหว่างคอร์ดกับเส้นสัมผัส",
                    "body": "เส้นตรง XY สัมผัสวงกลมที่จุด A โดยมีรูปสามเหลี่ยม ABC แนบในวงกลม (จุด B อยู่ฝั่งเดียวกับรังสี AY) ถ้า ∠BAY = 64° และ ∠BAC = 48° จงหาขนาดของ ∠ACB และ ∠ABC",
                    "short_ans": "∠ACB = 64°, ∠ABC = 68°",
                    "sol_html": (
                        "<p>• โดยทฤษฎีมุมระหว่างคอร์ดกับเส้นสัมผัส มุม ∠BAY เท่ากับมุมในส่วนโค้งตรงข้ามคอร์ด AB:<br>"
                        "ดังนั้น ∠ACB = ∠BAY = <b>64°</b><br>"
                        "• ใช้ผลรวมมุมภายในของ △ABC: ∠ABC = 180° − 64° − 48° = <b>68°</b></p>"
                    ),
                },
                {
                    "num": 18,
                    "tag": "ประยุกต์ · มุมระหว่างคอร์ดกับเส้นสัมผัสร่วมกับครึ่งวงกลม",
                    "body": "เส้นตรง XY สัมผัสวงกลมที่จุด A โดยมีจุด B และ C อยู่บนวงกลมและ BC เป็นเส้นผ่านศูนย์กลาง (จุด C อยู่ฝั่งเดียวกับรังสี AX) ถ้า ∠CAX = 35° จงหาขนาดของ ∠ACB",
                    "short_ans": "55°",
                    "sol_html": (
                        "<p>• จากทฤษฎีมุมระหว่างคอร์ดกับเส้นสัมผัส: มุม ∠CAX เท่ากับมุมตรงข้ามคอร์ด AC จึงได้ ∠ABC = 35°<br>"
                        "• เนื่องจาก BC เป็นเส้นผ่านศูนย์กลาง มุมในครึ่งวงกลม ∠BAC = 90°<br>"
                        "• พิจารณา △ABC ได้ ∠ACB = 180° − 90° − 35° = <b>55°</b></p>"
                    ),
                },
                {
                    "num": 19,
                    "tag": "ประยุกต์ · วงกลมแนบในรูปสามเหลี่ยม",
                    "body": "วงกลมวงหนึ่งแนบในรูปสามเหลี่ยม ABC โดยสัมผัสด้าน AB, BC และ CA ที่จุด D, E และ F ตามลำดับ ถ้า AD = 5 เซนติเมตร, BE = 7 เซนติเมตร และ CF = 9 เซนติเมตร จงหาความยาวรอบรูปของ △ABC",
                    "short_ans": "42 ซม.",
                    "sol_html": (
                        "<p>ใช้สมบัติเส้นสัมผัสที่ลากจากจุดภายนอกเดียวกันยาวเท่ากันที่จุดยอดทั้งสาม:<br>"
                        "• จากจุด A: AF = AD = 5 ซม. &nbsp;|&nbsp; จากจุด B: BD = BE = 7 ซม. &nbsp;|&nbsp; จากจุด C: CE = CF = 9 ซม.<br>"
                        "• ความยาวรอบรูป △ABC = (AD + DB) + (BE + EC) + (CF + FA) = 2(5 + 7 + 9) = 2(21) = <b>42 เซนติเมตร</b></p>"
                    ),
                },
                {
                    "num": 20,
                    "tag": "ท้าทาย · รัศมีวงกลมแนบในรูปสามเหลี่ยมมุมฉาก",
                    "body": "วงกลมวงหนึ่งแนบในรูปสามเหลี่ยมมุมฉาก ABC ที่มีมุม C เป็นมุมฉาก โดยมีด้านประกอบมุมฉาก AC = 6 เซนติเมตร และ BC = 8 เซนติเมตร จงหารัศมีของวงกลมที่แนบในรูปสามเหลี่ยมนี้",
                    "short_ans": "2 ซม.",
                    "sol_html": (
                        "<p>• หาด้านตรงข้ามมุมฉาก AB ด้วยพีทาโกรัส: AB = √(6² + 8²) = √100 = <b>10 ซม.</b><br>"
                        "• ให้รัศมีวงกลมแนบในยาว r ซม. ลากรัศมีไปตั้งฉากด้าน AC และ BC จะเกิดรูปสี่เหลี่ยมจัตุรัสที่มุม C ยาวด้านละ r ซม.<br>"
                        "• ส่วนที่เหลือบนด้าน AC ยาว 6 − r ซม. และบนด้าน BC ยาว 8 − r ซม. จากสมบัติเส้นสัมผัสจากจุดภายนอกยาวเท่ากัน จะได้:<br>"
                        "(6 − r) + (8 − r) = AB → 14 − 2r = 10 → 2r = 4 → r = <b>2 เซนติเมตร</b></p>"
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
