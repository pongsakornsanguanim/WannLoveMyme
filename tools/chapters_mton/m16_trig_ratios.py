#!/usr/bin/env python3
"""
WannBreeze Math Handout ม.ต้น บทที่ 16 : อัตราส่วนตรีโกณมิติ (Trigonometric Ratios)
-----------------------------------------------------------------------------------
- ระดับชั้น: คณิตศาสตร์ ม.ต้น (ม.3 สสวท. — ไม่รวมวงกลมหนึ่งหน่วยและเรเดียนของ ม.ปลาย)
- 2 ส่วน (4 หน้าเนื้อหา + แบบฝึกหัด 20 ข้อ + เฉลยคำตอบย่อ + เฉลยแบบละเอียด)
- ตรวจคำตอบทุกข้อและตัวอย่างด้วย Python assert (math.sin, math.cos, math.tan, Fraction) 100%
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

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/ม.ต้น/WannBreeze_มต้น_บทที่16_อัตราส่วนตรีโกณมิติ.pdf"


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL WORKED EXAMPLES + ALL 20 QUESTIONS)
# ==============================================================================
def verify_all_math():
    s = lambda deg: math.sin(math.radians(deg))
    c = lambda deg: math.cos(math.radians(deg))
    t = lambda deg: math.tan(math.radians(deg))

    # --- Special angles table verification ---
    assert math.isclose(s(30), 0.5, rel_tol=1e-12)
    assert math.isclose(c(30), math.sqrt(3) / 2, rel_tol=1e-12)
    assert math.isclose(t(30), 1 / math.sqrt(3), rel_tol=1e-12)

    assert math.isclose(s(45), math.sqrt(2) / 2, rel_tol=1e-12)
    assert math.isclose(c(45), math.sqrt(2) / 2, rel_tol=1e-12)
    assert math.isclose(t(45), 1.0, rel_tol=1e-12)

    assert math.isclose(s(60), math.sqrt(3) / 2, rel_tol=1e-12)
    assert math.isclose(c(60), 0.5, rel_tol=1e-12)
    assert math.isclose(t(60), math.sqrt(3), rel_tol=1e-12)

    # Basic identities
    for deg in [15, 20, 25, 30, 37, 45, 60, 70]:
        assert math.isclose(s(deg) ** 2 + c(deg) ** 2, 1.0, rel_tol=1e-12)
        assert math.isclose(s(deg), c(90 - deg), rel_tol=1e-12)
        assert math.isclose(t(deg) * t(90 - deg), 1.0, rel_tol=1e-12)

    # --- Worked Examples ---
    # Ex 1: sin A = 5/13 -> adj = 12 -> cos A = 12/13, tan A = 5/12, sec A = 13/12
    assert 5**2 + 12**2 == 13**2
    assert Fraction(12, 13) == Fraction(math.isqrt(13**2 - 5**2), 13)
    assert Fraction(5, 12) == Fraction(5, 13) / Fraction(12, 13)
    assert Fraction(13, 12) == 1 / Fraction(12, 13)

    # Ex 2: sin30*cos60 + cos30*sin60 + tan^2(45) = 2
    ex2 = s(30) * c(60) + c(30) * s(60) + t(45) ** 2
    assert math.isclose(ex2, 2.0, rel_tol=1e-12)

    # Ex 3: Flagpole dist 12m, elev 60 deg, eye height 1.5m -> 12*sqrt(3) + 1.5 ~= 22.28
    ex3 = 12 * t(60) + 1.5
    assert math.isclose(ex3, 12 * math.sqrt(3) + 1.5, rel_tol=1e-12)
    assert round(ex3, 2) == 22.28

    # Ex 4: Lighthouse 30m, depression 30 deg -> d = 30 / tan(30) = 30*sqrt(3)
    ex4 = 30 / t(30)
    assert math.isclose(ex4, 30 * math.sqrt(3), rel_tol=1e-12)

    # Ex 5: Two points 30 deg and 60 deg, walk 40m -> h = 20*sqrt(3)
    h_ex5 = 40 / (1 / t(30) - 1 / t(60))
    assert math.isclose(h_ex5, 20 * math.sqrt(3), rel_tol=1e-12)

    # --- Part 1: Q1 - Q10 ---
    # Q1: right triangle C=90, AC=8, BC=6 -> AB=10; sin A = 3/5, cos A = 4/5, tan A = 3/4
    ab1 = math.isqrt(8**2 + 6**2)
    assert ab1 == 10
    assert Fraction(6, ab1) == Fraction(3, 5)
    assert Fraction(8, ab1) == Fraction(4, 5)
    assert Fraction(6, 8) == Fraction(3, 4)

    # Q2: right triangle C=90, BC=5, AB=13 -> AC=12; sin A + cos B + tan B = 5/13 + 5/13 + 12/5 = 206/65
    ac2 = math.isqrt(13**2 - 5**2)
    assert ac2 == 12
    ans2 = Fraction(5, 13) + Fraction(5, 13) + Fraction(ac2, 5)
    assert ans2 == Fraction(206, 65)

    # Q3: cos A = 8/17 -> opp = 15; csc A = 17/15, sec A = 17/8, cot A = 8/15
    opp3 = math.isqrt(17**2 - 8**2)
    assert opp3 == 15
    assert Fraction(17, opp3) == Fraction(17, 15)
    assert Fraction(17, 8) == Fraction(17, 8)
    assert Fraction(8, opp3) == Fraction(8, 15)

    # Q4: 4*sin30 + 2*cos60 + 3*tan45 = 6
    ans4 = 4 * s(30) + 2 * c(60) + 3 * t(45)
    assert math.isclose(ans4, 6.0, rel_tol=1e-12)

    # Q5: 2*sin^2(60) + cos^2(45) + tan^2(30) = 7/3
    ans5 = 2 * (s(60) ** 2) + (c(45) ** 2) + (t(30) ** 2)
    assert math.isclose(ans5, float(Fraction(7, 3)), rel_tol=1e-12)

    # Q6: sec^2(45) + csc^2(30) - cot^2(60) = 2 + 4 - 1/3 = 17/3
    ans6 = (1 / c(45)) ** 2 + (1 / s(30)) ** 2 - (1 / t(60)) ** 2
    assert math.isclose(ans6, float(Fraction(17, 3)), rel_tol=1e-12)

    # Q7: right at Q, P=30 deg, PR=16 -> QR = 8, PQ = 8*sqrt(3)
    qr7 = 16 * s(30)
    pq7 = 16 * c(30)
    assert math.isclose(qr7, 8.0, rel_tol=1e-12)
    assert math.isclose(pq7, 8 * math.sqrt(3), rel_tol=1e-12)

    # Q8: sin^2(25) + sin^2(65) + tan(20)*tan(70) = 1 + 1 = 2
    ans8 = s(25) ** 2 + s(65) ** 2 + t(20) * t(70)
    assert math.isclose(ans8, 2.0, rel_tol=1e-12)

    # Q9: sin(A+B) = sqrt(3)/2 -> A+B=60; cos(A-B) = sqrt(3)/2 -> A-B=30 => A=45, B=15
    A9, B9 = 45, 15
    assert math.isclose(s(A9 + B9), math.sqrt(3) / 2, rel_tol=1e-12)
    assert math.isclose(c(A9 - B9), math.sqrt(3) / 2, rel_tol=1e-12)
    assert A9 == 45 and B9 == 15

    # Q10: tan A = 3/4 -> sin A = 3/5, cos A = 4/5 -> (5sinA - 2cosA)/(5sinA + 2cosA) = 7/23
    sin10, cos10 = Fraction(3, 5), Fraction(4, 5)
    ans10 = (5 * sin10 - 2 * cos10) / (5 * sin10 + 2 * cos10)
    assert ans10 == Fraction(7, 23)

    # --- Part 2: Q11 - Q20 ---
    # Q11: ladder 10m, angle 60 deg -> height = 5*sqrt(3), base = 5
    assert math.isclose(10 * s(60), 5 * math.sqrt(3), rel_tol=1e-12)
    assert math.isclose(10 * c(60), 5.0, rel_tol=1e-12)

    # Q12: sun 45 deg, shadow 15m -> height = 15m
    assert math.isclose(15 * t(45), 15.0, rel_tol=1e-12)

    # Q13: dist 24m, elev 30 deg, eye 1.6m -> h = 8*sqrt(3) + 1.6
    h13 = 24 * t(30) + 1.6
    assert math.isclose(h13, 8 * math.sqrt(3) + 1.6, rel_tol=1e-12)

    # Q14: kite string 80m, angle 30 deg, hand height 1.2m -> 41.2m
    h14 = 80 * s(30) + 1.2
    assert math.isclose(h14, 41.2, rel_tol=1e-12)

    # Q15: tower 45m, depression 60 deg -> d = 15*sqrt(3)
    d15 = 45 / t(60)
    assert math.isclose(d15, 15 * math.sqrt(3), rel_tol=1e-12)

    # Q16: cliff 60m, depression 37 deg (given sin37=0.6, cos37=0.8, tan37=0.75) -> d=80m, direct=100m
    d16 = Fraction(60, Fraction(3, 4))
    l16 = Fraction(60, Fraction(3, 5))
    assert d16 == 80 and l16 == 100 and 60**2 + 80**2 == 100**2

    # Q17: lighthouse 30m, boat A east depr 45, boat B west depr 30 -> 30 + 30*sqrt(3) = 30(1 + sqrt(3))
    dist17 = 30 / t(45) + 30 / t(30)
    assert math.isclose(dist17, 30 * (1 + math.sqrt(3)), rel_tol=1e-12)

    # Q18: lighthouse 50m, elev 30 to 45 -> distance sailed = 50*sqrt(3) - 50 = 50(sqrt(3) - 1)
    dist18 = 50 / t(30) - 50 / t(45)
    assert math.isclose(dist18, 50 * (math.sqrt(3) - 1), rel_tol=1e-12)

    # Q19: walk 60m from 30 deg to 60 deg -> h = 30*sqrt(3)
    h19 = 60 / (1 / t(30) - 1 / t(60))
    assert math.isclose(h19, 30 * math.sqrt(3), rel_tol=1e-12)

    # Q20: Building A height 20m, from roof of A to top of B elev 45, to base of B depr 30
    # -> dist d = 20*sqrt(3), height B = 20 + 20*sqrt(3) = 20(1 + sqrt(3))
    d20 = 20 / t(30)
    hb20 = 20 + d20 * t(45)
    assert math.isclose(d20, 20 * math.sqrt(3), rel_tol=1e-12)
    assert math.isclose(hb20, 20 * (1 + math.sqrt(3)), rel_tol=1e-12)


# ==============================================================================
# 2. INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE, ZERO OVERLAPPING LABELS)
# ==============================================================================
SVG_RIGHT_TRIANGLE_TRIG = """
<svg viewBox="0 0 640 206" width="100%" height="190" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="202" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- LEFT PANEL: Right Triangle ABC with Opposite / Adjacent / Hypotenuse -->
  <text x="160" y="24" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1E293B">ด้านทั้งสามเทียบกับมุมแหลม A</text>

  <!-- Triangle vertices: A=(54, 162), C=(244, 162), B=(244, 52) -->
  <polygon points="54,162 244,162 244,52" fill="#FFFFFF" stroke="#1E293B" stroke-width="2.2"/>

  <!-- Colored side highlights -->
  <line x1="244" y1="52" x2="244" y2="162" stroke="#E05A9A" stroke-width="4" stroke-linecap="round"/>
  <line x1="54" y1="162" x2="244" y2="162" stroke="#3B9EE3" stroke-width="4" stroke-linecap="round"/>
  <line x1="54" y1="162" x2="244" y2="52" stroke="#7C3AED" stroke-width="3.2" stroke-linecap="round"/>

  <!-- Right angle symbol at C=(244,162) -->
  <polyline points="231,162 231,149 244,149" fill="none" stroke="#3B9EE3" stroke-width="2"/>

  <!-- Angle A arc -->
  <path d="M 88,162 A 34,34 0 0 0 83,145" fill="none" stroke="#E05A9A" stroke-width="2.2"/>
  <text x="96" y="154" font-size="12.5" font-weight="800" fill="#BE3B78">A</text>

  <!-- Vertex dots and names -->
  <circle cx="54" cy="162" r="4" fill="#BE3B78"/>
  <circle cx="244" cy="162" r="4" fill="#1D6FA5"/>
  <circle cx="244" cy="52" r="4" fill="#1E293B"/>
  <text x="40" y="168" text-anchor="middle" font-size="12.5" font-weight="800" fill="#BE3B78">A</text>
  <text x="256" y="174" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1D6FA5">C</text>
  <text x="256" y="50" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1E293B">B</text>

  <!-- Side Labels (zero overlap) -->
  <!-- Opposite (a) on right -->
  <rect x="254" y="88" width="58" height="36" rx="7" fill="#FFF0F6" stroke="#F472B6" stroke-width="1.2"/>
  <text x="283" y="103" text-anchor="middle" font-size="11.5" font-weight="800" fill="#BE3B78">ข้าม (a)</text>
  <text x="283" y="118" text-anchor="middle" font-size="9.5" font-weight="600" fill="#9D174D">ตรงข้ามมุม A</text>

  <!-- Adjacent (b) on bottom -->
  <rect x="108" y="170" width="84" height="24" rx="7" fill="#EFF8FF" stroke="#38BDF8" stroke-width="1.2"/>
  <text x="150" y="186" text-anchor="middle" font-size="11.2" font-weight="800" fill="#1D6FA5">ชิด (b) · ประชิด A</text>

  <!-- Hypotenuse (c) above slanted edge -->
  <rect x="86" y="66" width="76" height="34" rx="7" fill="#F5F3FF" stroke="#A78BFA" stroke-width="1.2"/>
  <text x="124" y="81" text-anchor="middle" font-size="11.2" font-weight="800" fill="#6D28D9">ฉาก (c)</text>
  <text x="124" y="94" text-anchor="middle" font-size="9.2" font-weight="600" fill="#5B21B6">ตรงข้ามมุมฉาก</text>

  <!-- Divider -->
  <line x1="324" y1="16" x2="324" y2="190" stroke="#E2E8F0" stroke-width="1.4" stroke-dasharray="4,4"/>

  <!-- RIGHT PANEL: Formula Summary Cards -->
  <text x="480" y="24" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1E293B">สรุปอัตราส่วนหลักและส่วนกลับ</text>

  <rect x="342" y="36" width="276" height="68" rx="10" fill="#FFF0F6" stroke="#F472B6" stroke-width="1.4"/>
  <text x="480" y="54" text-anchor="middle" font-size="11.2" font-weight="800" fill="#BE3B78">3 อัตราส่วนหลัก (ท่องจำ: ข้าม-ฉาก, ชิด-ฉาก, ข้าม-ชิด)</text>
  <text x="390" y="79" text-anchor="middle" font-size="12.2" font-weight="800" fill="#0F172A">sin A = ข้าม/ฉาก</text>
  <text x="485" y="79" text-anchor="middle" font-size="12.2" font-weight="800" fill="#0F172A">cos A = ชิด/ฉาก</text>
  <text x="574" y="79" text-anchor="middle" font-size="12.2" font-weight="800" fill="#0F172A">tan A = ข้าม/ชิด</text>
  <text x="480" y="96" text-anchor="middle" font-size="10.2" font-weight="600" fill="#64748B">(sin A = a/c  |  cos A = b/c  |  tan A = a/b = sin A / cos A)</text>

  <rect x="342" y="114" width="276" height="76" rx="10" fill="#EFF8FF" stroke="#38BDF8" stroke-width="1.4"/>
  <text x="480" y="133" text-anchor="middle" font-size="11.2" font-weight="800" fill="#1D6FA5">3 อัตราส่วนส่วนกลับ (กลับเศษเป็นส่วนจากคู่หลัก)</text>
  <text x="392" y="156" text-anchor="middle" font-size="11.8" font-weight="800" fill="#0F172A">cosec A = ฉาก/ข้าม</text>
  <text x="492" y="156" text-anchor="middle" font-size="11.8" font-weight="800" fill="#0F172A">sec A = ฉาก/ชิด</text>
  <text x="578" y="156" text-anchor="middle" font-size="11.8" font-weight="800" fill="#0F172A">cot A = ชิด/ข้าม</text>
  <text x="480" y="178" text-anchor="middle" font-size="10.2" font-weight="600" fill="#475569">cosec A = 1/sin A   ·   sec A = 1/cos A   ·   cot A = 1/tan A</text>
</svg>
"""

SVG_SPECIAL_TRIANGLES = """
<svg viewBox="0 0 640 182" width="100%" height="168" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="178" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- LEFT: 30-60-90 Triangle (half of equilateral side 2) -->
  <text x="164" y="23" text-anchor="middle" font-size="11.2" font-weight="800" fill="#BE3B78">สามเหลี่ยมพิเศษ 30°–60°–90° (ครึ่งสามเหลี่ยมด้านเท่า)</text>

  <!-- Ghost left half of equilateral triangle -->
  <polygon points="154,42 86,154 154,154" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.4" stroke-dasharray="4,3"/>
  <!-- Active right half: Top=(154,42), RightAngle=(154,154), Right=(222,154) -->
  <polygon points="154,42 154,154 222,154" fill="#FFF0F6" stroke="#E05A9A" stroke-width="2.4"/>
  <!-- Right angle mark -->
  <polyline points="154,142 166,142 166,154" fill="none" stroke="#3B9EE3" stroke-width="1.8"/>

  <!-- Angle labels inside -->
  <text x="157" y="88" font-size="10.5" font-weight="800" fill="#BE3B78">30°</text>
  <text x="191" y="148" font-size="10.5" font-weight="800" fill="#1D6FA5">60°</text>

  <!-- Side labels -->
  <text x="144" y="104" text-anchor="end" font-size="12.5" font-weight="800" fill="#1D6FA5">√3</text>
  <text x="188" y="170" text-anchor="middle" font-size="12.5" font-weight="800" fill="#BE3B78">1</text>
  <text x="199" y="96" text-anchor="start" font-size="12.5" font-weight="800" fill="#6D28D9">2</text>

  <!-- Ratio note -->
  <rect x="234" y="70" width="76" height="50" rx="8" fill="#FFFFFF" stroke="#F472B6" stroke-width="1.2"/>
  <text x="272" y="90" text-anchor="middle" font-size="10.2" font-weight="800" fill="#BE3B78">อัตราส่วนด้าน</text>
  <text x="272" y="108" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0F172A">1 : √3 : 2</text>

  <!-- Divider -->
  <line x1="326" y1="16" x2="326" y2="166" stroke="#E2E8F0" stroke-width="1.4" stroke-dasharray="4,4"/>

  <!-- RIGHT: 45-45-90 Triangle (half of unit square) -->
  <text x="482" y="23" text-anchor="middle" font-size="11.2" font-weight="800" fill="#1D6FA5">สามเหลี่ยมพิเศษ 45°–45°–90° (ครึ่งสี่เหลี่ยมจัตุรัส)</text>

  <!-- Ghost upper-right half of square -->
  <polygon points="376,46 484,46 484,154" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.4" stroke-dasharray="4,3"/>
  <!-- Active lower-left half: TopLeft=(376,46), BottomLeft=(376,154), BottomRight=(484,154) -->
  <polygon points="376,46 376,154 484,154" fill="#EFF8FF" stroke="#3B9EE3" stroke-width="2.4"/>
  <!-- Right angle mark -->
  <polyline points="376,142 388,142 388,154" fill="none" stroke="#E05A9A" stroke-width="1.8"/>

  <!-- Angle labels inside -->
  <text x="382" y="84" font-size="10.5" font-weight="800" fill="#1D6FA5">45°</text>
  <text x="444" y="148" font-size="10.5" font-weight="800" fill="#1D6FA5">45°</text>

  <!-- Side labels -->
  <text x="364" y="105" text-anchor="end" font-size="12.5" font-weight="800" fill="#1D6FA5">1</text>
  <text x="430" y="170" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1D6FA5">1</text>
  <text x="444" y="96" text-anchor="start" font-size="12.5" font-weight="800" fill="#6D28D9">√2</text>

  <!-- Ratio note -->
  <rect x="514" y="70" width="96" height="50" rx="8" fill="#FFFFFF" stroke="#38BDF8" stroke-width="1.2"/>
  <text x="562" y="90" text-anchor="middle" font-size="10.2" font-weight="800" fill="#1D6FA5">อัตราส่วนด้าน</text>
  <text x="562" y="108" text-anchor="middle" font-size="11.5" font-weight="800" fill="#0F172A">1 : 1 : √2</text>
</svg>
"""

SVG_ELEVATION_DEPRESSION = """
<svg viewBox="0 0 640 206" width="100%" height="190" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="202" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- LEFT PANEL: Angle of Elevation -->
  <text x="158" y="23" text-anchor="middle" font-size="12.5" font-weight="800" fill="#BE3B78">1. มุมเงย (Angle of Elevation)</text>

  <!-- Ground -->
  <line x1="24" y1="176" x2="292" y2="176" stroke="#64748B" stroke-width="2"/>
  <!-- Building on right -->
  <rect x="236" y="50" width="38" height="126" rx="3" fill="#EFF8FF" stroke="#3B9EE3" stroke-width="2"/>
  <rect x="245" y="62" width="8" height="12" fill="#BAE6FD"/>
  <rect x="259" y="62" width="8" height="12" fill="#BAE6FD"/>
  <rect x="245" y="84" width="8" height="12" fill="#BAE6FD"/>
  <rect x="259" y="84" width="8" height="12" fill="#BAE6FD"/>

  <!-- Observer stick figure at x=66, eye at (66, 142) -->
  <circle cx="66" cy="142" r="5" fill="#BE3B78"/>
  <line x1="66" y1="147" x2="66" y2="176" stroke="#BE3B78" stroke-width="2.5"/>
  <text x="48" y="164" text-anchor="end" font-size="10" font-weight="700" fill="#BE3B78">สูง h₀</text>

  <!-- Horizontal eye-level dashed line -->
  <line x1="66" y1="142" x2="236" y2="142" stroke="#3B9EE3" stroke-width="1.8" stroke-dasharray="5,3"/>
  <text x="152" y="156" text-anchor="middle" font-size="10" font-weight="700" fill="#1D6FA5">เส้นระดับสายตา (แนวนอน)</text>

  <!-- Line of sight UP to top of building (236, 50) -->
  <line x1="66" y1="142" x2="236" y2="50" stroke="#E05A9A" stroke-width="2.6"/>
  <!-- Right angle mark -->
  <polyline points="226,142 226,132 236,132" fill="none" stroke="#3B9EE3" stroke-width="1.6"/>

  <!-- Elevation arc -->
  <path d="M 106,142 A 40,40 0 0 0 101,123" fill="none" stroke="#E05A9A" stroke-width="2.2"/>
  <text x="115" y="135" font-size="11" font-weight="800" fill="#BE3B78">มุมเงย θ</text>
  <text x="116" y="78" text-anchor="middle" font-size="10.2" font-weight="700" fill="#BE3B78">แนวสายตามองขึ้น</text>
  <text x="158" y="192" text-anchor="middle" font-size="10.5" font-weight="700" fill="#334155">ความสูงตึกทั้งหมด = (ระยะห่าง × tan θ) + h₀</text>

  <!-- Divider -->
  <line x1="318" y1="16" x2="318" y2="190" stroke="#E2E8F0" stroke-width="1.4" stroke-dasharray="4,4"/>

  <!-- RIGHT PANEL: Angle of Depression -->
  <text x="478" y="23" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1D6FA5">2. มุมก้ม (Angle of Depression)</text>

  <!-- Water / ground line -->
  <line x1="342" y1="170" x2="616" y2="170" stroke="#38BDF8" stroke-width="2.2"/>
  <!-- Cliff / Lighthouse on left -->
  <rect x="352" y="56" width="38" height="114" rx="3" fill="#FFF0F6" stroke="#E05A9A" stroke-width="2"/>
  <text x="371" y="118" text-anchor="middle" font-size="10.5" font-weight="800" fill="#BE3B78">สูง H</text>

  <!-- Horizontal eye-level dashed line from top of cliff (390, 56) -->
  <line x1="390" y1="56" x2="584" y2="56" stroke="#3B9EE3" stroke-width="1.8" stroke-dasharray="5,3"/>
  <text x="506" y="49" text-anchor="middle" font-size="10" font-weight="700" fill="#1D6FA5">เส้นระดับสายตา (แนวนอน)</text>

  <!-- Boat on water at (566, 170) -->
  <polygon points="550,164 584,164 578,170 556,170" fill="#1D6FA5"/>
  <text x="568" y="185" text-anchor="middle" font-size="10" font-weight="700" fill="#1D6FA5">เรือ</text>

  <!-- Line of sight DOWN from (390, 56) to (566, 170) -->
  <line x1="390" y1="56" x2="566" y2="170" stroke="#E05A9A" stroke-width="2.6"/>
  <!-- Right angle at base (390, 170) -->
  <polyline points="390,159 401,159 401,170" fill="none" stroke="#3B9EE3" stroke-width="1.6"/>

  <!-- Depression arc at top (390, 56) -->
  <path d="M 432,56 A 42,42 0 0 1 425,79" fill="none" stroke="#E05A9A" stroke-width="2.2"/>
  <text x="440" y="75" font-size="11" font-weight="800" fill="#BE3B78">มุมก้ม θ</text>

  <!-- Alternate interior angle arc at boat (566, 170) -->
  <path d="M 526,170 A 40,40 0 0 1 533,149" fill="none" stroke="#1D6FA5" stroke-width="2.2"/>
  <text x="518" y="164" text-anchor="end" font-size="11" font-weight="800" fill="#1D6FA5">θ (มุมแย้ง)</text>

  <text x="478" y="196" text-anchor="middle" font-size="10.5" font-weight="700" fill="#334155">เส้นระดับขนานพื้น → มุมก้ม = มุมเงยจากเรือ</text>
</svg>
"""

SVG_TWO_POINTS = """
<svg viewBox="0 0 640 162" width="100%" height="150" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="158" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- Ground -->
  <line x1="34" y1="130" x2="364" y2="130" stroke="#64748B" stroke-width="2"/>
  <!-- Tower on right at x=316, top y=28 -->
  <line x1="316" y1="28" x2="316" y2="130" stroke="#E05A9A" stroke-width="4" stroke-linecap="round"/>
  <polyline points="305,130 305,119 316,119" fill="none" stroke="#3B9EE3" stroke-width="1.6"/>
  <text x="330" y="84" font-size="12" font-weight="800" fill="#BE3B78">สูง h</text>

  <!-- Point A=(66, 130) angle 30 deg, Point B=(236, 130) angle 60 deg -->
  <line x1="66" y1="130" x2="316" y2="28" stroke="#3B9EE3" stroke-width="2.2"/>
  <line x1="236" y1="130" x2="316" y2="28" stroke="#E05A9A" stroke-width="2.2"/>

  <!-- Dots -->
  <circle cx="66" cy="130" r="4" fill="#1D6FA5"/>
  <circle cx="236" cy="130" r="4" fill="#BE3B78"/>
  <circle cx="316" cy="130" r="4" fill="#334155"/>

  <!-- Angles -->
  <path d="M 102,130 A 36,36 0 0 0 99,117" fill="none" stroke="#3B9EE3" stroke-width="2"/>
  <text x="110" y="124" font-size="11" font-weight="800" fill="#1D6FA5">30°</text>
  <path d="M 262,130 A 26,26 0 0 0 253,109" fill="none" stroke="#E05A9A" stroke-width="2"/>
  <text x="268" y="122" font-size="11" font-weight="800" fill="#BE3B78">60°</text>

  <!-- Point & Distance Labels -->
  <text x="66" y="146" text-anchor="middle" font-size="11" font-weight="800" fill="#1D6FA5">A</text>
  <text x="236" y="146" text-anchor="middle" font-size="11" font-weight="800" fill="#BE3B78">B</text>
  <text x="316" y="146" text-anchor="middle" font-size="11" font-weight="800" fill="#334155">C</text>
  <text x="151" y="146" text-anchor="middle" font-size="11" font-weight="800" fill="#334155">ระยะเดินเข้าหา (d)</text>
  <text x="276" y="146" text-anchor="middle" font-size="11" font-weight="800" fill="#BE3B78">x</text>

  <!-- Right side key steps -->
  <line x1="380" y1="16" x2="380" y2="146" stroke="#E2E8F0" stroke-width="1.4" stroke-dasharray="4,4"/>
  <text x="508" y="30" text-anchor="middle" font-size="12" font-weight="800" fill="#1E293B">หลักตั้งสมการโจทย์มอง 2 จุด</text>
  <rect x="396" y="42" width="224" height="44" rx="8" fill="#FFF0F6" stroke="#F472B6" stroke-width="1.2"/>
  <text x="508" y="60" text-anchor="middle" font-size="10.8" font-weight="800" fill="#BE3B78">รูปเล็ก (△ ด้านใน): tan 60° = h / x</text>
  <text x="508" y="77" text-anchor="middle" font-size="10.5" font-weight="600" fill="#475569">เขียน x ในรูปของ h → x = h / √3</text>

  <rect x="396" y="94" width="224" height="48" rx="8" fill="#EFF8FF" stroke="#38BDF8" stroke-width="1.2"/>
  <text x="508" y="113" text-anchor="middle" font-size="10.8" font-weight="800" fill="#1D6FA5">รูปใหญ่ (△ ด้านนอก): tan 30° = h / (d + x)</text>
  <text x="508" y="131" text-anchor="middle" font-size="10.5" font-weight="600" fill="#475569">แทนค่า x แล้วแก้สมการหา h ได้ทันที</text>
</svg>
"""


# ==============================================================================
# 3. CHAPTER SPECIFICATION
# ==============================================================================
SPEC = {
    "chapter_no": "16",
    "kicker": "คณิตศาสตร์ ม.ต้น · บทที่ 16",
    "title_main": "อัตราส่วนตรีโกณมิติ",
    "title_accent": "(Trigonometric Ratios)",
    "subtitle": "เข้าใจนิยาม sin, cos, tan และส่วนกลับ cosec, sec, cot บนรูปสามเหลี่ยมมุมฉาก ค่ามุมพิเศษ 30°, 45°, 60° เอกลักษณ์พื้นฐานและโคฟังก์ชัน พร้อมการประยุกต์มุมเงย มุมก้ม วัดความสูงและระยะทาง แบบฝึกหัด 20 ข้อและเฉลยละเอียด",
    "parts": [
        # ======================================================================
        # PART 1
        # ======================================================================
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "อัตราส่วนตรีโกณมิติของสามเหลี่ยมมุมฉาก และค่ามุมพิเศษ 30°, 45°, 60°",
            "toc_desc": "นิยาม sin, cos, tan, cosec, sec, cot ตารางค่ามุมพิเศษ และเอกลักษณ์พื้นฐาน ม.3",
            "theory_pages": [
                {
                    "title": "นิยามอัตราส่วนตรีโกณมิติบนรูปสามเหลี่ยมมุมฉาก",
                    "toc_title": "1.1 นิยามอัตราส่วนตรีโกณมิติ 6 อัตราส่วน",
                    "toc_desc": "การเรียกชื่อด้าน ข้าม/ชิด/ฉาก อัตราส่วนหลัก 3 ตัว และอัตราส่วนส่วนกลับ 3 ตัว",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
                      <h2 class="ch-title">อัตราส่วนตรีโกณมิติของรูปสามเหลี่ยมมุมฉาก</h2>
                      <p class="ch-lead">ทำความรู้จักความสัมพันธ์ระหว่างขนาดของมุมแหลมกับอัตราส่วนความยาวด้านของรูปสามเหลี่ยมมุมฉาก ทั้ง 6 อัตราส่วนพื้นฐานระดับ ม.3</p>
                    </div>

                    <div class="sub-h3">1. การเรียกชื่อด้านของรูปสามเหลี่ยมมุมฉากเทียบกับมุมที่สนใจ</div>
                    <p class="prose">
                      รูปสามเหลี่ยมมุมฉากสองรูปใดๆ ที่มีขนาดของมุมแหลมเท่ากันจะเป็นรูปสามเหลี่ยมคล้ายกัน ทำให้อัตราส่วนความยาวด้านคู่ที่สมนัยกันมีค่าคงตัวเสมอ
                      เราเรียกอัตราส่วนเหล่านี้ว่า <b>อัตราส่วนตรีโกณมิติ</b> โดยกำหนดชื่อด้านทั้งสามเทียบกับมุมแหลม {m("A")} ดังภาพ
                    </p>
                    {SVG_RIGHT_TRIANGLE_TRIG}

                    <div class="sub-h3">2. ตารางสรุปอัตราส่วนตรีโกณมิติทั้ง 6 ตัว</div>
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th style="width:20%;">อัตราส่วนหลัก</th>
                          <th style="width:28%;">นิยามจากด้าน</th>
                          <th style="width:22%;">อัตราส่วนส่วนกลับ</th>
                          <th style="width:30%;">ความสัมพันธ์สำคัญ</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>ไซน์ ({m("sin A")})</b></td>
                          <td>{frac("ข้าม", "ฉาก")} = {frac("a", "c")}</td>
                          <td><b>โคเซแคนต์ ({m("cosec A")})</b></td>
                          <td>{m("cosec A")} = {frac("1", "sin A")} = {frac("ฉาก", "ข้าม")}</td>
                        </tr>
                        <tr>
                          <td><b>โคไซน์ ({m("cos A")})</b></td>
                          <td>{frac("ชิด", "ฉาก")} = {frac("b", "c")}</td>
                          <td><b>เซแคนต์ ({m("sec A")})</b></td>
                          <td>{m("sec A")} = {frac("1", "cos A")} = {frac("ฉาก", "ชิด")}</td>
                        </tr>
                        <tr>
                          <td><b>แทนเจนต์ ({m("tan A")})</b></td>
                          <td>{frac("ข้าม", "ชิด")} = {frac("a", "b")}</td>
                          <td><b>โคแทนเจนต์ ({m("cot A")})</b></td>
                          <td>{m("cot A")} = {frac("1", "tan A")} = {frac("ชิด", "ข้าม")}</td>
                        </tr>
                      </tbody>
                    </table>

                    <div class="warn-strip">
                      <b>จุดที่มักพลาดในห้องสอบ:</b> (1) ด้าน "ข้าม" และ "ชิด" จะสลับกันเมื่อเปลี่ยนไปมองมุมแหลมอีกมุมหนึ่ง (มุม {m("B")}) แต่ด้าน "ฉาก" อยู่ตรงข้ามมุมฉากเสมอ &nbsp;|&nbsp;
                      (2) จำคู่ส่วนกลับง่ายๆ: {m("sin")} คู่ {m("cosec")} (s คู่ c), {m("cos")} คู่ {m("sec")} (c คู่ s), และ {m("tan A = ") + frac("sin A", "cos A")}
                    </div>
                    """,
                },
                {
                    "title": "ค่ามุมพิเศษ 30°, 45°, 60° และเอกลักษณ์พื้นฐาน",
                    "toc_title": "1.2 ค่ามุมพิเศษ 30°, 45°, 60° และเอกลักษณ์พื้นฐาน",
                    "toc_desc": "ที่มาของสามเหลี่ยมพิเศษ ตารางค่ามุม เอกลักษณ์ sin²A + cos²A = 1 และโคฟังก์ชัน",
                    "html": f"""
                    <div class="sub-h3">3. สามเหลี่ยมพิเศษ 30°–60°–90° และ 45°–45°–90°</div>
                    {SVG_SPECIAL_TRIANGLES}

                    <table class="clean-table" style="margin-top:4px;">
                      <thead>
                        <tr>
                          <th style="width:16%;">มุม ({m("A")})</th>
                          <th style="width:14%;">{m("sin A")}</th>
                          <th style="width:14%;">{m("cos A")}</th>
                          <th style="width:14%;">{m("tan A")}</th>
                          <th style="width:14%;">{m("cosec A")}</th>
                          <th style="width:14%;">{m("sec A")}</th>
                          <th style="width:14%;">{m("cot A")}</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>30°</b></td>
                          <td>{frac("1", "2")}</td>
                          <td>{frac(sqrt("3"), "2")}</td>
                          <td>{frac("1", sqrt("3"))}</td>
                          <td>{m("2")}</td>
                          <td>{frac("2", sqrt("3"))}</td>
                          <td>{sqrt("3")}</td>
                        </tr>
                        <tr>
                          <td><b>45°</b></td>
                          <td>{frac(sqrt("2"), "2")}</td>
                          <td>{frac(sqrt("2"), "2")}</td>
                          <td>{m("1")}</td>
                          <td>{sqrt("2")}</td>
                          <td>{sqrt("2")}</td>
                          <td>{m("1")}</td>
                        </tr>
                        <tr>
                          <td><b>60°</b></td>
                          <td>{frac(sqrt("3"), "2")}</td>
                          <td>{frac("1", "2")}</td>
                          <td>{sqrt("3")}</td>
                          <td>{frac("2", sqrt("3"))}</td>
                          <td>{m("2")}</td>
                          <td>{frac("1", sqrt("3"))}</td>
                        </tr>
                      </tbody>
                    </table>

                    <div class="sub-h3">4. เอกลักษณ์พื้นฐานและสมบัติโคฟังก์ชัน (ระดับ ม.3)</div>
                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">เอกลักษณ์พีทาโกรัส</span>
                        <div class="mr-title">{m("sin²A + cos²A = 1")}</div>
                        <p>
                          ได้จาก {m("a² + b² = c²")} แล้วหารตลอดด้วย {m("c²")}<br>
                          หมายเหตุ: {m("sin²A")} หมายถึง {m("(sin A)²")}
                        </p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">โคฟังก์ชัน (มุมรวมกัน 90°)</span>
                        <div class="mr-title">{m("sin A = cos(90° - A)")}</div>
                        <p>
                          ถ้า {m("A + B = 90°")} จะได้ {m("sin A = cos B")},<br>
                          {m("tan A = cot B")} และ {m("tan A · tan B = 1")}
                        </p>
                      </div>
                    </div>

                    <div class="two-col" style="margin-top:8px;">
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 1 · ทราบค่า 1 ตัว หาตัวอื่น</div>
                        <p class="ex-q">กำหนดมุมแหลม {m("A")} โดยมี {m("sin A = ") + frac("5", "13")} จงหา {m("cos A, tan A")} และ {m("sec A")}</p>
                        <div class="ex-sol">
                          ให้ ข้าม = 5, ฉาก = 13 → หาชิดจากพีทาโกรัส: {m("b = ") + sqrt("13² - 5²") + m(" = 12")}<br>
                          จะได้ {m("cos A = ") + frac("12", "13")}, {m("tan A = ") + frac("5", "12")} และ {m("sec A = ") + frac("13", "12")}
                        </div>
                      </div>
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 2 · คำนวณนิพจน์มุมพิเศษ</div>
                        <p class="ex-q">จงหาค่าของ {m("sin 30° cos 60° + cos 30° sin 60° + tan²45°")}</p>
                        <div class="ex-sol">
                          แทนค่า: {frac("1", "2")}·{frac("1", "2")} + {frac(sqrt("3"), "2")}·{frac(sqrt("3"), "2")} + 1² = {frac("1", "4")} + {frac("3", "4")} + 1 = <b>2</b>
                          <div class="ans-highlight">ตอบ 2</div>
                        </div>
                      </div>
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 1,
                    "tag": "พื้นฐาน · นิยามจากสามเหลี่ยมมุมฉาก",
                    "body": "รูปสามเหลี่ยมมุมฉาก ABC มีมุม C เป็นมุมฉาก ด้าน AC = 8 ซม. และด้าน BC = 6 ซม. จงหาค่าของ sin A, cos A และ tan A ในรูปเศษส่วนอย่างต่ำ",
                    "short_ans": "sin A = 3/5, cos A = 4/5, tan A = 3/4",
                    "sol_html": (
                        "<p>หาด้านตรงข้ามมุมฉาก AB ด้วยพีทาโกรัส: AB² = AC² + BC² = 8² + 6² = 64 + 36 = 100 → AB = 10 ซม.<br>"
                        "เทียบกับมุม A: ด้านข้าม = BC = 6, ด้านชิด = AC = 8, ด้านฉาก = AB = 10<br>"
                        f"• sin A = {frac('6', '10')} = <b>{frac('3', '5')}</b> &nbsp;|&nbsp; "
                        f"• cos A = {frac('8', '10')} = <b>{frac('4', '5')}</b> &nbsp;|&nbsp; "
                        f"• tan A = {frac('6', '8')} = <b>{frac('3', '4')}</b></p>"
                    ),
                },
                {
                    "num": 2,
                    "tag": "พื้นฐาน · เปรียบเทียบมุม A และมุม B",
                    "body": "รูปสามเหลี่ยมมุมฉาก ABC มีมุม C เป็นมุมฉาก ด้าน BC = 5 ซม. และด้าน AB = 13 ซม. จงหาค่าของ sin A + cos B + tan B",
                    "short_ans": "206/65",
                    "sol_html": (
                        "<p>หาด้าน AC: AC² = AB² - BC² = 13² - 5² = 169 - 25 = 144 → AC = 12 ซม.<br>"
                        f"• มุม A (ข้าม=5, ชิด=12, ฉาก=13): sin A = {frac('5', '13')}<br>"
                        f"• มุม B (ข้าม=12, ชิด=5, ฉาก=13): cos B = {frac('5', '13')}, tan B = {frac('12', '5')}<br>"
                        f"รวมค่า: {frac('5', '13')} + {frac('5', '13')} + {frac('12', '5')} = {frac('10', '13')} + {frac('12', '5')} = {frac('50 + 156', '65')} = <b>{frac('206', '65')}</b></p>"
                    ),
                },
                {
                    "num": 3,
                    "tag": "พื้นฐาน · อัตราส่วนส่วนกลับ",
                    "body": f"กำหนดให้มุม A เป็นมุมแหลม โดยมี cos A = {frac('8', '17')} จงหาค่าของ cosec A, sec A และ cot A",
                    "short_ans": "cosec A = 17/15, sec A = 17/8, cot A = 8/15",
                    "sol_html": (
                        "<p>จาก cos A = ชิด/ฉาก = 8/17 ให้ด้านชิด = 8 และด้านฉาก = 17<br>"
                        "หาด้านข้ามจากพีทาโกรัส: a² = 17² - 8² = 289 - 64 = 225 → ด้านข้าม = 15<br>"
                        f"• cosec A = ฉาก/ข้าม = <b>{frac('17', '15')}</b> &nbsp;|&nbsp; "
                        f"• sec A = ฉาก/ชิด = <b>{frac('17', '8')}</b> &nbsp;|&nbsp; "
                        f"• cot A = ชิด/ข้าม = <b>{frac('8', '15')}</b></p>"
                    ),
                },
                {
                    "num": 4,
                    "tag": "พื้นฐาน · แทนค่ามุมพิเศษ",
                    "body": "จงหาค่าของ 4 sin 30° + 2 cos 60° + 3 tan 45°",
                    "short_ans": "6",
                    "sol_html": (
                        f"<p>แทนค่าจากตารางมุมพิเศษ: sin 30° = {frac('1', '2')}, cos 60° = {frac('1', '2')}, tan 45° = 1<br>"
                        f"4({frac('1', '2')}) + 2({frac('1', '2')}) + 3(1) = 2 + 1 + 3 = <b>6</b></p>"
                    ),
                },
                {
                    "num": 5,
                    "tag": "มาตรฐาน · นิพจน์กำลังสองของมุมพิเศษ",
                    "body": "จงหาค่าของ 2 sin²60° + cos²45° + tan²30°",
                    "short_ans": "7/3",
                    "sol_html": (
                        f"<p>แทนค่า: sin 60° = {frac(sqrt('3'), '2')}, cos 45° = {frac(sqrt('2'), '2')}, tan 30° = {frac('1', sqrt('3'))}<br>"
                        f"2({frac('3', '4')}) + {frac('2', '4')} + {frac('1', '3')} = {frac('3', '2')} + {frac('1', '2')} + {frac('1', '3')} = 2 + {frac('1', '3')} = <b>{frac('7', '3')}</b></p>"
                    ),
                },
                {
                    "num": 6,
                    "tag": "มาตรฐาน · ส่วนกลับของมุมพิเศษ",
                    "body": "จงหาค่าของ sec²45° + cosec²30° - cot²60°",
                    "short_ans": "17/3",
                    "sol_html": (
                        f"<p>หาค่าส่วนกลับแต่ละตัว: sec 45° = {sqrt('2')}, cosec 30° = 2, cot 60° = {frac('1', sqrt('3'))}<br>"
                        f"ยกกำลังสองแล้วคำนวณ: ({sqrt('2')})² + 2² - ({frac('1', sqrt('3'))})² = 2 + 4 - {frac('1', '3')} = 6 - {frac('1', '3')} = <b>{frac('17', '3')}</b></p>"
                    ),
                },
                {
                    "num": 7,
                    "tag": "มาตรฐาน · หาความยาวด้านด้วยมุมพิเศษ",
                    "body": "รูปสามเหลี่ยมมุมฉาก PQR มีมุม Q เป็นมุมฉาก มุม P = 30° และด้านตรงข้ามมุมฉาก PR ยาว 16 ซม. จงหาความยาวของด้าน QR และด้าน PQ",
                    "short_ans": "QR = 8 ซม., PQ = 8√3 ซม.",
                    "sol_html": (
                        f"<p>• หาด้าน QR (ตรงข้ามมุม 30°): sin 30° = {frac('QR', '16')} → {frac('1', '2')} = {frac('QR', '16')} → QR = <b>8 ซม.</b><br>"
                        f"• หาด้าน PQ (ประชิดมุม 30°): cos 30° = {frac('PQ', '16')} → {frac(sqrt('3'), '2')} = {frac('PQ', '16')} → PQ = <b>8{sqrt('3')} ซม.</b></p>"
                    ),
                },
                {
                    "num": 8,
                    "tag": "มาตรฐาน · โคฟังก์ชันและเอกลักษณ์",
                    "body": "จงหาค่าของ sin²25° + sin²65° + tan 20° · tan 70°",
                    "short_ans": "2",
                    "sol_html": (
                        "<p>ใช้สมบัติโคฟังก์ชัน (มุมประกอบมุมฉาก):<br>"
                        "• เนื่องจาก 25° + 65° = 90° จึงได้ sin 65° = cos 25° → sin²25° + sin²65° = sin²25° + cos²25° = 1<br>"
                        "• เนื่องจาก 20° + 70° = 90° จึงได้ tan 70° = cot 20° → tan 20° · tan 70° = tan 20° · cot 20° = 1<br>"
                        "รวมทั้งสองส่วน = 1 + 1 = <b>2</b></p>"
                    ),
                },
                {
                    "num": 9,
                    "tag": "ประยุกต์ · หามุมแหลมจากสมการตรีโกณมิติ",
                    "body": f"กำหนดให้ A และ B เป็นมุมแหลม ถ้า sin(A + B) = {frac(sqrt('3'), '2')} และ cos(A - B) = {frac(sqrt('3'), '2')} จงหาขนาดของมุม A และมุม B",
                    "short_ans": "A = 45°, B = 15°",
                    "sol_html": (
                        f"<p>• จาก sin(A + B) = {frac(sqrt('3'), '2')} และ sin 60° = {frac(sqrt('3'), '2')} จะได้ A + B = 60° ... (1)<br>"
                        f"• จาก cos(A - B) = {frac(sqrt('3'), '2')} และ cos 30° = {frac(sqrt('3'), '2')} จะได้ A - B = 30° ... (2)<br>"
                        "นำ (1) + (2): 2A = 90° → <b>A = 45°</b> และแทนกลับใน (1) ได้ <b>B = 15°</b></p>"
                    ),
                },
                {
                    "num": 10,
                    "tag": "ท้าทาย · คำนวณนิพจน์จากค่า tan A",
                    "body": f"กำหนดให้ A เป็นมุมแหลม โดยมี tan A = {frac('3', '4')} จงหาค่าของ {frac('5 sin A - 2 cos A', '5 sin A + 2 cos A')}",
                    "short_ans": "7/23",
                    "sol_html": (
                        "<p><b>วิธีที่ 1 (สร้างสามเหลี่ยม):</b> จาก tan A = 3/4 ได้ด้าน 3, 4, 5 → sin A = 3/5 และ cos A = 4/5<br>"
                        f"แทนค่า: ตัวเศษ = 5({frac('3', '5')}) - 2({frac('4', '5')}) = 3 - {frac('8', '5')} = {frac('7', '5')}, "
                        f"ตัวส่วน = 3 + {frac('8', '5')} = {frac('23', '5')} → ผลหาร = <b>{frac('7', '23')}</b><br>"
                        f"<b>วิธีที่ 2 (หารด้วย cos A ทั้งเศษและส่วน):</b> {frac('5 tan A - 2', '5 tan A + 2')} = {frac('15/4 - 2', '15/4 + 2')} = {frac('7/4', '23/4')} = <b>{frac('7', '23')}</b></p>"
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
            "title": "การประยุกต์อัตราส่วนตรีโกณมิติ (มุมเงย มุมก้ม วัดความสูงและระยะทาง)",
            "toc_desc": "ความหมายของมุมเงยและมุมก้ม การคำนวณความสูงตึก หอคอย บันได เรือ และโจทย์มอง 2 จุด",
            "theory_pages": [
                {
                    "title": "มุมเงย มุมก้ม และขั้นตอนการแก้โจทย์ปัญหา",
                    "toc_title": "2.1 มุมเงย มุมก้ม และขั้นตอนการแก้โจทย์ปัญหา",
                    "toc_desc": "ความแตกต่างของมุมเงย-มุมก้ม เส้นระดับสายตา สมบัติมุมแย้ง และขั้นตอนเลือกอัตราส่วน",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
                      <h2 class="ch-title">การประยุกต์ตรีโกณมิติ : มุมเงยและมุมก้ม</h2>
                      <p class="ch-lead">นำความรู้เรื่องอัตราส่วนตรีโกณมิติไปใช้วัดความสูงของตึก เสาธง หอคอย และระยะห่างของวัตถุที่ไม่สามารถใช้ตลับเมตรวัดได้โดยตรง</p>
                    </div>

                    <div class="sub-h3">1. ความหมายของเส้นระดับสายตา มุมเงย และมุมก้ม</div>
                    <p class="prose">
                      เมื่อผู้สังเกตมองตรงไปข้างหน้าในแนวขนานกับพื้นราบ เราเรียกแนวนี้ว่า <b>เส้นระดับสายตา</b>
                      ถ้าเงยหน้าขึ้นมองวัตถุที่อยู่สูงกว่า มุมระหว่างเส้นระดับสายตากับแนวสายตาเรียกว่า <b>มุมเงย</b>
                      และถ้าก้มหน้าลงมองวัตถุที่อยู่ต่ำกว่า มุมระหว่างเส้นระดับสายตากับแนวสายตาเรียกว่า <b>มุมก้ม</b>
                    </p>
                    {SVG_ELEVATION_DEPRESSION}

                    <div class="sub-h3">2. ขั้นตอนการแก้โจทย์ปัญหาความสูงและระยะทาง</div>
                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">ขั้นที่ 1 – 2</span>
                        <div class="mr-title">วาดรูปและระบุสามเหลี่ยมมุมฉาก</div>
                        <p>
                          • วาดรูปคร่าวๆ ลากเส้นระดับสายตาให้ขนานกับพื้น<br>
                          • ถ้าโจทย์ให้ <b>มุมก้ม</b> ให้ถ่ายมุมลงมาที่พื้นด้วยสมบัติมุมแย้ง<br>
                          • เขียนความยาวด้านที่โจทย์บอกและตัวแปรที่ต้องการหา
                        </p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">ขั้นที่ 3 – 4</span>
                        <div class="mr-title">เลือกอัตราส่วนและตรวจระดับสายตา</div>
                        <p>
                          • เกี่ยวข้องกับ ข้าม–ชิด → ใช้ {m("tan")}<br>
                          • เกี่ยวข้องกับ ข้าม–ฉาก → ใช้ {m("sin")} | ชิด–ฉาก → ใช้ {m("cos")}<br>
                          • หากโจทย์ระบุความสูงระดับสายตา <b>อย่าลืมบวกเพิ่มตอนท้าย</b>
                        </p>
                      </div>
                    </div>

                    <div class="warn-strip">
                      <b>จุดที่มักพลาดในเรื่องมุมก้ม-มุมเงย:</b> (1) มุมก้มวัดจาก <b>เส้นแนวนอน</b> ลงมา ไม่ใช่วัดจากแนวตั้งของผนังตึก &nbsp;|&nbsp;
                      (2) ตอบในรูปติดรากที่สอง ({m(sqrt("2"))}, {m(sqrt("3"))}) เว้นแต่โจทย์กำหนดค่าประมาณ ({m(sqrt("2") + " ≈ 1.414")}, {m(sqrt("3") + " ≈ 1.732")})
                    </div>
                    """,
                },
                {
                    "title": "ตัวอย่างโจทย์ยอดนิยม และเทคนิคโจทย์มอง 2 จุด",
                    "toc_title": "2.2 ตัวอย่างโจทย์ความสูง-ระยะทาง และโจทย์มอง 2 จุด",
                    "toc_desc": "โจทย์ระดับสายตา โจทย์ประภาคาร-เรือ และวิธีตั้งสมการโจทย์มองยอดตึกจาก 2 จุด",
                    "html": f"""
                    <div class="sub-h3">3. ตัวอย่างโจทย์ความสูงและระยะทางพื้นฐาน</div>
                    <div class="two-col">
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 3 · ความสูงพร้อมระดับสายตา</div>
                        <p class="ex-q">ต้นยืนห่างจากโคนเสาธง 12 เมตร มองยอดเสาธงเป็นมุมเงย 60° ถ้าระดับสายตาของต้นสูง 1.5 เมตร เสาธงสูงประมาณกี่เมตร (ใช้ {m(sqrt("3") + " ≈ 1.732")})</p>
                        <div class="ex-sol">
                          ให้ส่วนที่สูงกว่าระดับสายตา = {m("h₁")}<br>
                          {m("tan 60° = ") + frac("h₁", "12")} → {m("h₁ = 12" + sqrt("3") + " ≈ 12(1.732) = 20.78")} ม.<br>
                          บวกระดับสายตา: {m("20.78 + 1.5 = 22.28")} เมตร
                          <div class="ans-highlight">ตอบ 12{sqrt("3")} + 1.5 ม. (ประมาณ 22.28 ม.)</div>
                        </div>
                      </div>
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 4 · มุมก้มจากประภาคาร</div>
                        <p class="ex-q">จากยอดประภาคารสูง 30 เมตร มองเห็นเรือลำหนึ่งบนผิวน้ำเป็นมุมก้ม 30° เรืออยู่ห่างจากฐานประภาคารกี่เมตร</p>
                        <div class="ex-sol">
                          มุมก้ม 30° เท่ากับมุมเงยจากเรือ 30° (มุมแย้ง)<br>
                          {m("tan 30° = ") + frac("30", "d")} → {frac("1", sqrt("3"))} = {frac("30", "d")}<br>
                          คูณไขว้ได้ {m("d = 30" + sqrt("3"))} เมตร
                          <div class="ans-highlight">ตอบ 30{sqrt("3")} เมตร</div>
                        </div>
                      </div>
                    </div>

                    <div class="sub-h3">4. โจทย์มอง 2 จุด (สามเหลี่ยมมุมฉากซ้อนกัน — ออกสอบบ่อย)</div>
                    {SVG_TWO_POINTS}

                    <div class="example-box" style="margin-top:4px;">
                      <div class="ex-label">ตัวอย่างที่ 5 · โจทย์เดินเข้าหาหอคอย (มุมเปลี่ยนจาก 30° เป็น 60°)</div>
                      <p class="ex-q">ผู้สังเกตยืนที่จุด A มองยอดหอคอยเป็นมุมเงย 30° เมื่อเดินตรงเข้าหาหอคอยเป็นระยะทาง 40 เมตร ถึงจุด B มองยอดหอคอยเป็นมุมเงย 60° หอคอยนี้สูงกี่เมตร</p>
                      <div class="ex-sol">
                        ให้หอคอยสูง {m("h")} เมตร และจุด B อยู่ห่างจากฐานหอคอย {m("x")} เมตร<br>
                        • จากรูปสามเหลี่ยมเล็ก (มุม 60°): {m("tan 60° = ") + frac("h", "x")} → {m(sqrt("3") + " = ") + frac("h", "x")} → {m("x = ") + frac("h", sqrt("3"))}<br>
                        • จากรูปสามเหลี่ยมใหญ่ (มุม 30°): {m("tan 30° = ") + frac("h", "40 + x")} → {frac("1", sqrt("3"))} = {frac("h", "40 + x")} → {m("40 + x = h" + sqrt("3"))}<br>
                        • แทน {m("x = ") + frac("h", sqrt("3"))}: {m("40 + ") + frac("h", sqrt("3")) + m(" = h" + sqrt("3"))} → คูณ {m(sqrt("3"))} ตลอดได้ {m("40" + sqrt("3") + " + h = 3h")} → {m("2h = 40" + sqrt("3"))} → {m("h = 20" + sqrt("3"))}
                        <div class="ans-highlight">ตอบ 20{sqrt("3")} เมตร</div>
                      </div>
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 11,
                    "tag": "พื้นฐาน · บันไดพาดกำแพง",
                    "body": "บันไดยาว 10 เมตร พาดพิงกำแพงตั้งฉากกับพื้น โดยตัวบันไดทำมุม 60° กับพื้นราบ ปลายบันไดอยู่สูงจากพื้นกี่เมตร และโคนบันไดอยู่ห่างจากกำแพงกี่เมตร",
                    "short_ans": "สูง 5√3 ม., ห่างกำแพง 5 ม.",
                    "sol_html": (
                        f"<p>• ความสูงจากพื้น (ด้านข้ามมุม 60°): sin 60° = {frac('h', '10')} → {frac(sqrt('3'), '2')} = {frac('h', '10')} → h = <b>5{sqrt('3')} เมตร</b><br>"
                        f"• ระยะห่างจากกำแพง (ด้านชิดมุม 60°): cos 60° = {frac('d', '10')} → {frac('1', '2')} = {frac('d', '10')} → d = <b>5 เมตร</b></p>"
                    ),
                },
                {
                    "num": 12,
                    "tag": "พื้นฐาน · เงาของเสาธง",
                    "body": "ในเวลาที่แสงอาทิตย์ส่องลงมาทำมุม 45° กับพื้นราบ เสาธงต้นหนึ่งทอดเงาบนพื้นราบยาว 15 เมตร เสาธงต้นนี้สูงกี่เมตร",
                    "short_ans": "15 เมตร",
                    "sol_html": (
                        f"<p>ให้เสาธงสูง h เมตร จะได้รูปสามเหลี่ยมมุมฉากที่มีมุมเงย 45° และฐาน (เงา) ยาว 15 เมตร<br>"
                        f"tan 45° = {frac('h', '15')} → 1 = {frac('h', '15')} → h = <b>15 เมตร</b></p>"
                    ),
                },
                {
                    "num": 13,
                    "tag": "พื้นฐาน · ความสูงพร้อมระดับสายตา",
                    "body": "เมย์ยืนห่างจากตึกเรียน 24 เมตร มองขึ้นไปยังยอดตึกเป็นมุมเงย 30° ถ้าระดับสายตาของเมย์อยู่สูงจากพื้นดิน 1.6 เมตร ตึกเรียนสูงกี่เมตร (ตอบในรูปติดรากที่สอง)",
                    "short_ans": "8√3 + 1.6 เมตร",
                    "sol_html": (
                        f"<p>หาความสูงของตึกส่วนที่เหนือระดับสายตา (h₁):<br>"
                        f"tan 30° = {frac('h₁', '24')} → {frac('1', sqrt('3'))} = {frac('h₁', '24')} → h₁ = {frac('24', sqrt('3'))} = 8{sqrt('3')} เมตร<br>"
                        f"รวมกับความสูงระดับสายตา 1.6 เมตร จะได้ตึกเรียนสูง <b>8{sqrt('3')} + 1.6 เมตร</b></p>"
                    ),
                },
                {
                    "num": 14,
                    "tag": "มาตรฐาน · เชือกว่าว",
                    "body": "เด็กชายคนหนึ่งปล่อยว่าวโดยใช้เชือกยาว 80 เมตร เชือกขึงตึงเป็นเส้นตรงและทำมุมเงย 30° กับแนวระดับ ถ้ามือที่จับเชือกอยู่สูงจากพื้น 1.2 เมตร ว่าวลอยอยู่สูงจากพื้นดินกี่เมตร",
                    "short_ans": "41.2 เมตร",
                    "sol_html": (
                        f"<p>เชือกยาว 80 เมตรคือด้านตรงข้ามมุมฉาก หาความสูงเหนือระดับมือ (h₁):<br>"
                        f"sin 30° = {frac('h₁', '80')} → {frac('1', '2')} = {frac('h₁', '80')} → h₁ = 40 เมตร<br>"
                        "บวกความสูงมือจากพื้น 1.2 เมตร → ว่าวลอยสูงจากพื้น 40 + 1.2 = <b>41.2 เมตร</b></p>"
                    ),
                },
                {
                    "num": 15,
                    "tag": "มาตรฐาน · มุมก้มจากหอคอย",
                    "body": "เจ้าหน้าที่อยู่บนยอดหอคอยสูง 45 เมตร มองลงมาเห็นรถยนต์คันหนึ่งจอดอยู่บนพื้นราบเป็นมุมก้ม 60° รถยนต์คันนี้อยู่ห่างจากฐานหอคอยกี่เมตร",
                    "short_ans": "15√3 เมตร",
                    "sol_html": (
                        f"<p>จากสมบัติมุมแย้ง มุมเงยจากรถยนต์ไปยังยอดหอคอยเท่ากับ 60°<br>"
                        f"ให้ระยะห่างจากฐานหอคอยคือ d เมตร: tan 60° = {frac('45', 'd')} → {sqrt('3')} = {frac('45', 'd')}<br>"
                        f"จะได้ d = {frac('45', sqrt('3'))} = {frac('45' + sqrt('3'), '3')} = <b>15{sqrt('3')} เมตร</b></p>"
                    ),
                },
                {
                    "num": 16,
                    "tag": "มาตรฐาน · ใช้ค่าตารางตรีโกณมิติ",
                    "body": "จากยอดหน้าผาสูง 60 เมตร มองลงมาเห็นเรือลำหนึ่งเป็นมุมก้ม 37° (กำหนดให้ sin 37° ≈ 0.6, cos 37° ≈ 0.8 และ tan 37° ≈ 0.75) เรืออยู่ห่างจากฐานหน้าผาประมาณกี่เมตร และอยู่ห่างจากยอดหน้าผาเป็นระยะทางตรงประมาณกี่เมตร",
                    "short_ans": "ห่างฐาน 80 ม., ห่างยอด 100 ม.",
                    "sol_html": (
                        f"<p>มุมเงยจากเรือไปยังยอดหน้าผา = 37°<br>"
                        f"• ระยะห่างจากฐานหน้าผา (d): tan 37° = {frac('60', 'd')} → 0.75 = {frac('60', 'd')} → d = {frac('60', '0.75')} = <b>80 เมตร</b><br>"
                        f"• ระยะทางตรงจากยอดหน้าผา (L): sin 37° = {frac('60', 'L')} → 0.6 = {frac('60', 'L')} → L = {frac('60', '0.6')} = <b>100 เมตร</b></p>"
                    ),
                },
                {
                    "num": 17,
                    "tag": "มาตรฐาน · เรือสองลำคนละฝั่งประภาคาร",
                    "body": "จากยอดประภาคารสูง 30 เมตร มองเห็นเรือ A อยู่ทางทิศตะวันออกเป็นมุมก้ม 45° และมองเห็นเรือ B อยู่ทางทิศตะวันตกเป็นมุมก้ม 30° เรือทั้งสองลำอยู่ห่างกันกี่เมตร (ตอบในรูปติดรากที่สอง)",
                    "short_ans": "30(1 + √3) เมตร",
                    "sol_html": (
                        f"<p>• ระยะเรือ A จากฐานประภาคาร (ทิศตะวันออก): tan 45° = {frac('30', 'd₁')} → d₁ = 30 เมตร<br>"
                        f"• ระยะเรือ B จากฐานประภาคาร (ทิศตะวันตก): tan 30° = {frac('30', 'd₂')} → {frac('1', sqrt('3'))} = {frac('30', 'd₂')} → d₂ = 30{sqrt('3')} เมตร<br>"
                        f"เรืออยู่คนละฝั่งกัน จึงนำระยะมาบวกกัน: d₁ + d₂ = 30 + 30{sqrt('3')} = <b>30(1 + {sqrt('3')}) เมตร</b></p>"
                    ),
                },
                {
                    "num": 18,
                    "tag": "ประยุกต์ · เรือแล่นเข้าหาประภาคาร",
                    "body": "เรือลำหนึ่งแล่นตรงเข้าหาประภาคารสูง 50 เมตร จากตำแหน่งแรกมองยอดประภาคารเป็นมุมเงย 30° เมื่อแล่นต่อไปอีกช่วงหนึ่งมองยอดประภาคารเป็นมุมเงย 45° เรือแล่นเข้ามาใกล้ประภาคารเป็นระยะทางกี่เมตร (ตอบในรูปติดรากที่สอง)",
                    "short_ans": "50(√3 - 1) เมตร",
                    "sol_html": (
                        f"<p>• ตำแหน่งแรก (มุม 30°): tan 30° = {frac('50', 'd₁')} → d₁ = 50{sqrt('3')} เมตร<br>"
                        f"• ตำแหน่งที่สอง (มุม 45°): tan 45° = {frac('50', 'd₂')} → d₂ = 50 เมตร<br>"
                        f"ระยะทางที่เรือแล่นเข้ามา = d₁ - d₂ = 50{sqrt('3')} - 50 = <b>50({sqrt('3')} - 1) เมตร</b></p>"
                    ),
                },
                {
                    "num": 19,
                    "tag": "ประยุกต์ · หาความสูงตึกจาก 2 จุด",
                    "body": "ก้องยืนที่จุด P มองยอดอาคารเป็นมุมเงย 30° เมื่อเดินตรงเข้าหาอาคารอีก 60 เมตรถึงจุด Q มองยอดอาคารเป็นมุมเงย 60° อาคารนี้สูงกี่เมตร (ไม่คิดความสูงผู้สังเกต)",
                    "short_ans": "30√3 เมตร",
                    "sol_html": (
                        f"<p>ให้อาคารสูง h เมตร และจุด Q อยู่ห่างจากฐานอาคาร x เมตร<br>"
                        f"• รูปสามเหลี่ยมเล็ก (มุม 60°): tan 60° = {frac('h', 'x')} → x = {frac('h', sqrt('3'))}<br>"
                        f"• รูปสามเหลี่ยมใหญ่ (มุม 30°): tan 30° = {frac('h', '60 + x')} → 60 + x = h{sqrt('3')}<br>"
                        f"แทน x: 60 + {frac('h', sqrt('3'))} = h{sqrt('3')} → คูณ {sqrt('3')} ตลอด: 60{sqrt('3')} + h = 3h → 2h = 60{sqrt('3')} → h = <b>30{sqrt('3')} เมตร</b></p>"
                    ),
                },
                {
                    "num": 20,
                    "tag": "ท้าทาย · มองจากตึกหนึ่งไปยังอีกตึกหนึ่ง",
                    "body": "ตึก A สูง 20 เมตร ตั้งอยู่ตรงข้ามตึก B บนพื้นราบเดียวกัน จากดาดฟ้าตึก A มองขึ้นไปยังยอดตึก B เป็นมุมเงย 45° และมองลงไปยังฐานตึก B เป็นมุมก้ม 30° จงหาระยะห่างระหว่างตึกทั้งสอง และความสูงของตึก B",
                    "short_ans": "ห่างกัน 20√3 ม., ตึก B สูง 20(1 + √3) ม.",
                    "sol_html": (
                        f"<p><b>ขั้นที่ 1 (หาระยะห่างระหว่างตึก d):</b> จากมุมก้ม 30° ไปยังฐานตึก B และตึก A สูง 20 เมตร<br>"
                        f"tan 30° = {frac('20', 'd')} → {frac('1', sqrt('3'))} = {frac('20', 'd')} → d = <b>20{sqrt('3')} เมตร</b><br>"
                        f"<b>ขั้นที่ 2 (หาความสูงส่วนที่ตึก B สูงกว่าตึก A):</b> จากมุมเงย 45° และระยะห่าง d = 20{sqrt('3')} เมตร<br>"
                        f"tan 45° = {frac('Δh', 'd')} → 1 = {frac('Δh', '20' + sqrt('3'))} → Δh = 20{sqrt('3')} เมตร<br>"
                        f"ดังนั้นตึก B สูงทั้งหมด = 20 + 20{sqrt('3')} = <b>20(1 + {sqrt('3')}) เมตร</b></p>"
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
