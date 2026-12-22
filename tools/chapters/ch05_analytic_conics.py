#!/usr/bin/env python3
"""
WannBreeze Math Handout บทที่ 05 : เรขาคณิตวิเคราะห์และภาคตัดกรวย
(Analytic Geometry & Conic Sections)
-------------------------------------------------------------------
- ส่วนที่ 1 : เรขาคณิตวิเคราะห์ (2 หน้าเนื้อหา + SVG + แบบฝึกหัด 10 ข้อ)
- ส่วนที่ 2 : ภาคตัดกรวย (3 หน้าเนื้อหา + ตารางเปรียบเทียบ + SVG + แบบฝึกหัด 10 ข้อ)
- ตรวจคำตอบครบทั้ง 20 ข้อด้วย Python assert ก่อนสร้าง PDF
"""
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, "/Users/pongsakron/Documents/WannBreeze/tools")
from wannbreeze_handout_engine import build_handout_pdf, frac, m, sqrt

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/WannBreeze_บทที่05_เรขาคณิตวิเคราะห์และภาคตัดกรวย.pdf"


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL 20 PROBLEMS)
# ==============================================================================
def verify_all_answers():
    # ------------------ PART 1: ANALYTIC GEOMETRY (10 Qs) ------------------
    # Q1: A(-2,1), B(4,5), C(8,-1) -> right isosceles at B, Area = 26
    A, B, C = (-2, 1), (4, 5), (8, -1)
    ab2 = (B[0] - A[0]) ** 2 + (B[1] - A[1]) ** 2
    bc2 = (C[0] - B[0]) ** 2 + (C[1] - B[1]) ** 2
    ac2 = (C[0] - A[0]) ** 2 + (C[1] - A[1]) ** 2
    assert ab2 == 52 and bc2 == 52 and ac2 == 104
    assert ab2 + bc2 == ac2  # right angle at B
    area_q1 = Fraction(1, 2) * math.isqrt(ab2 * bc2)
    assert area_q1 == 26

    # Q2: P(-1,8), Q(9,-2), PR:RQ = 2:3 -> R(3,4), OR = 5
    P, Q = (-1, 8), (9, -2)
    m_r, n_r = 2, 3
    rx = Fraction(n_r * P[0] + m_r * Q[0], m_r + n_r)
    ry = Fraction(n_r * P[1] + m_r * Q[1], m_r + n_r)
    assert (rx, ry) == (3, 4)
    dist_or = math.isqrt(int(rx) ** 2 + int(ry) ** 2)
    assert dist_or == 5 and dist_or ** 2 == int(rx) ** 2 + int(ry) ** 2

    # Q3: Parallelogram ABCD with A(-2,3), B(4,5), C(6,-1) -> M(2,1), D(0,-3)
    A3, B3, C3 = (-2, 3), (4, 5), (6, -1)
    mx = Fraction(A3[0] + C3[0], 2)
    my = Fraction(A3[1] + C3[1], 2)
    assert (mx, my) == (2, 1)
    dx = 2 * mx - B3[0]
    dy = 2 * my - B3[1]
    assert (dx, dy) == (0, -3)
    assert (B3[0] - A3[0], B3[1] - A3[1]) == (C3[0] - dx, C3[1] - dy)

    # Q4: Collinear A(k,2), B(4,k), C(5,4) -> k in {3, 6}, sum = 9
    ks = []
    for k in range(-20, 21):
        if k == 4:
            continue
        slope_ab = Fraction(k - 2, 4 - k)
        slope_bc = Fraction(4 - k, 5 - 4)
        if slope_ab == slope_bc:
            ks.append(k)
    assert ks == [3, 6] and sum(ks) == 9

    # Q5: Perpendicular bisector of P(-1,2) and Q(5,6) -> 3x + 2y - 14 = 0
    P5, Q5 = (-1, 2), (5, 6)
    M5 = (Fraction(P5[0] + Q5[0], 2), Fraction(P5[1] + Q5[1], 2))
    assert M5 == (2, 4)
    m_pq = Fraction(Q5[1] - P5[1], Q5[0] - P5[0])
    m_perp = -1 / m_pq
    assert m_pq == Fraction(2, 3) and m_perp == Fraction(-3, 2)
    # Check 3x + 2y - 14 = 0
    assert 3 * M5[0] + 2 * M5[1] - 14 == 0
    assert Fraction(-3, 2) == m_perp

    # Q6: Intersection of 2x - y = 4 and x + 3y = 9 -> (3,2), parallel to 4x + 2y - 7 = 0
    # -> 2x + y - 8 = 0, intercepts (4,0) and (0,8)
    x6, y6 = 3, 2
    assert 2 * x6 - y6 == 4 and x6 + 3 * y6 == 9
    c6 = -(2 * x6 + y6)
    assert c6 == -8
    x_int6 = Fraction(-c6, 2)
    y_int6 = Fraction(-c6, 1)
    assert (x_int6, y_int6) == (4, 8)

    # Q7: Distance from P(2,-3) to 3x - 4y + 7 = 0 is 5; base AB = 8 -> Area = 20
    num7 = abs(3 * 2 - 4 * (-3) + 7)
    den7 = math.isqrt(3 ** 2 + (-4) ** 2)
    d7 = Fraction(num7, den7)
    assert d7 == 5
    area7 = Fraction(1, 2) * 8 * d7
    assert area7 == 20

    # Q8: Parallel lines 5x - 12y + 8 = 0 and 10x - 24y - 36 = 0 -> d = 2
    c1_8 = Fraction(8, 1)
    c2_8 = Fraction(-36, 2)  # normalize 10x - 24y - 36 = 0 -> 5x - 12y - 18 = 0
    assert c2_8 == -18
    d8 = Fraction(abs(c1_8 - c2_8), math.isqrt(5 ** 2 + (-12) ** 2))
    assert d8 == 2

    # Q9: Reflection of P(1,5) across x - 2y + 4 = 0 -> P'(3,1)
    px9, py9 = 1, 5
    A9, B9, C9 = 1, -2, 4
    t9 = Fraction(A9 * px9 + B9 * py9 + C9, A9 ** 2 + B9 ** 2)
    hx9, hy9 = px9 - A9 * t9, py9 - B9 * t9
    assert (hx9, hy9) == (2, 3)
    assert A9 * hx9 + B9 * hy9 + C9 == 0
    rx9, ry9 = 2 * hx9 - px9, 2 * hy9 - py9
    assert (rx9, ry9) == (3, 1)
    assert Fraction(ry9 - py9, rx9 - px9) * Fraction(-A9, B9) == -1

    # Q10: Parallel to 3x + 4y - 5 = 0, distance 4 from Q(2,-1) -> C in {18, -22}
    # |3(2) + 4(-1) + C| / 5 = 4 -> |2 + C| = 20 -> C = 18 or -22
    c10_vals = sorted([20 - 2, -20 - 2])
    assert c10_vals == [-22, 18]
    for c_val in c10_vals:
        assert Fraction(abs(3 * 2 + 4 * (-1) + c_val), 5) == 4

    # ------------------ PART 2: CONIC SECTIONS (10 Qs) ------------------
    # Q1: Circle x^2 + y^2 - 6x + 8y - 11 = 0 -> C(3,-4), r=6, Area = 36*pi
    h1, k1 = 3, -4
    r1_sq = 11 + h1 ** 2 + k1 ** 2
    assert r1_sq == 36 and math.isqrt(r1_sq) == 6

    # Q2: Circle center (-2,3), tangent to 3x - 4y - 7 = 0 -> r=5, (x+2)^2 + (y-3)^2 = 25
    r2 = Fraction(abs(3 * (-2) - 4 * 3 - 7), math.isqrt(3 ** 2 + (-4) ** 2))
    assert r2 == 5 and r2 ** 2 == 25

    # Q3: Parabola x^2 - 4x - 8y + 20 = 0 -> (x-2)^2 = 8(y-2), V(2,2), F(2,4), y=0
    # Check: (x-2)^2 - 8(y-2) = x^2 - 4x + 4 - 8y + 16 = x^2 - 4x - 8y + 20
    c3_p = Fraction(8, 4)
    assert c3_p == 2
    assert (2, 2 + c3_p) == (2, 4) and (2 - c3_p) == 0

    # Q4: Parabola focus (-1,3), directrix x=5 -> V(2,3), c=-3, LR=12, (y-3)^2 = -12(x-2)
    vx4 = Fraction(-1 + 5, 2)
    vy4 = 3
    c4_p = -1 - vx4
    assert (vx4, vy4) == (2, 3) and c4_p == -3 and abs(4 * c4_p) == 12

    # Q5: Ellipse 9x^2 + 25y^2 - 36x + 50y - 164 = 0 -> (x-2)^2/25 + (y+1)^2/9 = 1
    rhs5 = 164 + 9 * (2 ** 2) + 25 * (1 ** 2)
    assert rhs5 == 225
    a5_sq, b5_sq = Fraction(rhs5, 9), Fraction(rhs5, 25)
    assert a5_sq == 25 and b5_sq == 9
    a5, b5 = 5, 3
    c5 = math.isqrt(a5 ** 2 - b5 ** 2)
    assert c5 == 4
    foci5 = [(2 - c5, -1), (2 + c5, -1)]
    assert foci5 == [(-2, -1), (6, -1)] and 2 * a5 == 10

    # Q6: Ellipse vertices (1,9), (1,-3), e = 2/3 -> C(1,3), a=6, c=4, b^2=20, PF1+PF2=12
    h6, k6 = 1, Fraction(9 + (-3), 2)
    a6 = Fraction(9 - (-3), 2)
    c6_e = a6 * Fraction(2, 3)
    b6_sq = a6 ** 2 - c6_e ** 2
    assert (h6, k6) == (1, 3) and a6 == 6 and c6_e == 4 and b6_sq == 20 and 2 * a6 == 12

    # Q7: Hyperbola 16x^2 - 9y^2 + 64x + 18y - 89 = 0 -> (x+2)^2/9 - (y-1)^2/16 = 1
    rhs7 = 89 + 16 * (2 ** 2) - 9 * (1 ** 2)
    assert rhs7 == 144
    a7_sq, b7_sq = Fraction(rhs7, 16), Fraction(rhs7, 9)
    assert a7_sq == 9 and b7_sq == 16
    a7, b7 = 3, 4
    c7 = math.isqrt(a7 ** 2 + b7 ** 2)
    assert c7 == 5
    foci7 = [(-2 - c7, 1), (-2 + c7, 1)]
    assert foci7 == [(-7, 1), (3, 1)] and Fraction(b7, a7) == Fraction(4, 3)

    # Q8: Vertical hyperbola C(0,0), vertices (0,±5), asymptotes y = ±(5/12)x
    a8 = 5
    b8 = 12
    c8 = math.isqrt(a8 ** 2 + b8 ** 2)
    assert c8 == 13 and Fraction(a8, b8) == Fraction(5, 12)

    # Q9: Mixed Ellipse (x-3)^2/25 + (y+1)^2/16 = 1 + Parabola
    c9_e = math.isqrt(25 - 16)
    assert c9_e == 3
    v9_p = (3, -1)
    f9_p = (3 + c9_e, -1)
    assert f9_p == (6, -1)
    c9_p = f9_p[0] - v9_p[0]
    assert c9_p == 3 and 4 * c9_p == 12

    # Q10: Mixed Hyperbola x^2/9 - y^2/16 = 1 + Circle at right focus, r = dist to asymptote
    a10, b10 = 3, 4
    c10 = math.isqrt(a10 ** 2 + b10 ** 2)
    assert c10 == 5
    # Asymptote 4x - 3y = 0, focus (5, 0)
    r10 = Fraction(abs(4 * c10 - 3 * 0), math.isqrt(4 ** 2 + (-3) ** 2))
    assert r10 == 4 == b10 and r10 ** 2 == 16

    print("ALL 20 MATH ASSERTIONS PASSED 100%!")


# ==============================================================================
# 2. CRISP INLINE SVG DIAGRAMS (PASTEL PINK & PASTEL SKY-BLUE)
# ==============================================================================
SVG_PERP_AND_DIST = """
<svg viewBox="0 0 360 188" width="320" height="167" xmlns="http://www.w3.org/2000/svg"
     style="display:block; background:#FAFBFD; border:1px solid #DCE7F5; border-radius:9px;">
  <defs>
    <marker id="arrG" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#94A3B8"/>
    </marker>
  </defs>
  <!-- Soft Axes -->
  <line x1="22" y1="158" x2="342" y2="158" stroke="#CBD5E1" stroke-width="1.3" marker-end="url(#arrG)"/>
  <line x1="42" y1="176" x2="42" y2="14" stroke="#CBD5E1" stroke-width="1.3" marker-end="url(#arrG)"/>
  <text x="344" y="162" font-size="11" fill="#64748B" font-style="italic">x</text>
  <text x="38" y="12" font-size="11" fill="#64748B" font-style="italic">y</text>
  <text x="29" y="170" font-size="10" fill="#94A3B8">O</text>

  <!-- Line L1 (Sky-Blue): passes (45,165) -> (315,57), H=(185,109) -->
  <line x1="45" y1="165" x2="315" y2="57" stroke="#3B9EE3" stroke-width="2.6" stroke-linecap="round"/>

  <!-- Line L2 extension below H (dashed Pink) -->
  <line x1="185" y1="109" x2="207" y2="164" stroke="#F472B6" stroke-width="1.8" stroke-dasharray="4 3"/>

  <!-- Distance segment PH (solid Pastel Pink) -->
  <line x1="157" y1="39" x2="185" y2="109" stroke="#E05A9A" stroke-width="2.8" stroke-linecap="round"/>

  <!-- Exact 90-deg Right-Angle Marker at H(185,109) -->
  <polyline points="195.2,104.9 191.1,94.7 180.9,98.8" fill="none" stroke="#8B5CF6" stroke-width="1.6"/>

  <!-- Points P and H -->
  <circle cx="157" cy="39" r="4.5" fill="#E05A9A" stroke="#FFFFFF" stroke-width="1.5"/>
  <circle cx="185" cy="109" r="4" fill="#3B9EE3" stroke="#FFFFFF" stroke-width="1.5"/>

  <!-- Labels (Zero overlap) -->
  <text x="86" y="34" font-size="11.5" font-weight="700" fill="#BE3B78">P(x₁, y₁)</text>
  <rect x="66" y="64" width="90" height="20" rx="10" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="111" y="78" text-anchor="middle" font-size="10.5" font-weight="700" fill="#C94584">ระยะสั้นสุด d</text>

  <text x="232" y="47" font-size="11.5" font-weight="700" fill="#256BA8">L₁ : Ax + By + C = 0</text>
  <text x="200" y="122" font-size="10.5" font-weight="600" fill="#475569">H (จุดตั้งฉาก)</text>
  <text x="213" y="150" font-size="10.5" font-weight="700" fill="#E05A9A">L₂</text>

  <!-- Formula Pill -->
  <rect x="218" y="164" width="128" height="19" rx="9" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="282" y="177" text-anchor="middle" font-size="10" font-weight="700" fill="#254B73">L₁ ⊥ L₂  ⇒  m₁ · m₂ = -1</text>
</svg>
"""

SVG_ELLIPSE_HYPERBOLA = """
<svg viewBox="0 0 640 202" width="100%" height="195" xmlns="http://www.w3.org/2000/svg"
     style="display:block; margin: 2px auto 6px auto;">
  <!-- ============ LEFT PANEL: ELLIPSE ============ -->
  <rect x="4" y="4" width="308" height="194" rx="11" fill="#FAFBFD" stroke="#D9E8F7" stroke-width="1.3"/>
  <rect x="52" y="11" width="212" height="21" rx="10" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="158" y="25" text-anchor="middle" font-size="11.2" font-weight="700" fill="#256BA8">วงรี : a² = b² + c²  (a ยาวสุด)</text>

  <!-- Axes -->
  <line x1="28" y1="114" x2="290" y2="114" stroke="#CBD5E1" stroke-width="1.2"/>
  <line x1="158" y1="42" x2="158" y2="184" stroke="#CBD5E1" stroke-width="1.2"/>

  <!-- Ellipse rx=104, ry=58, c=sqrt(104^2-58^2)=86.3 -->
  <ellipse cx="158" cy="114" rx="104" ry="58" fill="rgba(91,182,240,0.09)" stroke="#3B9EE3" stroke-width="2.4"/>

  <!-- Right triangle showing a, b, c -->
  <line x1="158" y1="114" x2="158" y2="56" stroke="#3B9EE3" stroke-width="2.2"/>
  <line x1="158" y1="114" x2="244" y2="114" stroke="#E05A9A" stroke-width="2.2"/>
  <line x1="158" y1="56" x2="244" y2="114" stroke="#A855F7" stroke-width="2.1" stroke-dasharray="4 3"/>
  <polyline points="158,104 168,104 168,114" fill="none" stroke="#64748B" stroke-width="1.2"/>

  <!-- Points -->
  <circle cx="158" cy="114" r="3.2" fill="#254B73"/>
  <circle cx="72" cy="114" r="4" fill="#E05A9A" stroke="#FFF" stroke-width="1.2"/>
  <circle cx="244" cy="114" r="4" fill="#E05A9A" stroke="#FFF" stroke-width="1.2"/>
  <circle cx="54" cy="114" r="3.8" fill="#3B9EE3" stroke="#FFF" stroke-width="1.2"/>
  <circle cx="262" cy="114" r="3.8" fill="#3B9EE3" stroke="#FFF" stroke-width="1.2"/>
  <circle cx="158" cy="56" r="3.5" fill="#A855F7" stroke="#FFF" stroke-width="1.2"/>

  <!-- Labels -->
  <text x="148" y="88" text-anchor="end" font-size="11.5" font-weight="700" fill="#256BA8">b</text>
  <text x="200" y="128" text-anchor="middle" font-size="11.5" font-weight="700" fill="#C94584">c</text>
  <text x="210" y="80" font-size="11.5" font-weight="700" fill="#7E22CE">a</text>
  <text x="72" y="130" text-anchor="middle" font-size="10.5" font-weight="700" fill="#C94584">F₁</text>
  <text x="242" y="130" text-anchor="middle" font-size="10.5" font-weight="700" fill="#C94584">F₂</text>
  <text x="41" y="109" text-anchor="end" font-size="10.5" font-weight="700" fill="#256BA8">V₁</text>
  <text x="275" y="109" text-anchor="start" font-size="10.5" font-weight="700" fill="#256BA8">V₂</text>
  <text x="150" y="129" text-anchor="end" font-size="9.5" fill="#475569">(h,k)</text>
  <text x="158" y="189" text-anchor="middle" font-size="10" fill="#475569">แกนเอก = 2a  |  แกนโท = 2b  |  PF₁ + PF₂ = 2a</text>

  <!-- ============ RIGHT PANEL: HYPERBOLA ============ -->
  <rect x="328" y="4" width="308" height="194" rx="11" fill="#FFF9FC" stroke="#F6D2E4" stroke-width="1.3"/>
  <rect x="366" y="11" width="232" height="21" rx="10" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="482" y="25" text-anchor="middle" font-size="11.2" font-weight="700" fill="#BE3B78">ไฮเพอร์โบลา : c² = a² + b²  (c ยาวสุด)</text>

  <!-- Axes -->
  <line x1="346" y1="112" x2="618" y2="112" stroke="#CBD5E1" stroke-width="1.2"/>
  <line x1="482" y1="42" x2="482" y2="176" stroke="#CBD5E1" stroke-width="1.2"/>

  <!-- Auxiliary box: center (482,112), a=42, b=44 => c=sqrt(42^2+44^2)=60.8 -->
  <rect x="440" y="68" width="84" height="88" fill="rgba(167,139,250,0.06)" stroke="#A78BFA" stroke-width="1.2" stroke-dasharray="3 3"/>

  <!-- Asymptotes slope = ±44/42 = ±1.048; dx=±56 => dy=±58.7 (stops at y=53..171, well above text!) -->
  <line x1="426" y1="53" x2="538" y2="171" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="5 3"/>
  <line x1="426" y1="171" x2="538" y2="53" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="5 3"/>

  <!-- Hyperbola branches: stopped cleanly at y=58..166 -->
  <path d="M 547 58 Q 524 85 524 112 Q 524 139 547 166" fill="none" stroke="#E05A9A" stroke-width="2.5" stroke-linecap="round"/>
  <path d="M 417 58 Q 440 85 440 112 Q 440 139 417 166" fill="none" stroke="#E05A9A" stroke-width="2.5" stroke-linecap="round"/>

  <!-- Right triangle a, b, c -->
  <line x1="482" y1="112" x2="524" y2="112" stroke="#3B9EE3" stroke-width="2.3"/>
  <line x1="524" y1="112" x2="524" y2="68" stroke="#A855F7" stroke-width="2.1"/>
  <line x1="482" y1="112" x2="524" y2="68" stroke="#E05A9A" stroke-width="2.1" stroke-dasharray="4 2"/>

  <!-- Points -->
  <circle cx="482" cy="112" r="3.2" fill="#254B73"/>
  <circle cx="440" cy="112" r="3.8" fill="#3B9EE3" stroke="#FFF" stroke-width="1.2"/>
  <circle cx="524" cy="112" r="3.8" fill="#3B9EE3" stroke="#FFF" stroke-width="1.2"/>
  <circle cx="421" cy="112" r="4" fill="#E05A9A" stroke="#FFF" stroke-width="1.2"/>
  <circle cx="543" cy="112" r="4" fill="#E05A9A" stroke="#FFF" stroke-width="1.2"/>

  <!-- Labels -->
  <text x="502" y="126" text-anchor="middle" font-size="11.5" font-weight="700" fill="#256BA8">a</text>
  <text x="534" y="92" font-size="11.5" font-weight="700" fill="#7E22CE">b</text>
  <text x="494" y="85" font-size="11.5" font-weight="700" fill="#C94584">c</text>
  <text x="408" y="116" text-anchor="end" font-size="10.5" font-weight="700" fill="#C94584">F₁</text>
  <text x="553" y="116" text-anchor="start" font-size="10.5" font-weight="700" fill="#C94584">F₂</text>
  <text x="450" y="126" text-anchor="middle" font-size="10" font-weight="700" fill="#256BA8">V₁</text>
  <text x="534" y="128" text-anchor="start" font-size="10" font-weight="700" fill="#256BA8">V₂</text>
  <text x="551" y="54" font-size="9.5" fill="#64748B">เส้นกำกับ</text>
  <text x="482" y="189" text-anchor="middle" font-size="10" fill="#475569">แกนตามขวาง = 2a  |  |PF₁ − PF₂| = 2a</text>
</svg>
"""


# ==============================================================================
# 3. THEORY PAGES (HUMAN-FRIENDLY THAI, CLEANLY SIZED PER A4 PAGE)
# ==============================================================================
P1_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
  <h2 class="ch-title">เรขาคณิตวิเคราะห์พื้นฐาน : จุด ระยะทาง และความชัน</h2>
  <p class="ch-lead">เปลี่ยนรูปเรขาคณิตบนกระดาษ ให้กลายเป็น "ตัวเลขและพิกัด {m('(x, y)')}" เพื่อคำนวณได้โดยไม่ต้องพึ่งไม้บรรทัด</p>
</div>

<h3 class="sub-h3">1. สูตรจุดและระยะทาง (ใช้บ่อยที่สุดในบทนี้)</h3>
<div class="three-col">
  <div class="mini-rule">
    <span class="mr-badge">ระยะห่าง 2 จุด</span>
    <div class="mr-title">พี่พีทาโกรัสปลอมตัวมา</div>
    <p>{m('d = ' + sqrt('(x₂ − x₁)² + (y₂ − y₁)²'))}<br>
    <span style="color:#64748B;">จับ {m('x')} ลบกันกำลังสอง บวก {m('y')} ลบกันกำลังสอง แล้วถอดรูท</span></p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">จุดกึ่งกลาง</span>
    <div class="mr-title">ค่าเฉลี่ยของพิกัด</div>
    <p>{m('M = (' + frac('x₁ + x₂', '2') + ', ' + frac('y₁ + y₂', '2') + ')')}<br>
    <span style="color:#64748B;">เอาหัวกับท้ายมาบวกกันแล้วหาร 2 ทั้งฝั่ง {m('x')} และ {m('y')}</span></p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">จุดแบ่งอัตราส่วน m : n</span>
    <div class="mr-title">ทริค "คูณไขว้ข้ามฝั่ง"</div>
    <p>{m('R = (' + frac('nx₁ + mx₂', 'm + n') + ', ' + frac('ny₁ + my₂', 'm + n') + ')')}<br>
    <span style="color:#64748B;">จำง่าย: เลขฝั่งใกล้ใคร เอาไปคูณอีกฝั่งหนึ่ง</span></p>
  </div>
</div>

<h3 class="sub-h3">2. ความชัน (Slope) : วัดว่ากราฟ "ไต่ขึ้น" หรือ "ดิ่งลง" ชันแค่ไหน</h3>
<div class="formula-hero">
  <div class="fh-eq">{m('m = ' + frac('y₂ − y₁', 'x₂ − x₁') + ' = ' + frac('Δy', 'Δx'))}</div>
  <div class="fh-meta">
    <b>อ่านง่าย ๆ:</b> "เดินไปทางขวา 1 ก้าว กราฟขยับขึ้น/ลงกี่ก้าว?"<br>
    • {m('m > 0')} เฉียงขึ้นขวา &nbsp;|&nbsp; {m('m < 0')} เฉียงลงขวา &nbsp;|&nbsp; {m('m = 0')} แนวนอน &nbsp;|&nbsp; แนวตั้ง <b>หาความชันไม่ได้</b>
    <div class="fh-note">★ ทริคจุด 3 จุดอยู่บนเส้นตรงเดียวกัน (Collinear): ความชันช่วงแรก = ความชันช่วงหลัง (m<sub>AB</sub> = m<sub>BC</sub>)</div>
  </div>
</div>

<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">เส้นขนาน (L₁ // L₂)</span>
    <div class="mr-title">เอียงเท่ากัน⇒ {m('m₁ = m₂')}</div>
    <p>เหมือนรางรถไฟที่ไม่มีวันชนกัน ความชันทั้งสองเส้นจึงเท่ากันทุกประการ</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">เส้นตั้งฉาก (L₁ ⊥ L₂)</span>
    <div class="mr-title">คูณกันได้ −1 ⇒ {m('m₁ · m₂ = −1')}</div>
    <p><b>ทริค 1 วิ:</b> "กลับเศษเป็นส่วน แล้วสลับเครื่องหมาย" เช่น {m(frac('2', '3'))} ตั้งฉากกับ {m('−' + frac('3', '2'))}</p>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก</b> ตอนหาจุดแบ่งอัตราส่วน {m('PR : RQ = 2 : 3')} หลายคนเผลอเอา {m('2')} ไปคูณจุด {m('P')} (ผิดทันที)
  ต้อง<b>คูณไขว้</b>เอา {m('3')} คูณ {m('P')} และเอา {m('2')} คูณ {m('Q')} — เช็กง่ายๆ ถ้าระยะ {m('PR')} สั้นกว่า จุด {m('R')} ต้องอยู่ใกล้ {m('P')} มากกว่า
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 1 · ใช้สูตรระยะทาง + ความชัน ตรวจรูปสามเหลี่ยม</div>
  <p class="ex-q">กำหนดจุด {m('A(1, 2)')}, {m('B(4, 6)')} และ {m('C(8, 3)')} จงตรวจสอบว่า {m('△ABC')} เป็นสามเหลี่ยมมุมฉากหรือไม่?</p>
  <div class="ex-sol">
    <b>วิธีคิดไวด้วยความชัน:</b> หาความชันด้าน {m('AB')} ได้ {m('m<sub>AB</sub> = ' + frac('6 − 2', '4 − 1') + ' = ' + frac('4', '3'))}
    และด้าน {m('BC')} ได้ {m('m<sub>BC</sub> = ' + frac('3 − 6', '8 − 4') + ' = −' + frac('3', '4'))}<br>
    เช็กผลคูณความชัน: {m('m<sub>AB</sub> · m<sub>BC</sub> = ' + frac('4', '3') + ' × (−' + frac('3', '4') + ') = −1')} ⇒ แปลว่า {m('AB ⊥ BC')} ตั้งฉากกันที่จุด {m('B')} พอดี<br>
    <span class="ans-highlight">ตอบ: เป็นสามเหลี่ยมมุมฉาก โดยมีมุมฉากอยู่ที่จุด B (เร็วกว่าเข้าพีทาโกรัสตั้งเยอะ)</span>
  </div>
</div>
"""

P1_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 2/2</div>
  <h2 class="ch-title">สมการเส้นตรง และระยะห่างจากจุดถึงเส้นตรง</h2>
  <p class="ch-lead">อยากสร้างสมการเส้นตรง ขอแค่รู้ 2 อย่างคือ <b>"จุดผ่าน 1 จุด"</b> กับ <b>"ความชัน"</b> ที่เหลือเข้าสูตรจบ</p>
</div>

<h3 class="sub-h3">1. รูปแบบสมการเส้นตรงที่ต้องคล่อง</h3>
<div class="cheat-grid">
  <div class="cheat-card">
    <div class="cc-formula">{m('y − y₁ = m(x − x₁)')}</div>
    <div class="cc-explain"><b>สูตรหากินอันดับ 1 (Point-Slope):</b> ใช้ทันทีเมื่อรู้จุดผ่าน {m('(x₁, y₁)')} และความชัน {m('m')} แล้วจัดรูปต่อตามที่โจทย์ขอ</div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula">{m('y = mx + c')}</div>
    <div class="cc-explain"><b>รูปความชัน-จุดตัดแกน y:</b> เลขหน้า {m('x')} คือความชัน {m('m')} ส่วน {m('c')} คือระยะตัดแกน {m('y')} ที่จุด {m('(0, c)')}</div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula">{m('Ax + By + C = 0')}</div>
    <div class="cc-explain"><b>รูปทั่วไป (General Form):</b> อ่านความชันไวใน 1 วิคือ {m('m = −' + frac('A', 'B'))} • เส้นขนานใช้ {m('Ax + By + k = 0')} • เส้นตั้งฉากสลับเป็น {m('Bx − Ay + k = 0')}</div>
  </div>
</div>

<h3 class="sub-h3">2. ระยะห่างจากจุดถึงเส้นตรง &amp; ระยะระหว่างเส้นขนาน</h3>
<div class="example-box" style="padding: 8px 11px;">
  <div class="ex-split">
    <div class="ex-split-svg">{SVG_PERP_AND_DIST}</div>
    <div class="ex-split-text">
      <div style="font-weight:700; color:#254B73; margin-bottom:4px;">ระยะจากจุด {m('P(x₁, y₁)')} ถึงเส้น {m('Ax+By+C=0')}</div>
      <div style="font-size:15px; font-weight:700; color:#BE3B78; margin:4px 0 6px 0;">
        {m('d = ' + frac('|Ax₁ + By₁ + C|', sqrt('A² + B²')))}
      </div>
      <p style="margin:0 0 6px 0; font-size:11.8px;"><b>ความหมาย:</b> เอาพิกัดจุด {m('(x₁, y₁)')} โยนเข้าไปแทนในสมการเส้นตรง ใส่ค่าสัมบูรณ์ แล้วหารด้วย {m(sqrt('A² + B²'))}</p>
      <div style="font-weight:700; color:#254B73; margin-bottom:2px;">ระยะระหว่างเส้นขนาน 2 เส้น</div>
      <div style="font-size:14.5px; font-weight:700; color:#256BA8; margin:2px 0;">
        {m('d = ' + frac('|C₁ − C₂|', sqrt('A² + B²')))}
      </div>
    </div>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก (ออกสอบบ่อยมาก):</b> ก่อนใช้สูตรระยะเส้นขนาน {m(frac('|C₁ − C₂|', sqrt('A² + B²')))} ต้องเช็กก่อนว่า<b>สัมประสิทธิ์หน้า {m('x')} และ {m('y')} ของทั้งสองเส้นเท่ากันหรือยัง</b> เช่น {m('3x−4y+2=0')} กับ {m('6x−8y−10=0')} ต้องหาร 2 เส้นหลังให้เป็น {m('3x−4y−5=0')} ก่อนเสมอ
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 2 · สูตรลัดเส้นตั้งฉาก + ระยะจากจุดถึงเส้น</div>
  <p class="ex-q">หาสมการเส้นตรงที่ผ่านจุด {m('(2, 1)')} และตั้งฉากกับเส้นตรง {m('2x − 3y + 5 = 0')}</p>
  <div class="ex-sol">
    ใช้ทริคสลับ {m('A, B')} แล้วเปลี่ยนเครื่องหมายตรงกลาง: จาก {m('2x − 3y')} กลายเป็น {m('3x + 2y + k = 0')}<br>
    แทนจุดผ่าน {m('(2, 1)')} ลงไป: {m('3(2) + 2(1) + k = 0 ⇒ 8 + k = 0 ⇒ k = −8')}<br>
    <span class="ans-highlight">ตอบ: 3x + 2y − 8 = 0 (ไวมาก ไม่ต้องยุ่งกับเศษส่วนความชันเลย)</span>
  </div>
</div>
"""

P2_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 1/3</div>
  <h2 class="ch-title">ภาคตัดกรวยทั้ง 4 รูป : ตารางสรุปจบครบในหน้าเดียว</h2>
  <p class="ch-lead">ภาคตัดกรวยเกิดจากการเอามีดเฉือนกรวยกลมในมุมต่างๆ จนได้ 4 รูปสุดฮิต จำตารางนี้ได้ เก็บคะแนนได้เกือบทั้งบท</p>
</div>

<table class="clean-table" style="font-size:11.3px; margin-bottom:9px;">
  <thead>
    <tr>
      <th style="width:12%;">หัวข้อ</th>
      <th style="width:20%;">วงกลม (Circle)</th>
      <th style="width:22%;">พาราโบลา (Parabola)</th>
      <th style="width:23%;">วงรี (Ellipse)</th>
      <th style="width:23%;">ไฮเพอร์โบลา (Hyperbola)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>สมการมาตรฐาน</b><br>(แนวนอน/หลัก)</td>
      <td>{m('(x−h)² + (y−k)² = r²')}</td>
      <td>{m('(x−h)² = 4c(y−k)')}<br>{m('(y−k)² = 4c(x−h)')}</td>
      <td>{m(frac('(x−h)²', 'a²') + ' + ' + frac('(y−k)²', 'b²') + ' = 1')}<br><span style="color:#C94584;">(a² ใหญ่กว่าอยู่ใต้แกนเอก)</span></td>
      <td>{m(frac('(x−h)²', 'a²') + ' − ' + frac('(y−k)²', 'b²') + ' = 1')}<br><span style="color:#256BA8;">(ตัวที่เป็นบวกคือแกนหลัก)</span></td>
    </tr>
    <tr>
      <td><b>จุดศูนย์กลาง / ยอด</b></td>
      <td>ศูนย์กลาง {m('(h, k)')}<br>รัศมี {m('r')}</td>
      <td>จุดยอด {m('V(h, k)')}<br><span style="color:#64748B;">(ไม่มีจุดศูนย์กลาง)</span></td>
      <td>ศูนย์กลาง {m('(h, k)')}<br>ยอดห่างจากศูนย์กลาง {m('a')}</td>
      <td>ศูนย์กลาง {m('(h, k)')}<br>ยอดห่างจากศูนย์กลาง {m('a')}</td>
    </tr>
    <tr>
      <td><b>ความสัมพันธ์<br>{m('a, b, c')}</b></td>
      <td>—<br>(มีแค่รัศมี {m('r')})</td>
      <td>{m('|c|')} = ระยะจากจุดยอด<br>ถึงโฟกัส &amp; ไดเรกตริกซ์</td>
      <td><b>{m('a² = b² + c²')}</b><br><span style="color:#C94584;">(จำ: วงรี <b>a</b> ใหญ่สุด)</span></td>
      <td><b>{m('c² = a² + b²')}</b><br><span style="color:#256BA8;">(จำ: ไฮเพอร์ <b>c</b> ใหญ่สุด)</span></td>
    </tr>
    <tr>
      <td><b>จุดโฟกัส ({m('F')})</b></td>
      <td>จุดศูนย์กลาง {m('(h, k)')}</td>
      <td>ขยับจากยอดไป {m('c')} หน่วย<br>ตามทิศที่กราฟอ้าปาก</td>
      <td>ขยับจาก {m('(h, k)')} ไป {m('±c')}<br>ตามแนวแกนเอก</td>
      <td>ขยับจาก {m('(h, k)')} ไป {m('±c')}<br>ตามแนวแกนตามขวาง</td>
    </tr>
    <tr>
      <td><b>เส้นพิเศษ</b></td>
      <td>เส้นสัมผัสตั้งฉากรัศมี<br>({m('d = r')})</td>
      <td>ไดเรกตริกซ์อยู่ตรงข้าม<br>โฟกัสห่างยอด {m('|c|')}</td>
      <td>ความเยื้องศูนย์กลาง<br>{m('e = ' + frac('c', 'a') + ' < 1')}</td>
      <td>เส้นกำกับ {m('y−k = ±' + frac('b', 'a') + '(x−h)')}<br>{m('e = ' + frac('c', 'a') + ' > 1')}</td>
    </tr>
    <tr>
      <td><b>ลาตัสเรกตัม<br>(Latus Rectum)</b></td>
      <td>เส้นผ่านศูนย์กลาง {m('2r')}</td>
      <td>{m('|4c|')}</td>
      <td>{m(frac('2b²', 'a'))}</td>
      <td>{m(frac('2b²', 'a'))}</td>
    </tr>
  </tbody>
</table>

<h3 class="sub-h3">ทริคสแกนตาเปล่า 3 วิ ดูสมการรูปทั่วไป {m('Ax² + Cy² + Dx + Ey + F = 0')}</h3>
<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">กลุ่ม 1 · เครื่องหมายเหมือนกัน / หายไปตัวนึง</span>
    <p>
      • <b>{m('A = C')}</b> (และไม่เป็น 0) ⇒ <b>วงกลม</b> เช่น {m('2x² + 2y² − 4x + 8 = 0')}<br>
      • <b>{m('A = 0')} หรือ {m('C = 0')}</b> (กำลังสองแค่ตัวเดียว) ⇒ <b>พาราโบลา</b>
    </p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">กลุ่ม 2 · มีกำลังสองทั้งคู่แต่เลขไม่เท่ากัน</span>
    <p>
      • <b>{m('A, C')} เครื่องหมายเดียวกัน ({m('AC > 0')})</b> แต่ {m('A ≠ C')} ⇒ <b>วงรี</b><br>
      • <b>{m('A, C')} เครื่องหมายต่างกัน ({m('AC < 0')})</b> ⇒ <b>ไฮเพอร์โบลา</b>
    </p>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก (ภาคตัดกรวยลดรูป):</b> แม้หน้าตาสมการจะเข้าเกณฑ์วงกลม เช่น {m('(x−1)² + (y+2)² = 0')} แบบนี้ได้แค่ <b>"จุดเดียว"</b> หรือถ้าฝั่งขวาติดลบ {m('(x−1)² + (y+2)² = −4')} แบบนี้คือ <b>"ไม่มีกราฟ (เซตว่าง)"</b> ต้องจัดรูปเช็กฝั่งขวาเสมอ
</div>

<div class="tip-card">
  <div class="tip-title">วิธีจำไม่ให้สูตรสับสนในห้องสอบ</div>
  <p>
    • <b>วงรี</b> เครื่องหมายตรงกลางสมการเป็น <b>บวก (+)</b> แต่เวลาหา {m('c²')} ให้เอาไป <b>ลบ (−)</b> คือ {m('c² = a² − b²')}<br>
    • <b>ไฮเพอร์โบลา</b> เครื่องหมายตรงกลางสมการเป็น <b>ลบ (−)</b> แต่เวลาหา {m('c²')} ให้เอาไป <b>บวก (+)</b> คือ {m('c² = a² + b²')} — จำว่า <b>"เครื่องหมายสวนทางกันเสมอ"</b>
  </p>
</div>
"""

P2_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 2/3</div>
  <h2 class="ch-title">เจาะลึกวงกลม พาราโบลา &amp; วิธีจัดกำลังสองสมบูรณ์</h2>
  <p class="ch-lead">หัวใจของการแก้โจทย์ภาคตัดกรวยเกือบทุกข้อคือการแปลงรูปทั่วไปให้เป็น <b>"รูปมาตรฐาน"</b> ด้วยการทำกำลังสองสมบูรณ์</p>
</div>

<h3 class="sub-h3">1. สูตรลัด 3 ขั้นตอน "จัดกำลังสองสมบูรณ์" (ใช้ได้ทั้ง 4 รูป)</h3>
<div class="three-col">
  <div class="mini-rule">
    <span class="mr-badge">ขั้นที่ 1</span>
    <div class="mr-title">จับกลุ่ม &amp; ดึงตัวร่วม</div>
    <p>จับ {m('x')} อยู่กับ {m('x')}, {m('y')} อยู่กับ {m('y')} แล้วย้ายค่าคงที่ไปฝั่งขวา ถ้ามีเลขหน้า {m('x², y²')} ต้อง<b>ดึงออกมานอกวงเล็บก่อน</b></p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">ขั้นที่ 2</span>
    <div class="mr-title">หาร 2 แล้วยกกำลังสอง</div>
    <p>ดูเลขหน้า {m('x')} (หรือ {m('y')}) จับมา <b>หาร 2 แล้วยกกำลังสอง</b> เติมลงในวงเล็บเพื่อให้ยุบเป็น {m('(x ± □)²')} ได้</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">ขั้นที่ 3</span>
    <div class="mr-title">บวกชดเชยฝั่งขวา</div>
    <p>เติมอะไรฝั่งซ้าย ต้องเติมฝั่งขวาให้เท่ากัน <b>ห้ามลืมคูณเลขที่ดึงไว้หน้าวงเล็บ</b> (รวมถึงเครื่องหมายลบด้วย)</p>
  </div>
</div>

<h3 class="sub-h3">2. วงกลม (Circle) &amp; พาราโบลา (Parabola) แบบเข้าใจง่าย</h3>
<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">วงกลม · สูตรลัดไม่ต้องจัดรูป</span>
    <div class="mr-title">{m('x² + y² + Dx + Ey + F = 0')}</div>
    <p>
      • จุดศูนย์กลาง {m('(h, k) = (−' + frac('D', '2') + ', −' + frac('E', '2') + ')')}<br>
      • รัศมี {m('r = ' + sqrt('h² + k² − F'))}<br>
      <span style="color:#64748B;">★ ใช้ได้เมื่อสัมประสิทธิ์หน้า {m('x², y²')} เป็น <b>1</b> เท่านั้น</span>
    </p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">พาราโบลา · ดูทิศอ้าปากใน 1 วิ</span>
    <div class="mr-title">ดูที่ตัวแปร "กำลังหนึ่ง"</div>
    <p>
      • {m('(x−h)² = 4c(y−k)')} ⇒ ตัวกำลังหนึ่งคือ {m('y')} (แนวตั้ง)<br>
      &nbsp;&nbsp;{m('c > 0')} หงายขึ้น ↑ &nbsp;|&nbsp; {m('c < 0')} คว่ำลง ↓<br>
      • {m('(y−k)² = 4c(x−h)')} ⇒ ตัวกำลังหนึ่งคือ {m('x')} (แนวนอน)<br>
      &nbsp;&nbsp;{m('c > 0')} ตะแคงขวา → &nbsp;|&nbsp; {m('c < 0')} ตะแคงซ้าย ←
    </p>
  </div>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 3 · จัดกำลังสองสมบูรณ์ (วงกลม + ทริคเช็กสูตรลัด)</div>
  <p class="ex-q">หาจุดศูนย์กลางและรัศมีของวงกลม {m('2x² + 2y² − 12x + 4y − 12 = 0')}</p>
  <div class="ex-sol">
    <b>ขั้น 1:</b> หารตลอดด้วย 2 ก่อน (สำคัญมาก) ⇒ {m('x² + y² − 6x + 2y − 6 = 0')}<br>
    <b>ขั้น 2–3:</b> จัดกลุ่ม {m('(x² − 6x + 9) + (y² + 2y + 1) = 6 + 9 + 1 = 16')} ⇒ {m('(x − 3)² + (y + 1)² = 4²')}<br>
    <span class="ans-highlight">ตอบ: จุดศูนย์กลาง (3, −1) และรัศมี r = 4 หน่วย</span>
  </div>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 4 · จัดรูปพาราโบลาหาจุดยอด โฟกัส และไดเรกตริกซ์</div>
  <p class="ex-q">หาส่วนประกอบของพาราโบลา {m('y² + 6y + 12x − 15 = 0')}</p>
  <div class="ex-sol">
    ตัวกำลังสองคือ {m('y')} ให้ทิ้ง {m('y')} ไว้ซ้าย แล้วย้าย {m('x')} กับตัวเลขไปขวา: {m('y² + 6y = −12x + 15')}<br>
    เติม {m('(6/2)² = 9')} ทั้งสองข้าง: {m('(y + 3)² = −12x + 24 = −12(x − 2)')}<br>
    เทียบ {m('4c = −12 ⇒ c = −3')} (ตะแคงซ้าย) • จุดยอด {m('V(2, −3)')} • โฟกัสขยับซ้าย 3 หน่วย {m('F(−1, −3)')} • ไดเรกตริกซ์ {m('x = 2 + 3 = 5')}<br>
    <span class="ans-highlight">ตอบ: ยอด (2, −3), โฟกัส (−1, −3), ไดเรกตริกซ์ x = 5, ลาตัสเรกตัม |4c| = 12</span>
  </div>
</div>
"""

P2_THEORY_3 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 3/3</div>
  <h2 class="ch-title">เจาะลึกวงรีและไฮเพอร์โบลา : เห็นภาพชัดเรื่อง a, b, c</h2>
  <p class="ch-lead">หลายคนสับสนว่าตัวไหนคือ {m('a')} ตัวไหนคือ {m('b')} และแกนไหนคือแกนหลัก ดูแผนภาพด้านล่างทีเดียวเคลียร์ตลอดกาล</p>
</div>

{SVG_ELLIPSE_HYPERBOLA}

<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">วงรี · กฎเหล็ก "เลขเยอะชนะ"</span>
    <div class="mr-title">ดูตัวส่วนที่ "มากกว่า" เป็น {m('a²')} เสมอ</div>
    <p>
      • เลขเยอะอยู่ใต้ {m('x')} ⇒ <b>วงรีแนวนอน</b> (โฟกัสขยับซ้าย-ขวา)<br>
      • เลขเยอะอยู่ใต้ {m('y')} ⇒ <b>วงรีแนวตั้ง</b> (โฟกัสขยับขึ้น-ลง)<br>
      • <b>นิยามฮิตออกสอบ:</b> จุด {m('P')} ใดๆ บนวงรี มี {m('PF₁ + PF₂ = 2a')} เสมอ
    </p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">ไฮเพอร์โบลา · กฎเหล็ก "ตัวบวกชนะ"</span>
    <div class="mr-title">ดูตัวที่เครื่องหมายเป็น "บวก" เป็น {m('a²')} เสมอ</div>
    <p>
      • {m('x²')} เป็นบวก ⇒ <b>อ้าซ้าย-ขวา</b>, เส้นกำกับ {m('y−k = ±' + frac('b', 'a') + '(x−h)')}<br>
      • {m('y²')} เป็นบวก ⇒ <b>อ้าบน-ล่าง</b>, เส้นกำกับ {m('y−k = ±' + frac('a', 'b') + '(x−h)')}<br>
      • <b>นิยามฮิตออกสอบ:</b> จุด {m('P')} ใดๆ บนกราฟ มี {m('|PF₁ − PF₂| = 2a')} เสมอ
    </p>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอกเรื่องเส้นกำกับ (Asymptotes)!</b> อย่าท่องแค่ {m('±b/a')} แบบหลับหูหลับตา
  <b>ทริค 1 วิ:</b> อยากได้สมการเส้นกำกับของไฮเพอร์โบลารูปไหน ให้<b>เปลี่ยนเลข 1 ฝั่งขวาเป็น 0</b> แล้วถอดรูทจัดรูปหา {m('y − k')} ได้คำตอบทั้งแนวนอนและแนวตั้ง ไม่มีวันสลับ {m('a, b')}!
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 5 · ทริคเปลี่ยน 1 เป็น 0 หาเส้นกำกับไฮเพอร์โบลาแนวตั้ง</div>
  <p class="ex-q">หาจุดศูนย์กลาง จุดโฟกัส และสมการเส้นกำกับของไฮเพอร์โบลา {m(frac('(y − 2)²', '16') + ' − ' + frac('(x + 1)²', '9') + ' = 1')}</p>
  <div class="ex-sol">
    พจน์ {m('y')} เป็นบวก ⇒ <b>แนวตั้ง</b> ศูนย์กลาง {m('(−1, 2)')}, {m('a² = 16 (a = 4)')}, {m('b² = 9 (b = 3)')} ⇒ {m('c = ' + sqrt('16 + 9') + ' = 5')}<br>
    จุดโฟกัสขยับขึ้น-ลง 5 หน่วย: {m('(−1, 2 + 5) = (−1, 7)')} และ {m('(−1, 2 − 5) = (−1, −3)')}<br>
    หาเส้นกำกับด้วยทริคเปลี่ยน 1 เป็น 0: {m(frac('(y − 2)²', '16') + ' = ' + frac('(x + 1)²', '9') + ' ⇒ y − 2 = ±' + frac('4', '3') + '(x + 1)')}<br>
    <span class="ans-highlight">ตอบ: ศูนย์กลาง (−1, 2), โฟกัส (−1, 7) และ (−1, −3), เส้นกำกับ y − 2 = ±(4/3)(x + 1)</span>
  </div>
</div>
"""


# ==============================================================================
# 4. QUESTIONS & DETAILED SOLUTIONS (20 FRESH, VERIFIED PROBLEMS)
# ==============================================================================
PART1_QUESTIONS = [
    {
        "num": 1,
        "tag": "ระยะห่าง 2 จุด & สามเหลี่ยมมุมฉาก",
        "body": (
            f"กำหนดจุดยอดของรูปสามเหลี่ยมคือ {m('A(−2, 1)')}, {m('B(4, 5)')} และ {m('C(8, −1)')} "
            f"จงตรวจสอบว่า {m('△ABC')} เป็นรูปสามเหลี่ยมมุมฉากหรือไม่ พร้อมหา<b>พื้นที่</b>ของรูปสามเหลี่ยม {m('ABC')}"
        ),
        "short_ans": "26 ตารางหน่วย",
        "sol_html": (
            f"<p><b>1) หาความยาวกำลังสอง 3 ด้าน:</b> AB² = 6² + 4² = 52, BC² = 4² + (−6)² = 52, AC² = 10² + (−2)² = 104<br>"
            f"<b>2) เช็กมุมฉาก &amp; พื้นที่:</b> เพราะ AB² + BC² = 52 + 52 = 104 = AC² จึงเป็น<b>สามเหลี่ยมมุมฉากที่ B</b><br>"
            f"พื้นที่ = {frac('1', '2')} × √52 × √52 = {frac('52', '2')} = <b>26 ตารางหน่วย</b></p>"
        ),
    },
    {
        "num": 2,
        "tag": "จุดแบ่งอัตราส่วน m : n",
        "body": (
            f"บ้านของแป้งอยู่ที่พิกัด {m('P(−1, 8)')} และร้านชานมไข่มุกอยู่ที่พิกัด {m('Q(9, −2)')} "
            f"ถ้านัดเจอเพื่อนที่จุด {m('R')} ซึ่งอยู่บนส่วนของเส้นตรง {m('PQ')} โดยแบ่งระยะ {m('PR : RQ = 2 : 3')} "
            f"จงหาพิกัดของจุด {m('R')} และระยะห่างจากจุด {m('R')} ไปยังจุดกำเนิด {m('(0, 0)')}"
        ),
        "short_ans": "R(3, 4), ระยะ 5 หน่วย",
        "sol_html": (
            f"<p><b>1) ทริคคูณไขว้ (m=2, n=3):</b> x = {frac('3(−1) + 2(9)', '2 + 3')} = {frac('15', '5')} = 3, "
            f"y = {frac('3(8) + 2(−2)', '2 + 3')} = {frac('20', '5')} = 4 ⇒ ได้ <b>R(3, 4)</b><br>"
            f"<b>2) ระยะจากจุดกำเนิด (0, 0):</b> d = √(3² + 4²) = √25 = <b>5 หน่วย</b></p>"
        ),
    },
    {
        "num": 3,
        "tag": "จุดกึ่งกลาง & สี่เหลี่ยมด้านขนาน",
        "body": (
            f"รูปสี่เหลี่ยมด้านขนาน {m('ABCD')} (เรียงจุดยอดตามลำดับ) มีพิกัด {m('A(−2, 3)')}, {m('B(4, 5)')} และ {m('C(6, −1)')} "
            f"จงหาพิกัดของจุดตัดเส้นทแยงมุม {m('M')} และพิกัดของจุดยอด {m('D')}"
        ),
        "short_ans": "M(2, 1), D(0, −3)",
        "sol_html": (
            f"<p><b>ทริค:</b> เส้นทแยงมุม AC และ BD แบ่งครึ่งกันที่จุดเดียวกัน หา M จาก AC: "
            f"M = ({frac('−2 + 6', '2')}, {frac('3 − 1', '2')}) = <b>(2, 1)</b><br>"
            f"ให้ D(x, y) จะได้จุดกึ่งกลาง BD = M ⇒ {frac('4 + x', '2')} = 2 ⇒ x = 0 และ {frac('5 + y', '2')} = 1 ⇒ y = −3 ⇒ <b>D(0, −3)</b></p>"
        ),
    },
    {
        "num": 4,
        "tag": "ความชัน & จุด 3 จุดบนเส้นตรงเดียวกัน",
        "body": (
            f"กำหนดให้จุด {m('A(k, 2)')}, {m('B(4, k)')} และ {m('C(5, 4)')} อยู่บนเส้นตรงเดียวกัน "
            f"จงหาค่า {m('k')} ทั้งหมดที่เป็นไปได้ พร้อมหาผลบวกของค่า {m('k')} เหล่านั้น"
        ),
        "short_ans": "k = 3, 6 (ผลบวก 9)",
        "sol_html": (
            f"<p>อยู่บนเส้นตรงเดียวกัน ⇒ m<sub>AB</sub> = m<sub>BC</sub> (k ≠ 4): "
            f"{frac('k − 2', '4 − k')} = {frac('4 − k', '5 − 4')} ⇒ k − 2 = (4 − k)²<br>"
            f"กระจายย้ายข้าง: k² − 9k + 18 = 0 ⇒ (k − 3)(k − 6) = 0 ⇒ <b>k = 3, 6</b> (ผลบวก = 3 + 6 = <b>9</b>)</p>"
        ),
    },
    {
        "num": 5,
        "tag": "เส้นแบ่งครึ่งและตั้งฉาก",
        "body": (
            f"จงหาสมการเส้นตรงในรูปทั่วไป ({m('Ax + By + C = 0')} โดย {m('A > 0')}) "
            f"ที่<b>แบ่งครึ่งและตั้งฉาก</b>กับส่วนของเส้นตรงซึ่งเชื่อมจุด {m('P(−1, 2)')} และ {m('Q(5, 6)')}"
        ),
        "short_ans": m("3x + 2y − 14 = 0"),
        "sol_html": (
            f"<p><b>1) จุดกึ่งกลาง PQ:</b> M = ({frac('−1+5', '2')}, {frac('2+6', '2')}) = (2, 4)<br>"
            f"<b>2) ความชันตั้งฉาก:</b> m<sub>PQ</sub> = {frac('6−2', '5−(−1)')} = {frac('2', '3')} ⇒ กลับเศษส่วนสลับเครื่องหมายได้ m<sub>⊥</sub> = −{frac('3', '2')}<br>"
            f"<b>3) สมการ:</b> y − 4 = −{frac('3', '2')}(x − 2) ⇒ 2y − 8 = −3x + 6 ⇒ <b>3x + 2y − 14 = 0</b></p>"
        ),
    },
    {
        "num": 6,
        "tag": "จุดตัดเส้นตรง & เส้นขนาน",
        "body": (
            f"เส้นตรง {m('L₁')} ผ่านจุดตัดของเส้นตรง {m('2x − y = 4')} กับ {m('x + 3y = 9')} "
            f"และ<b>ขนาน</b>กับเส้นตรง {m('4x + 2y − 7 = 0')} จงหาจุดตัดแกน {m('x')} และจุดตัดแกน {m('y')} ของเส้นตรง {m('L₁')}"
        ),
        "short_ans": "(4, 0) และ (0, 8)",
        "sol_html": (
            f"<p><b>1) หาจุดตัด:</b> แทน y = 2x − 4 ใน x + 3(2x − 4) = 9 ⇒ 7x = 21 ⇒ x = 3, y = 2 ได้จุด (3, 2)<br>"
            f"<b>2) สร้าง L₁:</b> ขนาน 4x + 2y − 7 = 0 (ทอน 2 คือ 2x + y) ตั้งรูป 2x + y + k = 0 แทน (3, 2) ได้ k = −8 ⇒ 2x + y − 8 = 0<br>"
            f"<b>3) จุดตัดแกน:</b> แทน y=0 ได้ <b>(4, 0)</b> | แทน x=0 ได้ <b>(0, 8)</b></p>"
        ),
    },
    {
        "num": 7,
        "tag": "ระยะห่างจากจุดถึงเส้นตรง",
        "body": (
            f"กำหนดจุด {m('P(2, −3)')} และเส้นตรง {m('L : 3x − 4y + 7 = 0')} "
            f"ถ้าส่วนของเส้นตรง {m('AB')} อยู่บนเส้นตรง {m('L')} และมีความยาว {m('8')} หน่วย "
            f"จงหาพื้นที่ของรูปสามเหลี่ยม {m('PAB')}"
        ),
        "short_ans": "20 ตารางหน่วย",
        "sol_html": (
            f"<p><b>1) ความสูง h</b> = ระยะตั้งฉากจาก P(2, −3) ถึง 3x − 4y + 7 = 0:<br>"
            f"h = {frac('|3(2) − 4(−3) + 7|', '√(3² + (−4)²)')} = {frac('|6 + 12 + 7|', '5')} = {frac('25', '5')} = 5 หน่วย<br>"
            f"<b>2) พื้นที่ △PAB</b> = {frac('1', '2')} × ฐาน(8) × สูง(5) = <b>20 ตารางหน่วย</b></p>"
        ),
    },
    {
        "num": 8,
        "tag": "ระยะระหว่างเส้นขนาน (ระวังกับดัก)",
        "body": (
            f"จงหาระยะห่างระหว่างเส้นตรงขนาน {m('L₁ : 5x − 12y + 8 = 0')} และ {m('L₂ : 10x − 24y − 36 = 0')}"
        ),
        "short_ans": "2 หน่วย",
        "sol_html": (
            f"<p><b>1) ระวังกับดัก</b> ทำให้สัมประสิทธิ์ x, y เท่ากันก่อน: จับ L₂ หาร 2 ได้ 5x − 12y − 18 = 0<br>"
            f"<b>2) เข้าสูตรระยะเส้นขนาน:</b> d = {frac('|8 − (−18)|', '√(5² + (−12)²)')} = {frac('26', '13')} = <b>2 หน่วย</b></p>"
        ),
    },
    {
        "num": 9,
        "tag": "จุดสะท้อนข้ามเส้นตรง (แนว A-Level)",
        "body": (
            f"จงหาพิกัดของจุด {m('P′')} ซึ่งเป็น<b>ภาพสะท้อน</b>ของจุด {m('P(1, 5)')} เมื่อสะท้อนข้ามเส้นตรง {m('L : x − 2y + 4 = 0')}"
        ),
        "short_ans": "(3, 1)",
        "sol_html": (
            f"<p><b>1) เส้นตั้งฉากผ่าน P(1, 5):</b> สลับสัมประสิทธิ์ L ได้ 2x + y + k = 0 แทน (1, 5) ⇒ k = −7 คือ 2x + y = 7<br>"
            f"<b>2) หาจุดตั้งฉาก H:</b> แก้ x − 2y = −4 กับ 2x + y = 7 (คูณ 2 สมการหลังแล้วบวกได้ 5x = 10) ⇒ H(2, 3)<br>"
            f"<b>3) H เป็นจุดกึ่งกลาง PP′:</b> P′ = (2(2) − 1, 2(3) − 5) = <b>(3, 1)</b></p>"
        ),
    },
    {
        "num": 10,
        "tag": "สร้างเส้นตรงจากระยะห่าง (แนว PAT 1)",
        "body": (
            f"เส้นตรง {m('L')} ขนานกับเส้นตรง {m('3x + 4y − 5 = 0')} และอยู่ห่างจากจุด {m('Q(2, −1)')} เป็นระยะทาง {m('4')} หน่วย "
            f"จงหาสมการของเส้นตรง {m('L')} ทั้งหมดที่เป็นไปได้ (ตอบในรูปทั่วไป)"
        ),
        "short_ans": m("3x+4y+18=0, 3x+4y−22=0"),
        "sol_html": (
            f"<p><b>1) ตั้งรูปขนาน:</b> 3x + 4y + C = 0 แล้วเข้าสูตรระยะจาก Q(2, −1) เท่ากับ 4:<br>"
            f"{frac('|3(2) + 4(−1) + C|', '√(3² + 4²)')} = 4 ⇒ {frac('|2 + C|', '5')} = 4 ⇒ |C + 2| = 20 ⇒ C = 18 หรือ −22<br>"
            f"ได้ 2 เส้นคือ <b>3x + 4y + 18 = 0</b> และ <b>3x + 4y − 22 = 0</b></p>"
        ),
    },
]

PART2_QUESTIONS = [
    {
        "num": 1,
        "tag": "วงกลม · จัดกำลังสองสมบูรณ์",
        "body": (
            f"กำหนดสมการวงกลม {m('x² + y² − 6x + 8y − 11 = 0')} "
            f"จงหาพิกัดจุดศูนย์กลาง ความยาวรัศมี และพื้นที่ของวงกลมนี้ (ติดค่า {m('π')})"
        ),
        "short_ans": "C(3,−4), r=6, 36π",
        "sol_html": (
            f"<p><b>1) จัดกำลังสองสมบูรณ์:</b> (x² − 6x + 9) + (y² + 8y + 16) = 11 + 9 + 16 ⇒ (x − 3)² + (y + 4)² = 36 = 6²<br>"
            f"<b>2) อ่านค่า:</b> ศูนย์กลาง <b>C(3, −4)</b>, รัศมี <b>r = 6</b>, พื้นที่ = πr² = <b>36π ตารางหน่วย</b></p>"
        ),
    },
    {
        "num": 2,
        "tag": "วงกลม · เส้นสัมผัสวงกลม",
        "body": (
            f"วงกลมวงหนึ่งมีจุดศูนย์กลางอยู่ที่ {m('C(−2, 3)')} และ<b>สัมผัส</b>กับเส้นตรง {m('3x − 4y − 7 = 0')} "
            f"จงหาความยาวรัศมี และสมการของวงกลมในรูปมาตรฐาน"
        ),
        "short_ans": m("(x+2)²+(y−3)² = 25"),
        "sol_html": (
            f"<p><b>คอนเซปต์:</b> รัศมี r = ระยะตั้งฉากจาก C(−2, 3) ถึงเส้นสัมผัส 3x − 4y − 7 = 0<br>"
            f"r = {frac('|3(−2) − 4(3) − 7|', '√(3² + (−4)²)')} = {frac('|−25|', '5')} = 5 หน่วย ⇒ สมการคือ <b>(x + 2)² + (y − 3)² = 25</b></p>"
        ),
    },
    {
        "num": 3,
        "tag": "พาราโบลา · จัดรูปหาส่วนประกอบ",
        "body": (
            f"กำหนดสมการพาราโบลา {m('x² − 4x − 8y + 20 = 0')} "
            f"จงหาพิกัดจุดยอด พิกัดจุดโฟกัส และสมการเส้นไดเรกตริกซ์"
        ),
        "short_ans": "V(2,2), F(2,4), y=0",
        "sol_html": (
            f"<p><b>1) จัดรูป:</b> x² − 4x + 4 = 8y − 20 + 4 ⇒ (x − 2)² = 8(y − 2) (ตัวกำลังหนึ่งคือ y, 4c = 8 ⇒ c = 2 หงายขึ้น ↑)<br>"
            f"<b>2) อ่านค่า:</b> จุดยอด <b>V(2, 2)</b> | โฟกัสขยับขึ้น 2 หน่วย <b>F(2, 4)</b> | ไดเรกตริกซ์ลง 2 หน่วย <b>y = 0</b></p>"
        ),
    },
    {
        "num": 4,
        "tag": "พาราโบลา · สร้างสมการจากโฟกัส-ไดเรกตริกซ์",
        "body": (
            f"พาราโบลารูปหนึ่งมีจุดโฟกัสอยู่ที่ {m('F(−1, 3)')} และมีเส้นไดเรกตริกซ์คือเส้นตรง {m('x = 5')} "
            f"จงหาสมการพาราโบลาในรูปมาตรฐาน และความยาวลาตัสเรกตัม"
        ),
        "short_ans": m("(y−3)²=−12(x−2), LR=12"),
        "sol_html": (
            f"<p><b>1) วิเคราะห์ทิศ:</b> ไดเรกตริกซ์ x = 5 อยู่ขวาของ F(−1, 3) ⇒ ตะแคงซ้าย ←, จุดยอดอยู่กึ่งกลางคือ V(2, 3)<br>"
            f"<b>2) หาสมการ:</b> c = −1 − 2 = −3 ⇒ 4c = −12, ลาตัสเรกตัม |4c| = <b>12</b> ⇒ สมการ <b>(y − 3)² = −12(x − 2)</b></p>"
        ),
    },
    {
        "num": 5,
        "tag": "วงรี · จัดรูปทั่วไปเป็นมาตรฐาน",
        "body": (
            f"กำหนดสมการวงรี {m('9x² + 25y² − 36x + 50y − 164 = 0')} "
            f"จงหาจุดศูนย์กลาง พิกัดจุดโฟกัสทั้งสอง และความยาวแกนเอก"
        ),
        "short_ans": "C(2,−1), F(−2,−1),(6,−1), 2a=10",
        "sol_html": (
            f"<p><b>1) จัดรูป:</b> 9(x² − 4x + 4) + 25(y² + 2y + 1) = 164 + 36 + 25 = 225 ⇒ "
            f"{frac('(x − 2)²', '25')} + {frac('(y + 1)²', '9')} = 1<br>"
            f"<b>2) อ่านค่า:</b> แนวนอน (25 ใต้ x), <b>C(2, −1)</b>, a=5, b=3 ⇒ c=√(25−9)=4 • โฟกัส <b>(−2, −1), (6, −1)</b> • แกนเอก 2a = <b>10</b></p>"
        ),
    },
    {
        "num": 6,
        "tag": "วงรี · ความเยื้องศูนย์กลาง & นิยาม",
        "body": (
            f"วงรีรูปหนึ่งมีจุดยอดอยู่ที่ {m('(1, 9)')} และ {m('(1, −3)')} และมีความเยื้องศูนย์กลาง {m('e = ' + frac('2', '3'))} "
            f"จงหาสมการของวงรีนี้ในรูปมาตรฐาน และถ้าจุด {m('P')} อยู่บนวงรี จงหาค่า {m('PF₁ + PF₂')}"
        ),
        "short_ans": m(frac("(x−1)²", "20") + "+" + frac("(y−3)²", "36") + "=1, 12"),
        "sol_html": (
            f"<p><b>1) จากจุดยอด (1, 9), (1, −3):</b> ค่า x เท่ากัน ⇒ แนวตั้ง, ศูนย์กลาง (1, 3), a = {frac('9−(−3)', '2')} = 6 ⇒ a² = 36<br>"
            f"<b>2) หา b² &amp; นิยาม:</b> e = {frac('c', '6')} = {frac('2', '3')} ⇒ c = 4 ⇒ b² = 36 − 16 = 20 ⇒ "
            f"<b>{frac('(x − 1)²', '20')} + {frac('(y − 3)²', '36')} = 1</b> และ PF₁ + PF₂ = 2a = <b>12</b></p>"
        ),
    },
    {
        "num": 7,
        "tag": "ไฮเพอร์โบลา · จัดรูป (ระวังเครื่องหมายลบ)",
        "body": (
            f"กำหนดสมการไฮเพอร์โบลา {m('16x² − 9y² + 64x + 18y − 89 = 0')} "
            f"จงหาพิกัดจุดศูนย์กลาง จุดโฟกัสทั้งสอง และสมการเส้นกำกับ (Asymptotes)"
        ),
        "short_ans": "C(−2,1), F(−7,1),(3,1), y−1=±(4/3)(x+2)",
        "sol_html": (
            f"<p><b>1) ระวังดึง −9 หน้า y²!</b> 16(x² + 4x + 4) − 9(y² − 2y + 1) = 89 + 64 − 9 = 144 ⇒ "
            f"{frac('(x + 2)²', '9')} − {frac('(y − 1)²', '16')} = 1<br>"
            f"<b>2) อ่านค่า:</b> แนวนอน, <b>C(−2, 1)</b>, a=3, b=4 ⇒ c=5 • โฟกัส <b>(−7, 1), (3, 1)</b> • เส้นกำกับ <b>y − 1 = ±{frac('4', '3')}(x + 2)</b></p>"
        ),
    },
    {
        "num": 8,
        "tag": "ไฮเพอร์โบลา · สร้างสมการจากเส้นกำกับ",
        "body": (
            f"ไฮเพอร์โบลารูปหนึ่งมีจุดศูนย์กลางที่ {m('(0, 0)')} จุดยอดอยู่ที่ {m('(0, 5)')} และ {m('(0, −5)')} "
            f"และมีสมการเส้นกำกับคือ {m('y = ±' + frac('5', '12') + 'x')} จงหาสมการไฮเพอร์โบลาและพิกัดจุดโฟกัสทั้งสอง"
        ),
        "short_ans": m(frac("y²", "25") + "−" + frac("x²", "144") + "=1, (0,±13)"),
        "sol_html": (
            f"<p><b>1) แนวตั้ง:</b> จุดยอด (0, ±5) ⇒ รูป {frac('y²', 'a²')} − {frac('x²', 'b²')} = 1 โดย a = 5<br>"
            f"<b>2) เส้นกำกับแนวตั้ง</b> y = ±{frac('a', 'b')}x = ±{frac('5', '12')}x ⇒ b = 12 ⇒ c = √(5²+12²) = 13<br>"
            f"ได้สมการ <b>{frac('y²', '25')} − {frac('x²', '144')} = 1</b> และจุดโฟกัส <b>(0, 13), (0, −13)</b></p>"
        ),
    },
    {
        "num": 9,
        "tag": "โจทย์ผสม · วงรี + พาราโบลา (แนว A-Level)",
        "body": (
            f"กำหนดวงรี {m(frac('(x − 3)²', '25') + ' + ' + frac('(y + 1)²', '16') + ' = 1')} "
            f"พาราโบลารูปหนึ่งมี<b>จุดยอด</b>อยู่ที่จุดศูนย์กลางของวงรีนี้ และมี<b>จุดโฟกัส</b>อยู่ที่จุดโฟกัสทางขวาของวงรีนี้ "
            f"จงหาสมการของพาราโบลาและความยาวลาตัสเรกตัม"
        ),
        "short_ans": m("(y+1)²=12(x−3), LR=12"),
        "sol_html": (
            f"<p><b>1) จากวงรี:</b> ศูนย์กลาง (3, −1), แนวนอน, a=5, b=4 ⇒ c = √(25−16) = 3 ⇒ โฟกัสขวาคือ (6, −1)<br>"
            f"<b>2) สร้างพาราโบลา:</b> ยอด V(3, −1), โฟกัส F(6, −1) (ตะแคงขวา →, c = 3) ⇒ "
            f"<b>(y + 1)² = 12(x − 3)</b> และ LR = 4c = <b>12</b></p>"
        ),
    },
    {
        "num": 10,
        "tag": "โจทย์ผสม · ไฮเพอร์โบลา + วงกลม + ระยะจุดถึงเส้น (PAT 1)",
        "body": (
            f"กำหนดไฮเพอร์โบลา {m(frac('x²', '9') + ' − ' + frac('y²', '16') + ' = 1')} "
            f"สร้างวงกลมที่มีจุดศูนย์กลางอยู่ที่<b>จุดโฟกัสทางขวา</b>ของไฮเพอร์โบลานี้ "
            f"และมีรัศมีเท่ากับ<b>ระยะห่างจากจุดโฟกัสนั้นไปยังเส้นกำกับ</b> จงหาสมการของวงกลมนี้"
        ),
        "short_ans": m("(x − 5)² + y² = 16"),
        "sol_html": (
            f"<p><b>1) จากไฮเพอร์โบลา:</b> a=3, b=4 ⇒ c=5 ได้โฟกัสขวา F₂(5, 0) และเส้นกำกับ y = ±{frac('4', '3')}x ⇒ 4x − 3y = 0<br>"
            f"<b>2) หารัศมี:</b> r = {frac('|4(5) − 3(0)|', '√(4² + (−3)²)')} = {frac('20', '5')} = 4 <span style='color:#C94584;'>(★ ทริคลับ: ระยะโฟกัสถึงเส้นกำกับ = b เสมอ)</span><br>"
            f"ได้สมการวงกลม: <b>(x − 5)² + y² = 16</b></p>"
        ),
    },
]


# ==============================================================================
# 5. CHAPTER SPEC & BUILD
# ==============================================================================
SPEC = {
    "chapter_no": "05",
    "kicker": "คณิตศาสตร์ ม.ปลาย · บทที่ 05",
    "title_main": "เรขาคณิตวิเคราะห์<br>และภาคตัดกรวย",
    "title_accent": "(Analytic Geometry & Conic Sections)",
    "subtitle": (
        "สรุปครบจบทั้งเส้นตรงและภาคตัดกรวย 4 รูป"
        "พร้อมตารางเปรียบเทียบในหน้าเดียว แผนภาพสีพาสเทล ทริคจำไม่ให้สลับสูตร "
        "และแบบฝึกหัดใหม่เอี่ยม 20 ข้อพร้อมเฉลยละเอียดทุกขั้นตอน"
    ),
    "parts": [
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "เรขาคณิตวิเคราะห์ (จุด ความชัน เส้นตรง ระยะห่าง)",
            "toc_desc": "ระยะห่าง 2 จุด, จุดกึ่งกลาง, จุดแบ่ง m:n, ความชัน, เส้นขนาน-ตั้งฉาก และระยะจุดถึงเส้น",
            "theory_pages": [
                {
                    "title": "จุด ระยะทาง จุดแบ่ง และความชัน",
                    "toc_title": "1.1 จุด ระยะทาง จุดกึ่งกลาง และความชัน",
                    "toc_desc": "สูตรพื้นฐาน + เงื่อนไขเส้นขนาน/ตั้งฉาก + ตัวอย่าง",
                    "html": P1_THEORY_1,
                },
                {
                    "title": "สมการเส้นตรง และระยะห่างจากจุดถึงเส้น",
                    "toc_title": "1.2 สมการเส้นตรง & ระยะจากจุดถึงเส้น (+ แผนภาพ)",
                    "toc_desc": "สมการเส้นตรง 3 รูปแบบ, สูตรระยะจุดถึงเส้น, เส้นขนาน และกับดักข้อสอบ",
                    "html": P1_THEORY_2,
                },
            ],
            "questions": PART1_QUESTIONS,
            "ex_per_page": 3,
        },
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "ภาคตัดกรวย (วงกลม พาราโบลา วงรี ไฮเพอร์โบลา)",
            "toc_desc": "ตารางเปรียบเทียบ 4 รูป, จัดกำลังสองสมบูรณ์, แผนภาพ a-b-c และโจทย์ผสมแนว A-Level",
            "theory_pages": [
                {
                    "title": "ตารางเปรียบเทียบภาคตัดกรวยทั้ง 4 รูป",
                    "toc_title": "2.1 ตารางเปรียบเทียบภาคตัดกรวย 4 รูปจบในหน้าเดียว",
                    "toc_desc": "สมการมาตรฐาน, a-b-c, โฟกัส, ลาตัสเรกตัม และวิธีดูรูปทั่วไปใน 3 วิ",
                    "html": P2_THEORY_1,
                },
                {
                    "title": "วงกลม พาราโบลา & การจัดกำลังสองสมบูรณ์",
                    "toc_title": "2.2 วงกลม พาราโบลา & วิธีจัดกำลังสองสมบูรณ์",
                    "toc_desc": "ขั้นตอนจัดรูป 3 ขั้น, สูตรลัดวงกลม, ทิศพาราโบลา + ตัวอย่าง",
                    "html": P2_THEORY_2,
                },
                {
                    "title": "เจาะลึกวงรีและไฮเพอร์โบลา (+ แผนภาพ a, b, c)",
                    "toc_title": "2.3 วงรี & ไฮเพอร์โบลา (+ แผนภาพ a, b, c และจุดโฟกัส)",
                    "toc_desc": "ภาพเปรียบเทียบ a-b-c, นิยามโฟกัส และทริคหาเส้นกำกับเปลี่ยน 1 เป็น 0",
                    "html": P2_THEORY_3,
                },
            ],
            "questions": PART2_QUESTIONS,
            "ex_per_page": 3,
        },
    ],
}


if __name__ == "__main__":
    verify_all_answers()
    result = build_handout_pdf(SPEC, OUTPUT_PDF)
    print("BUILD RESULT:", result)
