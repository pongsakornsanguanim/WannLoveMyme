#!/usr/bin/env python3
"""
WannBreeze Math Handout ม.ต้น บทที่ 14 : การแปลงทางเรขาคณิต (Geometric Transformations)
----------------------------------------------------------------------------------------
- ระดับชั้น: คณิตศาสตร์ ม.ต้น (ม.2 สสวท.)
- 2 ส่วน (4 หน้าเนื้อหา + 2 SVG พิกัดฉาก + แบบฝึกหัด 20 ข้อ + เฉลยคำตอบย่อ + เฉลยแบบละเอียด)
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

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/ม.ต้น/WannBreeze_มต้น_บทที่14_การแปลงทางเรขาคณิต.pdf"


# ==============================================================================
# 1. TRANSFORMATION HELPERS & PROGRAMMATIC MATH VERIFICATION (ALL EXAMPLES + Q1-Q20)
# ==============================================================================
def translate(pt, dx, dy):
    return (pt[0] + dx, pt[1] + dy)


def reflect_x(pt):
    return (pt[0], -pt[1])


def reflect_y(pt):
    return (-pt[0], pt[1])


def reflect_y_eq_x(pt):
    return (pt[1], pt[0])


def reflect_y_eq_neg_x(pt):
    return (-pt[1], -pt[0])


def reflect_vertical(pt, a):
    return (2 * a - pt[0], pt[1])


def reflect_horizontal(pt, b):
    return (pt[0], 2 * b - pt[1])


def rot_90_ccw(pt):
    return (-pt[1], pt[0])


def rot_180(pt):
    return (-pt[0], -pt[1])


def rot_90_cw(pt):
    return (pt[1], -pt[0])


def rot_around_90_ccw(pt, center):
    rel = (pt[0] - center[0], pt[1] - center[1])
    rot = rot_90_ccw(rel)
    return (rot[0] + center[0], rot[1] + center[1])


def verify_all_math():
    # --- Verify SVG 1 Coordinates ---
    # Left panel: Translation (+4, +2)
    assert translate((-3, -1), 4, 2) == (1, 1)
    assert translate((-1, -1), 4, 2) == (3, 1)
    assert translate((-3, 1), 4, 2) == (1, 3)
    # Right panel: Reflections of P(3, 1)
    assert reflect_x((3, 1)) == (3, -1)
    assert reflect_y((3, 1)) == (-3, 1)
    assert reflect_y_eq_x((3, 1)) == (1, 3)

    # --- Verify SVG 2 Coordinates ---
    # Rotation 90° CCW around origin of A(3, 1), B(4, 1), C(3, 3)
    assert rot_90_ccw((3, 1)) == (-1, 3)
    assert rot_90_ccw((4, 1)) == (-1, 4)
    assert rot_90_ccw((3, 3)) == (-3, 3)

    # --- Worked Examples ---
    # Ex 1: Translate A(-2, 5) by (+4, -3) -> (2, 2); find vector from B(1, -2) to B'(6, 3) -> (+5, +5)
    assert translate((-2, 5), 4, -3) == (2, 2)
    assert translate((1, -2), 5, 5) == (6, 3)

    # Ex 2: Reflect P(4, -2) across X-axis -> (4, 2), Y-axis -> (-4, -2), y = x -> (-2, 4)
    assert reflect_x((4, -2)) == (4, 2)
    assert reflect_y((4, -2)) == (-4, -2)
    assert reflect_y_eq_x((4, -2)) == (-2, 4)

    # Ex 3: Reflect Q(5, 1) across x = 2 -> (-1, 1), across y = 3 -> (5, 5)
    assert reflect_vertical((5, 1), 2) == (-1, 1)
    assert reflect_horizontal((5, 1), 3) == (5, 5)

    # Ex 4: Rotate A(2, 5) around origin: 90° CCW -> (-5, 2), 180° -> (-2, -5), 90° CW -> (5, -2)
    assert rot_90_ccw((2, 5)) == (-5, 2)
    assert rot_180((2, 5)) == (-2, -5)
    assert rot_90_cw((2, 5)) == (5, -2)

    # Ex 5: Sequential: P(3, -1) -> reflect Y-axis -> (-3, -1) -> translate (+5, +4) -> (2, 3)
    ex5_1 = reflect_y((3, -1))
    ex5_2 = translate(ex5_1, 5, 4)
    assert ex5_1 == (-3, -1) and ex5_2 == (2, 3)

    # Ex 6: Rotate P(5, 3) around C(2, 1) by 90° CCW -> (0, 4)
    assert rot_around_90_ccw((5, 3), (2, 1)) == (0, 4)

    # --- Part 1: Q1 - Q10 ---
    # Q1: Translate A(2, -5) right 4, up 7 -> (6, 2)
    assert translate((2, -5), 4, 7) == (6, 2)

    # Q2: Translate triangle A(-3, 2), B(1, -4), C(0, 5) left 2, down 3
    assert translate((-3, 2), -2, -3) == (-5, -1)
    assert translate((1, -4), -2, -3) == (-1, -7)
    assert translate((0, 5), -2, -3) == (-2, 2)

    # Q3: P(-4, 3) -> P'(2, -5) gives (+6, -8); apply to Q(1, 4) -> Q'(7, -4)
    dx3, dy3 = 2 - (-4), -5 - 3
    assert (dx3, dy3) == (6, -8)
    assert translate((1, 4), dx3, dy3) == (7, -4)

    # Q4: Reverse translation: M + (-5, +3) = (1, -2) -> M(6, -5)
    m4 = (1 - (-5), -2 - 3)
    assert m4 == (6, -5) and translate(m4, -5, 3) == (1, -2)

    # Q5: Reflect A(4, -3) across X-axis, Y-axis, y = x
    assert reflect_x((4, -3)) == (4, 3)
    assert reflect_y((4, -3)) == (-4, -3)
    assert reflect_y_eq_x((4, -3)) == (-3, 4)

    # Q6: Reflect B(-2, 5) across y = -x -> (-5, 2)
    assert reflect_y_eq_neg_x((-2, 5)) == (-5, 2)

    # Q7: Reflect C(5, 2) across x = 1 -> (-3, 2), and across y = -1 -> (5, -4)
    assert reflect_vertical((5, 2), 1) == (-3, 2)
    assert reflect_horizontal((5, 2), -1) == (5, -4)

    # Q8: P(3, 4) reflected to P'(3, -2) -> horizontal line y = (4 + (-2))/2 = 1
    assert Fraction(4 + (-2), 2) == 1
    assert reflect_horizontal((3, 4), 1) == (3, -2)

    # Q9: Triangle A(1, 2), B(5, 2), C(1, 6) reflected across Y-axis
    a9, b9, c9 = reflect_y((1, 2)), reflect_y((5, 2)), reflect_y((1, 6))
    assert a9 == (-1, 2) and b9 == (-5, 2) and c9 == (-1, 6)
    base9 = abs(a9[0] - b9[0])
    height9 = abs(c9[1] - a9[1])
    area9 = Fraction(1, 2) * base9 * height9
    assert base9 == 4 and height9 == 4 and area9 == 8

    # Q10: P(a, b) reflected across X-axis is (a, -b) = (2a - 3, b + 6) -> a = 3, b = -3
    a10 = 3
    b10 = -3
    assert reflect_x((a10, b10)) == (2 * a10 - 3, b10 + 6)

    # --- Part 2: Q11 - Q20 ---
    # Q11: Rotate A(4, 2) around origin: 90° CCW, 180°, 90° CW
    assert rot_90_ccw((4, 2)) == (-2, 4)
    assert rot_180((4, 2)) == (-4, -2)
    assert rot_90_cw((4, 2)) == (2, -4)

    # Q12: Rotate B(-3, 5) by 270° CCW (= 90° CW) -> (5, 3)
    assert rot_90_cw((-3, 5)) == (5, 3)
    assert rot_90_ccw(rot_90_ccw(rot_90_ccw((-3, 5)))) == (5, 3)

    # Q13: Reverse 90° CCW: (-y, x) = (-6, 2) -> x = 2, y = 6 -> P(2, 6)
    assert rot_90_ccw((2, 6)) == (-6, 2)

    # Q14: Rotate triangle A(1, 0), B(4, 0), C(4, 2) by 180° -> A'(-1, 0), B'(-4, 0), C'(-4, -2), B'C' = 2
    a14, b14, c14 = rot_180((1, 0)), rot_180((4, 0)), rot_180((4, 2))
    assert a14 == (-1, 0) and b14 == (-4, 0) and c14 == (-4, -2)
    assert abs(b14[1] - c14[1]) == 2 and b14[0] == c14[0]

    # Q15: P(2, -3) -> translate (+3, +5) -> (5, 2) -> reflect Y-axis -> (-5, 2)
    p15_1 = translate((2, -3), 3, 5)
    p15_2 = reflect_y(p15_1)
    assert p15_1 == (5, 2) and p15_2 == (-5, 2)

    # Q16: Q(-4, 1) -> reflect X-axis -> (-4, -1) -> rotate 90° CCW -> (1, -4)
    q16_1 = reflect_x((-4, 1))
    q16_2 = rot_90_ccw(q16_1)
    assert q16_1 == (-4, -1) and q16_2 == (1, -4)

    # Q17: R(3, 1): Method A (reflect X, then +4 up) -> (3, 3); Method B (+4 up, then reflect X) -> (3, -5); dist = 8
    r17_a = translate(reflect_x((3, 1)), 0, 4)
    r17_b = reflect_x(translate((3, 1), 0, 4))
    assert r17_a == (3, 3) and r17_b == (3, -5)
    assert abs(r17_a[1] - r17_b[1]) == 8

    # Q18: S(2, 5) -> reflect X -> (2, -5) -> reflect Y -> (-2, -5) == rot_180(S)
    s18 = reflect_y(reflect_x((2, 5)))
    assert s18 == (-2, -5) and s18 == rot_180((2, 5))

    # Q19: Rotate A(6, 4) around C(2, 1) by 90° CCW -> (-1, 5)
    assert rot_around_90_ccw((6, 4), (2, 1)) == (-1, 5)

    # Q20: M(a, b) -> rot 90° CW -> (b, -a) -> translate (-2, +5) -> (b - 2, -a + 5) = (1, 9)
    # -> b = 3, a = -4 -> M(-4, 3), a + b = -1
    m20 = (-4, 3)
    assert translate(rot_90_cw(m20), -2, 5) == (1, 9)
    assert m20[0] + m20[1] == -1


# ==============================================================================
# 2. INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE, ZERO OVERLAPPING LABELS)
# ==============================================================================
# SVG 1: Two-panel coordinate plane (Left: Translation (+4, +2), Right: Reflections across X, Y, y=x)
# Left panel origin: (162, 118), scale = 22px per unit (x in [-4, 4], y in [-3, 4])
#   A(-3,-1) -> (96, 140), B(-1,-1) -> (140, 140), C(-3,1) -> (96, 96)
#   A'(1,1)  -> (184, 96), B'(3,1)  -> (228, 96),  C'(1,3) -> (184, 52)
# Right panel origin: (478, 118), scale = 22px per unit (x in [-4, 4], y in [-3, 4])
#   P(3, 1)  -> (544, 96)
#   P1(3,-1) -> (544, 140) [reflect X]
#   P2(-3,1) -> (412, 96)  [reflect Y]
#   P3(1, 3) -> (500, 52)  [reflect y=x]
#   Line y=x from (-3,-3) -> (412, 184) to (3.5, 3.5) -> (555, 41)
SVG_TRANSLATION_REFLECTION = """
<svg viewBox="0 0 640 226" width="100%" height="210" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <defs>
    <marker id="arr-pink" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#E05A9A"/>
    </marker>
    <marker id="arr-axis" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M 0 2 L 9 5 L 0 8 z" fill="#64748B"/>
    </marker>
  </defs>

  <rect x="2" y="2" width="636" height="222" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- ===================== LEFT PANEL: TRANSLATION ===================== -->
  <text x="162" y="21" text-anchor="middle" font-size="12" font-weight="800" fill="#1D6FA5">การเลื่อนขนาน: เลื่อนขวา 4, ขึ้น 2  (+4, +2)</text>

  <!-- Grid Left: x from 74 to 250 (step 22), y from 30 to 184 (step 22) -->
  <g stroke="#E2E8F0" stroke-width="0.9">
    <line x1="74" y1="30" x2="74" y2="184"/>
    <line x1="96" y1="30" x2="96" y2="184"/>
    <line x1="118" y1="30" x2="118" y2="184"/>
    <line x1="140" y1="30" x2="140" y2="184"/>
    <line x1="184" y1="30" x2="184" y2="184"/>
    <line x1="206" y1="30" x2="206" y2="184"/>
    <line x1="228" y1="30" x2="228" y2="184"/>
    <line x1="250" y1="30" x2="250" y2="184"/>
    <line x1="74" y1="30" x2="250" y2="30"/>
    <line x1="74" y1="52" x2="250" y2="52"/>
    <line x1="74" y1="74" x2="250" y2="74"/>
    <line x1="74" y1="96" x2="250" y2="96"/>
    <line x1="74" y1="140" x2="250" y2="140"/>
    <line x1="74" y1="162" x2="250" y2="162"/>
    <line x1="74" y1="184" x2="250" y2="184"/>
  </g>

  <!-- Axes Left -->
  <line x1="66" y1="118" x2="262" y2="118" stroke="#64748B" stroke-width="1.4" marker-end="url(#arr-axis)"/>
  <line x1="162" y1="190" x2="162" y2="26" stroke="#64748B" stroke-width="1.4" marker-end="url(#arr-axis)"/>
  <text x="267" y="122" font-size="10.5" font-weight="700" fill="#475569">X</text>
  <text x="167" y="34" font-size="10.5" font-weight="700" fill="#475569">Y</text>
  <text x="155" y="130" text-anchor="end" font-size="9.5" fill="#64748B">0</text>

  <!-- Original Triangle ABC (Sky-Blue) -->
  <polygon points="96,140 140,140 96,96" fill="rgba(56,189,248,0.22)" stroke="#3B9EE3" stroke-width="2"/>
  <circle cx="96" cy="140" r="3.2" fill="#1D6FA5"/>
  <circle cx="140" cy="140" r="3.2" fill="#1D6FA5"/>
  <circle cx="96" cy="96" r="3.2" fill="#1D6FA5"/>
  <text x="88" y="155" text-anchor="middle" font-size="9.8" font-weight="700" fill="#1D6FA5">A(-3,-1)</text>
  <text x="142" y="155" text-anchor="middle" font-size="9.8" font-weight="700" fill="#1D6FA5">B(-1,-1)</text>
  <text x="86" y="90" text-anchor="middle" font-size="9.8" font-weight="700" fill="#1D6FA5">C(-3,1)</text>

  <!-- Image Triangle A'B'C' (Pastel Pink) -->
  <polygon points="184,96 228,96 184,52" fill="rgba(244,114,182,0.24)" stroke="#E05A9A" stroke-width="2"/>
  <circle cx="184" cy="96" r="3.2" fill="#BE3B78"/>
  <circle cx="228" cy="96" r="3.2" fill="#BE3B78"/>
  <circle cx="184" cy="52" r="3.2" fill="#BE3B78"/>
  <text x="190" y="110" text-anchor="middle" font-size="9.8" font-weight="700" fill="#BE3B78">A'(1,1)</text>
  <text x="242" y="109" text-anchor="middle" font-size="9.8" font-weight="700" fill="#BE3B78">B'(3,1)</text>
  <text x="206" y="49" text-anchor="middle" font-size="9.8" font-weight="700" fill="#BE3B78">C'(1,3)</text>

  <!-- Translation Arrow C -> C' -->
  <line x1="101" y1="93" x2="177" y2="55" stroke="#E05A9A" stroke-width="1.6" stroke-dasharray="4,3" marker-end="url(#arr-pink)"/>
  <rect x="115" y="55" width="44" height="16" rx="5" fill="#FFF0F6" stroke="#F472B6" stroke-width="1"/>
  <text x="137" y="66.5" text-anchor="middle" font-size="9.5" font-weight="800" fill="#BE3B78">(+4, +2)</text>

  <!-- Legend Left -->
  <rect x="44" y="196" width="236" height="20" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
  <rect x="54" y="201" width="10" height="10" rx="2" fill="rgba(56,189,248,0.35)" stroke="#3B9EE3" stroke-width="1.2"/>
  <text x="69" y="209.5" font-size="9.5" font-weight="600" fill="#334155">รูปต้นแบบ (△ABC)</text>
  <rect x="166" y="201" width="10" height="10" rx="2" fill="rgba(244,114,182,0.35)" stroke="#E05A9A" stroke-width="1.2"/>
  <text x="181" y="209.5" font-size="9.5" font-weight="600" fill="#334155">ภาพที่ได้ (△A'B'C')</text>

  <!-- Divider -->
  <line x1="316" y1="14" x2="316" y2="212" stroke="#E2E8F0" stroke-width="1.4" stroke-dasharray="4,4"/>

  <!-- ===================== RIGHT PANEL: REFLECTIONS ===================== -->
  <text x="478" y="21" text-anchor="middle" font-size="12" font-weight="800" fill="#BE3B78">การสะท้อนจุด P(3, 1) ข้ามแกน X, แกน Y และเส้น y = x</text>

  <!-- Grid Right: x from 390 to 566 (step 22), y from 30 to 184 (step 22) -->
  <g stroke="#E2E8F0" stroke-width="0.9">
    <line x1="390" y1="30" x2="390" y2="184"/>
    <line x1="412" y1="30" x2="412" y2="184"/>
    <line x1="434" y1="30" x2="434" y2="184"/>
    <line x1="456" y1="30" x2="456" y2="184"/>
    <line x1="500" y1="30" x2="500" y2="184"/>
    <line x1="522" y1="30" x2="522" y2="184"/>
    <line x1="544" y1="30" x2="544" y2="184"/>
    <line x1="566" y1="30" x2="566" y2="184"/>
    <line x1="390" y1="30" x2="566" y2="30"/>
    <line x1="390" y1="52" x2="566" y2="52"/>
    <line x1="390" y1="74" x2="566" y2="74"/>
    <line x1="390" y1="96" x2="566" y2="96"/>
    <line x1="390" y1="140" x2="566" y2="140"/>
    <line x1="390" y1="162" x2="566" y2="162"/>
    <line x1="390" y1="184" x2="566" y2="184"/>
  </g>

  <!-- Axes Right -->
  <line x1="382" y1="118" x2="578" y2="118" stroke="#64748B" stroke-width="1.4" marker-end="url(#arr-axis)"/>
  <line x1="478" y1="190" x2="478" y2="26" stroke="#64748B" stroke-width="1.4" marker-end="url(#arr-axis)"/>
  <text x="583" y="122" font-size="10.5" font-weight="700" fill="#475569">X</text>
  <text x="483" y="34" font-size="10.5" font-weight="700" fill="#475569">Y</text>

  <!-- Line y = x (dashed purple) -->
  <line x1="412" y1="184" x2="555" y2="41" stroke="#8B5CF6" stroke-width="1.5" stroke-dasharray="5,3"/>
  <text x="562" y="42" font-size="10" font-weight="800" fill="#6D28D9">y = x</text>

  <!-- Reflection guide dashed lines -->
  <line x1="544" y1="96" x2="544" y2="140" stroke="#E05A9A" stroke-width="1.4" stroke-dasharray="3,2"/>
  <line x1="544" y1="96" x2="412" y2="96" stroke="#3B9EE3" stroke-width="1.4" stroke-dasharray="3,2"/>
  <line x1="544" y1="96" x2="500" y2="52" stroke="#8B5CF6" stroke-width="1.4" stroke-dasharray="3,2"/>

  <!-- Original Point P(3, 1) -->
  <circle cx="544" cy="96" r="4.5" fill="#1E293B" stroke="#FFFFFF" stroke-width="1.5"/>
  <rect x="551" y="83" width="42" height="17" rx="4" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1"/>
  <text x="572" y="95" text-anchor="middle" font-size="9.8" font-weight="800" fill="#0F172A">P(3,1)</text>

  <!-- P1(3, -1): Reflect X -->
  <circle cx="544" cy="140" r="4.2" fill="#E05A9A" stroke="#FFFFFF" stroke-width="1.2"/>
  <text x="552" y="154" text-anchor="start" font-size="9.5" font-weight="800" fill="#BE3B78">P₁(3,-1)</text>
  <text x="552" y="165" text-anchor="start" font-size="8.6" font-weight="600" fill="#BE3B78">(สะท้อนแกน X)</text>

  <!-- P2(-3, 1): Reflect Y -->
  <circle cx="412" cy="96" r="4.2" fill="#3B9EE3" stroke="#FFFFFF" stroke-width="1.2"/>
  <text x="380" y="84" text-anchor="middle" font-size="9.5" font-weight="800" fill="#1D6FA5">P₂(-3,1)</text>
  <text x="380" y="73" text-anchor="middle" font-size="8.6" font-weight="600" fill="#1D6FA5">(สะท้อนแกน Y)</text>

  <!-- P3(1, 3): Reflect y = x -->
  <circle cx="500" cy="52" r="4.2" fill="#8B5CF6" stroke="#FFFFFF" stroke-width="1.2"/>
  <text x="454" y="48" text-anchor="end" font-size="9.5" font-weight="800" fill="#6D28D9">P₃(1,3)</text>
  <text x="454" y="59" text-anchor="end" font-size="8.6" font-weight="600" fill="#6D28D9">(สะท้อน y=x)</text>

  <!-- Bottom note right -->
  <rect x="342" y="196" width="272" height="20" rx="6" fill="#FFF0F6" stroke="#F472B6" stroke-width="1"/>
  <text x="478" y="209.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="#BE3B78">ระยะจากจุดต้นแบบถึงเส้นสะท้อน = ระยะจากภาพถึงเส้นสะท้อนเสมอ</text>
</svg>
"""

# SVG 2: Rotation 90° CCW around Origin O(0, 0)
# Left coordinate plane origin: (180, 146), scale = 24px per unit (x in [-4, 5], y in [-1, 5])
#   A(3, 1)  -> (252, 122), B(4, 1)  -> (276, 122), C(3, 3)  -> (252, 74)
#   A'(-1,3) -> (156, 74),  B'(-1,4) -> (156, 50),  C'(-3,3) -> (108, 74)
SVG_ROTATION_90_CCW = """
<svg viewBox="0 0 640 202" width="100%" height="190" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <defs>
    <marker id="arr-rot" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#E05A9A"/>
    </marker>
    <marker id="arr-ax2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M 0 2 L 9 5 L 0 8 z" fill="#64748B"/>
    </marker>
  </defs>

  <rect x="2" y="2" width="636" height="198" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- Grid Left: x from 84 to 300 (step 24), y from 26 to 170 (step 24) -->
  <g stroke="#E2E8F0" stroke-width="0.9">
    <line x1="84" y1="26" x2="84" y2="170"/>
    <line x1="108" y1="26" x2="108" y2="170"/>
    <line x1="132" y1="26" x2="132" y2="170"/>
    <line x1="156" y1="26" x2="156" y2="170"/>
    <line x1="204" y1="26" x2="204" y2="170"/>
    <line x1="228" y1="26" x2="228" y2="170"/>
    <line x1="252" y1="26" x2="252" y2="170"/>
    <line x1="276" y1="26" x2="276" y2="170"/>
    <line x1="300" y1="26" x2="300" y2="170"/>
    <line x1="84" y1="26" x2="300" y2="26"/>
    <line x1="84" y1="50" x2="300" y2="50"/>
    <line x1="84" y1="74" x2="300" y2="74"/>
    <line x1="84" y1="98" x2="300" y2="98"/>
    <line x1="84" y1="122" x2="300" y2="122"/>
    <line x1="84" y1="170" x2="300" y2="170"/>
  </g>

  <!-- Axes -->
  <line x1="74" y1="146" x2="312" y2="146" stroke="#64748B" stroke-width="1.5" marker-end="url(#arr-ax2)"/>
  <line x1="180" y1="178" x2="180" y2="20" stroke="#64748B" stroke-width="1.5" marker-end="url(#arr-ax2)"/>
  <text x="317" y="150" font-size="10.5" font-weight="700" fill="#475569">X</text>
  <text x="185" y="27" font-size="10.5" font-weight="700" fill="#475569">Y</text>
  <circle cx="180" cy="146" r="3.5" fill="#1E293B"/>
  <text x="172" y="160" text-anchor="end" font-size="10" font-weight="700" fill="#334155">O(0,0)</text>

  <!-- Radii OA and OA' showing 90° angle -->
  <line x1="180" y1="146" x2="252" y2="122" stroke="#3B9EE3" stroke-width="1.5" stroke-dasharray="4,3"/>
  <line x1="180" y1="146" x2="156" y2="74" stroke="#E05A9A" stroke-width="1.5" stroke-dasharray="4,3"/>

  <!-- 90-degree curved arrow from OA toward OA' -->
  <!-- Radius r=46 from O(180,146): along OA direction (3,-1)/sqrt(10) -> (223.6, 131.5), along OA' (-1,-3)/sqrt(10) -> (165.5, 102.4) -->
  <path d="M 223.6 131.5 A 46 46 0 0 0 168 103.5" fill="none" stroke="#E05A9A" stroke-width="2" marker-end="url(#arr-rot)"/>
  <rect x="193" y="96" width="38" height="17" rx="5" fill="#FFF0F6" stroke="#F472B6" stroke-width="1"/>
  <text x="212" y="108" text-anchor="middle" font-size="10" font-weight="800" fill="#BE3B78">90°</text>

  <!-- Original Triangle ABC (Sky-Blue) -->
  <polygon points="252,122 276,122 252,74" fill="rgba(56,189,248,0.24)" stroke="#3B9EE3" stroke-width="2"/>
  <circle cx="252" cy="122" r="3.2" fill="#1D6FA5"/>
  <circle cx="276" cy="122" r="3.2" fill="#1D6FA5"/>
  <circle cx="252" cy="74" r="3.2" fill="#1D6FA5"/>
  <text x="247" y="137" text-anchor="middle" font-size="9.5" font-weight="700" fill="#1D6FA5">A(3,1)</text>
  <text x="291" y="137" text-anchor="middle" font-size="9.5" font-weight="700" fill="#1D6FA5">B(4,1)</text>
  <text x="271" y="70" text-anchor="middle" font-size="9.5" font-weight="700" fill="#1D6FA5">C(3,3)</text>

  <!-- Rotated Triangle A'B'C' (Pastel Pink) -->
  <polygon points="156,74 156,50 108,74" fill="rgba(244,114,182,0.24)" stroke="#E05A9A" stroke-width="2"/>
  <circle cx="156" cy="74" r="3.2" fill="#BE3B78"/>
  <circle cx="156" cy="50" r="3.2" fill="#BE3B78"/>
  <circle cx="108" cy="74" r="3.2" fill="#BE3B78"/>
  <text x="150" y="90" text-anchor="end" font-size="9.5" font-weight="700" fill="#BE3B78">A'(-1,3)</text>
  <text x="152" y="42" text-anchor="middle" font-size="9.5" font-weight="700" fill="#BE3B78">B'(-1,4)</text>
  <text x="90" y="90" text-anchor="middle" font-size="9.5" font-weight="700" fill="#BE3B78">C'(-3,3)</text>

  <!-- Divider -->
  <line x1="336" y1="16" x2="336" y2="186" stroke="#E2E8F0" stroke-width="1.4" stroke-dasharray="4,4"/>

  <!-- Right Side: Visual Key & Rule -->
  <text x="486" y="34" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1E293B">การหมุน 90° ทวนเข็มนาฬิการอบจุดกำเนิด</text>

  <rect x="356" y="46" width="260" height="44" rx="10" fill="#FFF0F6" stroke="#F472B6" stroke-width="1.4"/>
  <text x="486" y="65" text-anchor="middle" font-size="13.5" font-weight="800" fill="#BE3B78">(x, y)  →  (-y, x)</text>
  <text x="486" y="81" text-anchor="middle" font-size="10.2" font-weight="600" fill="#64748B">สลับตำแหน่ง x กับ y แล้วกลับเครื่องหมายตัวหน้า</text>

  <rect x="356" y="100" width="260" height="42" rx="10" fill="#EFF8FF" stroke="#38BDF8" stroke-width="1.3"/>
  <text x="486" y="117" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1D6FA5">ตรวจสอบจากภาพ:  A(3, 1) → A'(-1, 3)</text>
  <text x="486" y="133" text-anchor="middle" font-size="10.2" font-weight="600" fill="#475569">OA = OA' = √10 หน่วย และ ∠AOA' = 90°</text>

  <rect x="356" y="150" width="260" height="36" rx="9" fill="#FFFFFF" stroke="#DCE7F5" stroke-width="1.2"/>
  <text x="486" y="165" text-anchor="middle" font-size="10" font-weight="700" fill="#334155">จำง่าย: ทวนเข็ม 90° = ตามเข็ม 270°</text>
  <text x="486" y="179" text-anchor="middle" font-size="9.8" font-weight="600" fill="#64748B">ระยะจากจุดหมุนถึงจุดต้นแบบและภาพเท่ากันเสมอ</text>
</svg>
"""


# ==============================================================================
# 3. CHAPTER SPECIFICATION
# ==============================================================================
SPEC = {
    "chapter_no": "14",
    "kicker": "คณิตศาสตร์ ม.ต้น · บทที่ 14",
    "title_main": "การแปลงทางเรขาคณิต",
    "title_accent": "(Geometric Transformations)",
    "subtitle": "เข้าใจสมบัติและสูตรการเปลี่ยนพิกัด (x, y) ของการเลื่อนขนาน การสะท้อนข้ามแกนและเส้นตรง การหมุนรอบจุดกำเนิด (90°, 180°, 270°) การหมุนรอบจุดทั่วไป และการแปลงต่อเนื่อง 2 ขั้นตอน พร้อมแบบฝึกหัด 20 ข้อและเฉลยละเอียด",
    "parts": [
        # ======================================================================
        # PART 1
        # ======================================================================
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "การเลื่อนขนาน (Translation) และการสะท้อน (Reflection)",
            "toc_desc": "สมบัติการแปลงทางเรขาคณิต สูตรพิกัด (x, y) ของการเลื่อนขนาน และการสะท้อนข้ามแกน X, แกน Y, เส้น y = x, x = a, y = b",
            "theory_pages": [
                {
                    "title": "การเลื่อนขนานและการสะท้อนบนระนาบพิกัดฉาก",
                    "toc_title": "1.1 ความหมายของการแปลง การเลื่อนขนาน และการสะท้อน",
                    "toc_desc": "สมบัติความเท่ากันทุกประการ กราฟพิกัดฉากแสดงภาพต้นแบบและภาพหลังเลื่อนขนานกับสะท้อน",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
                      <h2 class="ch-title">การเลื่อนขนานและการสะท้อนบนระนาบพิกัดฉาก</h2>
                      <p class="ch-lead">ทำความเข้าใจแนวคิดของการแปลงทางเรขาคณิตทั้ง 3 แบบหลักในระดับ ม.ต้น พร้อมภาพแสดงการเปลี่ยนตำแหน่งพิกัดแบบเห็นภาพชัดเจน</p>
                    </div>

                    <div class="sub-h3">1. สมบัติพื้นฐานของการแปลงทางเรขาคณิต (Isometric Transformations)</div>
                    <p class="prose">
                      การแปลงทางเรขาคณิตที่เรียนในระดับ ม.2 ได้แก่ <b>การเลื่อนขนาน</b> <b>การสะท้อน</b> และ <b>การหมุน</b>
                      มีสมบัติสำคัญร่วมกันคือ <b>ภาพที่ได้จากการแปลงจะเท่ากันทุกประการกับรูปต้นแบบเสมอ</b>
                      นั่นคือ ความยาวด้าน ขนาดของมุม และพื้นที่ของรูปจะไม่เปลี่ยนแปลง เปลี่ยนเพียงตำแหน่งหรือทิศทางการวางรูปเท่านั้น
                    </p>

                    {SVG_TRANSLATION_REFLECTION}

                    <div class="sub-h3">2. หลักการคิดของการเลื่อนขนานและการสะท้อน</div>
                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">การเลื่อนขนาน (Translation)</span>
                        <div class="mr-title">เลื่อนทุกจุดไปทิศทางและระยะเท่ากัน</div>
                        <p>
                          • เลื่อนตามแกน X: ไปทางขวา {m("+h")}, ไปทางซ้าย {m("-h")}<br>
                          • เลื่อนตามแกน Y: ขึ้นด้านบน {m("+k")}, ลงด้านล่าง {m("-k")}<br>
                          • สูตรเปลี่ยนพิกัด: <b>{m("(x, y) → (x + h, y + k)")}</b>
                        </p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">การสะท้อน (Reflection)</span>
                        <div class="mr-title">พลิกรูปข้ามเส้นสะท้อนเหมือนกระจกเงา</div>
                        <p>
                          • เส้นเชื่อมจุดต้นแบบกับภาพจะ <b>ตั้งฉาก</b> กับเส้นสะท้อน<br>
                          • จุดต้นแบบและภาพอยู่ <b>ห่างจากเส้นสะท้อนเท่ากัน</b><br>
                          • จุดที่อยู่บนเส้นสะท้อนพอดีจะอยู่ที่เดิมไม่ย้ายตำแหน่ง
                        </p>
                      </div>
                    </div>

                    <div class="warn-strip">
                      <b>ข้อควรระวังในการอ่านโจทย์:</b> การเลื่อนขนานต้องดูเครื่องหมายให้ถูกเสมอ (ซ้าย/ลง เป็นลบ, ขวา/ขึ้น เป็นบวก)
                      ส่วนการสะท้อนข้ามแกน X ให้กลับเครื่องหมายที่ <b>ค่า y</b> (ไม่ใช่ค่า x) เพราะจุดย้ายจากบนลงล่างหรือจากล่างขึ้นบน
                    </div>
                    """,
                },
                {
                    "title": "ตารางสูตรเปลี่ยนพิกัด (x, y) และตัวอย่างการคำนวณ",
                    "toc_title": "1.2 ตารางสูตรเปลี่ยนพิกัด (x, y) และการสะท้อนข้ามเส้นตรง",
                    "toc_desc": "สรุปสูตรเลื่อนขนาน สะท้อนแกน X, Y, y = x, y = -x, x = a, y = b พร้อมตัวอย่าง 3 ข้อ",
                    "html": f"""
                    <div class="sub-h3">3. ตารางสรุปสูตรการเปลี่ยนพิกัด {m("(x, y)")} (เลื่อนขนานและสะท้อน)</div>
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th style="width:36%;">ชนิดของการแปลง</th>
                          <th style="width:28%;">พิกัดใหม่ที่ได้</th>
                          <th style="width:36%;">วิธีจำให้แม่น</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>เลื่อนขนาน</b> ขวา/ซ้าย {m("h")}, ขึ้น/ลง {m("k")}</td>
                          <td><b>{m("(x + h, y + k)")}</b></td>
                          <td>บวก/ลบตามแกน X และแกน Y ตรงๆ</td>
                        </tr>
                        <tr>
                          <td><b>สะท้อนข้ามแกน X</b> (เส้น {m("y = 0")})</td>
                          <td><b>{m("(x, -y)")}</b></td>
                          <td>ข้ามแกน X → ค่า {m("x")} คงเดิม, กลับเครื่องหมาย {m("y")}</td>
                        </tr>
                        <tr>
                          <td><b>สะท้อนข้ามแกน Y</b> (เส้น {m("x = 0")})</td>
                          <td><b>{m("(-x, y)")}</b></td>
                          <td>ข้ามแกน Y → ค่า {m("y")} คงเดิม, กลับเครื่องหมาย {m("x")}</td>
                        </tr>
                        <tr>
                          <td><b>สะท้อนข้ามเส้นตรง {m("y = x")}</b></td>
                          <td><b>{m("(y, x)")}</b></td>
                          <td>สลับที่ตัวเลข {m("x")} กับ {m("y")} ตรงๆ</td>
                        </tr>
                        <tr>
                          <td><b>สะท้อนข้ามเส้นตรง {m("y = -x")}</b></td>
                          <td><b>{m("(-y, -x)")}</b></td>
                          <td>สลับที่ {m("x")} กับ {m("y")} แล้วกลับเครื่องหมายทั้งคู่</td>
                        </tr>
                        <tr>
                          <td><b>สะท้อนข้ามเส้นตั้ง {m("x = a")}</b></td>
                          <td><b>{m("(2a - x, y)")}</b></td>
                          <td>ค่า {m("y")} คงเดิม, ค่า {m("x")} ใช้สูตร {m("2a - x")}</td>
                        </tr>
                        <tr>
                          <td><b>สะท้อนข้ามเส้นนอน {m("y = b")}</b></td>
                          <td><b>{m("(x, 2b - y)")}</b></td>
                          <td>ค่า {m("x")} คงเดิม, ค่า {m("y")} ใช้สูตร {m("2b - y")}</td>
                        </tr>
                      </tbody>
                    </table>

                    <div class="sub-h3">4. ตัวอย่างการหาพิกัดจากการเลื่อนขนานและการสะท้อน</div>
                    <div class="two-col">
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 1 · การเลื่อนขนาน</div>
                        <p class="ex-q">(1) เลื่อนจุด {m("A(-2, 5)")} ไปทางขวา 4 หน่วย และลง 3 หน่วย ได้จุดใด<br>(2) ถ้าเลื่อน {m("B(1, -2)")} ไปเป็น {m("B'(6, 3)")} เป็นการเลื่อนอย่างไร</p>
                        <div class="ex-sol">
                          (1) {m("A' = (-2 + 4, 5 - 3) = (2, 2)")}<br>
                          (2) {m("h = 6 - 1 = +5")}, {m("k = 3 - (-2) = +5")}<br>
                          คือเลื่อนไปทางขวา 5 หน่วย และขึ้นด้านบน 5 หน่วย
                          <div class="ans-highlight">ตอบ (1) A'(2, 2) &nbsp;|&nbsp; (2) ขวา 5, ขึ้น 5</div>
                        </div>
                      </div>
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 2 · สะท้อนข้ามแกนและเส้น y = x</div>
                        <p class="ex-q">กำหนดจุด {m("P(4, -2)")} จงหาภาพสะท้อนข้าม (1) แกน X, (2) แกน Y และ (3) เส้นตรง {m("y = x")}</p>
                        <div class="ex-sol">
                          (1) ข้ามแกน X → {m("(x, -y) = (4, -(-2)) = (4, 2)")}<br>
                          (2) ข้ามแกน Y → {m("(-x, y) = (-4, -2)")}<br>
                          (3) ข้าม {m("y = x")} → {m("(y, x) = (-2, 4)")}
                          <div class="ans-highlight">ตอบ (4, 2), (-4, -2) และ (-2, 4)</div>
                        </div>
                      </div>
                    </div>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 3 · สะท้อนข้ามเส้นตรง x = a และ y = b</div>
                      <p class="ex-q">จงหาภาพสะท้อนของจุด {m("Q(5, 1)")} เมื่อสะท้อนข้าม (1) เส้นตรง {m("x = 2")} และ (2) เส้นตรง {m("y = 3")}</p>
                      <div class="ex-sol">
                        • <b>(1) สะท้อนข้าม {m("x = 2")}:</b> ใช้สูตร {m("(2a - x, y)")} โดย {m("a = 2")} → {m("Q₁ = (2(2) - 5, 1) = (-1, 1)")}<br>
                        &nbsp;&nbsp;(ตรวจความเข้าใจ: จาก {m("x = 5")} ไปหาเส้น {m("x = 2")} ห่าง 3 หน่วย จึงเลยไปอีกฝั่ง 3 หน่วยได้ {m("2 - 3 = -1")})<br>
                        • <b>(2) สะท้อนข้าม {m("y = 3")}:</b> ใช้สูตร {m("(x, 2b - y)")} โดย {m("b = 3")} → {m("Q₂ = (5, 2(3) - 1) = (5, 5)")}
                        <div class="ans-highlight">ตอบ (1) Q₁(-1, 1) &nbsp;|&nbsp; (2) Q₂(5, 5)</div>
                      </div>
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 1,
                    "tag": "พื้นฐาน · เลื่อนขนานจุด",
                    "body": "จงหาพิกัดของจุด A' ที่ได้จากการเลื่อนขนานจุด A(2, -5) ไปทางขวา 4 หน่วย และเลื่อนขึ้นด้านบน 7 หน่วย",
                    "short_ans": "A'(6, 2)",
                    "sol_html": (
                        "<p>เลื่อนขวา 4 หน่วย (h = +4) และเลื่อนขึ้น 7 หน่วย (k = +7)<br>"
                        "พิกัดใหม่: A' = (2 + 4, -5 + 7) = <b>(6, 2)</b></p>"
                    ),
                },
                {
                    "num": 2,
                    "tag": "พื้นฐาน · เลื่อนขนานรูปสามเหลี่ยม",
                    "body": "กำหนดรูปสามเหลี่ยม ABC มีจุดยอดที่ A(-3, 2), B(1, -4) และ C(0, 5) จงหาพิกัดของจุดยอด A', B', C' เมื่อเลื่อนขนานไปทางซ้าย 2 หน่วย และลงด้านล่าง 3 หน่วย",
                    "short_ans": "A'(-5,-1), B'(-1,-7), C'(-2,2)",
                    "sol_html": (
                        "<p>เลื่อนซ้าย 2 หน่วย (h = -2) และลง 3 หน่วย (k = -3) ใช้สูตร (x - 2, y - 3):<br>"
                        "• A' = (-3 - 2, 2 - 3) = <b>(-5, -1)</b><br>"
                        "• B' = (1 - 2, -4 - 3) = <b>(-1, -7)</b><br>"
                        "• C' = (0 - 2, 5 - 3) = <b>(-2, 2)</b></p>"
                    ),
                },
                {
                    "num": 3,
                    "tag": "พื้นฐาน · หาเวกเตอร์เลื่อนขนานแล้วนำไปใช้",
                    "body": "การเลื่อนขนานแบบหนึ่งส่งจุด P(-4, 3) ไปยังจุด P'(2, -5) จงหาว่าภายใต้การเลื่อนขนานแบบเดียวกัน จุด Q(1, 4) จะถูกส่งไปยังจุดใด",
                    "short_ans": "Q'(7, -4)",
                    "sol_html": (
                        "<p>หาค่าการเลื่อน (h, k) จาก P(-4, 3) → P'(2, -5):<br>"
                        "h = 2 - (-4) = +6 และ k = -5 - 3 = -8 (ขวา 6, ลง 8)<br>"
                        "นำไปใช้กับ Q(1, 4): Q' = (1 + 6, 4 - 8) = <b>(7, -4)</b></p>"
                    ),
                },
                {
                    "num": 4,
                    "tag": "พื้นฐาน · ย้อนหาจุดต้นแบบจากการเลื่อนขนาน",
                    "body": "เมื่อเลื่อนขนานจุด M ไปทางซ้าย 5 หน่วย และขึ้นด้านบน 3 หน่วย จะได้ภาพเป็นจุด M'(1, -2) จงหาพิกัดของจุดต้นแบบ M",
                    "short_ans": "M(6, -5)",
                    "sol_html": (
                        "<p>ให้จุดต้นแบบคือ M(x, y) จากเงื่อนไขจะได้ (x - 5, y + 3) = (1, -2)<br>"
                        "แก้สมการ: x - 5 = 1 → x = 6 และ y + 3 = -2 → y = -5<br>"
                        "ดังนั้นจุดต้นแบบคือ <b>M(6, -5)</b></p>"
                    ),
                },
                {
                    "num": 5,
                    "tag": "พื้นฐาน · สะท้อนข้ามแกน X, แกน Y และ y = x",
                    "body": "กำหนดจุด A(4, -3) จงหาพิกัดของภาพที่ได้จากการสะท้อนจุด A ข้าม (1) แกน X, (2) แกน Y และ (3) เส้นตรง y = x",
                    "short_ans": "(4,3), (-4,-3), (-3,4)",
                    "sol_html": (
                        "<p>จากจุดต้นแบบ A(4, -3):<br>"
                        "(1) สะท้อนข้ามแกน X → (x, -y) = <b>(4, 3)</b><br>"
                        "(2) สะท้อนข้ามแกน Y → (-x, y) = <b>(-4, -3)</b><br>"
                        "(3) สะท้อนข้ามเส้นตรง y = x → (y, x) = <b>(-3, 4)</b></p>"
                    ),
                },
                {
                    "num": 6,
                    "tag": "มาตรฐาน · สะท้อนข้ามเส้นตรง y = -x",
                    "body": "จงหาพิกัดของจุด B' ที่ได้จากการสะท้อนจุด B(-2, 5) ข้ามเส้นตรง y = -x",
                    "short_ans": "B'(-5, 2)",
                    "sol_html": (
                        "<p>สูตรการสะท้อนข้ามเส้นตรง y = -x คือ (x, y) → (-y, -x)<br>"
                        "แทนค่า x = -2, y = 5 จะได้ B' = (-5, -(-2)) = <b>(-5, 2)</b></p>"
                    ),
                },
                {
                    "num": 7,
                    "tag": "มาตรฐาน · สะท้อนข้ามเส้นตรง x = a และ y = b",
                    "body": "กำหนดจุด C(5, 2) จงหาภาพสะท้อนของจุด C เมื่อสะท้อนข้าม (1) เส้นตรง x = 1 และ (2) เส้นตรง y = -1",
                    "short_ans": "(-3, 2) และ (5, -4)",
                    "sol_html": (
                        "<p>(1) สะท้อนข้ามเส้นตรง x = 1 (a = 1): ใช้สูตร (2a - x, y) = (2(1) - 5, 2) = <b>(-3, 2)</b><br>"
                        "(2) สะท้อนข้ามเส้นตรง y = -1 (b = -1): ใช้สูตร (x, 2b - y) = (5, 2(-1) - 2) = <b>(5, -4)</b></p>"
                    ),
                },
                {
                    "num": 8,
                    "tag": "มาตรฐาน · หาสมการเส้นสะท้อน",
                    "body": "ถ้าจุด P'(3, -2) เป็นภาพที่ได้จากการสะท้อนจุด P(3, 4) ข้ามเส้นตรงเส้นหนึ่ง จงหาสมการของเส้นสะท้อนนั้น",
                    "short_ans": "y = 1",
                    "sol_html": (
                        "<p>สังเกตว่าค่า x คงเดิม (x = 3) แต่ค่า y เปลี่ยนจาก 4 เป็น -2 แสดงว่าเส้นสะท้อนเป็นเส้นแนวนอน y = b<br>"
                        f"เส้นสะท้อนอยู่กึ่งกลางระหว่าง y = 4 กับ y = -2 พอดี: b = {frac('4 + (-2)', '2')} = {frac('2', '2')} = 1<br>"
                        "ดังนั้นสมการของเส้นสะท้อนคือ <b>y = 1</b></p>"
                    ),
                },
                {
                    "num": 9,
                    "tag": "มาตรฐาน · สะท้อนสามเหลี่ยมและหาพื้นที่",
                    "body": "รูปสามเหลี่ยม ABC มีจุดยอด A(1, 2), B(5, 2) และ C(1, 6) เมื่อสะท้อนรูปสามเหลี่ยมนี้ข้ามแกน Y จะได้รูปสามเหลี่ยม A'B'C' จงหาพิกัดจุดยอดทั้งสามและพื้นที่ของ △A'B'C'",
                    "short_ans": "A'(-1,2), B'(-5,2), C'(-1,6); พื้นที่ 8",
                    "sol_html": (
                        "<p>สะท้อนข้ามแกน Y ใช้สูตร (-x, y) จะได้ <b>A'(-1, 2), B'(-5, 2), C'(-1, 6)</b><br>"
                        "เนื่องจาก A'B' ขนานแกน X ยาว |-1 - (-5)| = 4 หน่วย และ A'C' ขนานแกน Y ยาว |6 - 2| = 4 หน่วย (ตั้งฉากกันที่ A')<br>"
                        f"พื้นที่ △A'B'C' = {frac('1', '2')} × 4 × 4 = <b>8 ตารางหน่วย</b> (เท่ากับพื้นที่รูปต้นแบบ)</p>"
                    ),
                },
                {
                    "num": 10,
                    "tag": "ประยุกต์ · แก้สมการหาพิกัดจุดต้นแบบ",
                    "body": "กำหนดจุด P(a, b) เมื่อสะท้อนจุด P ข้ามแกน X จะได้ภาพที่มีพิกัดเป็น (2a - 3, b + 6) จงหาพิกัดของจุด P",
                    "short_ans": "P(3, -3)",
                    "sol_html": (
                        "<p>เมื่อสะท้อนจุด P(a, b) ข้ามแกน X จะได้ภาพเป็น (a, -b)<br>"
                        "เทียบพิกัดกับที่โจทย์กำหนด: (a, -b) = (2a - 3, b + 6)<br>"
                        "• แก้หา a: a = 2a - 3 → a = 3<br>"
                        "• แก้หา b: -b = b + 6 → -2b = 6 → b = -3<br>"
                        "ดังนั้นพิกัดของจุดต้นแบบคือ <b>P(3, -3)</b></p>"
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
            "title": "การหมุน (Rotation) รอบจุดกำเนิด และการแปลงต่อเนื่อง",
            "toc_desc": "สูตรหมุน 90°, 180°, 270° ทวนเข็ม/ตามเข็มรอบจุดกำเนิด การหมุนรอบจุด (h, k) และโจทย์แปลงต่อเนื่อง 2 ขั้นตอน",
            "theory_pages": [
                {
                    "title": "การหมุนรอบจุดกำเนิด (90°, 180°, 270°)",
                    "toc_title": "2.1 การหมุนรอบจุดกำเนิดและตารางสูตรเปลี่ยนพิกัด",
                    "toc_desc": "ทิศทางทวนเข็มและตามเข็มนาฬิกา ภาพการหมุน 90° ทวนเข็ม และตารางสรุปสูตรหมุน",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
                      <h2 class="ch-title">การหมุนรอบจุดกำเนิด (Rotation)</h2>
                      <p class="ch-lead">เข้าใจองค์ประกอบของการหมุน ทิศทางทวนเข็มและตามเข็มนาฬิกา พร้อมสูตรเปลี่ยนพิกัดเมื่อหมุนรอบจุดกำเนิด O(0, 0)</p>
                    </div>

                    <div class="sub-h3">1. องค์ประกอบของการหมุนและความเทียบเท่าของมุม</div>
                    <p class="prose">
                      การกำหนดการหมุนต้องระบุให้ครบ 3 อย่าง คือ <b>จุดหมุน</b> (เช่น จุดกำเนิด {m("O(0, 0)")}), <b>ขนาดของมุมหมุน</b>
                      และ <b>ทิศทางการหมุน</b> (<b>ทวนเข็มนาฬิกา</b> เป็นทิศบวก, <b>ตามเข็มนาฬิกา</b> เป็นทิศลบ)
                      โดยมุมที่รวมกันได้ {m("360°")} ในทิศตรงข้ามกันจะให้ภาพเดียวกันเสมอ เช่น หมุน <b>90° ทวนเข็ม</b> จะได้ภาพเดียวกับ <b>270° ตามเข็ม</b>
                    </p>

                    {SVG_ROTATION_90_CCW}

                    <div class="sub-h3">2. ตารางสูตรการหมุนรอบจุดกำเนิด {m("O(0, 0)")}</div>
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th style="width:36%;">มุมและทิศทางการหมุน</th>
                          <th style="width:24%;">พิกัดใหม่ที่ได้</th>
                          <th style="width:40%;">วิธีตรวจสอบอย่างรวดเร็ว</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>90° ทวนเข็มนาฬิกา</b> (= 270° ตามเข็ม)</td>
                          <td><b>{m("(-y, x)")}</b></td>
                          <td>สลับ {m("x, y")} แล้วกลับเครื่องหมาย <b>ตัวหน้า</b></td>
                        </tr>
                        <tr>
                          <td><b>180° ทวนเข็ม หรือ ตามเข็ม</b></td>
                          <td><b>{m("(-x, -y)")}</b></td>
                          <td>ไม่สลับที่ แต่กลับเครื่องหมาย <b>ทั้งสองตัว</b></td>
                        </tr>
                        <tr>
                          <td><b>270° ทวนเข็มนาฬิกา</b> (= 90° ตามเข็ม)</td>
                          <td><b>{m("(y, -x)")}</b></td>
                          <td>สลับ {m("x, y")} แล้วกลับเครื่องหมาย <b>ตัวหลัง</b></td>
                        </tr>
                      </tbody>
                    </table>

                    <div class="warn-strip">
                      <b>เทคนิคกันสับสนระหว่าง 90° ทวนเข็ม กับ 90° ตามเข็ม:</b> ลองทดสอบกับจุดง่ายๆ เช่น {m("(1, 0)")} บนแกน X ด้านขวา
                      ถ้าหมุน <b>90° ทวนเข็ม</b> จะขึ้นไปอยู่บนแกน Y ด้านบนคือ {m("(0, 1)")} (ตรงกับ {m("(-y, x)")})
                      แต่ถ้าหมุน <b>90° ตามเข็ม</b> จะลงไปอยู่ด้านล่างคือ {m("(0, -1)")} (ตรงกับ {m("(y, -x)")})
                    </div>
                    """,
                },
                {
                    "title": "การหมุนรอบจุดทั่วไป (h, k) และการแปลงต่อเนื่อง 2 ขั้นตอน",
                    "toc_title": "2.2 การหมุนรอบจุด (h, k) และการแปลงต่อเนื่อง 2 ขั้นตอน",
                    "toc_desc": "วิธีหมุนรอบจุดที่ไม่ใช่จุดกำเนิด และลำดับขั้นตอนการทำโจทย์แปลงต่อเนื่อง 2 ขั้น",
                    "html": f"""
                    <div class="sub-h3">3. เทคนิคการหมุนรอบจุด {m("C(h, k)")} และการแปลงต่อเนื่อง</div>
                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">หมุนรอบจุด C(h, k)</span>
                        <div class="mr-title">3 ขั้นตอน: ลบจุดหมุน → หมุน → บวกกลับ</div>
                        <p>
                          1. เลื่อนจุดหมุนมาที่ {m("(0, 0)")}: หา {m("(x - h, y - k)")}<br>
                          2. ใช้สูตรหมุนรอบจุดกำเนิดตามมุมที่กำหนด<br>
                          3. บวก {m("(h, k)")} กลับเข้าไป จะได้พิกัดภาพจริง
                        </p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">การแปลงต่อเนื่อง 2 ขั้น</span>
                        <div class="mr-title">ทำทีละขั้นตามลำดับที่โจทย์สั่ง</div>
                        <p>
                          • นำจุดต้นแบบ {m("P")} แปลงขั้นที่ 1 ให้ได้ {m("P'")} ก่อน<br>
                          • แล้วนำ {m("P'")} ไปแปลงขั้นที่ 2 ต่อเป็น {m("P''")}<br>
                          • <b>ห้ามสลับลำดับ</b> เพราะคำตอบมักต่างกัน
                        </p>
                      </div>
                    </div>

                    <div class="sub-h3">4. ตัวอย่างการหมุนและการแปลงต่อเนื่อง</div>
                    <div class="two-col">
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 4 · หมุนจุดรอบจุดกำเนิด</div>
                        <p class="ex-q">กำหนดจุด {m("A(2, 5)")} จงหาพิกัดหลังหมุนรอบจุดกำเนิด (1) 90° ทวนเข็ม, (2) 180°, (3) 90° ตามเข็ม</p>
                        <div class="ex-sol">
                          (1) 90° ทวนเข็ม → {m("(-y, x) = (-5, 2)")}<br>
                          (2) 180° → {m("(-x, -y) = (-2, -5)")}<br>
                          (3) 90° ตามเข็ม → {m("(y, -x) = (5, -2)")}
                          <div class="ans-highlight">ตอบ (-5, 2), (-2, -5) และ (5, -2)</div>
                        </div>
                      </div>
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 5 · การแปลงต่อเนื่อง 2 ขั้นตอน</div>
                        <p class="ex-q">สะท้อนจุด {m("P(3, -1)")} ข้ามแกน Y แล้วเลื่อนขนานไปทางขวา 5 หน่วย ขึ้น 4 หน่วย จะได้จุดใด</p>
                        <div class="ex-sol">
                          <b>ขั้นที่ 1 (สะท้อนแกน Y):</b> {m("P(3, -1) → P'(-3, -1)")}<br>
                          <b>ขั้นที่ 2 (เลื่อนขวา 5, ขึ้น 4):</b><br>
                          {m("P'' = (-3 + 5, -1 + 4) = (2, 3)")}
                          <div class="ans-highlight">ตอบ P''(2, 3)</div>
                        </div>
                      </div>
                    </div>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 6 · การหมุนรอบจุด C(h, k) ที่ไม่ใช่จุดกำเนิด</div>
                      <p class="ex-q">จงหาพิกัดของจุด {m("P'")} เมื่อหมุนจุด {m("P(5, 3)")} รอบจุดหมุน {m("C(2, 1)")} ทวนเข็มนาฬิกาเป็นมุม {m("90°")}</p>
                      <div class="ex-sol">
                        <b>ขั้นที่ 1 (ลบจุดหมุน C):</b> {m("(5 - 2, 3 - 1) = (3, 2)")}<br>
                        <b>ขั้นที่ 2 (หมุน 90° ทวนเข็ม ใช้สูตร (-y, x)):</b> {m("(3, 2) → (-2, 3)")}<br>
                        <b>ขั้นที่ 3 (บวกจุดหมุน C กลับ):</b> {m("P' = (-2 + 2, 3 + 1) = (0, 4)")}
                        <div class="ans-highlight">ตอบ P'(0, 4)</div>
                      </div>
                    </div>

                    <div class="warn-strip">
                      <b>ข้อสังเกตสำคัญในข้อสอบ ม.ต้น:</b> การสะท้อนข้ามแกน X แล้วสะท้อนต่อข้ามแกน Y จะให้ผลลัพธ์ {m("(x, y) → (x, -y) → (-x, -y)")}
                      ซึ่งเทียบเท่ากับ <b>การหมุน 180° รอบจุดกำเนิด</b> พอดี
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 11,
                    "tag": "พื้นฐาน · หมุนจุดรอบจุดกำเนิด",
                    "body": "กำหนดจุด A(4, 2) จงหาพิกัดของภาพที่ได้จากการหมุนจุด A รอบจุดกำเนิด O(0, 0) เป็นมุม (1) 90° ทวนเข็มนาฬิกา, (2) 180° และ (3) 90° ตามเข็มนาฬิกา",
                    "short_ans": "(-2,4), (-4,-2), (2,-4)",
                    "sol_html": (
                        "<p>จากจุดต้นแบบ A(4, 2):<br>"
                        "(1) หมุน 90° ทวนเข็ม → (-y, x) = <b>(-2, 4)</b><br>"
                        "(2) หมุน 180° → (-x, -y) = <b>(-4, -2)</b><br>"
                        "(3) หมุน 90° ตามเข็ม → (y, -x) = <b>(2, -4)</b></p>"
                    ),
                },
                {
                    "num": 12,
                    "tag": "พื้นฐาน · หมุน 270° ทวนเข็มนาฬิกา",
                    "body": "จงหาพิกัดของจุด B' ที่ได้จากการหมุนจุด B(-3, 5) รอบจุดกำเนิด O(0, 0) ในทิศทางทวนเข็มนาฬิกาเป็นมุม 270°",
                    "short_ans": "B'(5, 3)",
                    "sol_html": (
                        "<p>การหมุน 270° ทวนเข็มนาฬิกา เทียบเท่ากับการหมุน 90° ตามเข็มนาฬิกา ใช้สูตร (x, y) → (y, -x)<br>"
                        "แทนค่า x = -3, y = 5 จะได้ B' = (5, -(-3)) = <b>(5, 3)</b></p>"
                    ),
                },
                {
                    "num": 13,
                    "tag": "พื้นฐาน · ย้อนหาจุดต้นแบบจากการหมุน",
                    "body": "เมื่อหมุนจุด P รอบจุดกำเนิด O(0, 0) ทวนเข็มนาฬิกาเป็นมุม 90° จะได้ภาพเป็นจุด P'(-6, 2) จงหาพิกัดของจุดต้นแบบ P",
                    "short_ans": "P(2, 6)",
                    "sol_html": (
                        "<p>ให้จุดต้นแบบคือ P(x, y) เมื่อหมุน 90° ทวนเข็มจะได้ (-y, x)<br>"
                        "เทียบพิกัด: (-y, x) = (-6, 2) → จะได้ x = 2 และ -y = -6 → y = 6<br>"
                        "ดังนั้นจุดต้นแบบคือ <b>P(2, 6)</b></p>"
                    ),
                },
                {
                    "num": 14,
                    "tag": "มาตรฐาน · หมุนรูปสามเหลี่ยม 180°",
                    "body": "รูปสามเหลี่ยม ABC มีจุดยอดที่ A(1, 0), B(4, 0) และ C(4, 2) เมื่อหมุนรูปสามเหลี่ยมนี้รอบจุดกำเนิด 180° จะได้รูปสามเหลี่ยม A'B'C' จงหาพิกัดจุดยอดทั้งสามและความยาวด้าน B'C'",
                    "short_ans": "A'(-1,0), B'(-4,0), C'(-4,-2); B'C'=2",
                    "sol_html": (
                        "<p>ใช้สูตรหมุน 180° คือ (x, y) → (-x, -y) จะได้:<br>"
                        "<b>A'(-1, 0), B'(-4, 0) และ C'(-4, -2)</b><br>"
                        "หาความยาว B'C': ทั้งสองจุดมี x = -4 เท่ากัน จึงยาว |0 - (-2)| = <b>2 หน่วย</b> (เท่ากับ BC เดิม)</p>"
                    ),
                },
                {
                    "num": 15,
                    "tag": "มาตรฐาน · แปลงต่อเนื่อง (เลื่อนขนาน → สะท้อน)",
                    "body": "นำจุด P(2, -3) ไปเลื่อนขนานไปทางขวา 3 หน่วยและขึ้นด้านบน 5 หน่วยได้จุด P' จากนั้นนำจุด P' ไปสะท้อนข้ามแกน Y ได้จุด P'' จงหาพิกัดของจุด P' และ P''",
                    "short_ans": "P'(5, 2), P''(-5, 2)",
                    "sol_html": (
                        "<p><b>ขั้นที่ 1 (เลื่อนขวา 3, ขึ้น 5):</b> P' = (2 + 3, -3 + 5) = <b>(5, 2)</b><br>"
                        "<b>ขั้นที่ 2 (สะท้อนข้ามแกน Y ใช้สูตร (-x, y)):</b> P'' = <b>(-5, 2)</b></p>"
                    ),
                },
                {
                    "num": 16,
                    "tag": "มาตรฐาน · แปลงต่อเนื่อง (สะท้อน → หมุน)",
                    "body": "นำจุด Q(-4, 1) ไปสะท้อนข้ามแกน X ได้จุด Q' จากนั้นหมุนจุด Q' รอบจุดกำเนิดทวนเข็มนาฬิกาเป็นมุม 90° ได้จุด Q'' จงหาพิกัดของจุด Q' และ Q''",
                    "short_ans": "Q'(-4, -1), Q''(1, -4)",
                    "sol_html": (
                        "<p><b>ขั้นที่ 1 (สะท้อนข้ามแกน X ใช้สูตร (x, -y)):</b> Q' = <b>(-4, -1)</b><br>"
                        "<b>ขั้นที่ 2 (หมุน 90° ทวนเข็ม ใช้สูตร (-y, x)):</b> Q'' = (-(-1), -4) = <b>(1, -4)</b></p>"
                    ),
                },
                {
                    "num": 17,
                    "tag": "มาตรฐาน · เปรียบเทียบลำดับการแปลง",
                    "body": "กำหนดจุด R(3, 1) ให้หาภาพที่ได้จาก 2 วิธีต่อไปนี้: วิธี ก สะท้อนข้ามแกน X แล้วเลื่อนขึ้น 4 หน่วย, วิธี ข เลื่อนขึ้น 4 หน่วยแล้วสะท้อนข้ามแกน X ภาพที่ได้จากทั้งสองวิธีอยู่ห่างกันกี่หน่วย",
                    "short_ans": "ก (3,3), ข (3,-5); ห่างกัน 8 หน่วย",
                    "sol_html": (
                        "<p>• <b>วิธี ก:</b> R(3, 1) → สะท้อนแกน X ได้ (3, -1) → เลื่อนขึ้น 4 ได้ <b>(3, 3)</b><br>"
                        "• <b>วิธี ข:</b> R(3, 1) → เลื่อนขึ้น 4 ได้ (3, 5) → สะท้อนแกน X ได้ <b>(3, -5)</b><br>"
                        "ทั้งสองจุดมี x = 3 เท่ากัน จึงอยู่ห่างกัน |3 - (-5)| = <b>8 หน่วย</b></p>"
                    ),
                },
                {
                    "num": 18,
                    "tag": "มาตรฐาน · สะท้อน 2 ครั้งเทียบเท่าการหมุน",
                    "body": "นำจุด S(2, 5) ไปสะท้อนข้ามแกน X แล้วนำภาพที่ได้ไปสะท้อนข้ามแกน Y ต่อ จงหาพิกัดของภาพสุดท้าย และระบุว่าการแปลง 2 ขั้นนี้เทียบเท่ากับการหมุนรอบจุดกำเนิดเป็นมุมกี่องศา",
                    "short_ans": "(-2, -5), เทียบเท่าหมุน 180°",
                    "sol_html": (
                        "<p><b>ขั้นที่ 1 (สะท้อนแกน X):</b> (2, 5) → (2, -5)<br>"
                        "<b>ขั้นที่ 2 (สะท้อนแกน Y):</b> (2, -5) → <b>(-2, -5)</b><br>"
                        "เนื่องจาก (x, y) → (-x, -y) จึง <b>เทียบเท่ากับการหมุน 180° รอบจุดกำเนิด</b></p>"
                    ),
                },
                {
                    "num": 19,
                    "tag": "ประยุกต์ · หมุนรอบจุด C(h, k)",
                    "body": "จงหาพิกัดของจุด A' ที่ได้จากการหมุนจุด A(6, 4) รอบจุดหมุน C(2, 1) ในทิศทางทวนเข็มนาฬิกาเป็นมุม 90°",
                    "short_ans": "A'(-1, 5)",
                    "sol_html": (
                        "<p><b>ขั้นที่ 1 (เลื่อนจุดหมุน C(2, 1) มาที่จุดกำเนิด):</b> (6 - 2, 4 - 1) = (4, 3)<br>"
                        "<b>ขั้นที่ 2 (หมุน 90° ทวนเข็ม ใช้สูตร (-y, x)):</b> (4, 3) → (-3, 4)<br>"
                        "<b>ขั้นที่ 3 (บวกพิกัดจุดหมุน C(2, 1) กลับ):</b> A' = (-3 + 2, 4 + 1) = <b>(-1, 5)</b></p>"
                    ),
                },
                {
                    "num": 20,
                    "tag": "ท้าทาย · ย้อนหาจุดต้นแบบจากการแปลง 2 ขั้น",
                    "body": "จุด M(a, b) ถูกหมุนรอบจุดกำเนิดตามเข็มนาฬิกา 90° แล้วเลื่อนขนานไปทางซ้าย 2 หน่วยและขึ้นด้านบน 5 หน่วย ทำให้ได้ภาพสุดท้ายคือ M''(1, 9) จงหาพิกัดของจุด M(a, b) และค่าของ a + b",
                    "short_ans": "M(-4, 3), a + b = -1",
                    "sol_html": (
                        "<p><b>ขั้นที่ 1:</b> หมุน M(a, b) ตามเข็ม 90° ได้ M'(b, -a)<br>"
                        "<b>ขั้นที่ 2:</b> เลื่อนซ้าย 2, ขึ้น 5 ได้ M''(b - 2, -a + 5)<br>"
                        "เทียบพิกัดกับ M''(1, 9): b - 2 = 1 → b = 3 และ -a + 5 = 9 → a = -4<br>"
                        "ดังนั้นจุดต้นแบบคือ <b>M(-4, 3)</b> และ a + b = -4 + 3 = <b>-1</b></p>"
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
