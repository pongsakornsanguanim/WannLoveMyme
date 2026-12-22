#!/usr/bin/env python3
"""
WannBreeze Math Handout ม.ต้น บทที่ 15 : พื้นที่ พื้นที่ผิว และปริมาตร (Area, Surface Area & Volume)
---------------------------------------------------------------------------------------------------
- ระดับชั้น: คณิตศาสตร์ ม.ต้น (ม.2–ม.3 สสวท.)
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

from wannbreeze_handout_engine import build_handout_pdf, frac, m, sqrt

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/ม.ต้น/WannBreeze_มต้น_บทที่15_พื้นที่พื้นที่ผิวและปริมาตร.pdf"


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL WORKED EXAMPLES + ALL 20 QUESTIONS)
# ==============================================================================
def verify_all_math():
    PI = Fraction(22, 7)

    # --- Worked Examples ---
    # Ex 1 (Page 1.1): Trapezoid parallel sides 10, 18, height 7 -> area = 98
    assert Fraction(1, 2) * (10 + 18) * 7 == 98

    # Ex 2 (Page 1.2): Right-triangular prism legs 6, 8 (hyp 10), height 12
    assert 6**2 + 8**2 == 10**2
    ex2_base = Fraction(1, 2) * 6 * 8
    ex2_perim = 6 + 8 + 10
    assert ex2_base * 12 == 288
    assert 2 * ex2_base + ex2_perim * 12 == 336

    # Ex 3 (Page 1.2): Cylinder r = 7, h = 10 (pi = 22/7) -> V = 1540, SA = 748
    assert PI * 7**2 * 10 == 1540
    assert 2 * PI * 7**2 + 2 * PI * 7 * 10 == 748

    # Ex 4 (Page 2.1): Square pyramid side 10, h = 12 -> half = 5, l = 13, V = 400, SA = 360
    assert 5**2 + 12**2 == 13**2
    assert Fraction(1, 3) * 10**2 * 12 == 400
    assert 10**2 + Fraction(1, 2) * (4 * 10) * 13 == 360

    # Ex 5 (Page 2.2): Melt sphere r = 6 into cone r = 6 -> h = 24
    # (4/3) pi 6^3 = (1/3) pi 6^2 h
    ex5_h = (Fraction(4, 3) * 6**3) / (Fraction(1, 3) * 6**2)
    assert ex5_h == 24

    # --- Part 1: Q1 - Q10 ---
    # Q1: Trapezoid parallel sides 14, 22, height 9 -> area = 162
    q1 = Fraction(1, 2) * (14 + 22) * 9
    assert q1 == 162

    # Q2: Rhombus diagonals 16, 24 -> area = 192
    q2 = Fraction(1, 2) * 16 * 24
    assert q2 == 192

    # Q3: Annulus inner r = 14, path width 7 -> outer R = 21, area = 770
    q3 = PI * (21**2 - 14**2)
    assert q3 == 770

    # Q4: Rectangular prism 8 x 15 x 10 -> V = 1200, SA = 700
    q4_v = 8 * 15 * 10
    q4_sa = 2 * (8 * 15 + 8 * 10 + 15 * 10)
    assert q4_v == 1200 and q4_sa == 700

    # Q5: Right-triangular prism legs 5, 12, height 20 -> hyp = 13, V = 600, SA = 660
    q5_hyp = math.isqrt(5**2 + 12**2)
    assert q5_hyp == 13 and 5**2 + 12**2 == 13**2
    q5_base = Fraction(1, 2) * 5 * 12
    q5_v = q5_base * 20
    q5_sa = 2 * q5_base + (5 + 12 + q5_hyp) * 20
    assert q5_v == 600 and q5_sa == 660

    # Q6: Swimming pool trapezoid cross-section (1.2 m & 2.4 m, length 25 m), width 10 m -> V = 450 m^3
    q6_cross = Fraction(1, 2) * (Fraction(12, 10) + Fraction(24, 10)) * 25
    q6_v = q6_cross * 10
    assert q6_cross == 45 and q6_v == 450

    # Q7: Cylinder d = 14 (r = 7), h = 15 -> V = 2310, Lateral SA = 660
    q7_r = Fraction(14, 2)
    q7_v = PI * q7_r**2 * 15
    q7_lat = 2 * PI * q7_r * 15
    assert q7_v == 2310 and q7_lat == 660

    # Q8: Open-top cylinder r = 3.5 = 7/2, h = 12 -> SA = pi*r^2 + 2*pi*r*h = 302.5
    q8_r = Fraction(7, 2)
    q8_base = PI * q8_r**2
    q8_lat = 2 * PI * q8_r * 12
    q8_sa = q8_base + q8_lat
    assert q8_base == Fraction(77, 2) and q8_lat == 264 and q8_sa == Fraction(605, 2)

    # Q9: Hollow cylinder pipe length 20, R = 10, r = 8 -> V = 720 pi
    q9_coeff = (10**2 - 8**2) * 20
    assert q9_coeff == 720

    # Q10: Fish tank 40 x 50 x 35, water 20 cm, add 16 L (16000 cm^3) -> rise 8 cm, below top 7 cm
    q10_base = 40 * 50
    q10_rise = Fraction(16 * 1000, q10_base)
    q10_below = 35 - (20 + q10_rise)
    assert q10_rise == 8 and q10_below == 7

    # --- Part 2: Q11 - Q20 ---
    # Q11: Rectangular pyramid 9 x 12, h = 15 -> V = 540
    q11_v = Fraction(1, 3) * (9 * 12) * 15
    assert q11_v == 540

    # Q12: Square pyramid side 12, slant height l = 10 -> SA = 144 + 240 = 384
    q12_sa = 12**2 + Fraction(1, 2) * (4 * 12) * 10
    assert q12_sa == 384

    # Q13: Square pyramid side 16, h = 15 -> half = 8, l = 17, V = 1280, SA = 800
    q13_l = math.isqrt(8**2 + 15**2)
    assert q13_l == 17 and 8**2 + 15**2 == 17**2
    q13_v = Fraction(1, 3) * 16**2 * 15
    q13_sa = 16**2 + Fraction(1, 2) * (4 * 16) * q13_l
    assert q13_v == 1280 and q13_sa == 800

    # Q14: Cone r = 7, h = 24 (pi = 22/7) -> l = 25, V = 1232, SA = 704
    q14_l = math.isqrt(7**2 + 24**2)
    assert q14_l == 25 and 7**2 + 24**2 == 25**2
    q14_v = Fraction(1, 3) * PI * 7**2 * 24
    q14_sa = PI * 7 * (7 + q14_l)
    assert q14_v == 1232 and q14_sa == 704

    # Q15: Sphere r = 21 (pi = 22/7) -> SA = 5544, V = 38808
    q15_sa = 4 * PI * 21**2
    q15_v = Fraction(4, 3) * PI * 21**3
    assert q15_sa == 5544 and q15_v == 38808

    # Q16: Solid hemisphere d = 12 (r = 6) -> V = 144 pi, SA = 3*pi*r^2 = 108 pi
    q16_r = Fraction(12, 2)
    q16_v_coeff = Fraction(2, 3) * q16_r**3
    q16_sa_coeff = 3 * q16_r**2
    assert q16_v_coeff == 144 and q16_sa_coeff == 108

    # Q17: Melt sphere r = 6 into small spheres r = 2 -> count = 27
    q17_n = (Fraction(4, 3) * 6**3) / (Fraction(4, 3) * 2**3)
    assert q17_n == 27

    # Q18: Pour cone (r = 3, h = 8) into cylinder (r = 6, h = 16) -> count = 24
    q18_cone = Fraction(1, 3) * 3**2 * 8
    q18_cyl = 6**2 * 16
    assert Fraction(q18_cyl, q18_cone) == 24

    # Q19: Silo = cylinder (r = 6, h = 10) + cone roof (r = 6, h = 8) -> l = 10, V = 456 pi, ext SA = 180 pi
    q19_l = math.isqrt(6**2 + 8**2)
    assert q19_l == 10 and 6**2 + 8**2 == 10**2
    q19_v_coeff = 6**2 * 10 + Fraction(1, 3) * 6**2 * 8
    q19_sa_coeff = 2 * 6 * 10 + 6 * q19_l
    assert q19_v_coeff == 456 and q19_sa_coeff == 180

    # Q20: Drop 2 solid spheres (r = 3) into cylinder (r = 6) -> dh = 2 cm
    q20_v_spheres = 2 * Fraction(4, 3) * 3**3
    q20_dh = Fraction(q20_v_spheres, 6**2)
    assert q20_v_spheres == 72 and q20_dh == 2


# ==============================================================================
# 2. INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE, ZERO OVERLAPPING LABELS)
# ==============================================================================
SVG_PRISM_CYLINDER = """
<svg viewBox="0 0 640 202" width="100%" height="190" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="198" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- Divider -->
  <line x1="318" y1="14" x2="318" y2="188" stroke="#E2E8F0" stroke-width="1.4" stroke-dasharray="4,4"/>

  <!-- ================= LEFT PANEL: PRISM ================= -->
  <text x="160" y="24" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1D6FA5">ปริซึม (Prism)</text>

  <!-- Back hidden edges -->
  <line x1="158" y1="106" x2="246" y2="106" stroke="#94A3B8" stroke-width="1.3" stroke-dasharray="4,3"/>
  <line x1="158" y1="106" x2="202" y2="42" stroke="#94A3B8" stroke-width="1.3" stroke-dasharray="4,3"/>
  <line x1="78" y1="130" x2="158" y2="106" stroke="#94A3B8" stroke-width="1.3" stroke-dasharray="4,3"/>

  <!-- Right lateral face -->
  <polygon points="122,66 202,42 246,106 166,130" fill="#EFF8FF" stroke="#3B9EE3" stroke-width="1.6"/>
  <!-- Left visible top edge -->
  <line x1="78" y1="130" x2="122" y2="66" stroke="#3B9EE3" stroke-width="1.6"/>
  <!-- Front triangular base (highlighted pastel pink) -->
  <polygon points="78,130 166,130 122,66" fill="#FFE4F0" stroke="#E05A9A" stroke-width="2"/>

  <!-- Labels for Prism -->
  <text x="122" y="114" text-anchor="middle" font-size="10.8" font-weight="800" fill="#BE3B78">ฐาน</text>
  <text x="186" y="88" text-anchor="middle" font-size="10.2" font-weight="700" fill="#1D6FA5">ผิวข้าง</text>

  <!-- Height h indicator parallel to bottom-right edge (166,130)->(246,106) -->
  <line x1="173" y1="140" x2="253" y2="116" stroke="#E05A9A" stroke-width="1.8"/>
  <circle cx="173" cy="140" r="2.5" fill="#E05A9A"/>
  <circle cx="253" cy="116" r="2.5" fill="#E05A9A"/>
  <text x="225" y="140" text-anchor="middle" font-size="10.8" font-weight="800" fill="#BE3B78">ความสูง (h)</text>

  <!-- Formula box for Prism -->
  <rect x="16" y="152" width="288" height="38" rx="8" fill="#FFFFFF" stroke="#BAE0FA" stroke-width="1.2"/>
  <text x="160" y="168" text-anchor="middle" font-size="10.8" font-weight="800" fill="#254B73">ปริมาตร = พื้นที่ฐาน × สูง (h)</text>
  <text x="160" y="183" text-anchor="middle" font-size="10.4" font-weight="700" fill="#BE3B78">พื้นที่ผิว = 2(พื้นที่ฐาน) + (ความยาวรอบฐาน × สูง)</text>

  <!-- ================= RIGHT PANEL: CYLINDER ================= -->
  <text x="478" y="24" text-anchor="middle" font-size="12.5" font-weight="800" fill="#BE3B78">ทรงกระบอก (Cylinder)</text>

  <!-- Cylinder body -->
  <path d="M 358,56 L 358,128 A 44,12 0 0,0 446,128 L 446,56 Z" fill="#EFF8FF" stroke="#3B9EE3" stroke-width="1.7"/>
  <!-- Bottom hidden arc -->
  <path d="M 358,128 A 44,12 0 0,1 446,128" fill="none" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="4,3"/>
  <!-- Top circular base -->
  <ellipse cx="402" cy="56" rx="44" ry="12" fill="#FFE4F0" stroke="#E05A9A" stroke-width="1.9"/>

  <!-- Radius r -->
  <circle cx="402" cy="56" r="2.5" fill="#BE3B78"/>
  <line x1="402" y1="56" x2="446" y2="56" stroke="#BE3B78" stroke-width="1.7"/>
  <text x="424" y="41" text-anchor="middle" font-size="11" font-weight="800" fill="#BE3B78">r</text>

  <!-- Height h -->
  <line x1="458" y1="56" x2="458" y2="128" stroke="#1D6FA5" stroke-width="1.6"/>
  <line x1="454" y1="56" x2="462" y2="56" stroke="#1D6FA5" stroke-width="1.5"/>
  <line x1="454" y1="128" x2="462" y2="128" stroke="#1D6FA5" stroke-width="1.5"/>
  <text x="469" y="96" text-anchor="start" font-size="11.2" font-weight="800" fill="#1D6FA5">h</text>

  <!-- Mini unfolded lateral surface -->
  <text x="502" y="95" text-anchor="middle" font-size="13" font-weight="800" fill="#94A3B8">→</text>
  <rect x="518" y="64" width="90" height="62" rx="4" fill="#FFF0F6" stroke="#E05A9A" stroke-width="1.5" stroke-dasharray="4,2"/>
  <text x="563" y="57" text-anchor="middle" font-size="10.5" font-weight="800" fill="#BE3B78">2πr</text>
  <text x="615" y="99" text-anchor="start" font-size="10.5" font-weight="800" fill="#1D6FA5">h</text>
  <text x="563" y="93" text-anchor="middle" font-size="10.2" font-weight="700" fill="#254B73">ผิวข้างคลี่ออก</text>
  <text x="563" y="108" text-anchor="middle" font-size="10.2" font-weight="800" fill="#BE3B78">= 2πrh</text>

  <!-- Formula box for Cylinder -->
  <rect x="334" y="152" width="290" height="38" rx="8" fill="#FFFFFF" stroke="#F7C2DA" stroke-width="1.2"/>
  <text x="479" y="168" text-anchor="middle" font-size="10.8" font-weight="800" fill="#254B73">ปริมาตร = πr²h</text>
  <text x="479" y="183" text-anchor="middle" font-size="10.4" font-weight="700" fill="#BE3B78">พื้นที่ผิวทั้งหมด = 2πr² + 2πrh</text>
</svg>
"""


SVG_PYRAMID_CONE_SPHERE = """
<svg viewBox="0 0 640 204" width="100%" height="192" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="200" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- Dividers -->
  <line x1="214" y1="14" x2="214" y2="190" stroke="#E2E8F0" stroke-width="1.4" stroke-dasharray="4,4"/>
  <line x1="428" y1="14" x2="428" y2="190" stroke="#E2E8F0" stroke-width="1.4" stroke-dasharray="4,4"/>

  <!-- ================= PANEL 1: PYRAMID ================= -->
  <text x="108" y="23" text-anchor="middle" font-size="12" font-weight="800" fill="#254B73">พีระมิด (Pyramid)</text>

  <!-- Base parallelogram: A(42,150), B(140,150), C(172,126), D(74,126), Center O(107,138) -->
  <polygon points="42,150 140,150 172,126 74,126" fill="#EFF8FF" stroke="#3B9EE3" stroke-width="1.4"/>
  <!-- Hidden back edges -->
  <line x1="74" y1="126" x2="107" y2="44" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="4,3"/>
  <line x1="42" y1="150" x2="74" y2="126" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="4,3"/>
  <line x1="74" y1="126" x2="172" y2="126" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="4,3"/>

  <!-- Visible lateral edges from Apex V(107, 44) -->
  <line x1="107" y1="44" x2="42" y2="150" stroke="#3B9EE3" stroke-width="1.7"/>
  <line x1="107" y1="44" x2="140" y2="150" stroke="#3B9EE3" stroke-width="1.7"/>
  <line x1="107" y1="44" x2="172" y2="126" stroke="#3B9EE3" stroke-width="1.7"/>
  <line x1="42" y1="150" x2="140" y2="150" stroke="#3B9EE3" stroke-width="1.8"/>
  <line x1="140" y1="150" x2="172" y2="126" stroke="#3B9EE3" stroke-width="1.8"/>

  <!-- Vertical height h (Sky-Blue dashed) from V(107,44) to O(107,138) -->
  <line x1="107" y1="44" x2="107" y2="138" stroke="#1D6FA5" stroke-width="2" stroke-dasharray="4,3"/>
  <!-- Half base segment O(107,138) to M(156,138) -->
  <line x1="107" y1="138" x2="156" y2="138" stroke="#64748B" stroke-width="1.5" stroke-dasharray="3,2"/>
  <!-- Right angle mark at O -->
  <polyline points="107,129 116,129 116,138" fill="none" stroke="#1D6FA5" stroke-width="1.4"/>
  <!-- Slant height l (Pastel Pink thick) from V(107,44) to M(156,138) -->
  <line x1="107" y1="44" x2="156" y2="138" stroke="#E05A9A" stroke-width="2.4"/>
  <circle cx="107" cy="44" r="3" fill="#254B73"/>
  <circle cx="107" cy="138" r="2.6" fill="#1D6FA5"/>
  <circle cx="156" cy="138" r="2.6" fill="#E05A9A"/>

  <!-- Labels -->
  <text x="96" y="102" text-anchor="end" font-size="11.2" font-weight="800" fill="#1D6FA5">h</text>
  <text x="148" y="88" text-anchor="start" font-size="11.2" font-weight="800" fill="#BE3B78">l</text>
  <text x="90" y="164" text-anchor="middle" font-size="10.2" font-weight="700" fill="#475569">ฐานยาว a</text>

  <!-- Formula pill -->
  <rect x="20" y="171" width="176" height="22" rx="6" fill="#FFF0F6" stroke="#F7C2DA" stroke-width="1"/>
  <text x="108" y="185.5" text-anchor="middle" font-size="10.5" font-weight="800" fill="#BE3B78">l² = h² + (a/2)²</text>

  <!-- ================= PANEL 2: CONE ================= -->
  <text x="321" y="23" text-anchor="middle" font-size="12" font-weight="800" fill="#254B73">กรวยตรง (Cone)</text>

  <!-- Cone shaded body -->
  <path d="M 321,44 L 265,142 A 56,14 0 0,0 377,142 Z" fill="#EFF8FF" stroke="#3B9EE3" stroke-width="1.7"/>
  <!-- Base ellipse -->
  <ellipse cx="321" cy="142" rx="56" ry="14" fill="#FFE4F0" fill-opacity="0.55" stroke="#3B9EE3" stroke-width="1.5"/>
  <path d="M 265,142 A 56,14 0 0,1 377,142" fill="none" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="4,3"/>

  <!-- Vertical height h (Sky-Blue dashed) -->
  <line x1="321" y1="44" x2="321" y2="142" stroke="#1D6FA5" stroke-width="2" stroke-dasharray="4,3"/>
  <!-- Radius r -->
  <line x1="321" y1="142" x2="377" y2="142" stroke="#1D6FA5" stroke-width="1.8"/>
  <!-- Right angle mark -->
  <polyline points="321,133 330,133 330,142" fill="none" stroke="#1D6FA5" stroke-width="1.4"/>
  <!-- Slant height l (Pastel Pink thick) along right generator -->
  <line x1="321" y1="44" x2="377" y2="142" stroke="#E05A9A" stroke-width="2.6"/>
  <circle cx="321" cy="44" r="3" fill="#254B73"/>
  <circle cx="321" cy="142" r="2.6" fill="#1D6FA5"/>

  <!-- Labels -->
  <text x="311" y="102" text-anchor="end" font-size="11.2" font-weight="800" fill="#1D6FA5">h</text>
  <text x="350" y="137" text-anchor="middle" font-size="11" font-weight="800" fill="#1D6FA5">r</text>
  <text x="360" y="92" text-anchor="start" font-size="11.2" font-weight="800" fill="#BE3B78">l</text>

  <!-- Formula pill -->
  <rect x="233" y="171" width="176" height="22" rx="6" fill="#EFF8FF" stroke="#BAE0FA" stroke-width="1"/>
  <text x="321" y="185.5" text-anchor="middle" font-size="10.5" font-weight="800" fill="#1D6FA5">l² = h² + r²</text>

  <!-- ================= PANEL 3: SPHERE ================= -->
  <text x="534" y="23" text-anchor="middle" font-size="12" font-weight="800" fill="#254B73">ทรงกลม (Sphere)</text>

  <defs>
    <radialGradient id="sphereGrad" cx="38%" cy="34%" r="65%">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="48%" stop-color="#FFF0F6"/>
      <stop offset="100%" stop-color="#DCEEFF"/>
    </radialGradient>
  </defs>

  <!-- Main sphere circle -->
  <circle cx="534" cy="100" r="52" fill="url(#sphereGrad)" stroke="#3B9EE3" stroke-width="1.8"/>
  <!-- Equator front & back -->
  <path d="M 482,100 A 52,15 0 0,0 586,100" fill="none" stroke="#E05A9A" stroke-width="1.5"/>
  <path d="M 482,100 A 52,15 0 0,1 586,100" fill="none" stroke="#E05A9A" stroke-width="1.2" stroke-dasharray="4,3"/>

  <!-- Center and radius r -->
  <circle cx="534" cy="100" r="3" fill="#BE3B78"/>
  <line x1="534" y1="100" x2="586" y2="100" stroke="#BE3B78" stroke-width="2"/>
  <rect x="553" y="83" width="14" height="14" rx="3" fill="#FFF8FB"/>
  <text x="560" y="94" text-anchor="middle" font-size="11.2" font-weight="800" fill="#BE3B78">r</text>

  <!-- Caption pill -->
  <rect x="446" y="171" width="176" height="22" rx="6" fill="#FFF0F6" stroke="#F7C2DA" stroke-width="1"/>
  <text x="534" y="185.5" text-anchor="middle" font-size="10.2" font-weight="700" fill="#BE3B78">ใช้เพียงรัศมี (r) ไม่มีสูงเอียง</text>
</svg>
"""


# ==============================================================================
# 3. CHAPTER SPECIFICATION
# ==============================================================================
SPEC = {
    "chapter_no": "15",
    "kicker": "คณิตศาสตร์ ม.ต้น · บทที่ 15",
    "title_main": "พื้นที่ พื้นที่ผิว และปริมาตร",
    "title_accent": "(Area, Surface Area & Volume)",
    "subtitle": "ทบทวนสูตรพื้นที่รูปเรขาคณิต 2 มิติ การหาพื้นที่ผิวและปริมาตรของปริซึม ทรงกระบอก พีระมิด กรวย และทรงกลม ความสัมพันธ์ระหว่างสูงตรงกับสูงเอียง และโจทย์ประยุกต์การหลอมเปลี่ยนรูปทรงและการตวงน้ำ พร้อมแบบฝึกหัด 20 ข้อและเฉลยละเอียด",
    "parts": [
        # ======================================================================
        # PART 1
        # ======================================================================
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "พื้นที่รูปเรขาคณิต 2 มิติ ปริซึม และทรงกระบอก",
            "toc_desc": "สูตรพื้นที่ 2 มิติ การเปลี่ยนหน่วย พื้นที่ผิวและปริมาตรของปริซึมและทรงกระบอก",
            "theory_pages": [
                {
                    "title": "พื้นที่รูปเรขาคณิต 2 มิติ และการเปลี่ยนหน่วย",
                    "toc_title": "1.1 พื้นที่รูปเรขาคณิต 2 มิติ และการเปลี่ยนหน่วย",
                    "toc_desc": "ตารางสรุปสูตรพื้นที่ 2 มิติ การเปลี่ยนหน่วยพื้นที่และปริมาตร พร้อมตัวอย่างประกอบ",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
                      <h2 class="ch-title">พื้นที่รูปเรขาคณิต 2 มิติ และการเปลี่ยนหน่วย</h2>
                      <p class="ch-lead">พื้นฐานสำคัญก่อนคำนวณรูปทรง 3 มิติ คือการหาพื้นที่หน้าตัดและฐานรูป 2 มิติให้ถูกต้องแม่นยำ รวมถึงการแปลงหน่วยให้ตรงกัน</p>
                    </div>

                    <div class="sub-h3">1. ตารางสรุปสูตรพื้นที่รูปเรขาคณิต 2 มิติที่ออกสอบบ่อย</div>
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th style="width:28%;">รูปเรขาคณิต 2 มิติ</th>
                          <th style="width:38%;">สูตรพื้นที่</th>
                          <th style="width:34%;">ข้อควรสังเกต</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>สามเหลี่ยมทั่วไป</b></td>
                          <td>{m(frac("1", "2") + " × ฐาน × สูง")}</td>
                          <td>ความสูงต้องตั้งฉากกับฐานเสมอ</td>
                        </tr>
                        <tr>
                          <td><b>สามเหลี่ยมด้านเท่า</b></td>
                          <td>{m(frac(sqrt("3"), "4") + " × ด้าน²")}</td>
                          <td>ใช้เมื่อทราบความยาวด้านเท่ากันทุกด้าน</td>
                        </tr>
                        <tr>
                          <td><b>สี่เหลี่ยมผืนผ้า / จัตุรัส</b></td>
                          <td>กว้าง × ยาว &nbsp;/&nbsp; ด้าน²</td>
                          <td>จัตุรัสใช้ {m(frac("1", "2") + " × (เส้นทแยงมุม)²")} ได้ด้วย</td>
                        </tr>
                        <tr>
                          <td><b>สี่เหลี่ยมด้านขนาน</b></td>
                          <td>ฐาน × สูง</td>
                          <td>ระวังอย่าใช้ความยาวด้านเอียงแทนความสูง</td>
                        </tr>
                        <tr>
                          <td><b>สี่เหลี่ยมคางหมู</b></td>
                          <td>{m(frac("1", "2") + " × ผลบวกด้านคู่ขนาน × สูง")}</td>
                          <td>ความสูงคือระยะห่างตั้งฉากระหว่างด้านคู่ขนาน</td>
                        </tr>
                        <tr>
                          <td><b>ขนมเปียกปูน / รูปว่าว</b></td>
                          <td>{m(frac("1", "2") + " × ผลคูณของเส้นทแยงมุม")}</td>
                          <td>เส้นทแยงมุมตัดกันเป็นมุมฉาก</td>
                        </tr>
                        <tr>
                          <td><b>วงกลม และ วงแหวน</b></td>
                          <td>{m("πr²")} &nbsp;และ&nbsp; {m("π(R² - r²)")}</td>
                          <td>เส้นรอบวง = {m("2πr")} (นิยมใช้ {m("π ≈ " + frac("22", "7"))} หรือ {m("3.14")})</td>
                        </tr>
                      </tbody>
                    </table>

                    <div class="sub-h3">2. การเปลี่ยนหน่วยพื้นที่และปริมาตรที่ควรจำ</div>
                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">หน่วยพื้นที่</span>
                        <div class="mr-title">ยกกำลังสองของหน่วยความยาว</div>
                        <p>• {m("1")} ตร.ม. = {m("100 × 100 = 10,000")} ตร.ซม.<br>• {m("1")} ตร.ซม. = {m("10 × 10 = 100")} ตร.มม.</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">หน่วยปริมาตรและความจุ</span>
                        <div class="mr-title">เชื่อมโยงกับหน่วยลิตร</div>
                        <p>• {m("1")} ลิตร = {m("1,000")} ลบ.ซม. (หรือ {m("1,000")} มล.)<br>• {m("1")} ลบ.ม. = {m("1,000")} ลิตร = {m("1,000,000")} ลบ.ซม.</p>
                      </div>
                    </div>

                    <div class="example-box">
                      <span class="ex-label">ตัวอย่างที่ 1 · การหาพื้นที่รูปสี่เหลี่ยมคางหมู</span>
                      <p class="ex-q">รูปสี่เหลี่ยมคางหมูมีด้านคู่ขนานยาว 10 ซม. และ 18 ซม. มีระยะห่างระหว่างด้านคู่ขนาน 7 ซม. จงหาพื้นที่</p>
                      <div class="ex-sol">
                        พื้นที่สี่เหลี่ยมคางหมู = {m(frac("1", "2") + " × (10 + 18) × 7 = " + frac("1", "2") + " × 28 × 7 = 14 × 7 = 98")} ตร.ซม.
                        <span class="ans-highlight">ตอบ 98 ตร.ซม.</span>
                      </div>
                    </div>

                    <div class="warn-strip">
                      <b>จุดที่มักพลาดในห้องสอบ:</b> (1) อ่านโจทย์ให้ละเอียดว่าให้ <b>รัศมี (r)</b> หรือ <b>เส้นผ่านศูนย์กลาง (d = 2r)</b> &nbsp;|&nbsp;
                      (2) เปลี่ยนหน่วยให้เป็นหน่วยเดียวกันก่อนแทนค่าลงสูตรทุกครั้ง
                    </div>
                    """,
                },
                {
                    "title": "พื้นที่ผิวและปริมาตรของปริซึมและทรงกระบอก",
                    "toc_title": "1.2 พื้นที่ผิวและปริมาตรของปริซึมและทรงกระบอก",
                    "toc_desc": "แผนภาพปริซึมและทรงกระบอก สูตรปริมาตร = พื้นที่ฐาน × สูง และพื้นที่ผิวทั้งหมด",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 1 · หน้า 2/2</div>
                      <h2 class="ch-title">พื้นที่ผิวและปริมาตรของปริซึมและทรงกระบอก</h2>
                      <p class="ch-lead">ทั้งปริซึมและทรงกระบอกมีหน้าตัดหัว-ท้ายขนานและเท่ากันทุกประการ จึงใช้หลักการเดียวกันคือ <b>ปริมาตร = พื้นที่ฐาน × สูง</b></p>
                    </div>

                    {SVG_PRISM_CYLINDER}

                    <div class="sub-h3">หลักการจำสูตรแบบเข้าใจง่าย</div>
                    <div class="formula-box">
                      <div class="fb-row">• <b>ปริซึม:</b> พื้นที่ผิวข้างเกิดจากสี่เหลี่ยมผืนผ้าต่อกันรอบฐาน จึงเท่ากับ <b>ความยาวรอบฐาน × สูง</b> แล้วบวกฐานทั้ง 2 หน้า</div>
                      <div class="fb-row">• <b>ทรงกระบอก:</b> เมื่อคลี่ผิวข้างออกจะได้สี่เหลี่ยมผืนผ้ากว้าง {m("2πr")} ยาว {m("h")} จึงได้พื้นที่ผิวข้าง = {m("2πrh")} (ถ้าไม่มีฝาให้คิดฐานเพียง {m("πr²")})</div>
                      <div class="fb-row">• <b>ท่อทรงกระบอกกลวง:</b> ปริมาตรเนื้อวัสดุ = {m("π(R² - r²)h")} โดย {m("R")} คือรัศมีภายนอก และ {m("r")} คือรัศมีภายใน</div>
                    </div>

                    <div class="example-box">
                      <span class="ex-label">ตัวอย่างที่ 2 · ปริซึมฐานสามเหลี่ยมมุมฉาก</span>
                      <p class="ex-q">ปริซึมฐานสามเหลี่ยมมุมฉากมีด้านประกอบมุมฉากยาว 6 ซม. และ 8 ซม. (ด้านตรงข้ามมุมฉาก 10 ซม.) สูง 12 ซม. จงหาปริมาตรและพื้นที่ผิวทั้งหมด</p>
                      <div class="ex-sol">
                        • พื้นที่ฐาน = {m(frac("1", "2") + " × 6 × 8 = 24")} ตร.ซม. &nbsp;|&nbsp; ความยาวรอบฐาน = {m("6 + 8 + 10 = 24")} ซม.<br>
                        • ปริมาตร = พื้นที่ฐาน × สูง = {m("24 × 12 = 288")} ลบ.ซม.<br>
                        • พื้นที่ผิวทั้งหมด = {m("2(24) + (24 × 12) = 48 + 288 = 336")} ตร.ซม.
                        <span class="ans-highlight">ตอบ ปริมาตร 288 ลบ.ซม., พื้นที่ผิว 336 ตร.ซม.</span>
                      </div>
                    </div>

                    <div class="example-box">
                      <span class="ex-label">ตัวอย่างที่ 3 · กระป๋องทรงกระบอกมีฝาปิด</span>
                      <p class="ex-q">กระป๋องทรงกระบอกมีรัศมีฐาน 7 ซม. และสูง 10 ซม. จงหาปริมาตรและพื้นที่ผิวทั้งหมด (กำหนด {m("π ≈ " + frac("22", "7"))})</p>
                      <div class="ex-sol">
                        • ปริมาตร = {m("πr²h ≈ " + frac("22", "7") + " × 7 × 7 × 10 = 1,540")} ลบ.ซม.<br>
                        • พื้นที่ผิวทั้งหมด = {m("2πr² + 2πrh ≈ 2(" + frac("22", "7") + ")(49) + 2(" + frac("22", "7") + ")(7)(10) = 308 + 440 = 748")} ตร.ซม.
                        <span class="ans-highlight">ตอบ ปริมาตร 1,540 ลบ.ซม., พื้นที่ผิว 748 ตร.ซม.</span>
                      </div>
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 1,
                    "tag": "พื้นฐาน · พื้นที่รูปสี่เหลี่ยมคางหมู",
                    "body": "รูปสี่เหลี่ยมคางหมูรูปหนึ่งมีด้านคู่ขนานยาว 14 ซม. และ 22 ซม. และมีความสูง 9 ซม. จงหาพื้นที่ของรูปสี่เหลี่ยมคางหมูนี้",
                    "short_ans": "162 ตร.ซม.",
                    "sol_html": (
                        f"<p>พื้นที่รูปสี่เหลี่ยมคางหมู = {frac('1', '2')} × (ผลบวกด้านคู่ขนาน) × สูง<br>"
                        f"= {frac('1', '2')} × (14 + 22) × 9 = {frac('1', '2')} × 36 × 9 = 18 × 9 = <b>162 ตร.ซม.</b></p>"
                    ),
                },
                {
                    "num": 2,
                    "tag": "พื้นฐาน · พื้นที่สี่เหลี่ยมขนมเปียกปูน",
                    "body": "รูปสี่เหลี่ยมขนมเปียกปูนรูปหนึ่งมีเส้นทแยงมุมทั้งสองยาว 16 ซม. และ 24 ซม. จงหาพื้นที่ของรูปสี่เหลี่ยมขนมเปียกปูนนี้",
                    "short_ans": "192 ตร.ซม.",
                    "sol_html": (
                        f"<p>พื้นที่สี่เหลี่ยมขนมเปียกปูน = {frac('1', '2')} × ผลคูณของความยาวเส้นทแยงมุม<br>"
                        f"= {frac('1', '2')} × 16 × 24 = 8 × 24 = <b>192 ตร.ซม.</b></p>"
                    ),
                },
                {
                    "num": 3,
                    "tag": "พื้นฐาน · พื้นที่วงแหวน",
                    "body": f"สวนหย่อมรูปวงกลมมีรัศมี 14 เมตร สร้างทางเดินล้อมรอบสวนหย่อมกว้าง 7 เมตร จงหาพื้นที่ของทางเดินนี้ (กำหนด {m('π ≈ ' + frac('22', '7'))})",
                    "short_ans": "770 ตร.ม.",
                    "sol_html": (
                        f"<p>รัศมีวงกลมด้านใน r = 14 เมตร และรัศมีวงกลมด้านนอก R = 14 + 7 = 21 เมตร<br>"
                        f"พื้นที่ทางเดิน (วงแหวน) = π(R² - r²) ≈ {frac('22', '7')} × (21² - 14²) = {frac('22', '7')} × (441 - 196)<br>"
                        f"= {frac('22', '7')} × 245 = 22 × 35 = <b>770 ตร.ม.</b></p>"
                    ),
                },
                {
                    "num": 4,
                    "tag": "พื้นฐาน · ปริซึมสี่เหลี่ยมมุมฉาก",
                    "body": "กล่องทรงสี่เหลี่ยมมุมฉากใบหนึ่งกว้าง 8 ซม. ยาว 15 ซม. และสูง 10 ซม. จงหาปริมาตรและพื้นที่ผิวทั้งหมดของกล่องใบนี้",
                    "short_ans": "1,200 ลบ.ซม., 700 ตร.ซม.",
                    "sol_html": (
                        "<p>• ปริมาตร = กว้าง × ยาว × สูง = 8 × 15 × 10 = <b>1,200 ลบ.ซม.</b><br>"
                        "• พื้นที่ผิวทั้งหมด = 2(กว้าง×ยาว + กว้าง×สูง + ยาว×สูง)<br>"
                        "= 2(8×15 + 8×10 + 15×10) = 2(120 + 80 + 150) = 2(350) = <b>700 ตร.ซม.</b></p>"
                    ),
                },
                {
                    "num": 5,
                    "tag": "มาตรฐาน · ปริซึมฐานสามเหลี่ยมมุมฉาก",
                    "body": "ปริซึมแท่งหนึ่งมีฐานเป็นรูปสามเหลี่ยมมุมฉากที่มีด้านประกอบมุมฉากยาว 5 ซม. และ 12 ซม. หากปริซึมแท่งนี้สูง 20 ซม. จงหาปริมาตรและพื้นที่ผิวทั้งหมดของปริซึม",
                    "short_ans": "600 ลบ.ซม., 660 ตร.ซม.",
                    "sol_html": (
                        f"<p><b>ขั้นที่ 1:</b> หาด้านตรงข้ามมุมฉากของฐาน = {sqrt('5² + 12²')} = {sqrt('169')} = 13 ซม.<br>"
                        f"พื้นที่ฐาน = {frac('1', '2')} × 5 × 12 = 30 ตร.ซม. และความยาวรอบฐาน = 5 + 12 + 13 = 30 ซม.<br>"
                        "<b>ขั้นที่ 2:</b> ปริมาตร = พื้นที่ฐาน × สูง = 30 × 20 = <b>600 ลบ.ซม.</b><br>"
                        "พื้นที่ผิวทั้งหมด = 2(30) + (30 × 20) = 60 + 600 = <b>660 ตร.ซม.</b></p>"
                    ),
                },
                {
                    "num": 6,
                    "tag": "มาตรฐาน · ปริซึมฐานสี่เหลี่ยมคางหมู",
                    "body": "สระว่ายน้ำทรงปริซึมยาว 25 เมตร กว้าง 10 เมตร พื้นสระลาดเอียงสม่ำเสมอจากด้านตื้นลึก 1.2 เมตร ไปยังด้านลึกลึก 2.4 เมตร หากเติมน้ำจนเต็มสระ จะจุน้ำได้กี่ลูกบาศก์เมตร",
                    "short_ans": "450 ลบ.ม.",
                    "sol_html": (
                        "<p>มองหน้าตัดด้านข้างของสระเป็นรูปสี่เหลี่ยมคางหมูที่มีด้านคู่ขนาน 1.2 ม. กับ 2.4 ม. และสูง 25 ม.<br>"
                        f"พื้นที่หน้าตัด = {frac('1', '2')} × (1.2 + 2.4) × 25 = 1.8 × 25 = 45 ตร.ม.<br>"
                        "ปริมาตรน้ำเต็มสระ = พื้นที่หน้าตัด × ความกว้างสระ = 45 × 10 = <b>450 ลบ.ม.</b></p>"
                    ),
                },
                {
                    "num": 7,
                    "tag": "มาตรฐาน · ทรงกระบอก",
                    "body": f"ถังน้ำทรงกระบอกใบหนึ่งมีเส้นผ่านศูนย์กลางฐาน 14 ซม. และสูง 15 ซม. จงหาปริมาตรและพื้นที่ผิวข้างของถังใบนี้ (กำหนด {m('π ≈ ' + frac('22', '7'))})",
                    "short_ans": "2,310 ลบ.ซม., 660 ตร.ซม.",
                    "sol_html": (
                        f"<p>รัศมีฐาน r = {frac('14', '2')} = 7 ซม. และความสูง h = 15 ซม.<br>"
                        f"• ปริมาตร = πr²h ≈ {frac('22', '7')} × 7 × 7 × 15 = 22 × 7 × 15 = <b>2,310 ลบ.ซม.</b><br>"
                        f"• พื้นที่ผิวข้าง = 2πrh ≈ 2 × {frac('22', '7')} × 7 × 15 = 44 × 15 = <b>660 ตร.ซม.</b></p>"
                    ),
                },
                {
                    "num": 8,
                    "tag": "มาตรฐาน · ทรงกระบอกเปิดฝา",
                    "body": f"แก้วน้ำทรงกระบอกเปิดปาก (ไม่มีฝาด้านบน) มีรัศมีฐาน 3.5 ซม. และสูง 12 ซม. จงหาพื้นที่ผิวภายนอกทั้งหมดของแก้วใบนี้ (กำหนด {m('π ≈ ' + frac('22', '7'))})",
                    "short_ans": "302.5 ตร.ซม.",
                    "sol_html": (
                        f"<p>เปลี่ยน r = 3.5 = {frac('7', '2')} ซม. เนื่องจากไม่มีฝา จึงคิดพื้นที่ฐานเพียง 1 ด้าน<br>"
                        f"• พื้นที่ฐาน = πr² ≈ {frac('22', '7')} × {frac('7', '2')} × {frac('7', '2')} = {frac('77', '2')} = 38.5 ตร.ซม.<br>"
                        f"• พื้นที่ผิวข้าง = 2πrh ≈ 2 × {frac('22', '7')} × {frac('7', '2')} × 12 = 22 × 12 = 264 ตร.ซม.<br>"
                        "• พื้นที่ผิวภายนอกทั้งหมด = 38.5 + 264 = <b>302.5 ตร.ซม.</b></p>"
                    ),
                },
                {
                    "num": 9,
                    "tag": "ประยุกต์ · ท่อทรงกระบอกกลวง",
                    "body": "ท่อเหล็กทรงกระบอกกลวงยาว 20 ซม. มีรัศมีภายนอก 10 ซม. และรัศมีภายใน 8 ซม. จงหาปริมาตรของเนื้อเหล็กที่ใช้ทำท่อนี้ (ตอบติดค่า π)",
                    "short_ans": "720π ลบ.ซม.",
                    "sol_html": (
                        "<p>ปริมาตรเนื้อเหล็ก = ปริมาตรทรงกระบอกนอก - ปริมาตรทรงกระบอกใน = π(R² - r²)h<br>"
                        "= π(10² - 8²) × 20 = π(100 - 64) × 20 = 36 × 20π = <b>720π ลบ.ซม.</b></p>"
                    ),
                },
                {
                    "num": 10,
                    "tag": "ท้าทาย · การเปลี่ยนหน่วยและระดับน้ำ",
                    "body": "ตู้ปลาทรงสี่เหลี่ยมมุมฉากกว้าง 40 ซม. ยาว 50 ซม. และสูง 35 ซม. เดิมมีน้ำอยู่สูง 20 ซม. หากเทน้ำเพิ่มลงไปอีก 16 ลิตร ระดับน้ำจะสูงขึ้นจากเดิมกี่เซนติเมตร และอยู่ต่ำกว่าขอบบนของตู้ปลากี่เซนติเมตร",
                    "short_ans": "สูงขึ้น 8 ซม., ต่ำกว่าขอบ 7 ซม.",
                    "sol_html": (
                        "<p>พื้นที่ฐานตู้ปลา = 40 × 50 = 2,000 ตร.ซม. และน้ำที่เทเพิ่ม 16 ลิตร = 16 × 1,000 = 16,000 ลบ.ซม.<br>"
                        f"• ระดับน้ำที่สูงขึ้น = {frac('16,000', '2,000')} = <b>8 ซม.</b><br>"
                        "• ระดับน้ำใหม่ = 20 + 8 = 28 ซม. จึงอยู่ต่ำกว่าขอบบนของตู้ปลา = 35 - 28 = <b>7 ซม.</b></p>"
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
            "title": "พีระมิด กรวย และทรงกลม (พร้อมโจทย์หลอมและตวงน้ำ)",
            "toc_desc": "สูงตรง h กับสูงเอียง l ตารางสรุปสูตรครบ 5 ทรง และโจทย์ประยุกต์หลอมเปลี่ยนรูปทรง/ตวงน้ำ",
            "theory_pages": [
                {
                    "title": "พีระมิด กรวย และทรงกลม : สูงตรง (h) กับสูงเอียง (l)",
                    "toc_title": "2.1 พีระมิด กรวย และทรงกลม : สูงตรง (h) กับสูงเอียง (l)",
                    "toc_desc": "แผนภาพเปรียบเทียบสูงตรง h กับสูงเอียง l สูตรพีระมิด กรวย ทรงกลม และตัวอย่างประกอบ",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
                      <h2 class="ch-title">พีระมิด กรวย และทรงกลม : สูงตรง (h) กับสูงเอียง (l)</h2>
                      <p class="ch-lead">รูปทรงยอดแหลมอย่างพีระมิดและกรวยจะมีปริมาตรเป็น <b>{m(frac("1", "3"))}</b> ของปริซึมหรือทรงกระบอกที่มีฐานและความสูงเท่ากัน</p>
                    </div>

                    {SVG_PYRAMID_CONE_SPHERE}

                    <div class="sub-h3">1. แยกให้ชัดเจนระหว่าง "สูงตรง (h)" กับ "สูงเอียง (l)"</div>
                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">สูงตรง (h) → ใช้หาปริมาตร</span>
                        <div class="mr-title">ลากจากยอดตั้งฉากลงกลางฐาน</div>
                        <p>• ปริมาตรพีระมิด = {m(frac("1", "3") + " × พื้นที่ฐาน × h")}<br>• ปริมาตรกรวย = {m(frac("1", "3") + "πr²h")}</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">สูงเอียง (l) → ใช้หาพื้นที่ผิวข้าง</span>
                        <div class="mr-title">ลากบนผิวเอียงจากยอดตั้งฉากขอบฐาน</div>
                        <p>• ผิวข้างพีระมิด = {m(frac("1", "2") + " × ความยาวรอบฐาน × l")}<br>• ผิวข้างกรวย = {m("πrl")} (หา {m("l")} ด้วยพีทาโกรัส)</p>
                      </div>
                    </div>

                    <div class="example-box">
                      <span class="ex-label">ตัวอย่างที่ 4 · พีระมิดฐานสี่เหลี่ยมจัตุรัส (หาสูงเอียงด้วยพีทาโกรัส)</span>
                      <p class="ex-q">พีระมิดฐานสี่เหลี่ยมจัตุรัสยาวด้านละ 10 ซม. สูงตรง 12 ซม. จงหาความสูงเอียง ปริมาตร และพื้นที่ผิวทั้งหมด</p>
                      <div class="ex-sol">
                        • ครึ่งหนึ่งของด้านฐาน = {m(frac("10", "2") + " = 5")} ซม. → สูงเอียง {m("l = " + sqrt("12² + 5²") + " = " + sqrt("169") + " = 13")} ซม.<br>
                        • ปริมาตร = {m(frac("1", "3") + " × 10² × 12 = 400")} ลบ.ซม.<br>
                        • พื้นที่ผิวทั้งหมด = ฐาน + ผิวข้าง = {m("10² + " + frac("1", "2") + "(4 × 10)(13) = 100 + 260 = 360")} ตร.ซม.
                        <span class="ans-highlight">ตอบ l = 13 ซม., ปริมาตร 400 ลบ.ซม., พื้นที่ผิว 360 ตร.ซม.</span>
                      </div>
                    </div>

                    <div class="warn-strip">
                      <b>จุดที่มักพลาดในห้องสอบ:</b> ครึ่งทรงกลมตันมีพื้นที่ผิวทั้งหมด = ผิวโค้ง ({m("2πr²")}) + หน้าตัดวงกลม ({m("πr²")}) = <b>{m("3πr²")}</b> อย่าลืมบวกพื้นที่หน้าตัดด้วยเสมอ
                    </div>
                    """,
                },
                {
                    "title": "สรุปสูตรครบ 5 ทรง และการประยุกต์หลอม / ตวงน้ำ",
                    "toc_title": "2.2 สรุปสูตรครบ 5 ทรง และการประยุกต์หลอม / ตวงน้ำ",
                    "toc_desc": "ตารางเปรียบเทียบสูตรพื้นที่ผิวและปริมาตรครบทั้ง 5 ทรง และเทคนิคการแก้โจทย์หลอมและตวงน้ำ",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 2 · หน้า 2/2</div>
                      <h2 class="ch-title">สรุปสูตรครบ 5 ทรง และการประยุกต์หลอม / ตวงน้ำ</h2>
                      <p class="ch-lead">รวบรวมสูตรพื้นที่ผิวและปริมาตรครบทั้ง 5 รูปทรงไว้ในหน้าเดียว พร้อมหลักการตั้งสมการเมื่อมีการหลอมเปลี่ยนรูปหรือตวงน้ำ</p>
                    </div>

                    <div class="sub-h3">1. ตารางสรุปสูตรพื้นที่ผิวและปริมาตรครบทั้ง 5 รูปทรง</div>
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th style="width:18%;">รูปทรง 3 มิติ</th>
                          <th style="width:27%;">พื้นที่ผิวข้าง / ผิวโค้ง</th>
                          <th style="width:31%;">พื้นที่ผิวทั้งหมด</th>
                          <th style="width:24%;">ปริมาตร</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>1. ปริซึม</b></td>
                          <td>ความยาวรอบฐาน × h</td>
                          <td>2(พื้นที่ฐาน) + ผิวข้าง</td>
                          <td>พื้นที่ฐาน × h</td>
                        </tr>
                        <tr>
                          <td><b>2. ทรงกระบอก</b></td>
                          <td>{m("2πrh")}</td>
                          <td>{m("2πr² + 2πrh")}</td>
                          <td>{m("πr²h")}</td>
                        </tr>
                        <tr>
                          <td><b>3. พีระมิด</b></td>
                          <td>{m(frac("1", "2") + " × รอบฐาน × l")}</td>
                          <td>พื้นที่ฐาน + ผิวข้าง</td>
                          <td>{m(frac("1", "3") + " × พื้นที่ฐาน × h")}</td>
                        </tr>
                        <tr>
                          <td><b>4. กรวยตรง</b></td>
                          <td>{m("πrl")}</td>
                          <td>{m("πr² + πrl = πr(r + l)")}</td>
                          <td>{m(frac("1", "3") + "πr²h")}</td>
                        </tr>
                        <tr>
                          <td><b>5. ทรงกลม</b></td>
                          <td>{m("4πr²")}</td>
                          <td>{m("4πr²")} &nbsp;(ครึ่งตัน = {m("3πr²")})</td>
                          <td>{m(frac("4", "3") + "πr³")}</td>
                        </tr>
                      </tbody>
                    </table>

                    <div class="sub-h3">2. หลักการแก้โจทย์หลอมเปลี่ยนรูปทรง ตวงน้ำ และหย่อนวัตถุ</div>
                    <div class="formula-box">
                      <div class="fb-row">• <b>หลอมเปลี่ยนรูปทรง:</b> ปริมาตรรวมก่อนหลอม = ปริมาตรรวมหลังหลอม (ติดค่า {m("π")} ไว้ก่อนแล้วตัดทิ้งทั้งสองฝั่งจะคิดไวมาก)</div>
                      <div class="fb-row">• <b>การตวงน้ำ:</b> จำนวนครั้งที่ตวง = {m(frac("ปริมาตรภาชนะใหญ่", "ปริมาตรภาชนะตวง"))}</div>
                      <div class="fb-row">• <b>หย่อนวัตถุจมมิดน้ำ:</b> ปริมาตรน้ำที่สูงขึ้น = ปริมาตรวัตถุที่จม → {m("พื้นที่ฐานภาชนะ × Δh = ปริมาตรวัตถุ")}</div>
                    </div>

                    <div class="example-box">
                      <span class="ex-label">ตัวอย่างที่ 5 · การหลอมทรงกลมเป็นกรวย (ตัดค่า π โดยไม่ต้องคูณยาว)</span>
                      <p class="ex-q">นำลูกเหล็กทรงกลมตันรัศมี 6 ซม. มาหลอมเป็นกรวยตันที่มีรัศมีฐาน 6 ซม. กรวยที่ได้จะสูงกี่เซนติเมตร</p>
                      <div class="ex-sol">
                        ตั้งสมการ ปริมาตรทรงกลม = ปริมาตรกรวย → {m(frac("4", "3") + "π(6³) = " + frac("1", "3") + "π(6²)h")}<br>
                        นำ {m(frac("1", "3") + "π(6²)")} หารทั้งสองข้าง จะได้ {m("4 × 6 = h")} → {m("h = 24")} ซม.
                        <span class="ans-highlight">ตอบ 24 ซม.</span>
                      </div>
                    </div>

                    <div class="tip-card">
                      <div class="tip-title">ข้อแนะนำเวลาทำโจทย์เปรียบเทียบอัตราส่วน</div>
                      <p>หากโจทย์ถามจำนวนชิ้นหลังหลอม หรือจำนวนครั้งที่ตวงน้ำ <b>อย่าเพิ่งแทนค่า {m("π = 3.14")} หรือ {m(frac("22", "7"))}</b> ให้ติด {m("π")} ไว้แล้วตัดทอนก่อน จะช่วยลดโอกาสคิดเลขผิดได้มาก</p>
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 11,
                    "tag": "พื้นฐาน · ปริมาตรพีระมิด",
                    "body": "พีระมิดฐานสี่เหลี่ยมผืนผ้า กว้าง 9 ซม. ยาว 12 ซม. และมีส่วนสูงตรง 15 ซม. จงหาปริมาตรของพีระมิดนี้",
                    "short_ans": "540 ลบ.ซม.",
                    "sol_html": (
                        f"<p>พื้นที่ฐาน = 9 × 12 = 108 ตร.ซม.<br>"
                        f"ปริมาตรพีระมิด = {frac('1', '3')} × พื้นที่ฐาน × สูงตรง = {frac('1', '3')} × 108 × 15 = 108 × 5 = <b>540 ลบ.ซม.</b></p>"
                    ),
                },
                {
                    "num": 12,
                    "tag": "พื้นฐาน · พื้นที่ผิวพีระมิด",
                    "body": "พีระมิดฐานสี่เหลี่ยมจัตุรัสยาวด้านละ 12 ซม. มีความสูงเอียงของหน้าข้าง 10 ซม. จงหาพื้นที่ผิวทั้งหมดของพีระมิดนี้",
                    "short_ans": "384 ตร.ซม.",
                    "sol_html": (
                        f"<p>• พื้นที่ฐาน = 12 × 12 = 144 ตร.ซม.<br>"
                        f"• พื้นที่ผิวข้าง = {frac('1', '2')} × ความยาวรอบฐาน × สูงเอียง = {frac('1', '2')} × (4 × 12) × 10 = 240 ตร.ซม.<br>"
                        "• พื้นที่ผิวทั้งหมด = 144 + 240 = <b>384 ตร.ซม.</b></p>"
                    ),
                },
                {
                    "num": 13,
                    "tag": "มาตรฐาน · พีระมิดหาสูงเอียงด้วยพีทาโกรัส",
                    "body": "พีระมิดฐานสี่เหลี่ยมจัตุรัสยาวด้านละ 16 ซม. และมีส่วนสูงตรง 15 ซม. จงหาปริมาตรและพื้นที่ผิวทั้งหมดของพีระมิดนี้",
                    "short_ans": "1,280 ลบ.ซม., 800 ตร.ซม.",
                    "sol_html": (
                        f"<p><b>ขั้นที่ 1:</b> ครึ่งหนึ่งของด้านฐาน = {frac('16', '2')} = 8 ซม. → สูงเอียง l = {sqrt('8² + 15²')} = {sqrt('289')} = 17 ซม.<br>"
                        f"<b>ขั้นที่ 2:</b> ปริมาตร = {frac('1', '3')} × 16² × 15 = 256 × 5 = <b>1,280 ลบ.ซม.</b><br>"
                        f"<b>ขั้นที่ 3:</b> พื้นที่ผิวทั้งหมด = 16² + {frac('1', '2')}(4 × 16)(17) = 256 + 544 = <b>800 ตร.ซม.</b></p>"
                    ),
                },
                {
                    "num": 14,
                    "tag": "มาตรฐาน · กรวยตรง",
                    "body": f"กรวยตันอันหนึ่งมีรัศมีฐาน 7 ซม. และสูงตรง 24 ซม. จงหาความสูงเอียง ปริมาตร และพื้นที่ผิวทั้งหมดของกรวยนี้ (กำหนด {m('π ≈ ' + frac('22', '7'))})",
                    "short_ans": "l = 25 ซม., V = 1,232 ลบ.ซม., SA = 704 ตร.ซม.",
                    "sol_html": (
                        f"<p>• สูงเอียง l = {sqrt('7² + 24²')} = {sqrt('625')} = <b>25 ซม.</b><br>"
                        f"• ปริมาตร = {frac('1', '3')}πr²h ≈ {frac('1', '3')} × {frac('22', '7')} × 7 × 7 × 24 = 22 × 7 × 8 = <b>1,232 ลบ.ซม.</b><br>"
                        f"• พื้นที่ผิวทั้งหมด = πr(r + l) ≈ {frac('22', '7')} × 7 × (7 + 25) = 22 × 32 = <b>704 ตร.ซม.</b></p>"
                    ),
                },
                {
                    "num": 15,
                    "tag": "พื้นฐาน · ทรงกลม",
                    "body": f"ลูกบอลทรงกลมตันมีรัศมี 21 ซม. จงหาพื้นที่ผิวและปริมาตรของลูกบอลนี้ (กำหนด {m('π ≈ ' + frac('22', '7'))})",
                    "short_ans": "5,544 ตร.ซม., 38,808 ลบ.ซม.",
                    "sol_html": (
                        f"<p>• พื้นที่ผิว = 4πr² ≈ 4 × {frac('22', '7')} × 21 × 21 = 4 × 22 × 3 × 21 = <b>5,544 ตร.ซม.</b><br>"
                        f"• ปริมาตร = {frac('4', '3')}πr³ ≈ {frac('4', '3')} × {frac('22', '7')} × 21 × 21 × 21 = 4 × 22 × 441 = <b>38,808 ลบ.ซม.</b></p>"
                    ),
                },
                {
                    "num": 16,
                    "tag": "มาตรฐาน · ครึ่งทรงกลมตัน",
                    "body": "โดมครึ่งทรงกลมตันมีเส้นผ่านศูนย์กลาง 12 ซม. จงหาปริมาตรและพื้นที่ผิวทั้งหมดของครึ่งทรงกลมตันนี้ (ตอบติดค่า π)",
                    "short_ans": "144π ลบ.ซม., 108π ตร.ซม.",
                    "sol_html": (
                        f"<p>รัศมี r = {frac('12', '2')} = 6 ซม.<br>"
                        f"• ปริมาตรครึ่งทรงกลม = {frac('2', '3')}πr³ = {frac('2', '3')}π(6³) = {frac('2', '3')}π(216) = <b>144π ลบ.ซม.</b><br>"
                        "• พื้นที่ผิวทั้งหมด (รวมหน้าตัดวงกลม) = 2πr² + πr² = 3πr² = 3π(36) = <b>108π ตร.ซม.</b></p>"
                    ),
                },
                {
                    "num": 17,
                    "tag": "ประยุกต์ · การหลอมลูกทรงกลม",
                    "body": "นำลูกเหล็กทรงกลมตันรัศมี 6 ซม. มาหลอมใหม่เป็นลูกเหล็กทรงกลมตันขนาดเล็กที่มีรัศมี 2 ซม. โดยไม่สูญเสียเนื้อเหล็ก จะได้ลูกเหล็กขนาดเล็กทั้งหมดกี่ลูก",
                    "short_ans": "27 ลูก",
                    "sol_html": (
                        f"<p>จำนวนลูกเหล็กเล็ก = {frac('ปริมาตรลูกใหญ่', 'ปริมาตรลูกเล็ก')} = {frac(frac('4', '3') + 'π(6³)', frac('4', '3') + 'π(2³)')}<br>"
                        f"ตัด {frac('4', '3')}π ทิ้ง จะได้ ({frac('6', '2')})³ = 3³ = <b>27 ลูก</b></p>"
                    ),
                },
                {
                    "num": 18,
                    "tag": "ประยุกต์ · การตวงน้ำจากกรวยใส่ทรงกระบอก",
                    "body": "ถ้วยตวงรูปกรวยมีรัศมีปากกรวย 3 ซม. และสูง 8 ซม. ใช้ตักน้ำจนเต็มแล้วเทลงในเหยือกทรงกระบอกที่มีรัศมีฐาน 6 ซม. และสูง 16 ซม. ต้องตักน้ำเต็มกรวยเทลงไปกี่ครั้งจึงจะเต็มเหยือกพอดี",
                    "short_ans": "24 ครั้ง",
                    "sol_html": (
                        f"<p>• ปริมาตรกรวย 1 ครั้ง = {frac('1', '3')}π(3²)(8) = 24π ลบ.ซม.<br>"
                        "• ปริมาตรเหยือกทรงกระบอก = π(6²)(16) = 576π ลบ.ซม.<br>"
                        f"• จำนวนครั้งที่ต้องตวง = {frac('576π', '24π')} = <b>24 ครั้ง</b></p>"
                    ),
                },
                {
                    "num": 19,
                    "tag": "ประยุกต์ · รูปทรงประกอบ (กรวยบนทรงกระบอก)",
                    "body": "ไซโลเก็บธัญพืชประกอบด้วยส่วนล่างเป็นทรงกระบอกรัศมี 6 เมตร สูง 10 เมตร และส่วนบนเป็นหลังคารูปกรวยรัศมีฐานเท่ากัน สูงตรง 8 เมตร จงหาปริมาตรทั้งหมดและพื้นที่ผิวภายนอก (ไม่รวมฐานล่างสุดที่ติดพื้น) ของไซโลนี้ (ตอบติดค่า π)",
                    "short_ans": "456π ลบ.ม., 180π ตร.ม.",
                    "sol_html": (
                        f"<p>• สูงเอียงหลังคากรวย l = {sqrt('6² + 8²')} = {sqrt('100')} = 10 เมตร<br>"
                        f"• ปริมาตรรวม = π(6²)(10) + {frac('1', '3')}π(6²)(8) = 360π + 96π = <b>456π ลบ.ม.</b><br>"
                        "• พื้นที่ผิวภายนอก = ผิวข้างทรงกระบอก + ผิวข้างกรวย = 2π(6)(10) + π(6)(10) = 120π + 60π = <b>180π ตร.ม.</b></p>"
                    ),
                },
                {
                    "num": 20,
                    "tag": "ท้าทาย · หย่อนลูกเหล็กทรงกลมลงในทรงกระบอก",
                    "body": "ภาชนะทรงกระบอกมีรัศมีฐาน 6 ซม. บรรจุน้ำอยู่จำนวนหนึ่ง เมื่อหย่อนลูกเหล็กทรงกลมตันรัศมี 3 ซม. ลงไป 2 ลูกจนจมมิดน้ำโดยน้ำไม่ล้น ระดับน้ำในภาชนะทรงกระบอกจะสูงขึ้นกี่เซนติเมตร",
                    "short_ans": "2 ซม.",
                    "sol_html": (
                        f"<p>• ปริมาตรลูกเหล็ก 2 ลูก = 2 × {frac('4', '3')}π(3³) = 2 × 36π = 72π ลบ.ซม.<br>"
                        "• ปริมาตรน้ำที่สูงขึ้น Δh ซม. = พื้นที่ฐานทรงกระบอก × Δh = π(6²)Δh = 36π·Δh<br>"
                        f"• ตั้งสมการ: 36π·Δh = 72π → Δh = {frac('72', '36')} = <b>2 ซม.</b></p>"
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
