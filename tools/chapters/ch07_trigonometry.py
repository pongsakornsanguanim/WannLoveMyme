#!/usr/bin/env python3
"""
WannBreeze Math Handout บทที่ 07 : ฟังก์ชันตรีโกณมิติ (Trigonometric Functions)
--------------------------------------------------------------------------------
- ส่วนที่ 1 : วงกลมหนึ่งหน่วย เอกลักษณ์พื้นฐาน สูตรมุมประกอบและมุมสองเท่า
             (2 หน้าเนื้อหา + SVG วงกลมหนึ่งหน่วย + ตารางมุมพื้นฐาน + แบบฝึกหัด 10 ข้อ)
- ส่วนที่ 2 : อินเวอร์สตรีโกณมิติ สมการตรีโกณ และกฎของไซน์–โคไซน์
             (2 หน้าเนื้อหา + ตารางโดเมน–เรนจ์ + SVG สามเหลี่ยม + แบบฝึกหัด 10 ข้อ)
- ตรวจคำตอบครบทั้ง 20 ข้อ (และตัวอย่างในเนื้อหา) ด้วย Python assert ก่อนสร้าง PDF
"""
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, "/Users/pongsakron/Documents/WannBreeze/tools")
from wannbreeze_handout_engine import build_handout_pdf, frac, m, sqrt

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/WannBreeze_บทที่07_ฟังก์ชันตรีโกณมิติ.pdf"


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL 20 PROBLEMS + WORKED EXAMPLES)
# ==============================================================================
def verify_all_answers():
    tol = 1e-11

    # ------------------ WORKED EXAMPLES IN THEORY ------------------
    # Example P1: sin(75°) = (sqrt(6) + sqrt(2)) / 4 and cos(2A) when sin A = 3/5
    assert math.isclose(math.sin(math.radians(75)), (math.sqrt(6) + math.sqrt(2)) / 4, abs_tol=tol)
    assert Fraction(1, 1) - 2 * Fraction(3, 5) ** 2 == Fraction(7, 25)
    # Example P2-1: sin(2 * arccos(3/5)) = 24/25
    th_ex = math.acos(3 / 5)
    assert math.isclose(math.sin(2 * th_ex), 24 / 25, abs_tol=tol)
    # Example P2-2: Triangle a=6, b=10, C=60° -> c = 2*sqrt(19), Area = 15*sqrt(3)
    c_sq_ex = 6 ** 2 + 10 ** 2 - 2 * 6 * 10 * Fraction(1, 2)
    assert c_sq_ex == 76  # 4 * 19
    assert math.isclose(0.5 * 6 * 10 * math.sin(math.radians(60)), 15 * math.sqrt(3), abs_tol=tol)

    # ------------------ PART 1: UNIT CIRCLE, IDENTITIES & FORMULAS (10 Qs) ------------------
    # Q1: sin(5pi/6) + cos(4pi/3) - tan(7pi/4) + sec(2pi/3) = -1
    q1_val = (
        math.sin(5 * math.pi / 6)
        + math.cos(4 * math.pi / 3)
        - math.tan(7 * math.pi / 4)
        + 1.0 / math.cos(2 * math.pi / 3)
    )
    assert math.isclose(q1_val, -1.0, abs_tol=tol)

    # Q2: cos(theta) = -5/13, pi < theta < 3pi/2 (Q3) -> tan(theta) + csc(theta) = 79/60
    cos2 = Fraction(-5, 13)
    sin2 = Fraction(-12, 13)
    assert cos2 ** 2 + sin2 ** 2 == 1
    tan2 = sin2 / cos2
    csc2 = 1 / sin2
    q2_exact = tan2 + csc2
    assert q2_exact == Fraction(79, 60)
    th2 = math.pi + math.acos(5 / 13)
    assert math.isclose(math.tan(th2) + 1.0 / math.sin(th2), float(q2_exact), abs_tol=tol)

    # Q3: sin(theta) + cos(theta) = 7/5 -> sin^3(theta) + cos^3(theta) = 91/125
    s3 = Fraction(7, 5)
    prod3 = (s3 ** 2 - 1) / 2
    assert prod3 == Fraction(12, 25)
    q3_exact = s3 * (1 - prod3)
    assert q3_exact == Fraction(91, 125)
    # Also check with an actual angle where sin=3/5, cos=4/5
    th3 = math.asin(3 / 5)
    assert math.isclose(math.sin(th3) + math.cos(th3), 7 / 5, abs_tol=tol)
    assert math.isclose(math.sin(th3) ** 3 + math.cos(th3) ** 3, float(q3_exact), abs_tol=tol)

    # Q4: A in Q2 with sin A = 3/5; B in Q4 with cos B = 5/13 -> sin(A + B) = 63/65
    sinA4, cosA4 = Fraction(3, 5), Fraction(-4, 5)
    cosB4, sinB4 = Fraction(5, 13), Fraction(-12, 13)
    q4_exact = sinA4 * cosB4 + cosA4 * sinB4
    assert q4_exact == Fraction(63, 65)
    A4 = math.pi - math.asin(3 / 5)
    B4 = 2 * math.pi - math.acos(5 / 13)
    assert math.isclose(math.sin(A4 + B4), float(q4_exact), abs_tol=tol)

    # Q5: (1 + tan 13°)(1 + tan 32°) + (1 + tan 20°)(1 + tan 25°) = 4
    q5_val = (
        (1 + math.tan(math.radians(13))) * (1 + math.tan(math.radians(32)))
        + (1 + math.tan(math.radians(20))) * (1 + math.tan(math.radians(25)))
    )
    assert math.isclose(q5_val, 4.0, abs_tol=tol)

    # Q6: tan(theta) = 3/4, pi < theta < 3pi/2 -> sin(2theta) + cos(2theta) = 31/25
    sin6, cos6 = Fraction(-3, 5), Fraction(-4, 5)
    sin2_6 = 2 * sin6 * cos6
    cos2_6 = cos6 ** 2 - sin6 ** 2
    q6_exact = sin2_6 + cos2_6
    assert sin2_6 == Fraction(24, 25) and cos2_6 == Fraction(7, 25) and q6_exact == Fraction(31, 25)
    th6 = math.pi + math.atan(3 / 4)
    assert math.isclose(math.sin(2 * th6) + math.cos(2 * th6), float(q6_exact), abs_tol=tol)

    # Q7: cos(theta) = -7/25, 180° < theta < 270° -> tan(theta/2) = -4/3
    th7 = math.pi + math.acos(7 / 25)  # in (pi, 3pi/2), so th7/2 in (pi/2, 3pi/4) Q2
    assert math.pi < th7 < 1.5 * math.pi
    assert 0.5 * math.pi < th7 / 2 < 0.75 * math.pi
    assert math.isclose(math.sin(th7 / 2), 4 / 5, abs_tol=tol)
    assert math.isclose(math.cos(th7 / 2), -3 / 5, abs_tol=tol)
    assert math.isclose(math.tan(th7 / 2), -4 / 3, abs_tol=tol)

    # Q8: (sin 80° + sin 40°) / (cos 80° + cos 40°) = sqrt(3)
    q8_val = (math.sin(math.radians(80)) + math.sin(math.radians(40))) / (
        math.cos(math.radians(80)) + math.cos(math.radians(40))
    )
    assert math.isclose(q8_val, math.sqrt(3), abs_tol=tol)

    # Q9: 16 * sin 20° * sin 40° * sin 60° * sin 80° = 3
    q9_val = (
        16
        * math.sin(math.radians(20))
        * math.sin(math.radians(40))
        * math.sin(math.radians(60))
        * math.sin(math.radians(80))
    )
    assert math.isclose(q9_val, 3.0, abs_tol=tol)

    # Q10: Max value of f(theta) = 6 sin(theta)cos(theta) + 8 cos^2(theta) - 2
    # = 3 sin(2theta) + 4 cos(2theta) + 2 -> max = sqrt(3^2 + 4^2) + 2 = 7
    def f10(th):
        return 6 * math.sin(th) * math.cos(th) + 8 * math.cos(th) ** 2 - 2

    # Check identity at several points + find max over fine grid and exact angle
    for deg in [0, 17, 35, 73, 128, 241]:
        rad = math.radians(deg)
        assert math.isclose(f10(rad), 3 * math.sin(2 * rad) + 4 * math.cos(2 * rad) + 2, abs_tol=tol)
    th10_opt = 0.5 * math.atan2(3, 4)
    assert math.isclose(f10(th10_opt), 7.0, abs_tol=tol)
    grid_max = max(f10(math.radians(d / 10)) for d in range(3600))
    assert math.isclose(grid_max, 7.0, abs_tol=1e-5)

    # ------------------ PART 2: INVERSE TRIG, EQUATIONS & SINE/COSINE LAWS (10 Qs) ------------------
    # Q1: arcsin(-1/2) + arccos(-sqrt(3)/2) + arctan(-1) = 5pi/12
    p2_q1 = math.asin(-0.5) + math.acos(-math.sqrt(3) / 2) + math.atan(-1.0)
    assert math.isclose(p2_q1, 5 * math.pi / 12, abs_tol=tol)

    # Q2: cos(arcsin(8/17) - arctan(3/4)) = 84/85
    p2_q2 = math.cos(math.asin(8 / 17) - math.atan(3 / 4))
    assert Fraction(15, 17) * Fraction(4, 5) + Fraction(8, 17) * Fraction(3, 5) == Fraction(84, 85)
    assert math.isclose(p2_q2, 84 / 85, abs_tol=tol)

    # Q3: tan(2 * arccos(-4/5)) = -24/7
    p2_q3 = math.tan(2 * math.acos(-4 / 5))
    t3 = Fraction(-3, 4)
    assert (2 * t3) / (1 - t3 ** 2) == Fraction(-24, 7)
    assert math.isclose(p2_q3, -24 / 7, abs_tol=tol)

    # Q4: arctan(2x) + arctan(3x) = pi/4 -> x = 1/6 (and x = -1 is extraneous!)
    assert math.isclose(math.atan(2 * (1 / 6)) + math.atan(3 * (1 / 6)), math.pi / 4, abs_tol=tol)
    assert not math.isclose(math.atan(2 * (-1)) + math.atan(3 * (-1)), math.pi / 4, abs_tol=1e-3)

    # Q5: 2 cos^2(x) - sin(x) - 1 = 0 on [0, 2pi) -> x in {pi/6, 5pi/6, 3pi/2}, sum = 5pi/2
    roots_q5 = [math.pi / 6, 5 * math.pi / 6, 3 * math.pi / 2]
    for r in roots_q5:
        assert math.isclose(2 * math.cos(r) ** 2 - math.sin(r) - 1, 0.0, abs_tol=tol)
    assert math.isclose(sum(roots_q5), 5 * math.pi / 2, abs_tol=tol)
    # Check no other roots in [0, 2pi)
    for k in range(360):
        ang = math.radians(k)
        val = 2 * math.cos(ang) ** 2 - math.sin(ang) - 1
        if abs(val) < 1e-6:
            assert any(abs(ang - r) < 1e-6 for r in roots_q5)

    # Q6: sin(2x) = cos(x) on [0, 2pi) -> x in {pi/6, pi/2, 5pi/6, 3pi/2}, sum = 3pi
    roots_q6 = [math.pi / 6, math.pi / 2, 5 * math.pi / 6, 3 * math.pi / 2]
    for r in roots_q6:
        assert math.isclose(math.sin(2 * r) - math.cos(r), 0.0, abs_tol=tol)
    assert math.isclose(sum(roots_q6), 3 * math.pi, abs_tol=tol)
    for k in range(360):
        ang = math.radians(k)
        if abs(math.sin(2 * ang) - math.cos(ang)) < 1e-6:
            assert any(abs(ang - r) < 1e-6 for r in roots_q6)

    # Q7: Law of Sines: A=45°, B=60°, a=6*sqrt(2) -> b = 6*sqrt(3), R = 6
    a7 = 6 * math.sqrt(2)
    two_R7 = a7 / math.sin(math.radians(45))
    R7 = two_R7 / 2
    b7 = two_R7 * math.sin(math.radians(60))
    assert math.isclose(R7, 6.0, abs_tol=tol)
    assert math.isclose(b7, 6 * math.sqrt(3), abs_tol=tol)

    # Q8: Law of Cosines: a=5, b=7, c=8 -> B = 60°, Area = 10*sqrt(3)
    cosB8 = Fraction(5 ** 2 + 8 ** 2 - 7 ** 2, 2 * 5 * 8)
    assert cosB8 == Fraction(1, 2)
    B8_deg = math.degrees(math.acos(float(cosB8)))
    assert math.isclose(B8_deg, 60.0, abs_tol=tol)
    area8 = 0.5 * 5 * 8 * math.sin(math.radians(B8_deg))
    assert math.isclose(area8, 10 * math.sqrt(3), abs_tol=tol)

    # Q9: Boats at 12 km/h and 20 km/h, 120° apart, after 30 min (0.5 h) -> d = 14 km
    d1_9, d2_9 = 12 * 0.5, 20 * 0.5
    d9 = math.sqrt(d1_9 ** 2 + d2_9 ** 2 - 2 * d1_9 * d2_9 * math.cos(math.radians(120)))
    assert math.isclose(d9, 14.0, abs_tol=tol)

    # Q10: Elevation angles 30° -> walk 40 m -> 60° -> height = 20*sqrt(3) m
    tc10 = 40 * math.sin(math.radians(30)) / math.sin(math.radians(60 - 30))
    h10 = tc10 * math.sin(math.radians(60))
    assert math.isclose(h10, 20 * math.sqrt(3), abs_tol=tol)
    # Cross-check with cot formula
    h10_alt = 40 / (1 / math.tan(math.radians(30)) - 1 / math.tan(math.radians(60)))
    assert math.isclose(h10_alt, 20 * math.sqrt(3), abs_tol=tol)

    print("ALL 20 MATH ASSERTIONS + WORKED EXAMPLES PASSED 100%!")


# ==============================================================================
# 2. CRISP INLINE SVG DIAGRAMS (PASTEL PINK & PASTEL SKY-BLUE, ZERO OVERLAP)
# ==============================================================================
SVG_UNIT_CIRCLE = """
<svg viewBox="0 0 344 218" width="320" height="203" xmlns="http://www.w3.org/2000/svg"
     style="display:block; background:#FAFBFD; border:1px solid #DCE7F5; border-radius:9px;">
  <defs>
    <marker id="arrAxis" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#94A3B8"/>
    </marker>
  </defs>

  <!-- Soft Quadrant Tints inside circle -->
  <path d="M 172 110 L 236 110 A 64 64 0 0 0 172 46 Z" fill="rgba(56,189,248,0.09)"/>
  <path d="M 172 110 L 172 46 A 64 64 0 0 0 108 110 Z" fill="rgba(244,114,182,0.09)"/>
  <path d="M 172 110 L 108 110 A 64 64 0 0 0 172 174 Z" fill="rgba(167,139,250,0.08)"/>
  <path d="M 172 110 L 172 174 A 64 64 0 0 0 236 110 Z" fill="rgba(56,189,248,0.07)"/>

  <!-- Axes -->
  <line x1="88" y1="110" x2="262" y2="110" stroke="#94A3B8" stroke-width="1.3" marker-end="url(#arrAxis)"/>
  <line x1="172" y1="196" x2="172" y2="20" stroke="#94A3B8" stroke-width="1.3" marker-end="url(#arrAxis)"/>
  <text x="266" y="114" font-size="11" fill="#64748B" font-style="italic">x</text>
  <text x="168" y="15" font-size="11" fill="#64748B" font-style="italic">y</text>

  <!-- Unit Circle x^2 + y^2 = 1 -->
  <circle cx="172" cy="110" r="64" fill="none" stroke="#5BB6F0" stroke-width="2.1"/>

  <!-- Angle 48 deg: cos48=0.669, sin48=0.743 -> P=(214.8, 62.4), H=(214.8, 110) -->
  <!-- Angle Arc -->
  <path d="M 190 110 A 18 18 0 0 0 184 96.6" fill="none" stroke="#A855F7" stroke-width="1.6"/>
  <text x="193" y="103" font-size="10.5" font-weight="700" fill="#7E22CE">θ</text>

  <!-- Right triangle segments -->
  <line x1="172" y1="110" x2="214.8" y2="110" stroke="#3B9EE3" stroke-width="2.8" stroke-linecap="round"/>
  <line x1="214.8" y1="110" x2="214.8" y2="62.4" stroke="#E05A9A" stroke-width="2.8" stroke-linecap="round"/>
  <line x1="172" y1="110" x2="214.8" y2="62.4" stroke="#8B5CF6" stroke-width="2.0"/>

  <!-- Right-angle square at H -->
  <polyline points="207.8,110 207.8,103 214.8,103" fill="none" stroke="#64748B" stroke-width="1.2"/>

  <!-- Key Dots -->
  <circle cx="172" cy="110" r="2.8" fill="#254B73"/>
  <circle cx="214.8" cy="62.4" r="4.3" fill="#E05A9A" stroke="#FFFFFF" stroke-width="1.5"/>
  <circle cx="236" cy="110" r="2.6" fill="#3B9EE3"/>
  <circle cx="172" cy="46" r="2.6" fill="#3B9EE3"/>
  <circle cx="108" cy="110" r="2.6" fill="#3B9EE3"/>
  <circle cx="172" cy="174" r="2.6" fill="#3B9EE3"/>

  <!-- Coordinate & Segment Labels (crisp white halo, zero overlap) -->
  <text x="223" y="64" font-size="10.5" font-weight="700" fill="#BE3B78"
        paint-order="stroke" stroke="#FAFBFD" stroke-width="3">P(cosθ, sinθ)</text>
  <text x="220" y="90" font-size="10" font-weight="700" fill="#C94584"
        paint-order="stroke" stroke="#FAFBFD" stroke-width="3">sin θ</text>
  <text x="193" y="124" text-anchor="middle" font-size="10" font-weight="700" fill="#256BA8"
        paint-order="stroke" stroke="#FAFBFD" stroke-width="3">cos θ</text>

  <!-- Axis angle markers -->
  <text x="242" y="124" font-size="9.5" font-weight="600" fill="#475569">0, 2π</text>
  <text x="178" y="38" font-size="9.5" font-weight="600" fill="#475569">π/2 (90°)</text>
  <text x="103" y="124" text-anchor="end" font-size="9.5" font-weight="600" fill="#475569">π</text>
  <text x="178" y="191" font-size="9.5" font-weight="600" fill="#475569">3π/2 (270°)</text>

  <!-- 4 Quadrant All-Sin-Tan-Cos Badges (cleanly placed in outer corners) -->
  <!-- Q1: Top-Right -->
  <rect x="252" y="10" width="84" height="34" rx="8" fill="#EEF8FF" stroke="#BAE0FA" stroke-width="1.2"/>
  <text x="294" y="24" text-anchor="middle" font-size="10.5" font-weight="800" fill="#256BA8">Q1 : All (+)</text>
  <text x="294" y="37" text-anchor="middle" font-size="9" fill="#475569">บวกทุกตัว</text>

  <!-- Q2: Top-Left -->
  <rect x="8" y="10" width="84" height="34" rx="8" fill="#FFF0F6" stroke="#F7C2DA" stroke-width="1.2"/>
  <text x="50" y="24" text-anchor="middle" font-size="10.5" font-weight="800" fill="#BE3B78">Q2 : Sin (+)</text>
  <text x="50" y="37" text-anchor="middle" font-size="9" fill="#475569">sin, csc เป็น +</text>

  <!-- Q3: Bottom-Left -->
  <rect x="8" y="174" width="84" height="34" rx="8" fill="#F5F3FF" stroke="#DDD6FE" stroke-width="1.2"/>
  <text x="50" y="188" text-anchor="middle" font-size="10.5" font-weight="800" fill="#6D28D9">Q3 : Tan (+)</text>
  <text x="50" y="201" text-anchor="middle" font-size="9" fill="#475569">tan, cot เป็น +</text>

  <!-- Q4: Bottom-Right -->
  <rect x="252" y="174" width="84" height="34" rx="8" fill="#EEF8FF" stroke="#BAE0FA" stroke-width="1.2"/>
  <text x="294" y="188" text-anchor="middle" font-size="10.5" font-weight="800" fill="#256BA8">Q4 : Cos (+)</text>
  <text x="294" y="201" text-anchor="middle" font-size="9" fill="#475569">cos, sec เป็น +</text>
</svg>
"""

SVG_TRIANGLE_LAWS = """
<svg viewBox="0 0 326 184" width="295" height="166" xmlns="http://www.w3.org/2000/svg"
     style="display:block; background:#FAFBFD; border:1px solid #DCE7F5; border-radius:9px;">
  <defs>
    <linearGradient id="triFill" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FFF0F6" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#EEF8FF" stop-opacity="0.9"/>
    </linearGradient>
  </defs>

  <!-- Triangle ABC: A(48,144), B(278,144), C(124,34) -->
  <polygon points="48,144 278,144 124,34" fill="url(#triFill)"/>

  <!-- Angle Arcs -->
  <!-- At A(48,144): vec AB=(1,0), vec AC=(76,-110)/133.7=(0.568,-0.823) -> r=24 -->
  <path d="M 72 144 A 24 24 0 0 0 61.6 124.2" fill="none" stroke="#E05A9A" stroke-width="2"/>
  <!-- At B(278,144): vec BA=(-1,0), vec BC=(-154,-110)/189.2=(-0.814,-0.581) -> r=26 -->
  <path d="M 256.8 128.9 A 26 26 0 0 0 252 144" fill="none" stroke="#3B9EE3" stroke-width="2"/>
  <!-- At C(124,34): vec CA=(-0.568,0.823), vec CB=(0.814,0.581) -> r=22 -->
  <path d="M 111.5 52.1 A 22 22 0 0 0 141.9 46.8" fill="none" stroke="#8B5CF6" stroke-width="2"/>

  <!-- Altitude h dashed from C(124,34) to H(124,144) -->
  <line x1="124" y1="34" x2="124" y2="144" stroke="#F472B6" stroke-width="1.6" stroke-dasharray="4 3"/>
  <polyline points="124,135 133,135 133,144" fill="none" stroke="#94A3B8" stroke-width="1.2"/>

  <!-- Color-coded Sides -->
  <line x1="48" y1="144" x2="278" y2="144" stroke="#8B5CF6" stroke-width="2.6" stroke-linecap="round"/>
  <line x1="48" y1="144" x2="124" y2="34" stroke="#3B9EE3" stroke-width="2.6" stroke-linecap="round"/>
  <line x1="124" y1="34" x2="278" y2="144" stroke="#E05A9A" stroke-width="2.6" stroke-linecap="round"/>

  <!-- Vertices -->
  <circle cx="48" cy="144" r="4" fill="#E05A9A" stroke="#FFFFFF" stroke-width="1.4"/>
  <circle cx="278" cy="144" r="4" fill="#3B9EE3" stroke="#FFFFFF" stroke-width="1.4"/>
  <circle cx="124" cy="34" r="4" fill="#8B5CF6" stroke="#FFFFFF" stroke-width="1.4"/>

  <!-- Vertex Labels (outside vertices) -->
  <text x="32" y="150" text-anchor="middle" font-size="13" font-weight="800" fill="#BE3B78">A</text>
  <text x="294" y="150" text-anchor="middle" font-size="13" font-weight="800" fill="#256BA8">B</text>
  <text x="124" y="23" text-anchor="middle" font-size="13" font-weight="800" fill="#6D28D9">C</text>

  <!-- Opposite Side Labels (matching vertex color!) -->
  <text x="214" y="80" font-size="13.5" font-weight="800" fill="#BE3B78">a</text>
  <text x="72" y="83" font-size="13.5" font-weight="800" fill="#256BA8">b</text>
  <text x="163" y="160" text-anchor="middle" font-size="13.5" font-weight="800" fill="#6D28D9">c</text>

  <!-- Altitude Label -->
  <text x="131" y="106" font-size="10.5" font-weight="700" fill="#C94584">h = b sin A</text>

  <!-- Bottom Legend Pill -->
  <rect x="44" y="165" width="238" height="15" rx="7.5" fill="#FFFFFF" stroke="#DCE7F5"/>
  <text x="163" y="176" text-anchor="middle" font-size="9.5" font-weight="700" fill="#254B73">
    สีเดียวกัน = คู่ตรงข้าม (มุม A ↔ ด้าน a, มุม B ↔ ด้าน b, มุม C ↔ ด้าน c)
  </text>
</svg>
"""


# ==============================================================================
# 3. THEORY PAGES (HUMAN-FRIENDLY THAI, CLEANLY SIZED FOR 1 A4 PAGE EACH)
# ==============================================================================
P1_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
  <h2 class="ch-title">วงกลมหนึ่งหน่วย (Unit Circle) และเอกลักษณ์ตรีโกณพื้นฐาน</h2>
  <p class="ch-lead">เปลี่ยนภาพสามเหลี่ยมมุมฉากให้หมุนได้รอบทิศ {m('360°')} บนวงกลมรัศมี {m('1')} หน่วย จำแค่ <b>"{m('x = cos θ')}, {m('y = sin θ')}"</b> จบทั้งบท</p>
</div>

<h3 class="sub-h3">1. วงกลมหนึ่งหน่วย &amp; กฎเครื่องหมาย 4 จตุภาค (All – Sin – Tan – Cos)</h3>
<div class="example-box" style="padding: 7px 10px;">
  <div class="ex-split">
    <div class="ex-split-svg">{SVG_UNIT_CIRCLE}</div>
    <div class="ex-split-text">
      <div style="font-weight:700; color:#254B73; margin-bottom:4px;">อ่านพิกัดบนวงกลม {m('x² + y² = 1')}</div>
      <p style="margin:0 0 5px 0; font-size:11.8px;">
        หมุนทวนเข็มนาฬิกาจากแกน {m('+x')} ไปเป็นมุม {m('θ')} จะได้จุดปลาย {m('P(cos θ, sin θ)')} ทันที
      </p>
      <div style="background:#FFF2F8; border:1px solid #F7C2DA; border-radius:7px; padding:5px 8px; font-size:11.6px; margin-bottom:5px;">
        <b style="color:#BE3B78;">ทริคจำจตุภาค:</b> <b>"All – Sin – Tan – Cos"</b><br>
        (Q1 บวกหมด → Q2 ซายบวก → Q3 แทนบวก → Q4 คอสบวก)
      </div>
      <div style="font-size:11.5px; color:#334155;">
        <b>ยุบมุมไวใน 2 วิ:</b><br>
        • อ้างอิงเส้นนอน ({m('π, 2π')}): <b>ชื่อเดิม</b> ดูเครื่องหมายจากจตุภาค<br>
        • อ้างอิงเส้นตั้ง ({m(frac('π', '2') + ', ' + frac('3π', '2'))}): <b>เปลี่ยนเป็น Co-function</b> ({m('sin↔cos, tan↔cot')})
      </div>
    </div>
  </div>
</div>

<h3 class="sub-h3">2. ตารางค่ามุมพิเศษที่ต้องคล่อง (ทริค: {m('sin = ' + frac(sqrt('นิ้ว'), '2'))} ไล่ {m('0, 1, 2, 3, 4')})</h3>
<table class="clean-table">
  <thead>
    <tr>
      <th>มุม (องศา / เรเดียน)</th>
      <th>{m('0° (0)')}</th>
      <th>{m('30° (' + frac('π', '6') + ')')}</th>
      <th>{m('45° (' + frac('π', '4') + ')')}</th>
      <th>{m('60° (' + frac('π', '3') + ')')}</th>
      <th>{m('90° (' + frac('π', '2') + ')')}</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>{m('sin θ')}</b></td>
      <td>{m('0')}</td>
      <td>{m(frac('1', '2'))}</td>
      <td>{m(frac(sqrt('2'), '2'))}</td>
      <td>{m(frac(sqrt('3'), '2'))}</td>
      <td>{m('1')}</td>
    </tr>
    <tr>
      <td><b>{m('cos θ')}</b> (ย้อนกลับ)</td>
      <td>{m('1')}</td>
      <td>{m(frac(sqrt('3'), '2'))}</td>
      <td>{m(frac(sqrt('2'), '2'))}</td>
      <td>{m(frac('1', '2'))}</td>
      <td>{m('0')}</td>
    </tr>
    <tr>
      <td><b>{m('tan θ = ' + frac('sin θ', 'cos θ'))}</b></td>
      <td>{m('0')}</td>
      <td>{m(frac(sqrt('3'), '3'))}</td>
      <td>{m('1')}</td>
      <td>{m(sqrt('3'))}</td>
      <td>หาค่าไม่ได้</td>
    </tr>
  </tbody>
</table>

<h3 class="sub-h3">3. เอกลักษณ์พีทาโกรัส &amp; สมบัติมุมติดลบ (ใช้แทบทุกข้อ)</h3>
<div class="three-col">
  <div class="mini-rule">
    <span class="mr-badge">เอกลักษณ์หลัก</span>
    <div class="mr-title">{m('sin²θ + cos²θ = 1')}</div>
    <p>หารด้วย {m('cos²θ')} ได้ {m('1 + tan²θ = sec²θ')}<br>หารด้วย {m('sin²θ')} ได้ {m('1 + cot²θ = csc²θ')}</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">ส่วนกลับ (Reciprocal)</span>
    <div class="mr-title">จับคู่หน้าตาตรงข้าม</div>
    <p>{m('csc θ = ' + frac('1', 'sin θ'))} &nbsp;|&nbsp; {m('sec θ = ' + frac('1', 'cos θ'))}<br>{m('cot θ = ' + frac('1', 'tan θ') + ' = ' + frac('cos θ', 'sin θ'))}</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">มุมติดลบ (−θ)</span>
    <div class="mr-title">{m('cos')} กลืนลบ</div>
    <p>{m('cos(−θ) = cos θ')} (ฟังก์ชันคู่)<br>{m('sin(−θ) = −sin θ')}, {m('tan(−θ) = −tan θ')}</p>
  </div>
</div>

<div class="warn-strip" style="margin-bottom:0;">
  <b>ระวังโดนหลอก</b> {m('180° = π')} เรเดียนเสมอ • เมื่อโจทย์บอกค่า {m('cos θ')} แต่ไม่บอกว่าเป็นมุมแหลม ให้<b>เช็กจตุภาคก่อนเสมอ</b>ว่า {m('sin θ')} เป็นบวกหรือลบ อย่าเผลอถอดรูทได้บวกอย่างเดียว
</div>
"""

P1_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 2/2</div>
  <h2 class="ch-title">สูตรมุมประกอบ มุมสองเท่า–ครึ่งเท่า และแปลงผลคูณ–ผลบวก</h2>
  <p class="ch-lead">ไม่ต้องท่องแบบนกแก้วนกขุนทอง จำแค่ <b>"สูตรแม่ {m('sin(A±B)')}, {m('cos(A±B)')}"</b> แล้วสูตรที่เหลืออีกสิบกว่าสูตรแตกออกมาเองหมด</p>
</div>

<h3 class="sub-h3">1. สูตรผลบวก–ผลต่างมุม (Compound Angles)</h3>
<div class="cheat-grid">
  <div class="cheat-card">
    <div class="cc-formula">{m('sin(A ± B) = sin A cos B ± cos A sin B')}</div>
    <div class="cc-explain"><b>ทริคจำ:</b> "ซาย–คอส, คอส–ซาย <b>เครื่องหมายตามเดิม</b>" (บวกได้บวก ลบได้ลบ)</div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula">{m('cos(A ± B) = cos A cos B ∓ sin A sin B')}</div>
    <div class="cc-explain"><b>ทริคจำ:</b> "คอส–คอส, ซาย–ซาย <b>เครื่องหมายกลับด้าน</b>" (บวกเป็นลบ ลบเป็นบวก)</div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula">{m('tan(A ± B) = ' + frac('tan A ± tan B', '1 ∓ tan A tan B'))}</div>
    <div class="cc-explain"><b>ทริคพิเศษออกสอบบ่อย:</b> ถ้า {m('A + B = 45°')} จะได้ <b>{m('(1 + tan A)(1 + tan B) = 2')}</b> ทันที</div>
  </div>
</div>

<h3 class="sub-h3">2. สูตรมุมสองเท่า (Double Angle) &amp; มุมครึ่งเท่า (Half Angle)</h3>
<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">มุมสองเท่า (แทน B = A)</span>
    <p style="margin-top:5px;">
      • {m('sin 2A = 2 sin A cos A = ' + frac('2 tan A', '1 + tan²A'))}<br>
      • {m('cos 2A = cos²A − sin²A = 2cos²A − 1 = 1 − 2sin²A')}<br>
      • {m('tan 2A = ' + frac('2 tan A', '1 − tan²A'))}
    </p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">มุมครึ่งเท่า (ย้ายข้างจาก cos 2A)</span>
    <p style="margin-top:5px;">
      • {m('sin ' + frac('A', '2') + ' = ±' + sqrt(frac('1 − cos A', '2')))}<br>
      • {m('cos ' + frac('A', '2') + ' = ±' + sqrt(frac('1 + cos A', '2')))}<br>
      <span style="color:#BE3B78; font-weight:600;">★ เลือกเครื่องหมาย ± จากจตุภาคของมุม {m(frac('A', '2'))} เสมอ</span>
    </p>
  </div>
</div>

<h3 class="sub-h3">3. แปลงผลคูณ ↔ ผลบวก (Product ↔ Sum) และสูตรค่าสูงสุด–ต่ำสุด</h3>
<div class="formula-box">
  <div class="fb-row"><b>ผลคูณ → ผลบวก:</b> &nbsp;
    {m('2 sin A cos B = sin(A+B) + sin(A−B)')} &nbsp;|&nbsp;
    {m('2 cos A cos B = cos(A+B) + cos(A−B)')} &nbsp;|&nbsp;
    {m('2 sin A sin B = cos(A−B) − cos(A+B)')}
  </div>
  <div class="fb-row"><b>ผลบวก → ผลคูณ:</b> &nbsp;
    {m('sin C + sin D = 2 sin ' + frac('C+D', '2') + ' cos ' + frac('C−D', '2'))} &nbsp;|&nbsp;
    {m('cos C + cos D = 2 cos ' + frac('C+D', '2') + ' cos ' + frac('C−D', '2'))}<br>
    {m('sin C − sin D = 2 cos ' + frac('C+D', '2') + ' sin ' + frac('C−D', '2'))} &nbsp;|&nbsp;
    <b style="color:#BE3B78;">{m('cos C − cos D = −2 sin ' + frac('C+D', '2') + ' sin ' + frac('C−D', '2'))}</b>
  </div>
</div>

<div class="tip-card" style="margin-bottom:8px;">
  <div class="tip-title">★ ทริค A-Level : ค่าสูงสุด–ต่ำสุดของ {m('a sin θ + b cos θ')}</div>
  <p>สำหรับทุกมุม {m('θ')} จะมีค่าอยู่ในช่วง <b>{m('−' + sqrt('a² + b²') + ' ≤ a sin θ + b cos θ ≤ ' + sqrt('a² + b²'))}</b> เสมอ (เช่น {m('3 sin θ + 4 cos θ')} สูงสุดที่ {m('5')}, ต่ำสุดที่ {m('−5')})</p>
</div>

<div class="example-box" style="margin-bottom:0;">
  <div class="ex-label">ตัวอย่าง · ประยุกต์สูตรมุมประกอบและมุมสองเท่า</div>
  <p class="ex-q">(1) หาค่า {m('sin 75°')} &nbsp;&nbsp; (2) ถ้า {m('sin A = ' + frac('3', '5'))} จงหา {m('cos 2A')}</p>
  <div class="ex-sol">
    <b>(1)</b> แตก {m('75° = 45° + 30°')}: {m('sin 75° = sin 45° cos 30° + cos 45° sin 30° = ' + frac(sqrt('2'), '2') + '·' + frac(sqrt('3'), '2') + ' + ' + frac(sqrt('2'), '2') + '·' + frac('1', '2') + ' = ' + frac(sqrt('6') + ' + ' + sqrt('2'), '4'))}<br>
    <b>(2)</b> เลือกสูตรที่มีแต่ {m('sin A')}: {m('cos 2A = 1 − 2 sin²A = 1 − 2(' + frac('3', '5') + ')² = 1 − ' + frac('18', '25') + ' = ')} <span class="ans-highlight">{m(frac('7', '25'))}</span> (ไม่ต้องรู้จตุภาคของ {m('A')} เลย)
  </div>
</div>
"""

P2_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
  <h2 class="ch-title">อินเวอร์สตรีโกณมิติ (arcsin, arccos, arctan) และสมการตรีโกณ</h2>
  <p class="ch-lead">ฟังก์ชันปกติ "ป้อนมุม → ได้ตัวเลข" แต่อินเวอร์สตรีโกณทำย้อนกลับคือ <b>"ป้อนตัวเลข → คืนค่ามุมหลัก (Principal Value)"</b>!</p>
</div>

<h3 class="sub-h3">1. ตารางโดเมน (ค่าที่ป้อนได้) และเรนจ์ (มุมคำตอบที่อนุญาต)</h3>
<table class="clean-table">
  <thead>
    <tr>
      <th>ฟังก์ชันอินเวอร์ส</th>
      <th>โดเมน (ค่า {m('x')})</th>
      <th>เรนจ์ (มุมคำตอบ {m('y')})</th>
      <th>จตุภาคที่ตอบได้</th>
      <th>สมบัติเมื่อป้อนค่าติดลบ</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>{m('y = arcsin x')}</b></td>
      <td>{m('[−1, 1]')}</td>
      <td><b>{m('[−' + frac('π', '2') + ', ' + frac('π', '2') + ']')}</b></td>
      <td>Q1 (+) และ Q4 (−)</td>
      <td>{m('arcsin(−x) = −arcsin x')}</td>
    </tr>
    <tr>
      <td><b>{m('y = arccos x')}</b></td>
      <td>{m('[−1, 1]')}</td>
      <td><b>{m('[0, π]')}</b></td>
      <td>Q1 (+) และ <b>Q2 (−)</b></td>
      <td><b style="color:#BE3B78;">{m('arccos(−x) = π − arccos x')}</b></td>
    </tr>
    <tr>
      <td><b>{m('y = arctan x')}</b></td>
      <td>{m('(−∞, ∞)')}</td>
      <td><b>{m('(−' + frac('π', '2') + ', ' + frac('π', '2') + ')')}</b></td>
      <td>Q1 (+) และ Q4 (−)</td>
      <td>{m('arctan(−x) = −arctan x')}</td>
    </tr>
  </tbody>
</table>

<div class="warn-strip">
  <b>ระวังโดนหลอก (จุดตายยอดฮิต):</b> หลายคนเผลอตอบ {m('arccos(−' + frac('1', '2') + ') = −' + frac('π', '3'))} ซึ่ง <b>ผิดทันที</b> เพราะเรนจ์ของ {m('arccos')} อยู่แค่ครึ่งวงบน {m('[0, π]')} เท่านั้น คำตอบที่ถูกคือ {m('π − ' + frac('π', '3') + ' = ' + frac('2π', '3'))} (อยู่ Q2)!
</div>

<h3 class="sub-h3">2. วิธีทำโจทย์อินเวอร์สตรีโกณ &amp; การแก้สมการตรีโกณมิติ</h3>
<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">ทริคอินเวอร์สตรีโกณ</span>
    <div class="mr-title">ตั้งชื่อมุมว่า {m('θ')} แล้ววาดสามเหลี่ยม</div>
    <p>เห็น {m('arcsin, arccos, arctan')} ซ้อนในฟังก์ชันอื่น ให้สมมติเป็นมุม {m('θ')} เช่น {m('θ = arccos ' + frac('3', '5'))} ⇒ {m('cos θ = ' + frac('3', '5'))} วาดสามเหลี่ยมมุมฉาก {m('3–4–5')} แล้วอ่านค่าฟังก์ชันที่ต้องการได้เลย (อย่าลืมเช็กจตุภาคของ {m('θ')}!)</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">3 ขั้นตอนแก้สมการตรีโกณ</span>
    <div class="mr-title">ยุบให้เหลือตัวแปรเดียว + เช็กทุกจตุภาค</div>
    <p><b>1)</b> แปลงให้เหลือฟังก์ชันเดียวและมุมเท่ากัน<br>
       <b>2)</b> ย้ายข้าง<b>แยกตัวประกอบ</b> (ห้ามหารตัวแปรทิ้งเด็ดขาด)<br>
       <b>3)</b> เช็กขอบเขต {m('[−1, 1]')} และเก็บคำตอบให้ครบทุกจตุภาคในช่วงที่โจทย์กำหนด (เช่น {m('[0, 2π)')})</p>
  </div>
</div>

<div class="example-box" style="margin-bottom:0;">
  <div class="ex-label">ตัวอย่าง · ประยุกต์อินเวอร์สตรีโกณด้วยวิธีตั้งชื่อมุม</div>
  <p class="ex-q">จงหาค่าของ {m('sin(2 arccos ' + frac('3', '5') + ')')}</p>
  <div class="ex-sol">
    <b>ขั้นที่ 1:</b> ให้ {m('θ = arccos ' + frac('3', '5'))} เนื่องจาก {m(frac('3', '5') + ' > 0')} จะได้ {m('θ ∈ (0, ' + frac('π', '2') + ')')} (จตุภาค 1) และ {m('cos θ = ' + frac('3', '5'))}<br>
    <b>ขั้นที่ 2:</b> วาดสามเหลี่ยมมุมฉาก {m('3–4–5')} ได้ {m('sin θ = ' + frac('4', '5'))}<br>
    <b>ขั้นที่ 3:</b> เข้าสูตรมุมสองเท่า: {m('sin 2θ = 2 sin θ cos θ = 2(' + frac('4', '5') + ')(' + frac('3', '5') + ') = ')} <span class="ans-highlight">{m(frac('24', '25'))}</span>
  </div>
</div>
"""

P2_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 2/2</div>
  <h2 class="ch-title">กฎของไซน์ (Law of Sines) และกฎของโคไซน์ (Law of Cosines)</h2>
  <p class="ch-lead">สามเหลี่ยมไม่ต้องเป็น "มุมฉาก" ก็คำนวณด้าน–มุม–พื้นที่ได้ทุกแบบ ด้วยอาวุธคู่หู 2 สูตรนี้</p>
</div>

<h3 class="sub-h3">1. โครงสร้างสามเหลี่ยม {m('ABC')} และคู่ตรงข้าม</h3>
<div class="example-box" style="padding: 7px 10px;">
  <div class="ex-split">
    <div class="ex-split-svg">{SVG_TRIANGLE_LAWS}</div>
    <div class="ex-split-text">
      <div style="font-weight:700; color:#254B73; margin-bottom:4px;">เลือกใช้กฎไหนดี? (เช็กใน 3 วิ)</div>
      <p style="margin:0 0 6px 0; font-size:11.9px;">
        <b style="color:#BE3B78;">● กฎของไซน์:</b> ใช้เมื่อรู้ <b>"คู่ตรงข้ามอย่างน้อย 1 คู่"</b> (รู้มุม {m('A')} กับด้าน {m('a')}) หรือโจทย์ถามหารัศมีวงกลมล้อมรอบ {m('R')}
      </p>
      <p style="margin:0 0 6px 0; font-size:11.9px;">
        <b style="color:#256BA8;">● กฎของโคไซน์:</b> ใช้เมื่อรู้ <b>"2 ด้าน + มุมคั่นกลาง"</b> (หาด้านที่ 3) หรือรู้ <b>"ครบทั้ง 3 ด้าน"</b> (หามุมใดก็ได้)
      </p>
      <p style="margin:0; font-size:11.8px;">
        <b style="color:#6D28D9;">● พื้นที่สามเหลี่ยม:</b> {m('พื้นที่ = ' + frac('1', '2') + '·ฐาน·สูง = ' + frac('1', '2') + 'c(b sin A)')}
      </p>
    </div>
  </div>
</div>

<h3 class="sub-h3">2. สรุป 3 สูตรหลักสำหรับรูปสามเหลี่ยมใดๆ</h3>
<div class="cheat-grid">
  <div class="cheat-card">
    <div class="cc-formula" style="min-width:212px;">{m(frac('a', 'sin A') + ' = ' + frac('b', 'sin B') + ' = ' + frac('c', 'sin C') + ' = 2R')}</div>
    <div class="cc-explain"><b>กฎของไซน์ (Law of Sines):</b> อัตราส่วน "ด้าน ÷ ไซน์มุมตรงข้าม" เท่ากันทุกคู่ และเท่ากับเส้นผ่านศูนย์กลาง {m('2R')} ของวงกลมล้อมรอบ</div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula" style="min-width:212px;">{m('c² = a² + b² − 2ab cos C')}</div>
    <div class="cc-explain"><b>กฎของโคไซน์ (Law of Cosines):</b> พี่พีทาโกรัสเวอร์ชันอัปเกรด ย้ายข้างหามุมได้ {m('cos C = ' + frac('a² + b² − c²', '2ab'))}</div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula" style="min-width:212px;">{m('พท. △ABC = ' + frac('1', '2') + ' ab sin C')}</div>
    <div class="cc-explain"><b>สูตรพื้นที่สามเหลี่ยม:</b> ครึ่งหนึ่งของผลคูณ 2 ด้าน คูณด้วยไซน์ของ<b>มุมที่คั่นระหว่าง 2 ด้านนั้น</b> (ใช้คู่ไหนก็ได้)</div>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก</b> ถ้ามุมคั่นกลางเป็น<b>มุมป้าน</b> ({m('90° < C < 180°')}) ค่า {m('cos C')} จะ<b>ติดลบ</b> ทำให้พจน์ {m('−2ab cos C')} กลายเป็น <b>บวก</b> (ด้านตรงข้ามมุมป้านต้องยาวขึ้นเสมอ)
</div>

<div class="example-box" style="margin-bottom:0;">
  <div class="ex-label">ตัวอย่าง · หาด้านที่เหลือและพื้นที่จาก 2 ด้าน + มุมคั่นกลาง</div>
  <p class="ex-q">รูปสามเหลี่ยม {m('ABC')} มีด้าน {m('a = 6')}, ด้าน {m('b = 10')} และมุม {m('C = 60°')} จงหาความยาวด้าน {m('c')} และพื้นที่ของ {m('△ABC')}</p>
  <div class="ex-sol">
    <b>1) กฎของโคไซน์:</b> {m('c² = 6² + 10² − 2(6)(10) cos 60° = 36 + 100 − 120(' + frac('1', '2') + ') = 136 − 60 = 76 ⇒ c = ' + sqrt('76') + ' = 2' + sqrt('19'))}<br>
    <b>2) พื้นที่สามเหลี่ยม:</b> {m('พื้นที่ = ' + frac('1', '2') + '(6)(10) sin 60° = 30 · ' + frac(sqrt('3'), '2') + ' = ')} <span class="ans-highlight">{m('15' + sqrt('3') + ' ตารางหน่วย')}</span>
  </div>
</div>
"""


# ==============================================================================
# 4. 20 NEWLY ADAPTED, PYTHON-VERIFIED EXERCISES (10 PART 1 + 10 PART 2)
# ==============================================================================
PART1_QUESTIONS = [
    {
        "num": 1,
        "tag": "วงกลมหนึ่งหน่วย · ยุบมุมเรเดียน",
        "body": (
            f"จงหาค่าของ {m('sin ' + frac('5π', '6') + ' + cos ' + frac('4π', '3') + ' − tan ' + frac('7π', '4') + ' + sec ' + frac('2π', '3'))}"
        ),
        "short_ans": m("−1"),
        "sol_html": (
            f"<p><b>ยุบมุมทีละพจน์โดยเช็กจตุภาค (All–Sin–Tan–Cos):</b><br>"
            f"• sin(5π/6) = sin(π − π/6) = +1/2 (Q2) &nbsp;|&nbsp; cos(4π/3) = cos(π + π/3) = −1/2 (Q3)<br>"
            f"• tan(7π/4) = tan(2π − π/4) = −1 (Q4) &nbsp;|&nbsp; sec(2π/3) = 1/cos(2π/3) = 1/(−1/2) = −2 (Q2)<br>"
            f"<b>รวมค่า:</b> 1/2 + (−1/2) − (−1) + (−2) = 0 + 1 − 2 = <b>−1</b></p>"
        ),
    },
    {
        "num": 2,
        "tag": "เอกลักษณ์พีทาโกรัส & การเลือกจตุภาค",
        "body": (
            f"กำหนดให้ {m('cos θ = −' + frac('5', '13'))} โดยที่ {m('π < θ < ' + frac('3π', '2'))} "
            f"จงหาค่าของ {m('tan θ + csc θ')}"
        ),
        "short_ans": m(frac("79", "60")),
        "sol_html": (
            f"<p><b>1) เช็กจตุภาค:</b> π &lt; θ &lt; 3π/2 คือ <b>จตุภาคที่ 3</b> (tan เป็นบวก แต่ sin, cos เป็นลบ)<br>"
            f"<b>2) หาค่า sin θ:</b> จากสามเหลี่ยม 5–12–13 ได้ sin θ = −12/13 ⇒ tan θ = (−12/13)/(−5/13) = 12/5 และ csc θ = −13/12<br>"
            f"<b>3) รวมค่า:</b> tan θ + csc θ = {frac('12', '5')} − {frac('13', '12')} = {frac('144 − 65', '60')} = <b>{frac('79', '60')}</b></p>"
        ),
    },
    {
        "num": 3,
        "tag": "จัดรูปเอกลักษณ์ · กำลังสอง & กำลังสาม",
        "body": (
            f"กำหนดให้ {m('sin θ + cos θ = ' + frac('7', '5'))} จงหาค่าของ {m('sin³θ + cos³θ')}"
        ),
        "short_ans": m(frac("91", "125")),
        "sol_html": (
            f"<p><b>1) ยกกำลังสองทั้งสองข้าง:</b> (sin θ + cos θ)² = 49/25 ⇒ 1 + 2 sin θ cos θ = 49/25 ⇒ sin θ cos θ = 12/25<br>"
            f"<b>2) แยกตัวประกอบผลบวกกำลังสาม:</b> sin³θ + cos³θ = (sin θ + cos θ)(1 − sin θ cos θ)<br>"
            f"แทนค่า: {frac('7', '5')} × (1 − {frac('12', '25')}) = {frac('7', '5')} × {frac('13', '25')} = <b>{frac('91', '125')}</b></p>"
        ),
    },
    {
        "num": 4,
        "tag": "สูตรผลบวกมุม sin(A + B)",
        "body": (
            f"กำหนดให้ {m('sin A = ' + frac('3', '5'))} เมื่อ {m(frac('π', '2') + ' < A < π')} "
            f"และ {m('cos B = ' + frac('5', '13'))} เมื่อ {m(frac('3π', '2') + ' < B < 2π')} "
            f"จงหาค่าของ {m('sin(A + B)')}"
        ),
        "short_ans": m(frac("63", "65")),
        "sol_html": (
            f"<p><b>1) หาค่าที่ขาดพร้อมเช็กจตุภาค:</b> A ∈ Q2 ⇒ cos A = −4/5 &nbsp;|&nbsp; B ∈ Q4 ⇒ sin B = −12/13<br>"
            f"<b>2) เข้าสูตรซาย–คอส คอส–ซาย:</b> sin(A + B) = sin A cos B + cos A sin B<br>"
            f"= (3/5)(5/13) + (−4/5)(−12/13) = {frac('15 + 48', '65')} = <b>{frac('63', '65')}</b></p>"
        ),
    },
    {
        "num": 5,
        "tag": "สูตร tan(A + B) · ทริคแนว A-Level",
        "body": (
            f"จงหาค่าของ {m('(1 + tan 13°)(1 + tan 32°) + (1 + tan 20°)(1 + tan 25°)')}"
        ),
        "short_ans": m("4"),
        "sol_html": (
            f"<p><b>ทริคทองคำ:</b> เมื่อ A + B = 45° จะได้ tan(A + B) = 1 ⇒ tan A + tan B = 1 − tan A tan B<br>"
            f"ย้ายข้างแล้วบวก 1 ทั้งสองฝั่งได้ <b>(1 + tan A)(1 + tan B) = 2</b> เสมอ<br>"
            f"สังเกตคู่ในโจทย์: 13° + 32° = 45° และ 20° + 25° = 45° พอดีทั้งสองวงเล็บ ⇒ คำตอบ = 2 + 2 = <b>4</b></p>"
        ),
    },
    {
        "num": 6,
        "tag": "สูตรมุมสองเท่า (sin 2θ, cos 2θ)",
        "body": (
            f"กำหนดให้ {m('tan θ = ' + frac('3', '4'))} โดยที่ {m('π < θ < ' + frac('3π', '2'))} "
            f"จงหาค่าของ {m('sin 2θ + cos 2θ')}"
        ),
        "short_ans": m(frac("31", "25")),
        "sol_html": (
            f"<p><b>1) เช็กจตุภาค Q3:</b> จาก tan θ = 3/4 ได้ sin θ = −3/5 และ cos θ = −4/5<br>"
            f"<b>2) เข้าสูตรมุมสองเท่า:</b> sin 2θ = 2(−3/5)(−4/5) = 24/25 &nbsp;|&nbsp; cos 2θ = (−4/5)² − (−3/5)² = 7/25<br>"
            f"<i>(วิธีลัด: ใช้สูตร sin 2θ = 2t/(1+t²) = 24/25 และ cos 2θ = (1−t²)/(1+t²) = 7/25)</i> ⇒ รวมได้ <b>{frac('31', '25')}</b></p>"
        ),
    },
    {
        "num": 7,
        "tag": "สูตรมุมครึ่งเท่า (ระวังกับดักจตุภาค)",
        "body": (
            f"กำหนดให้ {m('cos θ = −' + frac('7', '25'))} โดยที่ {m('180° < θ < 270°')} "
            f"จงหาค่าของ {m('tan ' + frac('θ', '2'))}"
        ),
        "short_ans": m("−" + frac("4", "3")),
        "sol_html": (
            f"<p><b>1) เช็กจตุภาคของ θ/2:</b> 180° &lt; θ &lt; 270° ⇒ 90° &lt; θ/2 &lt; 135° อยู่ <b>Q2</b> (sin บวก, cos ลบ, tan ลบ)<br>"
            f"<b>2) สูตรมุมครึ่งเท่า:</b> sin(θ/2) = +√((1 − (−7/25))/2) = √(16/25) = 4/5 &nbsp;|&nbsp; cos(θ/2) = −√((1 − 7/25)/2) = −3/5<br>"
            f"ดังนั้น tan(θ/2) = (4/5)/(−3/5) = <b>−{frac('4', '3')}</b></p>"
        ),
    },
    {
        "num": 8,
        "tag": "แปลงผลบวกเป็นผลคูณ (Sum-to-Product)",
        "body": (
            f"จงหาค่าของ {m(frac('sin 80° + sin 40°', 'cos 80° + cos 40°'))}"
        ),
        "short_ans": m(sqrt("3")),
        "sol_html": (
            f"<p><b>แปลงเศษและส่วนด้วยสูตรผลบวกเป็นผลคูณ:</b><br>"
            f"• เศษ: sin 80° + sin 40° = 2 sin 60° cos 20° &nbsp;|&nbsp; ส่วน: cos 80° + cos 40° = 2 cos 60° cos 20°<br>"
            f"ตัด 2 cos 20° ทิ้งทั้งเศษและส่วน ⇒ เหลือ {frac('sin 60°', 'cos 60°')} = tan 60° = <b>√3</b></p>"
        ),
    },
    {
        "num": 9,
        "tag": "แปลงผลคูณเป็นผลบวก (แนว PAT 1)",
        "body": (
            f"จงหาค่าของ {m('16 sin 20° sin 40° sin 60° sin 80°')}"
        ),
        "short_ans": m("3"),
        "sol_html": (
            f"<p><b>1) แทน sin 60° = √3/2:</b> โจทย์กลายเป็น 8√3 (sin 20° sin 40°) sin 80°<br>"
            f"<b>2) แปลง 2 sin 20° sin 40° = cos 20° − cos 60° = cos 20° − 1/2:</b> ได้ 2√3 (2 sin 80° cos 20° − sin 80°)<br>"
            f"<b>3) แปลง 2 sin 80° cos 20° = sin 100° + sin 60°</b> และ sin 100° = sin 80° ตัดกันหาย เหลือ 2√3 · (√3/2) = <b>3</b></p>"
        ),
    },
    {
        "num": 10,
        "tag": "ค่าสูงสุดของฟังก์ชันตรีโกณ (แนว A-Level)",
        "body": (
            f"จงหา<b>ค่าสูงสุด</b>ของฟังก์ชัน {m('f(θ) = 6 sin θ cos θ + 8 cos²θ − 2')} สำหรับทุกจำนวนจริง {m('θ')}"
        ),
        "short_ans": m("7"),
        "sol_html": (
            f"<p><b>1) ยุบเป็นมุมสองเท่า 2θ:</b> 6 sin θ cos θ = 3 sin 2θ และ 8 cos²θ = 4(2 cos²θ) = 4(cos 2θ + 1) = 4 cos 2θ + 4<br>"
            f"จะได้ f(θ) = 3 sin 2θ + 4 cos 2θ + 2<br>"
            f"<b>2) ค่าสูงสุดของ a sin x + b cos x คือ √(a² + b²):</b> สูงสุดของ 3 sin 2θ + 4 cos 2θ คือ √(3² + 4²) = 5 ⇒ ค่าสูงสุด f(θ) = 5 + 2 = <b>7</b></p>"
        ),
    },
]

PART2_QUESTIONS = [
    {
        "num": 1,
        "tag": "ค่าหลักของอินเวอร์สตรีโกณ (ระวังมุมติดลบ)",
        "body": (
            f"จงหาค่าของ {m('arcsin(−' + frac('1', '2') + ') + arccos(−' + frac(sqrt('3'), '2') + ') + arctan(−1)')} (ตอบในรูปติดค่า {m('π')})"
        ),
        "short_ans": m(frac("5π", "12")),
        "sol_html": (
            f"<p><b>เช็กเรนจ์ของแต่ละตัวให้:</b> arcsin(−1/2) = −π/6 (Q4) &nbsp;|&nbsp; arctan(−1) = −π/4 (Q4)<br>"
            f"<b>ระวัง</b> arccos(−√3/2) = π − π/6 = 5π/6 (เรนจ์ [0, π] อยู่ Q2!)<br>"
            f"<b>รวมค่า:</b> −π/6 + 5π/6 − π/4 = 2π/3 − π/4 = {frac('8π − 3π', '12')} = <b>{frac('5π', '12')}</b></p>"
        ),
    },
    {
        "num": 2,
        "tag": "อินเวอร์สตรีโกณซ้อน · วิธีวาดสามเหลี่ยม",
        "body": (
            f"จงหาค่าของ {m('cos(arcsin ' + frac('8', '17') + ' − arctan ' + frac('3', '4') + ')')}"
        ),
        "short_ans": m(frac("84", "85")),
        "sol_html": (
            f"<p><b>1) ตั้งชื่อมุม (อยู่ Q1 ทั้งคู่):</b> A = arcsin(8/17) ⇒ sin A = 8/17, cos A = 15/17 (สามเหลี่ยม 8–15–17)<br>"
            f"B = arctan(3/4) ⇒ sin B = 3/5, cos B = 4/5 (สามเหลี่ยม 3–4–5)<br>"
            f"<b>2) สูตร cos(A − B):</b> cos A cos B + sin A sin B = (15/17)(4/5) + (8/17)(3/5) = {frac('60 + 24', '85')} = <b>{frac('84', '85')}</b></p>"
        ),
    },
    {
        "num": 3,
        "tag": "อินเวอร์สตรีโกณ + มุมสองเท่า (กับดัก Q2!)",
        "body": (
            f"จงหาค่าของ {m('tan(2 arccos(−' + frac('4', '5') + '))')}"
        ),
        "short_ans": m("−" + frac("24", "7")),
        "sol_html": (
            f"<p><b>1) เช็กจตุภาค:</b> ให้ θ = arccos(−4/5) ⇒ cos θ = −4/5 และเรนจ์ arccos คือ [0, π] ⇒ <b>θ อยู่ Q2!</b><br>"
            f"จะได้ sin θ = +3/5 และ tan θ = −3/4 (ห้ามลืมเครื่องหมายลบ)<br>"
            f"<b>2) เข้าสูตร tan 2θ:</b> {frac('2 tan θ', '1 − tan²θ')} = {frac('2(−3/4)', '1 − 9/16')} = {frac('−3/2', '7/16')} = <b>−{frac('24', '7')}</b></p>"
        ),
    },
    {
        "num": 4,
        "tag": "สมการอินเวอร์สตรีโกณ (แนว A-Level)",
        "body": (
            f"จงหาค่าของจำนวนจริง {m('x')} ที่สอดคล้องกับสมการ {m('arctan(2x) + arctan(3x) = ' + frac('π', '4'))}"
        ),
        "short_ans": m(frac("1", "6")),
        "sol_html": (
            f"<p><b>1) เทก tan ทั้งสองข้าง:</b> {frac('2x + 3x', '1 − 6x²')} = tan(π/4) = 1 ⇒ 6x² + 5x − 1 = 0 ⇒ (6x − 1)(x + 1) = 0 ⇒ x = 1/6, −1<br>"
            f"<b>2) ตรวจคำตอบ (สำคัญมาก):</b> ถ้า x = −1 ได้ arctan(−2) + arctan(−3) &lt; 0 ≠ π/4 ⇒ <b>ตัดทิ้ง</b><br>"
            f"ส่วน x = 1/6 ได้ arctan(1/3) + arctan(1/2) = π/4 จริง ⇒ ตอบ <b>{frac('1', '6')}</b></p>"
        ),
    },
    {
        "num": 5,
        "tag": "สมการตรีโกณมิติ · แปลงเป็นกำลังสอง",
        "body": (
            f"จงหา<b>ผลบวกของคำตอบทั้งหมด</b>ของสมการ {m('2 cos²x − sin x − 1 = 0')} เมื่อ {m('x ∈ [0, 2π)')}"
        ),
        "short_ans": m(frac("5π", "2")),
        "sol_html": (
            f"<p><b>1) แปลง cos²x = 1 − sin²x:</b> 2(1 − sin²x) − sin x − 1 = 0 ⇒ 2 sin²x + sin x − 1 = 0 ⇒ (2 sin x − 1)(sin x + 1) = 0<br>"
            f"<b>2) เก็บคำตอบในช่วง [0, 2π):</b> sin x = 1/2 ⇒ x = π/6, 5π/6 &nbsp;|&nbsp; sin x = −1 ⇒ x = 3π/2<br>"
            f"<b>3) ผลบวกคำตอบ:</b> π/6 + 5π/6 + 3π/2 = π + 3π/2 = <b>{frac('5π', '2')}</b></p>"
        ),
    },
    {
        "num": 6,
        "tag": "สมการตรีโกณมิติ · มุมสองเท่า (ห้ามหารตัวแปรทิ้ง)",
        "body": (
            f"จงหา<b>ผลบวกของคำตอบทั้งหมด</b>ของสมการ {m('sin 2x = cos x')} เมื่อ {m('x ∈ [0, 2π)')}"
        ),
        "short_ans": m("3π"),
        "sol_html": (
            f"<p><b>1) แยกตัวประกอบ (ห้ามหาร cos x ทิ้ง):</b> 2 sin x cos x − cos x = 0 ⇒ cos x (2 sin x − 1) = 0<br>"
            f"<b>2) คำตอบในช่วง [0, 2π):</b> cos x = 0 ⇒ x = π/2, 3π/2 &nbsp;|&nbsp; sin x = 1/2 ⇒ x = π/6, 5π/6 (รวม 4 คำตอบ)<br>"
            f"<b>3) ผลบวกคำตอบ:</b> (π/2 + 3π/2) + (π/6 + 5π/6) = 2π + π = <b>3π</b></p>"
        ),
    },
    {
        "num": 7,
        "tag": "กฎของไซน์ & รัศมีวงกลมล้อมรอบ",
        "body": (
            f"รูปสามเหลี่ยม {m('ABC')} มีมุม {m('A = 45°')}, มุม {m('B = 60°')} และด้าน {m('a = 6' + sqrt('2'))} เซนติเมตร "
            f"จงหาความยาวด้าน {m('b')} และรัศมี {m('R')} ของวงกลมที่ล้อมรอบรูปสามเหลี่ยม {m('ABC')}"
        ),
        "short_ans": m("b = 6" + sqrt("3") + " ซม., R = 6 ซม."),
        "sol_html": (
            f"<p><b>1) หารัศมี R จากกฎของไซน์:</b> {frac('a', 'sin A')} = 2R ⇒ {frac('6√2', '√2/2')} = 2R ⇒ 12 = 2R ⇒ <b>R = 6 ซม.</b><br>"
            f"<b>2) หาด้าน b:</b> b = 2R · sin B = 12 × (√3/2) = <b>6√3 ซม.</b></p>"
        ),
    },
    {
        "num": 8,
        "tag": "กฎของโคไซน์ & พื้นที่สามเหลี่ยม",
        "body": (
            f"กำหนดรูปสามเหลี่ยม {m('ABC')} มีความยาวด้าน {m('a = 5')}, {m('b = 7')} และ {m('c = 8')} หน่วย "
            f"จงหาขนาดของมุม {m('B')} และพื้นที่ของรูปสามเหลี่ยม {m('ABC')}"
        ),
        "short_ans": m("B = 60°, พื้นที่ 10" + sqrt("3")),
        "sol_html": (
            f"<p><b>1) รู้ครบ 3 ด้าน ⇒ กฎของโคไซน์:</b> cos B = {frac('5² + 8² − 7²', '2(5)(8)')} = {frac('40', '80')} = {frac('1', '2')} ⇒ <b>B = 60°</b><br>"
            f"<b>2) สูตรพื้นที่สามเหลี่ยม:</b> พื้นที่ = {frac('1', '2')}(5)(8) sin 60° = 20 × (√3/2) = <b>10√3 ตารางหน่วย</b></p>"
        ),
    },
    {
        "num": 9,
        "tag": "โจทย์ประยุกต์กฎของโคไซน์ (มุมป้าน)",
        "body": (
            f"เรือสองลำแล่นออกจากท่าเรือ {m('O')} พร้อมกัน ลำแรกแล่นไปทางทิศเหนือด้วยอัตราเร็ว {m('12')} กม./ชม. "
            f"ส่วนลำที่สองแล่นไปในทิศทำมุม {m('120°')} จากทิศเหนือด้วยอัตราเร็ว {m('20')} กม./ชม. "
            f"เมื่อเวลาผ่านไป {m('30')} นาที เรือทั้งสองลำจะอยู่ห่างกันกี่กิโลเมตร?"
        ),
        "short_ans": "14 กิโลเมตร",
        "sol_html": (
            f"<p><b>1) ระยะทางใน 30 นาที (0.5 ชม.):</b> ลำแรก d₁ = 12 × 0.5 = 6 กม. &nbsp;|&nbsp; ลำที่สอง d₂ = 20 × 0.5 = 10 กม. (มุมคั่น 120°)<br>"
            f"<b>2) กฎของโคไซน์ (cos 120° = −1/2):</b> d² = 6² + 10² − 2(6)(10)(−1/2) = 36 + 100 + 60 = 196 ⇒ d = <b>14 กิโลเมตร</b></p>"
        ),
    },
    {
        "num": 10,
        "tag": "โจทย์ประยุกต์มุมเงย + กฎของไซน์ (แนว A-Level)",
        "body": (
            f"ณัชชายืนอยู่ที่จุด {m('A')} บนพื้นราบ มองยอดหอคอย {m('T')} เป็นมุมเงย {m('30°')} "
            f"จากนั้นเดินตรงเข้าหาฐานหอคอย {m('B')} เป็นระยะทาง {m('40')} เมตร มาถึงจุด {m('C')} "
            f"พบว่ามองยอดหอคอย {m('T')} เป็นมุมเงย {m('60°')} (ไม่คิดความสูงของณัชชา) จงหาความสูงของหอคอยนี้"
        ),
        "short_ans": m("20" + sqrt("3") + " เมตร"),
        "sol_html": (
            f"<p><b>1) พิจารณา △ATC:</b> มุมภายนอก ∠TCB = 60° และ ∠TAC = 30° ⇒ ∠ATC = 60° − 30° = 30° (สามเหลี่ยมหน้าจั่ว) ⇒ TC = AC = 40 ม.<br>"
            f"<b>2) ใน △TBC มุมฉาก:</b> ความสูง h = TC · sin 60° = 40 × (√3/2) = <b>20√3 เมตร</b><br>"
            f"<i>(ทริคลัด: h(cot 30° − cot 60°) = 40 ⇒ h(√3 − 1/√3) = 40 ⇒ h = 20√3 เมตร)</i></p>"
        ),
    },
]


# ==============================================================================
# 5. BUILD HANDOUT SPEC & RENDER PDF
# ==============================================================================
SPEC = {
    "chapter_no": "07",
    "kicker": "คณิตศาสตร์ ม.ปลาย · บทที่ 7",
    "title_main": "ฟังก์ชันตรีโกณมิติ",
    "title_accent": "(Trigonometric Functions)",
    "subtitle": (
        "สรุปครบตั้งแต่ <b>วงกลมหนึ่งหน่วย เอกลักษณ์ สูตรมุมประกอบ–มุมสองเท่า–แปลงผลคูณผลบวก</b> "
        "ไปจนถึง <b>อินเวอร์สตรีโกณ สมการตรีโกณ และกฎของไซน์–โคไซน์</b> "
        "พร้อมแบบฝึกหัด 20 ข้อพร้อมเฉลยละเอียดทุกขั้น"
    ),
    "parts": [
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "วงกลมหนึ่งหน่วย เอกลักษณ์ และสูตรมุมประกอบ–มุมสองเท่า",
            "toc_desc": "วงกลม 1 หน่วย All–Sin–Tan–Cos, ตารางมุมพิเศษ, สูตรผลบวก–สองเท่า–แปลงผลคูณผลบวก",
            "theory_pages": [
                {
                    "title": "วงกลมหนึ่งหน่วย & เอกลักษณ์ตรีโกณพื้นฐาน",
                    "toc_title": "วงกลมหนึ่งหน่วย 4 จตุภาค ตารางมุมพิเศษ และเอกลักษณ์พื้นฐาน",
                    "toc_desc": "ภาพ SVG วงกลม 1 หน่วย All-Sin-Tan-Cos + ตาราง 0°–90° + สมบัติมุมติดลบ",
                    "html": P1_THEORY_1,
                },
                {
                    "title": "สูตรมุมประกอบ มุมสองเท่า–ครึ่งเท่า และแปลงผลคูณ–ผลบวก",
                    "toc_title": "สูตรมุมประกอบ มุมสองเท่า–ครึ่งเท่า และแปลงผลคูณ–ผลบวก",
                    "toc_desc": "ทริคจำ sin/cos/tan(A±B), มุมสองเท่า–ครึ่งเท่า และค่าสูงสุดของ a sinθ + b cosθ",
                    "html": P1_THEORY_2,
                },
            ],
            "questions": PART1_QUESTIONS,
            "ex_per_page": 3,
        },
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "อินเวอร์สตรีโกณ สมการตรีโกณ และกฎของไซน์–โคไซน์",
            "toc_desc": "arcsin/arccos/arctan, การแก้สมการตรีโกณ, กฎของไซน์–โคไซน์ และโจทย์ประยุกต์",
            "theory_pages": [
                {
                    "title": "อินเวอร์สตรีโกณมิติ & การแก้สมการตรีโกณมิติ",
                    "toc_title": "อินเวอร์สตรีโกณมิติ (arcsin, arccos, arctan) & สมการตรีโกณ",
                    "toc_desc": "ตารางโดเมน–เรนจ์ กับดัก arccos ค่าติดลบ และ 3 ขั้นตอนแก้สมการตรีโกณ",
                    "html": P2_THEORY_1,
                },
                {
                    "title": "กฎของไซน์ กฎของโคไซน์ และพื้นที่สามเหลี่ยม",
                    "toc_title": "กฎของไซน์ กฎของโคไซน์ และพื้นที่สามเหลี่ยม",
                    "toc_desc": "ภาพ SVG สามเหลี่ยม ABC สีชมพู–ฟ้า + วิธีเลือกใช้สูตรใน 3 วินาที + ตัวอย่าง",
                    "html": P2_THEORY_2,
                },
            ],
            "questions": PART2_QUESTIONS,
            "ex_per_page": 3,
        },
    ],
}


def main():
    verify_all_answers()
    # Guard: ensure forbidden phrase is never present
    raw_check = str(SPEC)
    assert "ฉบับปรับปรุงใหม่" not in raw_check, "Forbidden phrase found!"
    res = build_handout_pdf(SPEC, OUTPUT_PDF)
    print(f"BUILT SUCCESSFULLY: {res}")


if __name__ == "__main__":
    main()
