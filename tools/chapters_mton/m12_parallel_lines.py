#!/usr/bin/env python3
"""
WannBreeze Math Handout ม.ต้น บทที่ 12 : เส้นขนาน (Parallel Lines)
---------------------------------------------------------------------------------
- ระดับชั้น: คณิตศาสตร์ ม.ต้น (ม.2 สสวท.)
- 2 ส่วน (4 หน้าเนื้อหา + แบบฝึกหัด 20 ข้อ + เฉลยคำตอบย่อ + เฉลยแบบละเอียด)
- ตรวจคำตอบทุกข้อและตัวอย่างด้วย Python assert 100%
- โทนสี Pastel Pink & Sky-Blue ผ่าน wannbreeze_handout_engine.py
"""
import os
import sys
from fractions import Fraction

TOOLS_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from wannbreeze_handout_engine import build_handout_pdf, frac, m

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/ม.ต้น/WannBreeze_มต้น_บทที่12_เส้นขนาน.pdf"


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL WORKED EXAMPLES + ALL 20 QUESTIONS)
# ==============================================================================
def verify_all_math():
    # --- Worked Examples ---
    # Ex 1: AB // CD, transversal cuts forming interior same-side angles (3x + 12) and (2x + 18)
    # 5x + 30 = 180 -> x = 30 -> angles 102 and 78
    x_ex1 = Fraction(180 - 30, 5)
    assert x_ex1 == 30
    assert (3 * x_ex1 + 12) == 102 and (2 * x_ex1 + 18) == 78 and 102 + 78 == 180

    # Ex 2: Check parallel: (1) same-side interior 112 and 68 -> sum 180 (parallel)
    #                       (2) alternate interior 74 and 76 -> not equal (not parallel)
    assert 112 + 68 == 180
    assert 74 != 76

    # Ex 3: AB // CD, corresponding angles (5x - 20) and (3x + 28) -> 2x = 48 -> x = 24, angle = 100, supplement = 80
    x_ex3 = Fraction(28 + 20, 5 - 3)
    assert x_ex3 == 24
    ang_ex3 = 5 * x_ex3 - 20
    assert ang_ex3 == 100 and (3 * x_ex3 + 28) == 100 and 180 - ang_ex3 == 80

    # Ex 4: Triangle ABC, DE // BC, angle A = 50, angle ADE = 64 -> angle B = 64, angle C = 66, ext at C = 114
    ang_c_ex4 = 180 - 50 - 64
    assert ang_c_ex4 == 66
    assert 50 + 64 == 114 and 180 - ang_c_ex4 == 114

    # Ex 5: Zigzag 2 bends: AB // CD, right-pointing 28 and 68; left-pointing 72 and c
    # 28 + 68 = 72 + c -> c = 24
    c_ex5 = (28 + 68) - 72
    assert c_ex5 == 24
    # Step-by-step parallel line check:
    # Bend 1 (left 72): upper = 28 -> lower = 72 - 28 = 44
    # Bend 2 (right 68): upper = 44 -> lower = 68 - 44 = 24 -> alternate at C = 24
    assert 72 - 28 == 44 and 68 - 44 == 24

    # --- Part 1: Q1 - Q10 ---
    # Q1: AB // CD, angle = 68 -> alternate interior = 68, same-side interior = 112
    assert 180 - 68 == 112

    # Q2: Same-side interior angles (2x + 15) and (3x - 35) -> 5x - 20 = 180 -> x = 40
    # Angles: 95 and 85
    x2 = Fraction(180 + 20, 5)
    assert x2 == 40
    assert (2 * x2 + 15) == 95 and (3 * x2 - 35) == 85 and 95 + 85 == 180

    # Q3: Corresponding angles (4x - 18) and (2x + 32) -> 2x = 50 -> x = 25, angle = 82
    x3 = Fraction(32 + 18, 4 - 2)
    assert x3 == 25
    assert (4 * x3 - 18) == 82 and (2 * x3 + 32) == 82

    # Q4: Parallel test: (1) 124 + 56 = 180 (parallel); (2) 83 != 87 (not parallel); (3) 65 + 115 = 180 (parallel)
    assert 124 + 56 == 180
    assert 83 != 87
    assert 65 + 115 == 180

    # Q5: Same-side interior in ratio 4 : 5 -> 4k + 5k = 180 -> k = 20 -> 80 and 100, diff = 20
    k5 = Fraction(180, 4 + 5)
    assert k5 == 20 and 4 * k5 == 80 and 5 * k5 == 100 and (5 * k5 - 4 * k5) == 20

    # Q6: AB // CD, transversal EF cuts AB at P and CD at Q. Angle APQ = 116.
    # Ray PR bisects angle BPQ? Let's check: angle BPQ = 180 - 116 = 64, bisector gives 32.
    # Let's make it super clear: angle BPQ = 124, so angle DQP = 56, angle PQD = 56, angle CQP = 124.
    # Ray PR bisects angle BPQ (124/2 = 62) and meets CD at R. Find angle PRD (same-side interior with angle BPR = 62) -> 118, and angle PRC (alternate to BPR) = 62.
    ang_bpq6 = 124
    ang_bpr6 = Fraction(ang_bpq6, 2)
    assert ang_bpr6 == 62
    assert 180 - ang_bpr6 == 118

    # Q7: Parallelogram ABCD: angle A = (3x + 10), angle B = (5x - 30) -> 8x - 20 = 180 -> x = 25
    # angle A = 85, angle B = 95, angle C = 85
    x7 = Fraction(180 + 20, 8)
    assert x7 == 25
    a7, b7 = 3 * x7 + 10, 5 * x7 - 30
    assert a7 == 85 and b7 == 95 and a7 + b7 == 180

    # Q8: Trapezoid ABCD with AB // CD, angle A = 74, angle B = 118 -> D = 106, C = 62
    d8, c8 = 180 - 74, 180 - 118
    assert d8 == 106 and c8 == 62 and (74 + 118 + d8 + c8) == 360

    # Q9: AB // CD, alternate interior: 3x + y = 115; same-side interior with 115: 2x - y = 65
    # Add equations: 5x = 180 -> x = 36, y = 115 - 108 = 7
    x9 = Fraction(115 + 65, 5)
    y9 = 115 - 3 * x9
    assert x9 == 36 and y9 == 7
    assert 3 * x9 + y9 == 115 and 2 * x9 - y9 == 65 and 115 + 65 == 180

    # Q10: L1 // L2 // L3 cut by transversal t:
    # corresponding angles on L1 and L2: (2x + 10) = (3x - 25) -> x = 35, angle = 80
    # same-side interior between L2 and L3: y = 180 - 80 = 100 -> x + y = 135
    x10 = 10 + 25
    ang10 = 2 * x10 + 10
    y10 = 180 - ang10
    assert x10 == 35 and ang10 == 80 and (3 * x10 - 25) == 80 and y10 == 100 and x10 + y10 == 135

    # --- Part 2: Q11 - Q20 ---
    # Q11: Triangle ABC: A = 48, B = 75 -> C = 57, ext at C = 123
    c11 = 180 - 48 - 75
    ext11 = 48 + 75
    assert c11 == 57 and ext11 == 123 and c11 + ext11 == 180

    # Q12: Triangle ABC: ext at C = 132, A = 54 -> B = 78, interior C = 48
    b12 = 132 - 54
    c12 = 180 - 132
    assert b12 == 78 and c12 == 48 and 54 + b12 + c12 == 180

    # Q13: Triangle PQR: P = 2x + 10, Q = 3x - 5, ext at R = 6x - 15 -> 5x + 5 = 6x - 15 -> x = 20
    # P = 50, Q = 55, ext R = 105, int R = 75
    x13 = 5 + 15
    p13, q13, ext_r13 = 2 * x13 + 10, 3 * x13 - 5, 6 * x13 - 15
    assert x13 == 20 and p13 == 50 and q13 == 55 and ext_r13 == 105 and p13 + q13 == ext_r13

    # Q14: Triangle ABC, DE // BC (D on AB, E on AC), angle ADE = 62, angle C = 53 -> AED = 53, B = 62, A = 65
    a14 = 180 - 62 - 53
    assert a14 == 65

    # Q15: Isosceles triangle ABC (AB = AC), line through A parallel to BC forms alternate angle 52 with AB
    # -> base angles B = C = 52 -> vertex angle BAC = 76
    bac15 = 180 - 2 * 52
    assert bac15 == 76

    # Q16: M-shape bend: AB // CD, point E between them, angle BAE = 38, angle DCE = 47 -> angle AEC = 85
    assert 38 + 47 == 85

    # Q17: C-shape obtuse bend: AB // CD, point E between them, angle BAE = 124, angle DCE = 131
    # Auxiliary parallel ray left from E: (180 - 124) + (180 - 131) = 56 + 49 = 105 (or 360 - 124 - 131 = 105)
    aec17 = (180 - 124) + (180 - 131)
    assert aec17 == 105 and 124 + 131 + aec17 == 360

    # Q18: M-shape with variable: BAE = 2x + 12, DCE = 3x - 8, AEC = 104 -> 5x + 4 = 104 -> x = 20, BAE = 52
    x18 = Fraction(104 - 4, 5)
    bae18 = 2 * x18 + 12
    dce18 = 3 * x18 - 8
    assert x18 == 20 and bae18 == 52 and dce18 == 52 and bae18 + dce18 == 104

    # Q19: Zigzag 2 bends: AB // CD, right-pointing 34 and 75; left-pointing 82 and C -> C = 27
    c19 = (34 + 75) - 82
    assert c19 == 27
    # Auxiliary lines check:
    assert 82 - 34 == 48 and 75 - 48 == 27

    # Q20: AB // CD, transversal EF cuts at P and Q. Bisectors of same-side interior BPQ and DQP meet at R.
    # Angle PRQ = 90 always. When BPQ = 114 -> QPR = 57, DQP = 66 -> PQR = 33, PRQ = 180 - 57 - 33 = 90.
    bpq20 = 114
    dqp20 = 180 - bpq20
    qpr20 = Fraction(bpq20, 2)
    pqr20 = Fraction(dqp20, 2)
    prq20 = 180 - qpr20 - pqr20
    assert dqp20 == 66 and qpr20 == 57 and pqr20 == 33 and prq20 == 90


# ==============================================================================
# 2. INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE, ZERO OVERLAPPING LABELS)
# ==============================================================================
SVG_PARALLEL_ZUF = """
<svg viewBox="0 0 640 202" width="100%" height="190" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <defs>
    <marker id="arr-p" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
      <path d="M 1 2 L 8 5 L 1 8 z" fill="#94A3B8"/>
    </marker>
  </defs>

  <!-- Panel 1: Alternate Interior Angles (Z) -->
  <rect x="4" y="4" width="204" height="194" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>
  <rect x="16" y="13" width="180" height="22" rx="11" fill="#FFF0F6" stroke="#F9A8D4" stroke-width="1"/>
  <text x="106" y="27.5" text-anchor="middle" font-size="11" font-weight="800" fill="#BE3B78">1. มุมแย้ง (ทรงตัว Z)</text>

  <!-- Parallel lines -->
  <line x1="22" y1="68" x2="190" y2="68" stroke="#94A3B8" stroke-width="1.6"/>
  <line x1="22" y1="140" x2="190" y2="140" stroke="#94A3B8" stroke-width="1.6"/>
  <!-- Parallel arrows -->
  <polyline points="172,64 179,68 172,72" fill="none" stroke="#64748B" stroke-width="1.5"/>
  <polyline points="172,136 179,140 172,144" fill="none" stroke="#64748B" stroke-width="1.5"/>
  <!-- Transversal -->
  <line x1="142" y1="44" x2="72" y2="164" stroke="#64748B" stroke-width="1.6"/>
  <!-- Highlighted Z path: (36,68) -> (128,68) -> (86,140) -> (176,140) -->
  <polyline points="36,68 128,68 86,140 176,140" fill="none" stroke="#E05A9A" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
  <!-- Angle arcs at P(128,68) and Q(86,140) -->
  <path d="M 106 68 A 22 22 0 0 0 117 87" fill="#FCE7F3" stroke="#E05A9A" stroke-width="1.8"/>
  <path d="M 108 140 A 22 22 0 0 0 97 121" fill="#FCE7F3" stroke="#E05A9A" stroke-width="1.8"/>
  <text x="95" y="88" text-anchor="middle" font-size="12.5" font-weight="800" fill="#BE3B78">a</text>
  <text x="119" y="130" text-anchor="middle" font-size="12.5" font-weight="800" fill="#BE3B78">b</text>
  <text x="106" y="184" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1E293B">a = b (ขนาดเท่ากัน)</text>

  <!-- Panel 2: Same-Side Interior Angles (U) -->
  <rect x="218" y="4" width="204" height="194" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>
  <rect x="230" y="13" width="180" height="22" rx="11" fill="#EBF6FF" stroke="#93C5FD" stroke-width="1"/>
  <text x="320" y="27.5" text-anchor="middle" font-size="10.5" font-weight="800" fill="#1D6FA5">2. มุมภายในข้างเดียวกัน (ตัว U)</text>

  <!-- Parallel lines -->
  <line x1="236" y1="68" x2="404" y2="68" stroke="#94A3B8" stroke-width="1.6"/>
  <line x1="236" y1="140" x2="404" y2="140" stroke="#94A3B8" stroke-width="1.6"/>
  <polyline points="248,64 255,68 248,72" fill="none" stroke="#64748B" stroke-width="1.5"/>
  <polyline points="248,136 255,140 248,144" fill="none" stroke="#64748B" stroke-width="1.5"/>
  <!-- Transversal from (292,44) to (332,164): at y=68 -> x=300; at y=140 -> x=324 -->
  <line x1="292" y1="44" x2="332" y2="164" stroke="#64748B" stroke-width="1.6"/>
  <!-- Highlighted U path -->
  <polyline points="392,68 300,68 324,140 392,140" fill="none" stroke="#3B9EE3" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/>
  <!-- Angle arcs at P(300,68) and Q(324,140) -->
  <path d="M 322 68 A 22 22 0 0 1 307 89" fill="#FCE7F3" stroke="#E05A9A" stroke-width="1.8"/>
  <path d="M 344 140 A 20 20 0 0 0 318 121" fill="#E0F2FE" stroke="#3B9EE3" stroke-width="1.8"/>
  <text x="331" y="88" text-anchor="middle" font-size="12.5" font-weight="800" fill="#BE3B78">c</text>
  <text x="348" y="123" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1D6FA5">d</text>
  <text x="320" y="184" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1E293B">c + d = 180°</text>

  <!-- Panel 3: Corresponding Angles (F) -->
  <rect x="432" y="4" width="204" height="194" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>
  <rect x="444" y="13" width="180" height="22" rx="11" fill="#FFF0F6" stroke="#F9A8D4" stroke-width="1"/>
  <text x="534" y="27.5" text-anchor="middle" font-size="10.8" font-weight="800" fill="#BE3B78">3. มุมภายนอก–ภายใน (ตัว F)</text>

  <!-- Parallel lines -->
  <line x1="450" y1="74" x2="618" y2="74" stroke="#94A3B8" stroke-width="1.6"/>
  <line x1="450" y1="142" x2="618" y2="142" stroke="#94A3B8" stroke-width="1.6"/>
  <polyline points="462,70 469,74 462,78" fill="none" stroke="#64748B" stroke-width="1.5"/>
  <polyline points="462,138 469,142 462,146" fill="none" stroke="#64748B" stroke-width="1.5"/>
  <!-- Transversal from (548,44) to (480,164): dx=-68, dy=120 -> at y=74 (t=0.25) x=531; at y=142 (t=0.817) x=492.5 -->
  <line x1="548" y1="44" x2="480" y2="164" stroke="#64748B" stroke-width="1.6"/>
  <!-- Highlighted F-like arms -->
  <line x1="531" y1="74" x2="606" y2="74" stroke="#3B9EE3" stroke-width="3" stroke-linecap="round"/>
  <line x1="492.5" y1="142" x2="582" y2="142" stroke="#3B9EE3" stroke-width="3" stroke-linecap="round"/>
  <line x1="548" y1="44" x2="492.5" y2="142" stroke="#3B9EE3" stroke-width="3" stroke-linecap="round"/>
  <!-- Acute top-right angle arcs at P(531,74) and Q(492.5,142) -->
  <path d="M 553 74 A 22 22 0 0 0 542 55" fill="#E0F2FE" stroke="#3B9EE3" stroke-width="1.8"/>
  <path d="M 514.5 142 A 22 22 0 0 0 503.5 123" fill="#E0F2FE" stroke="#3B9EE3" stroke-width="1.8"/>
  <text x="562" y="64" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1D6FA5">e</text>
  <text x="524" y="131" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1D6FA5">f</text>
  <text x="534" y="184" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1E293B">e = f (มุมสมนัยเท่ากัน)</text>
</svg>
"""

SVG_TRIANGLE_EXT = """
<svg viewBox="0 0 640 184" width="100%" height="174" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <!-- Left Panel: Proof of Triangle Angle Sum via Parallel Line -->
  <rect x="4" y="4" width="308" height="176" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>
  <text x="158" y="23" text-anchor="middle" font-size="11.2" font-weight="800" fill="#1D6FA5">ผลบวกมุมภายใน △ABC = 180° (ใช้เส้นขนานช่วย)</text>

  <!-- Auxiliary parallel line DE through A(156,52) -->
  <line x1="42" y1="52" x2="274" y2="52" stroke="#3B9EE3" stroke-width="2" stroke-dasharray="6,4"/>
  <polyline points="254,48 261,52 254,56" fill="none" stroke="#3B9EE3" stroke-width="1.6"/>
  <text x="34" y="56" text-anchor="end" font-size="10.5" font-weight="700" fill="#1D6FA5">D</text>
  <text x="282" y="56" text-anchor="start" font-size="10.5" font-weight="700" fill="#1D6FA5">E</text>

  <!-- Triangle ABC: A(156,52), B(72,146), C(244,146) -->
  <polygon points="156,52 72,146 244,146" fill="#F8FAFC" stroke="#334155" stroke-width="2" stroke-linejoin="round"/>
  <polyline points="222,142 229,146 222,150" fill="none" stroke="#3B9EE3" stroke-width="1.6"/>

  <!-- Angle arcs at A: left alpha, middle gamma, right beta -->
  <path d="M 132 52 A 24 24 0 0 0 140 70" fill="#FCE7F3" stroke="#E05A9A" stroke-width="1.6"/>
  <path d="M 140 70 A 24 24 0 0 0 172 70" fill="#F1F5F9" stroke="#64748B" stroke-width="1.5"/>
  <path d="M 172 70 A 24 24 0 0 0 180 52" fill="#E0F2FE" stroke="#3B9EE3" stroke-width="1.6"/>

  <!-- Base angle arcs at B and C -->
  <path d="M 96 146 A 24 24 0 0 0 88 128" fill="#FCE7F3" stroke="#E05A9A" stroke-width="1.6"/>
  <path d="M 228 128 A 24 24 0 0 0 220 146" fill="#E0F2FE" stroke="#3B9EE3" stroke-width="1.6"/>

  <!-- Vertex & angle labels -->
  <text x="156" y="42" text-anchor="middle" font-size="11" font-weight="800" fill="#1E293B">A</text>
  <text x="61" y="152" text-anchor="middle" font-size="11" font-weight="800" fill="#1E293B">B</text>
  <text x="255" y="152" text-anchor="middle" font-size="11" font-weight="800" fill="#1E293B">C</text>

  <text x="122" y="67" text-anchor="middle" font-size="11.5" font-weight="800" fill="#BE3B78">a</text>
  <text x="156" y="84" text-anchor="middle" font-size="11.5" font-weight="800" fill="#475569">c</text>
  <text x="190" y="67" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1D6FA5">b</text>
  <text x="103" y="139" text-anchor="middle" font-size="11.5" font-weight="800" fill="#BE3B78">a</text>
  <text x="213" y="139" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1D6FA5">b</text>

  <text x="158" y="170" text-anchor="middle" font-size="11" font-weight="800" fill="#334155">มุมแย้งเท่ากัน → a + c + b = 180°</text>

  <!-- Right Panel: Exterior Angle Theorem -->
  <rect x="328" y="4" width="308" height="176" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>
  <text x="482" y="23" text-anchor="middle" font-size="11.2" font-weight="800" fill="#BE3B78">ทฤษฎีบทมุมภายนอกของรูปสามเหลี่ยม</text>

  <!-- Triangle P(424,52), Q(364,146), R(496,146) extended to S(606,146) -->
  <polygon points="424,52 364,146 496,146" fill="#F8FAFC" stroke="#334155" stroke-width="2" stroke-linejoin="round"/>
  <line x1="496" y1="146" x2="604" y2="146" stroke="#E05A9A" stroke-width="2.4" stroke-linecap="round"/>

  <!-- Interior arcs at P and Q -->
  <path d="M 412 71 A 22 22 0 0 0 437 70" fill="#E0F2FE" stroke="#3B9EE3" stroke-width="1.8"/>
  <path d="M 386 146 A 22 22 0 0 0 376 127" fill="#E0F2FE" stroke="#3B9EE3" stroke-width="1.8"/>
  <!-- Interior arc at R (subtle) -->
  <path d="M 484 130 A 20 20 0 0 0 476 146" fill="#F1F5F9" stroke="#94A3B8" stroke-width="1.4"/>
  <!-- Exterior arc at R (pink) -->
  <path d="M 522 146 A 26 26 0 0 0 480 125" fill="#FCE7F3" stroke="#E05A9A" stroke-width="2"/>

  <!-- Labels -->
  <text x="424" y="43" text-anchor="middle" font-size="11" font-weight="800" fill="#1E293B">P</text>
  <text x="353" y="151" text-anchor="middle" font-size="11" font-weight="800" fill="#1E293B">Q</text>
  <text x="496" y="160" text-anchor="middle" font-size="11" font-weight="800" fill="#1E293B">R</text>
  <text x="612" y="150" text-anchor="start" font-size="11" font-weight="800" fill="#BE3B78">S</text>

  <text x="424" y="85" text-anchor="middle" font-size="12" font-weight="800" fill="#1D6FA5">a</text>
  <text x="394" y="139" text-anchor="middle" font-size="12" font-weight="800" fill="#1D6FA5">b</text>
  <text x="469" y="140" text-anchor="middle" font-size="10.5" font-weight="700" fill="#64748B">c</text>

  <rect x="524" y="106" width="84" height="24" rx="6" fill="#FFF0F6" stroke="#F472B6" stroke-width="1.2"/>
  <text x="566" y="122" text-anchor="middle" font-size="11.5" font-weight="800" fill="#BE3B78">x = a + b</text>

  <text x="482" y="172" text-anchor="middle" font-size="10.8" font-weight="800" fill="#334155">มุมภายนอก PRS = มุม P + มุม Q</text>
</svg>
"""

SVG_ZIGZAG_PARALLEL = """
<svg viewBox="0 0 640 198" width="100%" height="186" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <!-- Left Panel: Single Bend (M-shape) with Auxiliary Parallel Line -->
  <rect x="4" y="4" width="308" height="190" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>
  <text x="158" y="23" text-anchor="middle" font-size="11.2" font-weight="800" fill="#BE3B78">1. หักมุม 1 รอยพับ (ลากเส้นขนานผ่านจุด E)</text>

  <!-- Parallel lines AB & CD -->
  <line x1="28" y1="48" x2="288" y2="48" stroke="#334155" stroke-width="2"/>
  <line x1="28" y1="156" x2="288" y2="156" stroke="#334155" stroke-width="2"/>
  <polyline points="262,44 269,48 262,52" fill="none" stroke="#334155" stroke-width="1.6"/>
  <polyline points="262,152 269,156 262,160" fill="none" stroke="#334155" stroke-width="1.6"/>
  <text x="22" y="52" text-anchor="end" font-size="10.5" font-weight="700" fill="#334155">A</text>
  <text x="294" y="52" text-anchor="start" font-size="10.5" font-weight="700" fill="#334155">B</text>
  <text x="22" y="160" text-anchor="end" font-size="10.5" font-weight="700" fill="#334155">C</text>
  <text x="294" y="160" text-anchor="start" font-size="10.5" font-weight="700" fill="#334155">D</text>

  <!-- Auxiliary parallel line through E(194, 102) -->
  <line x1="46" y1="102" x2="278" y2="102" stroke="#3B9EE3" stroke-width="2" stroke-dasharray="6,4"/>
  <polyline points="256,98 263,102 256,106" fill="none" stroke="#3B9EE3" stroke-width="1.6"/>

  <!-- Bent segments P(92,48) -> E(194,102) -> Q(100,156) -->
  <polyline points="92,48 194,102 100,156" fill="none" stroke="#E05A9A" stroke-width="2.6" stroke-linejoin="round"/>
  <circle cx="194" cy="102" r="3.2" fill="#BE3B78"/>
  <text x="206" y="96" text-anchor="start" font-size="11.5" font-weight="800" fill="#BE3B78">E</text>

  <!-- Angle arcs: top alpha at P(92,48) and upper E; bottom beta at Q(100,156) and lower E -->
  <path d="M 118 48 A 26 26 0 0 1 115 60" fill="#FCE7F3" stroke="#E05A9A" stroke-width="1.6"/>
  <path d="M 168 102 A 26 26 0 0 1 171 90" fill="#FCE7F3" stroke="#E05A9A" stroke-width="1.6"/>
  <path d="M 126 156 A 26 26 0 0 0 123 143" fill="#E0F2FE" stroke="#3B9EE3" stroke-width="1.6"/>
  <path d="M 168 102 A 26 26 0 0 0 171 115" fill="#E0F2FE" stroke="#3B9EE3" stroke-width="1.6"/>

  <text x="132" y="62" text-anchor="middle" font-size="11.5" font-weight="800" fill="#BE3B78">α</text>
  <text x="155" y="96" text-anchor="middle" font-size="11.5" font-weight="800" fill="#BE3B78">α</text>
  <text x="138" y="149" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1D6FA5">β</text>
  <text x="155" y="117" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1D6FA5">β</text>

  <text x="158" y="182" text-anchor="middle" font-size="11" font-weight="800" fill="#1E293B">มุม E (ฝั่งซ้าย) = α + β</text>

  <!-- Right Panel: Double Zigzag (Left sum = Right sum) -->
  <rect x="328" y="4" width="308" height="190" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>
  <text x="482" y="23" text-anchor="middle" font-size="11.2" font-weight="800" fill="#1D6FA5">2. เส้นซิกแซกหลายรอยพับ (ชี้ซ้าย = ชี้ขวา)</text>

  <!-- Top & bottom parallel lines -->
  <line x1="350" y1="42" x2="612" y2="42" stroke="#334155" stroke-width="2"/>
  <line x1="350" y1="162" x2="612" y2="162" stroke="#334155" stroke-width="2"/>
  <polyline points="590,38 597,42 590,46" fill="none" stroke="#334155" stroke-width="1.6"/>
  <polyline points="590,158 597,162 590,166" fill="none" stroke="#334155" stroke-width="1.6"/>

  <!-- Two dashed auxiliary parallel lines at y=82 and y=122 -->
  <line x1="364" y1="82" x2="600" y2="82" stroke="#93C5FD" stroke-width="1.6" stroke-dasharray="5,4"/>
  <line x1="364" y1="122" x2="600" y2="122" stroke="#93C5FD" stroke-width="1.6" stroke-dasharray="5,4"/>

  <!-- Zigzag: P(434,42) -> E(516,82) -> F(436,122) -> Q(522,162) -->
  <polyline points="434,42 516,82 436,122 522,162" fill="none" stroke="#334155" stroke-width="2.4" stroke-linejoin="round"/>
  <circle cx="516" cy="82" r="3" fill="#1D6FA5"/>
  <circle cx="436" cy="122" r="3" fill="#BE3B78"/>

  <!-- Pink angles pointing RIGHT: a at P(434,42), c at F(436,122) -->
  <path d="M 460 42 A 26 26 0 0 1 457 53" fill="#FCE7F3" stroke="#E05A9A" stroke-width="1.8"/>
  <path d="M 457 111 A 24 24 0 0 1 457 132" fill="#FCE7F3" stroke="#E05A9A" stroke-width="1.8"/>
  <text x="473" y="56" text-anchor="middle" font-size="11.5" font-weight="800" fill="#BE3B78">a</text>
  <text x="471" y="126" text-anchor="middle" font-size="11.5" font-weight="800" fill="#BE3B78">c</text>

  <!-- Sky-Blue angles pointing LEFT: b at E(516,82), d at Q(522,162) -->
  <path d="M 495 72 A 24 24 0 0 0 495 92" fill="#E0F2FE" stroke="#3B9EE3" stroke-width="1.8"/>
  <path d="M 496 162 A 26 26 0 0 1 499 151" fill="#E0F2FE" stroke="#3B9EE3" stroke-width="1.8"/>
  <text x="481" y="86" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1D6FA5">b</text>
  <text x="482" y="156" text-anchor="middle" font-size="11.5" font-weight="800" fill="#1D6FA5">d</text>

  <!-- Legend pills -->
  <text x="482" y="182" text-anchor="middle" font-size="11" font-weight="800" fill="#1E293B">ชี้ซ้าย (b + d) = ชี้ขวา (a + c)</text>
</svg>
"""


# ==============================================================================
# 3. CHAPTER SPECIFICATION
# ==============================================================================
SPEC = {
    "chapter_no": "12",
    "kicker": "คณิตศาสตร์ ม.ต้น · บทที่ 12",
    "title_main": "เส้นขนาน",
    "title_accent": "(Parallel Lines)",
    "subtitle": "สรุปครบสมบัติเส้นขนาน มุมแย้ง มุมภายในบนข้างเดียวกันของเส้นตัด มุมภายนอก–มุมภายใน การตรวจสอบการขนาน เส้นขนานกับรูปสามเหลี่ยม ทฤษฎีบทมุมภายนอก และเทคนิคลากเส้นขนานช่วยแก้โจทย์เส้นหักมุม พร้อมแบบฝึกหัด 20 ข้อและเฉลยละเอียด",
    "parts": [
        # ======================================================================
        # PART 1
        # ======================================================================
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "มุมแย้ง มุมภายในบนข้างเดียวกันของเส้นตัด และมุมภายนอก–มุมภายใน",
            "toc_desc": "บทนิยามเส้นขนาน สมบัติตัว Z, U, F บทกลับตรวจสอบเส้นขนาน และการตั้งสมการหามุม",
            "theory_pages": [
                {
                    "title": "บทนิยามเส้นขนาน และสมบัติ 3 แบบเมื่อเส้นตรงตัดเส้นขนาน",
                    "toc_title": "1.1 บทนิยามเส้นขนาน และสมบัติตัว Z, U, F",
                    "toc_desc": "มุมแย้งเท่ากัน มุมภายในข้างเดียวกันรวม 180° และมุมภายนอก–มุมภายในเท่ากัน",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
                      <h2 class="ch-title">มุมแย้ง มุมภายในข้างเดียวกัน และมุมภายนอก–มุมภายใน</h2>
                      <p class="ch-lead">ทำความเข้าใจสมบัติพื้นฐานทั้ง 3 รูปแบบเมื่อมีเส้นตรงเส้นหนึ่งตัดเส้นขนาน พร้อมวิธีมองรูปตัว Z, ตัว U และตัว F ให้แม่นยำ</p>
                    </div>

                    <div class="sub-h3">1. บทนิยามของเส้นขนาน และเส้นตัด</div>
                    <p class="prose">
                      เส้นตรงสองเส้นที่อยู่บนระนาบเดียวกันจะ <b>ขนานกัน</b> (เขียนแทนด้วยสัญลักษณ์ {m("AB // CD")})
                      ก็ต่อเมื่อเส้นตรงทั้งสองเส้นนั้นไม่ตัดกัน หรือมีระยะห่างระหว่างเส้นตรงทั้งสองเท่ากันตลอดแนว
                      เมื่อมีเส้นตรงอีกเส้นหนึ่งมาตัดเส้นขนานทั้งสอง เราเรียกเส้นนั้นว่า <b>เส้นตัด (Transversal)</b> ซึ่งจะทำให้เกิดมุมทั้งหมด 8 มุมที่สัมพันธ์กันเป็นคู่ๆ
                    </p>
                    {SVG_PARALLEL_ZUF}

                    <div class="sub-h3">2. สรุปสมบัติ 3 คู่มุมหลักที่ต้องใช้ตลอดบท</div>
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th style="width:26%;">ชนิดของคู่มุม</th>
                          <th style="width:18%;">วิธีสังเกต</th>
                          <th style="width:24%;">ความสัมพันธ์เมื่อขนาน</th>
                          <th style="width:32%;">ข้อสังเกตสำคัญ</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>มุมแย้ง (Alternate Angles)</b></td>
                          <td>ทรงตัว <b>Z</b></td>
                          <td><b>ขนาดเท่ากัน</b> ({m("a = b")})</td>
                          <td>อยู่คนละฝั่งของเส้นตัด และอยู่ระหว่างเส้นขนาน</td>
                        </tr>
                        <tr>
                          <td><b>มุมภายในบนข้างเดียวกันของเส้นตัด</b></td>
                          <td>ทรงตัว <b>U</b></td>
                          <td><b>รวมกันได้ {m("180°")}</b> ({m("c + d = 180°")})</td>
                          <td>อยู่ฝั่งเดียวกันของเส้นตัด ระหว่างเส้นขนานทั้งสอง</td>
                        </tr>
                        <tr>
                          <td><b>มุมภายนอกและมุมภายใน (มุมสมนัย)</b></td>
                          <td>ทรงตัว <b>F</b></td>
                          <td><b>ขนาดเท่ากัน</b> ({m("e = f")})</td>
                          <td>อยู่ฝั่งเดียวกันของเส้นตัด และอยู่ในตำแหน่งเดียวกัน</td>
                        </tr>
                      </tbody>
                    </table>

                    <div class="warn-strip">
                      <b>จุดที่มักพลาดในห้องสอบ:</b> (1) อย่าจำสลับระหว่างตัว <b>Z</b> (เท่ากัน) กับตัว <b>U</b> (บวกกันได้ {m("180°")}) &nbsp;|&nbsp;
                      (2) สมบัติทั้ง 3 ข้อใช้ได้ <b>เฉพาะเมื่อโจทย์กำหนดว่าเส้นตรงขนานกัน</b> เท่านั้น &nbsp;|&nbsp;
                      (3) อย่าลืมใช้ <b>มุมตรงข้ามเท่ากัน</b> และ <b>มุมบนเส้นตรงรวมได้ {m("180°")}</b> ช่วยย้ายมุมไปหาตำแหน่งที่ต้องการ
                    </div>
                    """,
                },
                {
                    "title": "บทกลับการตรวจสอบเส้นขนาน และตัวอย่างการตั้งสมการหามุม",
                    "toc_title": "1.2 บทกลับการตรวจสอบเส้นขนาน และการตั้งสมการหามุม",
                    "toc_desc": "เงื่อนไขพิสูจน์ว่าเส้นตรงขนานกันหรือไม่ พร้อมตัวอย่างแก้สมการหาค่าตัวแปร",
                    "html": f"""
                    <div class="sub-h3">3. บทกลับ: วิธีตรวจสอบว่าเส้นตรงสองเส้นขนานกันหรือไม่</div>
                    <p class="prose">
                      ถ้ามีเส้นตรงเส้นหนึ่งตัดเส้นตรงคู่หนึ่ง แล้วพบว่า <b>ข้อใดข้อหนึ่ง</b> ต่อไปนี้เป็นจริง จะสรุปได้ทันทีว่าเส้นตรงคู่นั้นขนานกัน
                    </p>
                    <div class="three-col">
                      <div class="mini-rule">
                        <span class="mr-badge">เงื่อนไขที่ 1</span>
                        <div class="mr-title">มุมแย้งเท่ากัน</div>
                        <p>ถ้ามุมแย้งคู่ใดคู่หนึ่งมีขนาดเท่ากัน เส้นตรงคู่นั้นขนานกัน</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">เงื่อนไขที่ 2</span>
                        <div class="mr-title">มุมภายในรวมได้ 180°</div>
                        <p>ถ้ามุมภายในบนข้างเดียวกันของเส้นตัดบวกกันได้ {m("180°")} เส้นตรงคู่นั้นขนานกัน</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">เงื่อนไขที่ 3</span>
                        <div class="mr-title">มุมสมนัยเท่ากัน</div>
                        <p>ถ้ามุมภายนอกและมุมภายในบนข้างเดียวกันของเส้นตัดเท่ากัน เส้นตรงคู่นั้นขนานกัน</p>
                      </div>
                    </div>

                    <div class="sub-h3">4. ตัวอย่างการแก้โจทย์เส้นขนานและตั้งสมการ</div>
                    <div class="two-col">
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 1 · มุมภายในบนข้างเดียวกัน</div>
                        <p class="ex-q">กำหนด {m("AB // CD")} มีเส้นตัดทำให้เกิดมุมภายในบนข้างเดียวกันขนาด {m("(3x + 12)°")} และ {m("(2x + 18)°")} จงหาค่า {m("x")} และขนาดของทั้งสองมุม</p>
                        <div class="ex-sol">
                          มุมภายในบนข้างเดียวกันรวมได้ {m("180°")}:<br>
                          {m("(3x + 12) + (2x + 18) = 180")}<br>
                          {m("5x + 30 = 180")} → {m("5x = 150")} → {m("x = 30")}<br>
                          แทนค่าได้สองมุมคือ {m("3(30)+12 = 102°")} และ {m("2(30)+18 = 78°")}
                          <div class="ans-highlight">ตอบ x = 30, สองมุมคือ 102° และ 78°</div>
                        </div>
                      </div>
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 2 · ตรวจสอบการขนานกัน</div>
                        <p class="ex-q">เส้นตรงเส้นหนึ่งตัดเส้นตรงคู่หนึ่ง จงตรวจสอบว่าขนานกันหรือไม่:<br>(1) มุมภายในข้างเดียวกันคือ {m("112°")} และ {m("68°")}<br>(2) มุมแย้งคู่หนึ่งคือ {m("74°")} และ {m("76°")}</p>
                        <div class="ex-sol">
                          (1) บวกมุมภายในข้างเดียวกัน: {m("112° + 68° = 180°")} ตรงเงื่อนไข จึง <b>ขนานกัน</b><br>
                          (2) มุมแย้ง {m("74° ≠ 76°")} ไม่เท่ากัน จึง <b>ไม่ขนานกัน</b>
                          <div class="ans-highlight">ตอบ (1) ขนานกัน, (2) ไม่ขนานกัน</div>
                        </div>
                      </div>
                    </div>

                    <div class="example-box" style="margin-top:8px;">
                      <div class="ex-label">ตัวอย่างที่ 3 · มุมภายนอก–มุมภายใน (ตัว F) ร่วมกับมุมบนเส้นตรง</div>
                      <p class="ex-q">กำหนด {m("PQ // RS")} ถูกตัดด้วยเส้นตรงเส้นหนึ่ง ทำให้มุมภายนอกและมุมภายในบนข้างเดียวกันของเส้นตัดมีขนาด {m("(5x - 20)°")} และ {m("(3x + 28)°")} จงหาค่า {m("x")} และขนาดของมุมประชิดบนเส้นตรงเดียวกับมุมทั้งสอง</p>
                      <div class="ex-sol">
                        มุมภายนอกและมุมภายในบนข้างเดียวกันมีขนาดเท่ากัน:<br>
                        {m("5x - 20 = 3x + 28")} → {m("2x = 48")} → {m("x = 24")}<br>
                        ขนาดมุมทั้งสองคือ {m("5(24) - 20 = 100°")} (ตรวจ: {m("3(24) + 28 = 100°")})<br>
                        มุมประชิดบนเส้นตรงเดียวกัน = {m("180° - 100° = 80°")}
                        <div class="ans-highlight">ตอบ x = 24 และมุมประชิดเท่ากับ 80°</div>
                      </div>
                    </div>

                    <div class="tip-card">
                      <div class="tip-title">ข้อควรจำเมื่อเจอรูปสี่เหลี่ยมที่มีด้านขนาน</div>
                      <p>
                        • <b>สี่เหลี่ยมด้านขนาน:</b> ด้านตรงข้ามขนานกัน 2 คู่ ทำให้ <b>มุมที่อยู่ติดกันรวมได้ {m("180°")}</b> และ <b>มุมตรงข้ามเท่ากัน</b><br>
                        • <b>สี่เหลี่ยมคางหมู:</b> มีด้านขนานกัน 1 คู่ ทำให้ <b>มุมบนด้านที่ไม่ขนานเดียวกันรวมกันได้ {m("180°")}</b>
                      </p>
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 1,
                    "tag": "พื้นฐาน · มุมแย้งและมุมภายใน",
                    "body": "กำหนดเส้นตรง AB ขนานกับเส้นตรง CD และมีเส้นตัด EF ตัด AB ที่จุด P และตัด CD ที่จุด Q ถ้ามุมภายในมุมหนึ่งที่จุด P (มุม BPQ) มีขนาด 68° จงหาขนาดของมุมแย้งกับมุม BPQ และขนาดของมุมภายในบนข้างเดียวกันกับมุม BPQ",
                    "short_ans": "มุมแย้ง 68°, มุมภายในข้างเดียวกัน 112°",
                    "sol_html": (
                        "<p>เนื่องจาก AB // CD และมีเส้นตัด EF:<br>"
                        "• มุมแย้งกับมุม BPQ (คือมุม CQP) มีขนาดเท่ากัน = <b>68°</b><br>"
                        "• มุมภายในบนข้างเดียวกันของเส้นตัด (คือมุม DQP) รวมกันได้ 180° → 180° - 68° = <b>112°</b></p>"
                    ),
                },
                {
                    "num": 2,
                    "tag": "พื้นฐาน · ตั้งสมการมุมภายในข้างเดียวกัน",
                    "body": "เส้นตรงสองเส้นขนานกันและถูกตัดด้วยเส้นตรงอีกเส้นหนึ่ง ทำให้เกิดมุมภายในบนข้างเดียวกันของเส้นตัดขนาด (2x + 15)° และ (3x - 35)° จงหาค่า x และขนาดของมุมทั้งสอง",
                    "short_ans": "x = 40, มุมคือ 95° และ 85°",
                    "sol_html": (
                        "<p>มุมภายในบนข้างเดียวกันของเส้นตัดรวมกันได้ 180°:<br>"
                        "(2x + 15) + (3x - 35) = 180 → 5x - 20 = 180 → 5x = 200 → <b>x = 40</b><br>"
                        "แทนค่า x = 40 ได้ขนาดมุมทั้งสองคือ 2(40) + 15 = <b>95°</b> และ 3(40) - 35 = <b>85°</b> (ตรวจ: 95 + 85 = 180)</p>"
                    ),
                },
                {
                    "num": 3,
                    "tag": "พื้นฐาน · มุมภายนอก–มุมภายใน (มุมสมนัย)",
                    "body": "กำหนดเส้นตรง L₁ // L₂ ถูกตัดด้วยเส้นตรง t ทำให้มุมภายนอกและมุมภายในที่อยู่ตรงข้ามบนข้างเดียวกันของเส้นตัด (มุมสมนัย) มีขนาด (4x - 18)° และ (2x + 32)° จงหาค่า x และขนาดของมุมดังกล่าว",
                    "short_ans": "x = 25, ขนาดมุม 82°",
                    "sol_html": (
                        "<p>เมื่อ L₁ // L₂ มุมสมนัย (ทรงตัว F) จะมีขนาดเท่ากัน:<br>"
                        "4x - 18 = 2x + 32 → 2x = 50 → <b>x = 25</b><br>"
                        "แทนค่าได้ขนาดมุม = 4(25) - 18 = 100 - 18 = <b>82°</b> (ตรวจ: 2(25) + 32 = 82°)</p>"
                    ),
                },
                {
                    "num": 4,
                    "tag": "พื้นฐาน · บทกลับตรวจสอบเส้นขนาน",
                    "body": (
                        "มีเส้นตรงเส้นหนึ่งตัดเส้นตรงคู่หนึ่ง จงพิจารณาว่าเส้นตรงในแต่ละข้อขนานกันหรือไม่ พร้อมเหตุผลสั้นๆ"
                        "<div class='sub-list'>"
                        "<div>(1) มุมภายในบนข้างเดียวกันของเส้นตัดคือ 124° และ 56°</div>"
                        "<div>(2) มุมแย้งคู่หนึ่งมีขนาด 83° และ 87°</div>"
                        "<div>(3) มุมภายนอกคือ 65° และมุมภายในบนข้างเดียวกันที่ประชิดกับมุมสมนัยคือ 115°</div></div>"
                    ),
                    "short_ans": "(1) ขนาน, (2) ไม่ขนาน, (3) ขนาน",
                    "sol_html": (
                        "<p>(1) 124° + 56° = 180° (มุมภายในข้างเดียวกันรวมได้ 180°) → <b>ขนานกัน</b><br>"
                        "(2) 83° ≠ 87° (มุมแย้งไม่เท่ากัน) → <b>ไม่ขนานกัน</b><br>"
                        "(3) มุมสมนัยที่ประชิดกับ 115° บนเส้นตรงเดียวกันคือ 180° - 115° = 65° ซึ่งเท่ากับมุมภายนอก 65° → <b>ขนานกัน</b></p>"
                    ),
                },
                {
                    "num": 5,
                    "tag": "มาตรฐาน · อัตราส่วนของมุมภายใน",
                    "body": "เส้นตรงคู่หนึ่งขนานกันและถูกเส้นตรงเส้นหนึ่งตัดผ่าน หากขนาดของมุมภายในบนข้างเดียวกันของเส้นตัดคู่หนึ่งมีอัตราส่วนเป็น 4 : 5 จงหาขนาดของมุมทั้งสองและผลต่างของมุมทั้งสอง",
                    "short_ans": "80° และ 100°, ผลต่าง 20°",
                    "sol_html": (
                        "<p>ให้ขนาดมุมทั้งสองเป็น 4k และ 5k โดยมุมภายในบนข้างเดียวกันรวมได้ 180°:<br>"
                        "4k + 5k = 180 → 9k = 180 → k = 20<br>"
                        "ดังนั้นมุมทั้งสองคือ 4(20) = <b>80°</b> และ 5(20) = <b>100°</b> โดยมีผลต่างเท่ากับ 100° - 80° = <b>20°</b></p>"
                    ),
                },
                {
                    "num": 6,
                    "tag": "มาตรฐาน · เส้นขนานกับเส้นแบ่งครึ่งมุม",
                    "body": "กำหนด AB // CD มีเส้นตัด EF ตัด AB ที่จุด P และตัด CD ที่จุด Q โดยมุม BPQ = 124° หากลากรังสี PR แบ่งครึ่งมุม BPQ แล้วไปตัดเส้นตรง CD ที่จุด R (จุด R อยู่ด้านขวาของ Q บนเส้น CD) จงหาขนาดของมุม PRC และมุม PRD",
                    "short_ans": "มุม PRC = 62°, มุม PRD = 118°",
                    "sol_html": (
                        "<p>เนื่องจาก PR แบ่งครึ่งมุม BPQ (124°) จะได้มุม BPR = มุม QPR = 124° ÷ 2 = 62°<br>"
                        "พิจารณาเส้นขนาน AB // CD โดยมีเส้นตัด PR:<br>"
                        "• มุม PRC เป็นมุมแย้งกับมุม BPR → มุม PRC = <b>62°</b><br>"
                        "• มุม PRD เป็นมุมภายในข้างเดียวกันกับมุม BPR → มุม PRD = 180° - 62° = <b>118°</b></p>"
                    ),
                },
                {
                    "num": 7,
                    "tag": "มาตรฐาน · รูปสี่เหลี่ยมด้านขนาน",
                    "body": "รูปสี่เหลี่ยมด้านขนาน ABCD มีมุม A = (3x + 10)° และมุม B = (5x - 30)° จงหาค่า x และขนาดของมุม C",
                    "short_ans": "x = 25, มุม C = 85°",
                    "sol_html": (
                        "<p>ในสี่เหลี่ยมด้านขนาน ด้านตรงข้ามขนานกัน (AD // BC) ทำให้มุม A และมุม B เป็นมุมภายในข้างเดียวกันของเส้นตัด AB:<br>"
                        "(3x + 10) + (5x - 30) = 180 → 8x - 20 = 180 → 8x = 200 → <b>x = 25</b><br>"
                        "จะได้มุม A = 3(25) + 10 = 85° และเนื่องจากมุมตรงข้ามของสี่เหลี่ยมด้านขนานเท่ากัน มุม C = มุม A = <b>85°</b></p>"
                    ),
                },
                {
                    "num": 8,
                    "tag": "มาตรฐาน · รูปสี่เหลี่ยมคางหมู",
                    "body": "รูปสี่เหลี่ยมคางหมู ABCD มีด้าน AB ขนานกับด้าน CD ถ้ามุม A = 74° และมุม B = 118° จงหาขนาดของมุม D และมุม C",
                    "short_ans": "มุม D = 106°, มุม C = 62°",
                    "sol_html": (
                        "<p>เนื่องจาก AB // CD:<br>"
                        "• มุม A และมุม D เป็นมุมภายในบนข้างเดียวกันของเส้นตัด AD → มุม D = 180° - 74° = <b>106°</b><br>"
                        "• มุม B และมุม C เป็นมุมภายในบนข้างเดียวกันของเส้นตัด BC → มุม C = 180° - 118° = <b>62°</b><br>"
                        "(ตรวจสอบผลรวมมุมภายในสี่เหลี่ยม: 74° + 118° + 106° + 62° = 360°)</p>"
                    ),
                },
                {
                    "num": 9,
                    "tag": "ประยุกต์ · ระบบสมการจากเส้นขนาน",
                    "body": "กำหนดเส้นตรง AB // CD และมีเส้นตัดเส้นหนึ่ง ทำให้มุมแย้งคู่หนึ่งมีขนาด (3x + y)° และ 115° ส่วนมุมภายในบนข้างเดียวกันของเส้นตัดที่คู่กับมุม 115° มีขนาด (2x - y)° จงหาค่า x และ y",
                    "short_ans": "x = 36, y = 7",
                    "sol_html": (
                        "<p>ตั้งสมการ 2 สมการจากสมบัติเส้นขนาน:<br>"
                        "• จากมุมแย้งเท่ากัน: 3x + y = 115 ... (1)<br>"
                        "• จากมุมภายในข้างเดียวกันรวมได้ 180°: (2x - y) + 115 = 180 → 2x - y = 65 ... (2)<br>"
                        "นำ (1) + (2): 5x = 180 → <b>x = 36</b> แทนลงใน (1): 3(36) + y = 115 → 108 + y = 115 → <b>y = 7</b></p>"
                    ),
                },
                {
                    "num": 10,
                    "tag": "ท้าทาย · เส้นตรงขนานกันสามเส้น",
                    "body": "เส้นตรงสามเส้น L₁ // L₂ // L₃ ถูกตัดด้วยเส้นตรง t ทำให้มุมสมนัยบนเส้น L₁ และ L₂ มีขนาด (2x + 10)° และ (3x - 25)° ตามลำดับ และมุมภายในบนข้างเดียวกันของเส้นตัดระหว่างเส้น L₂ กับ L₃ ที่คู่กับมุม (3x - 25)° มีขนาด y° จงหาค่าของ x + y",
                    "short_ans": "135",
                    "sol_html": (
                        "<p><b>ขั้นที่ 1:</b> จาก L₁ // L₂ มุมสมนัยเท่ากัน: 2x + 10 = 3x - 25 → <b>x = 35</b><br>"
                        "จะได้ขนาดมุมบน L₂ เท่ากับ 2(35) + 10 = 80° (ตรวจ: 3(35) - 25 = 80°)<br>"
                        "<b>ขั้นที่ 2:</b> จาก L₂ // L₃ มุมภายในข้างเดียวกันรวมได้ 180°: y + 80 = 180 → <b>y = 100</b><br>"
                        "ดังนั้น x + y = 35 + 100 = <b>135</b></p>"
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
            "title": "เส้นขนานกับรูปสามเหลี่ยม และโจทย์เส้นหักมุม",
            "toc_desc": "ผลบวกมุมภายในสามเหลี่ยม ทฤษฎีบทมุมภายนอก และการลากเส้นขนานช่วยในโจทย์เส้นหักมุม",
            "theory_pages": [
                {
                    "title": "เส้นขนานกับรูปสามเหลี่ยม และทฤษฎีบทมุมภายนอก",
                    "toc_title": "2.1 เส้นขนานกับรูปสามเหลี่ยม และทฤษฎีบทมุมภายนอก",
                    "toc_desc": "พิสูจน์มุมภายในรวม 180° มุมภายนอกเท่ากับผลบวกมุมภายในตรงข้าม และสามเหลี่ยมหน้าจั่ว",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
                      <h2 class="ch-title">เส้นขนานกับรูปสามเหลี่ยม และทฤษฎีบทมุมภายนอก</h2>
                      <p class="ch-lead">เชื่อมโยงสมบัติเส้นขนานเข้ากับรูปสามเหลี่ยมเพื่อพิสูจน์ผลบวกมุมภายใน และนำทฤษฎีบทมุมภายนอกไปใช้คิดเลขได้รวดเร็วขึ้น</p>
                    </div>

                    <div class="sub-h3">1. ผลบวกมุมภายใน และทฤษฎีบทมุมภายนอกของรูปสามเหลี่ยม</div>
                    <p class="prose">
                      เมื่อลากเส้นตรงผ่านจุดยอด {m("A")} ให้ขนานกับฐาน {m("BC")} ของรูปสามเหลี่ยม {m("△ABC")} มุมแย้งจะช่วยย้ายมุมที่ฐานทั้งสองขึ้นมาเรียงติดกันบนเส้นตรงเดียวกัน
                      จึงได้ความจริงสำคัญสองข้อที่ใช้บ่อยมากในข้อสอบ ม.ต้น
                    </p>
                    {SVG_TRIANGLE_EXT}

                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">ทฤษฎีบทที่ 1</span>
                        <div class="mr-title">ผลบวกมุมภายในรูปสามเหลี่ยม</div>
                        <p>ขนาดของมุมภายในทั้งสามมุมของรูปสามเหลี่ยมใดๆ รวมกันเท่ากับ {m("180°")} เสมอ ({m("a + b + c = 180°")})</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">ทฤษฎีบทที่ 2</span>
                        <div class="mr-title">มุมภายนอกของรูปสามเหลี่ยม</div>
                        <p>มุมภายนอกที่เกิดจากการต่อด้านใดด้านหนึ่งออกไป <b>เท่ากับผลบวกของมุมภายในสองมุมที่ไม่ประชิด</b> ({m("x = a + b")})</p>
                      </div>
                    </div>

                    <div class="example-box" style="margin-top:8px;">
                      <div class="ex-label">ตัวอย่างที่ 4 · เส้นขนานตัดด้านของรูปสามเหลี่ยมและมุมภายนอก</div>
                      <p class="ex-q">ในรูปสามเหลี่ยม {m("△ABC")} ลากส่วนของเส้นตรง {m("DE // BC")} โดยจุด {m("D")} อยู่บน {m("AB")} และจุด {m("E")} อยู่บน {m("AC")} ถ้า {m("∠A = 50°")} และ {m("∠ADE = 64°")} จงหาขนาดของ {m("∠C")} และมุมภายนอกที่จุดยอด {m("C")}</p>
                      <div class="ex-sol">
                        • เนื่องจาก {m("DE // BC")} จะได้ {m("∠B = ∠ADE = 64°")} (มุมสมนัยทรงตัว F)<br>
                        • ใน {m("△ABC")} ผลบวกมุมภายใน = {m("180°")} → {m("∠C = 180° - 50° - 64° = 66°")}<br>
                        • มุมภายนอกที่จุดยอด {m("C")} = {m("∠A + ∠B = 50° + 64° = 114°")} (ตรวจ: {m("180° - 66° = 114°")})
                        <div class="ans-highlight">ตอบ ∠C = 66° และมุมภายนอกที่จุดยอด C = 114°</div>
                      </div>
                    </div>

                    <div class="warn-strip">
                      <b>ข้อควรระวังเรื่องมุมภายนอก:</b> มุมภายนอกต้องเกิดจากการ <b>ต่อด้านของรูปสามเหลี่ยมออกไปเป็นเส้นตรง</b> เท่านั้น
                      และต้องบวกเฉพาะ <b>มุมภายในสองมุมฝั่งตรงข้าม (ที่ไม่ติดกับมุมภายนอกนั้น)</b>
                    </div>
                    """,
                },
                {
                    "title": "โจทย์เส้นหักมุม (ซิกแซก) ด้วยเทคนิคลากเส้นขนานช่วย",
                    "toc_title": "2.2 โจทย์เส้นหักมุม (ซิกแซก) และเทคนิคลากเส้นขนานช่วย",
                    "toc_desc": "วิธีลากเส้นขนานผ่านรอยพับทุกจุด สูตรตรวจคำตอบชี้ซ้าย = ชี้ขวา และกรณีมุมป้าน",
                    "html": f"""
                    <div class="sub-h3">2. เทคนิคลากเส้นขนานช่วยตรงรอยพับ (โจทย์เส้นหักมุม / ซิกแซก)</div>
                    <p class="prose">
                      ข้อสอบเส้นขนานที่ออกบ่อยที่สุดในระดับ ม.2 คือ <b>โจทย์เส้นหักมุม</b> ที่เส้นเชื่อมระหว่างเส้นขนานไม่ได้เป็นเส้นตรงเดียวแต่หักพับเป็นรูปตัว M หรือเส้นซิกแซก
                      หัวใจของการแก้โจทย์แนวนี้คือ <b>ลากเส้นตรงขนานกับคู่เดิมผ่านทุกจุดหักมุม</b> แล้วใช้มุมแย้ง (ตัว Z) หรือมุมภายในข้างเดียวกัน (ตัว U) ไล่ขนาดมุมทีละชั้น
                    </p>
                    {SVG_ZIGZAG_PARALLEL}

                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">วิธีหลัก (ไม่พลาด)</span>
                        <div class="mr-title">ลากเส้นขนานผ่านทุกรอยพับ</div>
                        <p>เส้นขนานช่วยจะแบ่งมุมหักแต่ละจุดออกเป็นส่วนบนและส่วนล่าง ทำให้เทียบมุมแย้งทีละคู่ได้อย่างเป็นระบบ</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">สูตรตรวจคำตอบ</span>
                        <div class="mr-title">ผลรวมมุมชี้ซ้าย = ผลรวมมุมชี้ขวา</div>
                        <p>เมื่อทุกมุมเปิดเป็นมุมแหลม/มุมในรอยพับสลับฝั่งกัน ผลรวมมุมที่เปิดไปทางซ้ายจะเท่ากับผลรวมมุมที่เปิดไปทางขวาเสมอ</p>
                      </div>
                    </div>

                    <div class="example-box" style="margin-top:8px;">
                      <div class="ex-label">ตัวอย่างที่ 5 · โจทย์เส้นซิกแซก 2 รอยพับ</div>
                      <p class="ex-q">กำหนดเส้นตรง {m("AB // CD")} เชื่อมด้วยเส้นหักซิกแซก 2 รอยพับ {m("P–E–F–Q")} (ดังรูปด้านขวาข้างต้น) โดยมุมชี้ขวาที่จุด {m("P")} คือ {m("28°")}, มุมหักชี้ซ้ายที่จุด {m("E")} คือ {m("72°")} และมุมหักชี้ขวาที่จุด {m("F")} คือ {m("68°")} จงหาขนาดมุมชี้ซ้ายที่จุด {m("Q")}</p>
                      <div class="ex-sol">
                        <b>วิธีที่ 1 (ลากเส้นขนานผ่านจุด E และ F):</b><br>
                        • ที่จุด {m("E")}: ส่วนบนแย้งกับ {m("28°")} → ส่วนล่างเหลือ {m("72° - 28° = 44°")}<br>
                        • ที่จุด {m("F")}: ส่วนบนแย้งกับ {m("44°")} → ส่วนล่างเหลือ {m("68° - 44° = 24°")}<br>
                        • ที่จุด {m("Q")}: แย้งกับส่วนล่างของ {m("F")} จึงเท่ากับ {m("24°")}<br>
                        <b>วิธีที่ 2 (ตรวจด้วยสูตรชี้ซ้าย = ชี้ขวา):</b> {m("72° + d = 28° + 68° = 96°")} → {m("d = 96° - 72° = 24°")}
                        <div class="ans-highlight">ตอบ 24°</div>
                      </div>
                    </div>

                    <div class="tip-card">
                      <div class="tip-title">หลัก 3 ขั้นในการทำโจทย์เส้นขนานให้แม่นยำ</div>
                      <p>
                        • <b>ขั้นที่ 1:</b> ทำเครื่องหมายลูกศรกำกับเส้นที่ขนานกัน และมองหาจุดหักมุมหรือรูปสามเหลี่ยมที่ซ่อนอยู่<br>
                        • <b>ขั้นที่ 2:</b> หากมีจุดหักมุม ให้ลากเส้นประขนานกับเส้นเดิมผ่านจุดหักมุมทันที (กรณีรอยพับมุมป้านแบบตัว C ให้ใช้มุมภายในข้างเดียวกันรวม {m("180°")} หรือผลรวม 3 มุม = {m("360°")})<br>
                        • <b>ขั้นที่ 3:</b> ไล่เขียนขนาดมุมลงในภาพทีละจุด แล้วทวนคำถามว่าโจทย์ถามค่า {m("x")} หรือถามขนาดมุมจริง
                      </p>
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 11,
                    "tag": "พื้นฐาน · มุมภายในและมุมภายนอกสามเหลี่ยม",
                    "body": "รูปสามเหลี่ยม ABC มีมุม A = 48° และมุม B = 75° จงหาขนาดของมุมภายใน C และขนาดของมุมภายนอกที่จุดยอด C",
                    "short_ans": "มุมภายใน C = 57°, มุมภายนอก = 123°",
                    "sol_html": (
                        "<p>• ผลบวกมุมภายในสามเหลี่ยมเท่ากับ 180°: มุม C = 180° - 48° - 75° = <b>57°</b><br>"
                        "• มุมภายนอกที่จุดยอด C เท่ากับผลบวกมุมภายในตรงข้าม: 48° + 75° = <b>123°</b> (ตรวจ: 180° - 57° = 123°)</p>"
                    ),
                },
                {
                    "num": 12,
                    "tag": "พื้นฐาน · ทฤษฎีบทมุมภายนอก",
                    "body": "ต่อด้าน BC ของรูปสามเหลี่ยม ABC ออกไปถึงจุด D ทำให้เกิดมุมภายนอก ACD = 132° ถ้ามุม A = 54° จงหาขนาดของมุม B และมุมภายใน ACB",
                    "short_ans": "มุม B = 78°, มุม ACB = 48°",
                    "sol_html": (
                        "<p>• จากทฤษฎีบทมุมภายนอก: มุม ACD = มุม A + มุม B → 132° = 54° + มุม B → มุม B = 132° - 54° = <b>78°</b><br>"
                        "• มุมภายใน ACB ประชิดกับมุม ACD บนเส้นตรงเดียวกัน: มุม ACB = 180° - 132° = <b>48°</b><br>"
                        "(ตรวจ: 54° + 78° + 48° = 180°)</p>"
                    ),
                },
                {
                    "num": 13,
                    "tag": "พื้นฐาน · มุมภายนอกติดตัวแปร",
                    "body": "รูปสามเหลี่ยม PQR มีมุม P = (2x + 10)°, มุม Q = (3x - 5)° และมุมภายนอกที่จุดยอด R มีขนาด (6x - 15)° จงหาค่า x และขนาดของมุม P",
                    "short_ans": "x = 20, มุม P = 50°",
                    "sol_html": (
                        "<p>ตั้งสมการจากทฤษฎีบทมุมภายนอก (มุมภายนอกที่ R = มุม P + มุม Q):<br>"
                        "(2x + 10) + (3x - 5) = 6x - 15 → 5x + 5 = 6x - 15 → <b>x = 20</b><br>"
                        "แทนค่า x = 20 ได้มุม P = 2(20) + 10 = <b>50°</b> (ตรวจ: Q = 55°, มุมภายนอก R = 105° = 50° + 55°)</p>"
                    ),
                },
                {
                    "num": 14,
                    "tag": "มาตรฐาน · เส้นขนานตัดด้านของรูปสามเหลี่ยม",
                    "body": "ในรูปสามเหลี่ยม ABC ลากส่วนของเส้นตรง DE // BC โดยจุด D อยู่บนด้าน AB และจุด E อยู่บนด้าน AC ถ้ามุม ADE = 62° และมุม C = 53° จงหาขนาดของมุม AED และมุม A",
                    "short_ans": "มุม AED = 53°, มุม A = 65°",
                    "sol_html": (
                        "<p>เนื่องจาก DE // BC:<br>"
                        "• มุม AED และมุม C เป็นมุมสมนัย (ตัว F) → มุม AED = มุม C = <b>53°</b><br>"
                        "• ใน △ADE ผลบวกมุมภายใน = 180° → มุม A = 180° - 62° - 53° = <b>65°</b></p>"
                    ),
                },
                {
                    "num": 15,
                    "tag": "มาตรฐาน · เส้นขนานกับสามเหลี่ยมหน้าจั่ว",
                    "body": "รูปสามเหลี่ยมหน้าจั่ว ABC มีด้าน AB = AC ลากเส้นตรง DE ผ่านจุดยอด A ให้ขนานกับฐาน BC (จุด D อยู่ฝั่งเดียวกับ B) ถ้ามุม DAB = 52° จงหาขนาดของมุมยอด BAC",
                    "short_ans": "76°",
                    "sol_html": (
                        "<p>• เนื่องจาก DE // BC มุม B เป็นมุมแย้งกับมุม DAB → มุม B = 52°<br>"
                        "• เนื่องจาก △ABC เป็นสามเหลี่ยมหน้าจั่ว (AB = AC) มุมที่ฐานเท่ากัน → มุม C = มุม B = 52°<br>"
                        "• มุมยอด BAC = 180° - 52° - 52° = <b>76°</b></p>"
                    ),
                },
                {
                    "num": 16,
                    "tag": "มาตรฐาน · โจทย์หักมุม 1 รอยพับ (รูปตัว M)",
                    "body": "กำหนดเส้นตรง AB // CD (จุด A, C อยู่ทางซ้าย และจุด B, D อยู่ทางขวา) มีจุด E อยู่ระหว่างเส้นขนานทั้งสอง ลากส่วนของเส้นตรง AE และ CE หากมุม BAE = 38° และมุม DCE = 47° จงหาขนาดของมุม AEC (มุมฝั่งที่เปิดไปทางซ้าย)",
                    "short_ans": "85°",
                    "sol_html": (
                        "<p>ลากเส้นตรง EF // AB ผ่านจุด E ไปทางซ้าย (ซึ่งจะขนานกับ CD ด้วย):<br>"
                        "• มุม AEF แย้งกับมุม BAE → มุม AEF = 38°<br>"
                        "• มุม CEF แย้งกับมุม DCE → มุม CEF = 47°<br>"
                        "ดังนั้นมุม AEC = 38° + 47° = <b>85°</b></p>"
                    ),
                },
                {
                    "num": 17,
                    "tag": "มาตรฐาน · โจทย์หักมุมแบบมุมป้าน (รูปตัว C)",
                    "body": "กำหนดเส้นตรง AB // CD (จุด A, C อยู่ทางซ้าย และจุด B, D อยู่ทางขวา) มีจุด E อยู่ระหว่างเส้นขนานและลาก AE, CE โดยมุม BAE = 124° และมุม DCE = 131° จงหาขนาดของมุม AEC (มุมฝั่งที่หันไปทางซ้าย)",
                    "short_ans": "105°",
                    "sol_html": (
                        "<p>ลากเส้นตรง EF // AB ผ่านจุด E ไปทางซ้าย จะได้มุมภายในบนข้างเดียวกันของเส้นตัดสองคู่:<br>"
                        "• มุม AEF = 180° - 124° = 56°<br>"
                        "• มุม CEF = 180° - 131° = 49°<br>"
                        "ดังนั้นมุม AEC = 56° + 49° = <b>105°</b> (หรือตรวจด้วยกฎผลรวม 3 มุมในตัว C: 360° - 124° - 131° = 105°)</p>"
                    ),
                },
                {
                    "num": 18,
                    "tag": "ประยุกต์ · โจทย์หักมุมติดตัวแปร",
                    "body": "กำหนด AB // CD มีจุด E อยู่ระหว่างเส้นขนานในลักษณะรูปตัว M โดยมุม BAE = (2x + 12)°, มุม DCE = (3x - 8)° และมุม AEC (ฝั่งที่เปิดรับทั้งสองมุม) เท่ากับ 104° จงหาค่า x และขนาดของมุม BAE",
                    "short_ans": "x = 20, มุม BAE = 52°",
                    "sol_html": (
                        "<p>ลากเส้นขนานผ่านจุด E จะได้ มุม BAE + มุม DCE = มุม AEC:<br>"
                        "(2x + 12) + (3x - 8) = 104 → 5x + 4 = 104 → 5x = 100 → <b>x = 20</b><br>"
                        "แทนค่า x = 20 ได้มุม BAE = 2(20) + 12 = <b>52°</b> (ตรวจ: DCE = 52° และ 52° + 52° = 104°)</p>"
                    ),
                },
                {
                    "num": 19,
                    "tag": "ประยุกต์ · โจทย์เส้นซิกแซก 2 รอยพับ",
                    "body": "เส้นตรง AB // CD เชื่อมกันด้วยเส้นหักซิกแซก 2 รอยพับ A–E–F–C โดยมุมชี้ขวาที่จุด A มีขนาด 34°, มุมหักชี้ซ้ายที่จุด E มีขนาด 82° และมุมหักชี้ขวาที่จุด F มีขนาด 75° จงหาขนาดของมุมชี้ซ้ายที่จุด C (มุม FCD)",
                    "short_ans": "27°",
                    "sol_html": (
                        "<p><b>วิธีที่ 1 (ลากเส้นขนานผ่านจุด E และ F):</b><br>"
                        "• ที่จุด E: มุมส่วนบน = 34° (แย้งกับ A) → มุมส่วนล่าง = 82° - 34° = 48°<br>"
                        "• ที่จุด F: มุมส่วนบน = 48° (แย้งกับส่วนล่างของ E) → มุมส่วนล่าง = 75° - 48° = 27°<br>"
                        "• ที่จุด C: มุม FCD แย้งกับส่วนล่างของ F → มุม FCD = <b>27°</b><br>"
                        "<b>วิธีที่ 2 (ชี้ซ้าย = ชี้ขวา):</b> 82° + มุม FCD = 34° + 75° = 109° → มุม FCD = <b>27°</b></p>"
                    ),
                },
                {
                    "num": 20,
                    "tag": "ท้าทาย · เส้นแบ่งครึ่งมุมภายในของเส้นขนาน",
                    "body": "กำหนดเส้นตรง AB // CD มีเส้นตัด EF ตัด AB ที่จุด P และตัด CD ที่จุด Q หากลากเส้นแบ่งครึ่งมุมภายใน BPQ และเส้นแบ่งครึ่งมุมภายใน DQP (ซึ่งอยู่บนข้างเดียวกันของเส้นตัด) มาตัดกันที่จุด R โดยกำหนดมุม BPQ = 114° จงหาขนาดของมุม QPR, มุม PQR และมุม PRQ",
                    "short_ans": "QPR = 57°, PQR = 33°, PRQ = 90°",
                    "sol_html": (
                        "<p>• เนื่องจาก AB // CD มุมภายในบนข้างเดียวกันรวมได้ 180°: มุม DQP = 180° - 114° = 66°<br>"
                        "• จากเส้นแบ่งครึ่งมุม: มุม QPR = 114° ÷ 2 = <b>57°</b> และมุม PQR = 66° ÷ 2 = <b>33°</b><br>"
                        "• ใน △PRQ: มุม PRQ = 180° - 57° - 33° = <b>90°</b><br>"
                        "(ข้อสังเกตสำคัญ: เส้นแบ่งครึ่งมุมภายในบนข้างเดียวกันของเส้นขนานจะตั้งฉากกันเสมอ ไม่ว่ามุมตั้งต้นจะมีขนาดเท่าใด)</p>"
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
