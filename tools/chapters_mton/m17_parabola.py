#!/usr/bin/env python3
"""
WannBreeze Junior High School Math (คณิตศาสตร์ ม.ต้น)
Chapter 17: ฟังก์ชันกำลังสอง (พาราโบลา) — ระดับ ม.3 เท่านั้น
"""
from fractions import Fraction
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from wannbreeze_handout_engine import build_handout_pdf, frac, m, sqrt


# ==============================================================================
# 100% PYTHON ASSERT VERIFICATION FOR ALL WORKED EXAMPLES & ALL 20 EXERCISES
# ==============================================================================
def verify_all_math():
    def quad_std(a, h, k, x):
        return a * (x - h) ** 2 + k

    def quad_gen(a, b, c, x):
        return a * x**2 + b * x + c

    def vertex_gen(a, b, c):
        h = Fraction(-b, 2 * a)
        k = quad_gen(a, b, c, h)
        return h, k

    # --- Worked Examples ---
    # Ex 1.1: y = -2(x + 3)^2 + 5 => vertex (-3, 5), max = 5
    assert quad_std(-2, -3, 5, -3) == 5
    assert quad_std(-2, -3, 5, -2) < 5

    # Ex 1.2: vertex (2, -3), passes (4, 5) => a = 2, y = 2(x - 2)^2 - 3
    a_ex12 = Fraction(5 - (-3), (4 - 2) ** 2)
    assert a_ex12 == 2
    assert quad_std(a_ex12, 2, -3, 4) == 5
    assert quad_std(a_ex12, 2, -3, 2) == -3

    # Ex 2.1: y = 2x^2 - 8x + 6 => vertex (2, -2), y-int (0, 6), x-int (1, 0), (3, 0)
    assert vertex_gen(2, -8, 6) == (2, -2)
    assert quad_gen(2, -8, 6, 0) == 6
    assert quad_gen(2, -8, 6, 1) == 0 and quad_gen(2, -8, 6, 3) == 0
    for x in (-2, 0, 1, 2, 5):
        assert quad_gen(2, -8, 6, x) == quad_std(2, 2, -2, x)

    # Ex 2.2: y = -x^2 + 6x - 5 = -(x - 3)^2 + 4 => vertex (3, 4), max = 4
    assert vertex_gen(-1, 6, -5) == (3, 4)
    for x in (-1, 0, 3, 5):
        assert quad_gen(-1, 6, -5, x) == quad_std(-1, 3, 4, x)

    # Ex 2.3: Fence 40m against wall => A = x(40 - 2x) = -2x^2 + 40x => x = 10, max = 200
    h23, k23 = vertex_gen(-2, 40, 0)
    assert h23 == 10 and k23 == 200
    assert 10 * (40 - 2 * 10) == 200

    # Ex 2.4: Tea 40 baht, 120 cups; +1 baht => -2 cups
    # R = (40 + x)(120 - 2x) = -2x^2 + 40x + 4800 => x = 10, price = 50, max R = 5000
    h24, k24 = vertex_gen(-2, 40, 4800)
    assert h24 == 10 and k24 == 5000
    assert (40 + h24) == 50 and (40 + h24) * (120 - 2 * h24) == 5000

    # --- Part 1 Exercises (Q1–Q10) ---
    # Q1: y = 3(x - 2)^2 + 4 => opens up, vertex (2, 4), axis x = 2, min y = 4
    assert quad_std(3, 2, 4, 2) == 4 and quad_std(3, 2, 4, 3) == 7 > 4

    # Q2: y = -2(x + 5)^2 - 1 => opens down, vertex (-5, -1), axis x = -5, max y = -1
    assert quad_std(-2, -5, -1, -5) == -1 and quad_std(-2, -5, -1, -4) == -3 < -1

    # Q3: Compare width |a|: A=3, B=1/2, C=2 => narrowest to widest: A, C, B
    abs_a = {"A": abs(Fraction(3, 1)), "B": abs(Fraction(-1, 2)), "C": abs(Fraction(-2, 1))}
    order_q3 = [k for k, _ in sorted(abs_a.items(), key=lambda item: -item[1])]
    assert order_q3 == ["A", "C", "B"]

    # Q4: y = 2x^2 shift left 3, up 7 => y = 2(x + 3)^2 + 7, vertex (-3, 7)
    assert quad_std(2, -3, 7, -3) == 7

    # Q5: Vertex (1, -4), passes (3, 8) => a = 3, y = 3(x - 1)^2 - 4
    a5 = Fraction(8 - (-4), (3 - 1) ** 2)
    assert a5 == 3 and quad_std(a5, 1, -4, 3) == 8

    # Q6: Max at (-2, 9), y-int (0, 1) => a = -2, y = -2(x + 2)^2 + 9, at x=1 => y = -9
    a6 = Fraction(1 - 9, (0 - (-2)) ** 2)
    assert a6 == -2
    assert quad_std(a6, -2, 9, 0) == 1
    assert quad_std(a6, -2, 9, 1) == -9

    # Q7: Passes (-1, 5) and (7, 5), min = -3 => h = 3, k = -3, a = 1/2
    h7 = Fraction(-1 + 7, 2)
    assert h7 == 3
    a7 = Fraction(5 - (-3), (7 - h7) ** 2)
    assert a7 == Fraction(1, 2)
    assert quad_std(a7, h7, -3, -1) == 5 and quad_std(a7, h7, -3, 7) == 5

    # Q8: y = -(x - 4)^2 + c passes (1, 2) => c = 11, max = 11
    c8 = 2 + (1 - 4) ** 2
    assert c8 == 11 and quad_std(-1, 4, c8, 1) == 2

    # Q9: y = (1/2)(x - 2)^2 - 5 shifted right 4, down 3 => vertex (6, -8), at x=10 => y = 0
    h9, k9 = 2 + 4, -5 - 3
    assert (h9, k9) == (6, -8)
    assert quad_std(Fraction(1, 2), h9, k9, 10) == 0

    # Q10: y = 2(x - 3)^2 - 18 => x-intercepts (0, 0) and (6, 0), distance = 6
    assert quad_std(2, 3, -18, 0) == 0 and quad_std(2, 3, -18, 6) == 0
    assert 6 - 0 == 6

    # --- Part 2 Exercises (Q11–Q20) ---
    # Q11: y = x^2 - 6x + 11 = (x - 3)^2 + 2 => vertex (3, 2), min = 2
    assert vertex_gen(1, -6, 11) == (3, 2)
    for x in (-1, 0, 3, 6):
        assert quad_gen(1, -6, 11, x) == quad_std(1, 3, 2, x)

    # Q12: y = -2x^2 + 12x - 13 => vertex (3, 5), axis x = 3, max = 5
    assert vertex_gen(-2, 12, -13) == (3, 5)

    # Q13: y = x^2 - 5x - 6 => y-int (0, -6), x-int (-1, 0) and (6, 0)
    assert quad_gen(1, -5, -6, 0) == -6
    assert quad_gen(1, -5, -6, -1) == 0 and quad_gen(1, -5, -6, 6) == 0

    # Q14: y = x^2 - 8x + c touches x-axis => b^2 - 4ac = 0 => c = 16, point (4, 0)
    c14 = Fraction((-8) ** 2, 4 * 1)
    assert c14 == 16
    assert vertex_gen(1, -8, c14) == (4, 0)

    # Q15: y = 3x^2 - 12x + k has min = 5 => h = 2, k = 17
    h15 = Fraction(12, 6)
    k15 = 5 - (3 * h15**2 - 12 * h15)
    assert h15 == 2 and k15 == 17
    assert vertex_gen(3, -12, k15) == (2, 5)

    # Q16: Two reals sum = 24 => max product = 144 (at 12, 12)
    h16, k16 = vertex_gen(-1, 24, 0)
    assert h16 == 12 and k16 == 144

    # Q17: 60m fence, 4 sides => l = 30 - w, A = -w^2 + 30w => w = 15, l = 15, max A = 225
    h17, k17 = vertex_gen(-1, 30, 0)
    assert h17 == 15 and (30 - h17) == 15 and k17 == 225

    # Q18: 80m net, 3 sides along canal => A = x(80 - 2x) = -2x^2 + 80x => x = 20, max A = 800
    h18, k18 = vertex_gen(-2, 80, 0)
    assert h18 == 20 and (80 - 2 * h18) == 40 and k18 == 800

    # Q19: h = -5t^2 + 20t + 1 => t = 2 s, max height = 21 m
    h19, k19 = vertex_gen(-5, 20, 1)
    assert h19 == 2 and k19 == 21

    # Q20: Ticket 200 baht, 300 people; -10 baht => +25 people
    # R = (200 - 10x)(300 + 25x) = -250x^2 + 2000x + 60000 => x = 4, price = 160, max R = 64000
    h20, k20 = vertex_gen(-250, 2000, 60000)
    assert h20 == 4 and k20 == 64000
    assert (200 - 10 * h20) == 160 and (300 + 25 * h20) == 400
    assert 160 * 400 == 64000

    print("ALL 20 EXERCISES & 6 WORKED EXAMPLES VERIFIED VIA PYTHON ASSERT.")


# ==============================================================================
# INLINE SVG DIAGRAMS (Pastel Pink & Pastel Sky-Blue, Zero Overlapping Labels)
# ==============================================================================
SVG_PARABOLA_UP_DOWN = """
<svg viewBox="0 0 680 218" width="100%" style="display:block; margin:4px 0 8px 0;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="axArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#64748B"/>
    </marker>
  </defs>

  <!-- Left Panel: a > 0 (Upward) -->
  <rect x="6" y="4" width="328" height="210" rx="14" fill="#F8FCFF" stroke="#BAE6FD" stroke-width="1.5"/>
  <rect x="18" y="13" width="166" height="22" rx="11" fill="#E0F2FE"/>
  <text x="101" y="28" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369A1">กรณีที่ 1 : a &gt; 0 (พาราโบลาหงาย)</text>

  <!-- Axes Left -->
  <line x1="34" y1="168" x2="314" y2="168" stroke="#64748B" stroke-width="1.3" marker-end="url(#axArr)"/>
  <line x1="88" y1="184" x2="88" y2="44" stroke="#64748B" stroke-width="1.3" marker-end="url(#axArr)"/>
  <text x="319" y="172" font-size="11" font-weight="700" fill="#475569">x</text>
  <text x="80" y="48" font-size="11" font-weight="700" fill="#475569">y</text>

  <!-- Dashed symmetry axis x = h -->
  <line x1="186" y1="50" x2="186" y2="168" stroke="#3B9EE3" stroke-width="1.5" stroke-dasharray="4 3"/>
  <text x="186" y="44" text-anchor="middle" font-size="10.2" font-weight="700" fill="#0284C7">แกนสมมาตร x = h</text>

  <!-- Upward Parabola: vertex at (186, 138), endpoints (116, 56) and (256, 56), control y = 2*138 - 56 = 220 -->
  <path d="M 116 56 Q 186 220 256 56" fill="none" stroke="#3B9EE3" stroke-width="3" stroke-linecap="round"/>

  <!-- Vertex marker & horizontal dashed line to y-axis -->
  <line x1="88" y1="138" x2="186" y2="138" stroke="#F472B6" stroke-width="1.2" stroke-dasharray="3 3"/>
  <text x="74" y="142" text-anchor="end" font-size="10.5" font-weight="700" fill="#BE185D">k</text>
  <text x="186" y="182" text-anchor="middle" font-size="10.5" font-weight="700" fill="#0369A1">h</text>
  <circle cx="186" cy="138" r="5" fill="#E05A9A" stroke="#FFFFFF" stroke-width="1.8"/>
  <text x="196" y="150" font-size="10.8" font-weight="700" fill="#BE185D">จุดต่ำสุด (h, k)</text>

  <!-- Bottom note left -->
  <text x="170" y="203" text-anchor="middle" font-size="10.8" font-weight="600" fill="#0369A1">มีค่าต่ำสุด y = k (เกิดเมื่อ x = h) · ไม่มีค่าสูงสุด</text>

  <!-- Right Panel: a < 0 (Downward) -->
  <rect x="346" y="4" width="328" height="210" rx="14" fill="#FFF9FC" stroke="#FBCFE8" stroke-width="1.5"/>
  <rect x="358" y="13" width="166" height="22" rx="11" fill="#FCE7F3"/>
  <text x="441" y="28" text-anchor="middle" font-size="11.5" font-weight="700" fill="#BE185D">กรณีที่ 2 : a &lt; 0 (พาราโบลาคว่ำ)</text>

  <!-- Axes Right -->
  <line x1="374" y1="168" x2="654" y2="168" stroke="#64748B" stroke-width="1.3" marker-end="url(#axArr)"/>
  <line x1="428" y1="184" x2="428" y2="44" stroke="#64748B" stroke-width="1.3" marker-end="url(#axArr)"/>
  <text x="659" y="172" font-size="11" font-weight="700" fill="#475569">x</text>
  <text x="420" y="48" font-size="11" font-weight="700" fill="#475569">y</text>

  <!-- Dashed symmetry axis x = h -->
  <line x1="526" y1="70" x2="526" y2="168" stroke="#E05A9A" stroke-width="1.5" stroke-dasharray="4 3"/>

  <!-- Downward Parabola: vertex at (526, 70), endpoints (456, 154) and (596, 154), control y = 2*70 - 154 = -14 -->
  <path d="M 456 154 Q 526 -14 596 154" fill="none" stroke="#E05A9A" stroke-width="3" stroke-linecap="round"/>

  <!-- Symmetry label pill inside wide arch (zero overlap) -->
  <rect x="480" y="114" width="92" height="26" rx="6" fill="#FFF9FC" fill-opacity="0.92"/>
  <text x="526" y="125" text-anchor="middle" font-size="10" font-weight="700" fill="#BE185D">แกนสมมาตร</text>
  <text x="526" y="137" text-anchor="middle" font-size="10" font-weight="700" fill="#BE185D">x = h</text>

  <!-- Vertex marker & horizontal dashed line to y-axis -->
  <line x1="428" y1="70" x2="526" y2="70" stroke="#38BDF8" stroke-width="1.2" stroke-dasharray="3 3"/>
  <text x="414" y="74" text-anchor="end" font-size="10.5" font-weight="700" fill="#0369A1">k</text>
  <text x="526" y="182" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE185D">h</text>
  <circle cx="526" cy="70" r="5" fill="#3B9EE3" stroke="#FFFFFF" stroke-width="1.8"/>
  <text x="537" y="66" font-size="10.8" font-weight="700" fill="#0369A1">จุดสูงสุด (h, k)</text>

  <!-- Bottom note right -->
  <text x="510" y="203" text-anchor="middle" font-size="10.8" font-weight="600" fill="#BE185D">มีค่าสูงสุด y = k (เกิดเมื่อ x = h) · ไม่มีค่าต่ำสุด</text>
</svg>
"""

SVG_PARABOLA_WIDTH = """
<svg viewBox="0 0 680 176" width="100%" style="display:block; margin:4px 0 8px 0;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="wArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#64748B"/>
    </marker>
  </defs>

  <!-- Left Coordinate Card -->
  <rect x="6" y="4" width="356" height="168" rx="14" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.4"/>
  <!-- Axes -->
  <line x1="28" y1="146" x2="342" y2="146" stroke="#64748B" stroke-width="1.3" marker-end="url(#wArr)"/>
  <line x1="184" y1="162" x2="184" y2="18" stroke="#64748B" stroke-width="1.3" marker-end="url(#wArr)"/>
  <text x="347" y="150" font-size="11" font-weight="700" fill="#475569">x</text>
  <text x="174" y="22" font-size="11" font-weight="700" fill="#475569">y</text>

  <!-- Wide: y = (1/2)x^2, vertex (184, 146), endpoints (54, 46) and (314, 46), control y = 246 -->
  <path d="M 54 46 Q 184 246 314 46" fill="none" stroke="#38BDF8" stroke-width="2.6" stroke-dasharray="6 3" stroke-linecap="round"/>
  <!-- Standard: y = x^2, vertex (184, 146), endpoints (94, 34) and (274, 34), control y = 258 -->
  <path d="M 94 34 Q 184 258 274 34" fill="none" stroke="#3B9EE3" stroke-width="2.6" stroke-linecap="round"/>
  <!-- Narrow: y = 2x^2, vertex (184, 146), endpoints (126, 24) and (242, 24), control y = 268 -->
  <path d="M 126 24 Q 184 268 242 24" fill="none" stroke="#E05A9A" stroke-width="2.8" stroke-linecap="round"/>

  <!-- Vertex dot -->
  <circle cx="184" cy="146" r="4" fill="#1E293B"/>
  <text x="193" y="159" font-size="10" font-weight="600" fill="#475569">(0, 0)</text>

  <!-- Labels cleanly separated -->
  <text x="242" y="20" font-size="10.5" font-weight="700" fill="#BE185D">y = 2x² (แคบ)</text>
  <text x="280" y="42" font-size="10.5" font-weight="700" fill="#0369A1">y = x²</text>
  <text x="296" y="92" font-size="10.5" font-weight="700" fill="#0284C7">y = ½x²</text>
  <text x="302" y="105" font-size="10" font-weight="600" fill="#0284C7">(กว้าง)</text>

  <!-- Right Rule Summary Card -->
  <rect x="374" y="4" width="300" height="168" rx="14" fill="#F8FAFC" stroke="#BAE6FD" stroke-width="1.4"/>
  <text x="390" y="28" font-size="12" font-weight="700" fill="#0369A1">หลักดูความกว้าง–ความแคบจากค่า |a|</text>

  <rect x="390" y="40" width="268" height="36" rx="8" fill="#FCE7F3"/>
  <circle cx="406" cy="58" r="5" fill="#E05A9A"/>
  <text x="418" y="54" font-size="11" font-weight="700" fill="#BE185D">|a| ยิ่งมาก → กราฟยิ่งแคบ (บานน้อย)</text>
  <text x="418" y="69" font-size="10.2" fill="#475569">เช่น y = 3x² และ y = −3x² จะแคบกว่า y = x²</text>

  <rect x="390" y="84" width="268" height="36" rx="8" fill="#E0F2FE"/>
  <circle cx="406" cy="102" r="5" fill="#3B9EE3"/>
  <text x="418" y="98" font-size="11" font-weight="700" fill="#0369A1">|a| ยิ่งน้อย → กราฟยิ่งกว้าง (บานมาก)</text>
  <text x="418" y="113" font-size="10.2" fill="#475569">เช่น y = ½x² และ y = −¼x² จะกว้างกว่า y = x²</text>

  <text x="390" y="140" font-size="10.5" font-weight="700" fill="#334155">ข้อสังเกตสำคัญ:</text>
  <text x="390" y="156" font-size="10.3" fill="#475569">ถ้า |a| เท่ากัน (เช่น y = 2x² กับ y = −2x²) กราฟกว้างเท่ากัน</text>
</svg>
"""

SVG_FENCE_APP = """
<svg viewBox="0 0 680 144" width="100%" style="display:block; margin:4px 0 8px 0;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="fArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#64748B"/>
    </marker>
  </defs>

  <!-- Left Card: Fence along wall -->
  <rect x="6" y="4" width="328" height="136" rx="13" fill="#FFF9FC" stroke="#FBCFE8" stroke-width="1.4"/>
  <text x="20" y="23" font-size="11.2" font-weight="700" fill="#BE185D">แบบที่ 1 : โจทย์ล้อมรั้วติดกำแพง (ล้อม 3 ด้าน)</text>

  <!-- Wall bar -->
  <rect x="46" y="34" width="248" height="14" rx="3" fill="#CBD5E1"/>
  <text x="170" y="44.5" text-anchor="middle" font-size="9.6" font-weight="700" fill="#334155">กำแพงบ้าน (ไม่ต้องล้อมรั้วด้านนี้)</text>

  <!-- Fence 3 sides -->
  <polyline points="72,48 72,114 268,114 268,48" fill="#FCE7F3" fill-opacity="0.45" stroke="#E05A9A" stroke-width="2.6"/>
  <text x="58" y="85" text-anchor="end" font-size="11.5" font-weight="700" fill="#BE185D">x</text>
  <text x="282" y="85" text-anchor="start" font-size="11.5" font-weight="700" fill="#BE185D">x</text>
  <text x="170" y="131" text-anchor="middle" font-size="11.2" font-weight="700" fill="#BE185D">ด้านยาว = L − 2x</text>
  <text x="170" y="84" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">พื้นที่ A = x(L − 2x)</text>

  <!-- Right Card: Ball trajectory -->
  <rect x="346" y="4" width="328" height="136" rx="13" fill="#F8FCFF" stroke="#BAE6FD" stroke-width="1.4"/>
  <text x="360" y="23" font-size="11.2" font-weight="700" fill="#0369A1">แบบที่ 2 : วิถีการโยนวัตถุ (หาความสูงสูงสุด)</text>

  <!-- Ground & Height axis -->
  <line x1="382" y1="118" x2="646" y2="118" stroke="#64748B" stroke-width="1.3" marker-end="url(#fArr)"/>
  <line x1="398" y1="126" x2="398" y2="36" stroke="#64748B" stroke-width="1.3" marker-end="url(#fArr)"/>
  <text x="652" y="122" font-size="10.5" font-weight="700" fill="#475569">t</text>
  <text x="389" y="42" font-size="10.5" font-weight="700" fill="#475569">h</text>

  <!-- Trajectory curve: peak at (514, 52), start (404, 110), end (624, 110), yc = 2*52 - 110 = -6 -->
  <path d="M 404 110 Q 514 -6 624 110" fill="none" stroke="#3B9EE3" stroke-width="2.6" stroke-linecap="round"/>
  <line x1="514" y1="52" x2="514" y2="118" stroke="#F472B6" stroke-width="1.3" stroke-dasharray="3 3"/>
  <circle cx="514" cy="52" r="5" fill="#E05A9A" stroke="#FFFFFF" stroke-width="1.6"/>
  <text x="526" y="50" font-size="10.5" font-weight="700" fill="#BE185D">จุดสูงสุด (t, h_max)</text>
  <text x="514" y="132" text-anchor="middle" font-size="10.2" font-weight="600" fill="#0369A1">เวลาที่ถึงจุดสูงสุด t = −b/(2a)</text>
</svg>
"""


# ==============================================================================
# PART 1: THEORY PAGES (2 PAGES)
# ==============================================================================
P1_THEORY_1 = f"""
<div class="chapter-hero">
  <span class="ch-tag">ส่วนที่ 1 · หน้า 1</span>
  <h2 class="ch-title">กราฟพาราโบลา รูปมาตรฐาน {m("y = a(x − h)² + k")}</h2>
  <p class="ch-lead">ฟังก์ชันกำลังสองมีกราฟเป็นเส้นโค้งสมมาตรที่เรียกว่า <b>พาราโบลา</b> เมื่อจัดให้อยู่ในรูปมาตรฐาน เราสามารถอ่านลักษณะกราฟ จุดยอด แกนสมมาตร และค่าสูงสุดหรือต่ำสุดได้ทันที</p>
</div>

<div class="formula-hero">
  <div class="fh-eq">{m("y = a(x − h)² + k")}</div>
  <div class="fh-meta">
    <b>รูปมาตรฐานของฟังก์ชันกำลังสอง</b> โดย {m("a, h, k")} เป็นค่าคงตัว และ <b>{m("a ≠ 0")}</b>
    <div class="fh-note">จุดยอดคือ {m("(h, k)")} &nbsp;|&nbsp; แกนสมมาตรคือเส้นตรง {m("x = h")} &nbsp;|&nbsp; ทิศทางหงายหรือคว่ำดูจากเครื่องหมายของ {m("a")}</div>
  </div>
</div>

{SVG_PARABOLA_UP_DOWN}

<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">วิธีอ่านค่า h และ k ไม่ให้พลาดเครื่องหมาย</span>
    <div class="mr-title">ในวงเล็บกลับเครื่องหมาย · นอกวงเล็บเอาตามเดิม</div>
    <p>เพราะรูปมาตรฐานคือ {m("y = a(x − h)² + k")}<br>
    • ถ้าเจอ {m("(x − 4)²")} → <b>{m("h = 4")}</b> (จับ {m("x − 4 = 0")} ได้ {m("x = 4")})<br>
    • ถ้าเจอ {m("(x + 3)² = (x − (−3))²")} → <b>{m("h = −3")}</b><br>
    • ส่วนค่า {m("k")} นอกวงเล็บใช้เครื่องหมายตามที่เห็นได้เลย</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">สรุปค่าสูงสุด / ค่าต่ำสุด</span>
    <div class="mr-title">ดูค่า {m("a")} แล้วตอบค่า {m("y")} ที่จุดยอด</div>
    <p>• เมื่อ <b>{m("a > 0")}</b> (หงาย) : จุดยอด {m("(h, k)")} เป็น<b>จุดต่ำสุด</b><br>
    &nbsp;&nbsp;ได้ค่าต่ำสุดของฟังก์ชันคือ {m("y = k")} (เกิดเมื่อ {m("x = h")})<br>
    • เมื่อ <b>{m("a < 0")}</b> (คว่ำ) : จุดยอด {m("(h, k)")} เป็น<b>จุดสูงสุด</b><br>
    &nbsp;&nbsp;ได้ค่าสูงสุดของฟังก์ชันคือ {m("y = k")} (เกิดเมื่อ {m("x = h")})</p>
  </div>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 1.1 · อ่านลักษณะกราฟจากสมการรูปมาตรฐาน</div>
  <p class="ex-q">กำหนดสมการพาราโบลา {m("y = −2(x + 3)² + 5")} จงระบุลักษณะกราฟ จุดยอด แกนสมมาตร และค่าสูงสุดหรือต่ำสุด</p>
  <div class="ex-sol">
    จัดให้เห็นเครื่องหมายลบในวงเล็บชัดเจน: {m("y = −2(x − (−3))² + 5")} เทียบกับ {m("y = a(x − h)² + k")}<br>
    จะได้ {m("a = −2, h = −3, k = 5")}<br>
    • เนื่องจาก {m("a = −2 < 0")} กราฟจึงเป็น<b>พาราโบลาคว่ำ</b><br>
    • จุดยอดคือ <b>{m("(−3, 5)")}</b> (เป็นจุดสูงสุด) และแกนสมมาตรคือเส้นตรง <b>{m("x = −3")}</b><br>
    <span class="ans-highlight">พาราโบลาคว่ำ, จุดยอด {m("(−3, 5)")}, แกนสมมาตร {m("x = −3")}, ค่าสูงสุดคือ {m("y = 5")} (เมื่อ {m("x = −3")})</span>
  </div>
</div>
"""

P1_THEORY_2 = f"""
<div class="chapter-hero">
  <span class="ch-tag">ส่วนที่ 1 · หน้า 2</span>
  <h2 class="ch-title">ความกว้างของกราฟ การเลื่อนขนาน และการสร้างสมการพาราโบลา</h2>
  <p class="ch-lead">นอกจากทิศทางหงายหรือคว่ำแล้ว ค่า {m("|a|")} ยังบอกความกว้าง–ความแคบของโค้งพาราโบลา และสมบัติความสมมาตรช่วยให้หาสมการพาราโบลาจากข้อมูลจุดที่กำหนดได้</p>
</div>

<h3 class="sub-h3">การเปรียบเทียบความกว้าง–ความแคบของพาราโบลาจากค่า {m("|a|")}</h3>
{SVG_PARABOLA_WIDTH}

<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">การเลื่อนขนานกราฟ</span>
    <div class="mr-title">จาก {m("y = ax²")} ไปเป็น {m("y = a(x − h)² + k")}</div>
    <p>• <b>เลื่อนตามแกน X:</b> {m("h > 0")} เลื่อนขวา {m("h")} หน่วย · {m("h < 0")} เลื่อนซ้าย {m("|h|")} หน่วย<br>
    • <b>เลื่อนตามแกน Y:</b> {m("k > 0")} เลื่อนขึ้น {m("k")} หน่วย · {m("k < 0")} เลื่อนลง {m("|k|")} หน่วย<br>
    (ค่า {m("a")} ไม่เปลี่ยน จึงมีความกว้างและทิศทางเหมือนเดิม)</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">สมบัติความสมมาตรของจุดบนพาราโบลา</span>
    <div class="mr-title">จุดที่สูงเท่ากัน จะอยู่ห่างแกนสมมาตรเท่ากัน</div>
    <p>ถ้าพาราโบลาผ่านจุด {m("(x₁, y₀)")} และ {m("(x₂, y₀)")} ที่มีค่า {m("y")} เท่ากัน<br>
    แกนสมมาตรจะอยู่กึ่งกลางระหว่างจุดทั้งสองพอดี:<br>
    <b>{m("h = " + frac("x₁ + x₂", "2"))}</b></p>
  </div>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 1.2 · หาสมการพาราโบลาเมื่อรู้จุดยอดและจุดผ่าน 1 จุด</div>
  <p class="ex-q">พาราโบลาหนึ่งมีจุดยอดอยู่ที่ {m("(2, −3)")} และกราฟผ่านจุด {m("(4, 5)")} จงหาสมการพาราโบลาในรูปมาตรฐาน</p>
  <div class="ex-sol">
    ขั้นที่ 1 แทนจุดยอด {m("(h, k) = (2, −3)")} ลงในรูปมาตรฐาน {m("y = a(x − h)² + k")}:<br>
    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;{m("y = a(x − 2)² − 3")}<br>
    ขั้นที่ 2 แทนจุดผ่าน {m("(x, y) = (4, 5)")} เพื่อหาค่า {m("a")}:<br>
    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;{m("5 = a(4 − 2)² − 3")} → {m("5 = 4a − 3")} → {m("4a = 8")} → {m("a = 2")}<br>
    <span class="ans-highlight">สมการพาราโบลาในรูปมาตรฐานคือ {m("y = 2(x − 2)² − 3")}</span>
  </div>
</div>

<div class="warn-strip">
  <b>ข้อควรระวังที่พลาดบ่อย:</b> (1) อย่าสับสนระหว่าง "ค่า {m("a")}" กับ "ค่า {m("|a|")}" เช่น {m("y = −4x²")} มี {m("|a| = 4")} จึง<b>แคบกว่า</b> {m("y = 2x²")} แม้ว่า {m("−4 < 2")} ก็ตาม &nbsp; (2) เมื่อโจทย์ถาม "ค่าสูงสุดหรือต่ำสุด" ให้ตอบค่า <b>{m("k")}</b> (ค่า {m("y")}) ไม่ใช่ค่า {m("h")}
</div>
"""


# ==============================================================================
# PART 1: EXERCISES (Q1–Q10)
# ==============================================================================
P1_QUESTIONS = [
    {
        "num": 1,
        "tag": "พื้นฐาน · อ่านรูปมาตรฐาน",
        "body": f"จากสมการพาราโบลา {m('y = 3(x − 2)² + 4')} จงระบุลักษณะกราฟ (หงาย/คว่ำ) จุดยอด แกนสมมาตร และค่าต่ำสุดหรือค่าสูงสุดของฟังก์ชัน",
        "short_ans": f"หงาย, จุดยอด {m('(2, 4)')}, แกน {m('x = 2')}, ต่ำสุด {m('4')}",
        "sol_html": (
            f"เทียบกับรูปมาตรฐาน {m('y = a(x − h)² + k')} จะได้ {m('a = 3, h = 2, k = 4')}<br>"
            f"• เนื่องจาก {m('a = 3 > 0')} กราฟเป็น<b>พาราโบลาหงาย</b><br>"
            f"• จุดยอดคือ {m('(h, k) = (2, 4)')} (เป็นจุดต่ำสุด)<br>"
            f"• แกนสมมาตรคือเส้นตรง {m('x = 2')}<br>"
            f"• ค่าต่ำสุดของฟังก์ชันคือ {m('y = 4')} (เกิดเมื่อ {m('x = 2')})"
        ),
    },
    {
        "num": 2,
        "tag": "พื้นฐาน · ระวังเครื่องหมาย h",
        "body": f"จากสมการพาราโบลา {m('y = −2(x + 5)² − 1')} จงระบุจุดยอด แกนสมมาตร และค่าสูงสุดของฟังก์ชัน",
        "short_ans": f"จุดยอด {m('(−5, −1)')}, แกน {m('x = −5')}, สูงสุด {m('−1')}",
        "sol_html": (
            f"จัดรูปให้เห็นเครื่องหมายลบในวงเล็บ: {m('y = −2(x − (−5))² + (−1)')}<br>"
            f"จะได้ {m('a = −2 < 0')} (พาราโบลาคว่ำ), {m('h = −5')} และ {m('k = −1')}<br>"
            f"• จุดยอดคือ {m('(−5, −1)')} และแกนสมมาตรคือ {m('x = −5')}<br>"
            f"• ค่าสูงสุดของฟังก์ชันคือ {m('y = −1')} (เกิดเมื่อ {m('x = −5')})"
        ),
    },
    {
        "num": 3,
        "tag": "พื้นฐาน · เปรียบเทียบความกว้าง",
        "body": (
            f"กำหนดพาราโบลา 3 เส้น ได้แก่ (A) {m('y = 3x²')}, "
            f"(B) {m('y = −' + frac('1', '2') + '(x − 1)² + 4')} และ "
            f"(C) {m('y = −2(x + 2)² − 3')} จงเรียงลำดับจากกราฟที่<b>แคบที่สุดไปกว้างที่สุด</b>"
        ),
        "short_ans": "A, C, B",
        "sol_html": (
            f"ความกว้าง–แคบของพาราโบลาพิจารณาจากค่า {m('|a|')} โดย {m('|a|')} ยิ่งมาก กราฟยิ่งแคบ:<br>"
            f"• กราฟ A: {m('|a| = |3| = 3')}<br>"
            f"• กราฟ B: {m('|a| = |−' + frac('1', '2') + '| = ' + frac('1', '2'))}<br>"
            f"• กราฟ C: {m('|a| = |−2| = 2')}<br>"
            f"เรียงค่า {m('|a|')} จากมากไปน้อยได้ {m('3 > 2 > ' + frac('1', '2'))}<br>"
            f"ดังนั้นเรียงจากแคบที่สุดไปกว้างที่สุดคือ <b>A, C, B</b>"
        ),
    },
    {
        "num": 4,
        "tag": "พื้นฐาน · การเลื่อนขนานกราฟ",
        "body": f"ถ้านำกราฟของ {m('y = 2x²')} เลื่อนไปทางซ้าย 3 หน่วย และเลื่อนขึ้นด้านบน 7 หน่วย จงเขียนสมการพาราโบลาที่ได้ในรูปมาตรฐาน พร้อมระบุจุดยอดใหม่",
        "short_ans": f"{m('y = 2(x + 3)² + 7')}, จุดยอด {m('(−3, 7)')}",
        "sol_html": (
            f"เดิมกราฟ {m('y = 2x²')} มีจุดยอดที่ {m('(0, 0)')} และ {m('a = 2')}<br>"
            f"• เลื่อนไปทางซ้าย 3 หน่วย → {m('h = 0 − 3 = −3')}<br>"
            f"• เลื่อนขึ้นด้านบน 7 หน่วย → {m('k = 0 + 7 = 7')}<br>"
            f"แทนในรูปมาตรฐานได้ {m('y = 2(x − (−3))² + 7 = 2(x + 3)² + 7')}<br>"
            f"ดังนั้นสมการคือ {m('y = 2(x + 3)² + 7')} และจุดยอดใหม่คือ {m('(−3, 7)')}"
        ),
    },
    {
        "num": 5,
        "tag": "มาตรฐาน · หาสมการจากจุดยอด",
        "body": f"พาราโบลาหนึ่งมีจุดยอดอยู่ที่ {m('(1, −4)')} และกราฟผ่านจุด {m('(3, 8)')} จงหาสมการของพาราโบลานี้ในรูปมาตรฐาน",
        "short_ans": f"{m('y = 3(x − 1)² − 4')}",
        "sol_html": (
            f"แทนจุดยอด {m('(h, k) = (1, −4)')} ลงใน {m('y = a(x − h)² + k')} ได้:<br>"
            f"{m('y = a(x − 1)² − 4')}<br>"
            f"เนื่องจากกราฟผ่านจุด {m('(3, 8)')} แทน {m('x = 3, y = 8')}:<br>"
            f"{m('8 = a(3 − 1)² − 4')} → {m('8 = 4a − 4')} → {m('4a = 12')} → {m('a = 3')}<br>"
            f"ดังนั้นสมการพาราโบลาคือ {m('y = 3(x − 1)² − 4')}"
        ),
    },
    {
        "num": 6,
        "tag": "มาตรฐาน · พาราโบลาคว่ำและจุดตัดแกน Y",
        "body": f"พาราโบลาหนึ่งมีจุดสูงสุดอยู่ที่ {m('(−2, 9)')} และตัดแกน Y ที่จุด {m('(0, 1)')} จงหาสมการพาราโบลาในรูปมาตรฐาน และหาค่าของ {m('y')} เมื่อ {m('x = 1')}",
        "short_ans": f"{m('y = −2(x + 2)² + 9')}, ค่า {m('y = −9')}",
        "sol_html": (
            f"จุดสูงสุดคือจุดยอด {m('(h, k) = (−2, 9)')} จึงตั้งสมการเป็น {m('y = a(x + 2)² + 9')}<br>"
            f"แทนจุดผ่าน {m('(0, 1)')}: {m('1 = a(0 + 2)² + 9')} → {m('1 = 4a + 9')} → {m('4a = −8')} → {m('a = −2')}<br>"
            f"ได้สมการพาราโบลาคือ {m('y = −2(x + 2)² + 9')}<br>"
            f"เมื่อ {m('x = 1')}: แทนค่าได้ {m('y = −2(1 + 2)² + 9 = −2(9) + 9 = −18 + 9 = −9')}"
        ),
    },
    {
        "num": 7,
        "tag": "มาตรฐาน · สมบัติความสมมาตร",
        "body": f"พาราโบลา {m('y = a(x − h)² + k')} ผ่านจุด {m('(−1, 5)')} และ {m('(7, 5)')} จงหาสมการแกนสมมาตร และถ้าพาราโบลานี้มีค่าต่ำสุดเท่ากับ {m('−3')} จงหาค่าของ {m('a')}",
        "short_ans": f"แกน {m('x = 3')}, {m('a = ' + frac('1', '2'))}",
        "sol_html": (
            f"จุด {m('(−1, 5)')} และ {m('(7, 5)')} มีค่า {m('y')} เท่ากัน แกนสมมาตรจึงอยู่กึ่งกลางพอดี:<br>"
            f"{m('h = ' + frac('−1 + 7', '2') + ' = ' + frac('6', '2') + ' = 3')} → แกนสมมาตรคือ {m('x = 3')}<br>"
            f"พาราโบลามีค่าต่ำสุดเท่ากับ {m('−3')} ดังนั้น {m('k = −3')} สมการคือ {m('y = a(x − 3)² − 3')}<br>"
            f"แทนจุดผ่าน {m('(7, 5)')}: {m('5 = a(7 − 3)² − 3')} → {m('8 = 16a')} → {m('a = ' + frac('8', '16') + ' = ' + frac('1', '2'))}"
        ),
    },
    {
        "num": 8,
        "tag": "มาตรฐาน · หาค่าคงตัวจากจุดผ่าน",
        "body": f"กำหนดพาราโบลา {m('y = −(x − 4)² + c')} ผ่านจุด {m('(1, 2)')} จงหาค่าของ {m('c')} และระบุค่าสูงสุดของพาราโบลานี้",
        "short_ans": f"{m('c = 11')}, ค่าสูงสุด {m('11')}",
        "sol_html": (
            f"แทนจุดผ่าน {m('(x, y) = (1, 2)')} ลงในสมการ {m('y = −(x − 4)² + c')}:<br>"
            f"{m('2 = −(1 − 4)² + c')} → {m('2 = −(−3)² + c')} → {m('2 = −9 + c')}<br>"
            f"จะได้ {m('c = 2 + 9 = 11')}<br>"
            f"สมการคือ {m('y = −(x − 4)² + 11')} เนื่องจาก {m('a = −1 < 0')} จึงมีค่าสูงสุดเท่ากับ {m('11')}"
        ),
    },
    {
        "num": 9,
        "tag": "ท้าทาย · เลื่อนกราฟแล้วหาค่าฟังก์ชัน",
        "body": f"นำกราฟพาราโบลา {m('y = ' + frac('1', '2') + '(x − 2)² − 5')} เลื่อนไปทางขวา 4 หน่วย และเลื่อนลงด้านล่าง 3 หน่วย จงหาจุดยอดใหม่ และหาค่าของ {m('y')} บนกราฟใหม่เมื่อ {m('x = 10')}",
        "short_ans": f"จุดยอดใหม่ {m('(6, −8)')}, ค่า {m('y = 0')}",
        "sol_html": (
            f"จุดยอดเดิมคือ {m('(2, −5)')}<br>"
            f"• เลื่อนขวา 4 หน่วย และเลื่อนลง 3 หน่วย → จุดยอดใหม่คือ {m('(2 + 4, −5 − 3) = (6, −8)')}<br>"
            f"• สมการกราฟใหม่คือ {m('y = ' + frac('1', '2') + '(x − 6)² − 8')}<br>"
            f"• เมื่อ {m('x = 10')}: {m('y = ' + frac('1', '2') + '(10 − 6)² − 8 = ' + frac('1', '2') + '(16) − 8 = 8 − 8 = 0')}"
        ),
    },
    {
        "num": 10,
        "tag": "ท้าทาย · จุดตัดแกน X จากรูปมาตรฐาน",
        "body": f"จงหาจุดตัดแกน X ทั้งสองจุดของพาราโบลา {m('y = 2(x − 3)² − 18')} และหาระยะห่างระหว่างจุดตัดแกน X ทั้งสองจุดนั้น",
        "short_ans": f"{m('(0, 0)')} และ {m('(6, 0)')}, ห่างกัน {m('6')} หน่วย",
        "sol_html": (
            f"จุดตัดแกน X เกิดเมื่อ {m('y = 0')} แทนค่าลงในสมการ:<br>"
            f"{m('2(x − 3)² − 18 = 0')} → {m('2(x − 3)² = 18')} → {m('(x − 3)² = 9')}<br>"
            f"ถอดรากที่สองทั้งสองข้างได้ {m('x − 3 = ±3')}<br>"
            f"• กรณี {m('x − 3 = 3')} ได้ {m('x = 6')} และกรณี {m('x − 3 = −3')} ได้ {m('x = 0')}<br>"
            f"ดังนั้นจุดตัดแกน X คือ {m('(0, 0)')} และ {m('(6, 0)')} ซึ่งอยู่ห่างกัน {m('6 − 0 = 6')} หน่วย"
        ),
    },
]


# ==============================================================================
# PART 2: THEORY PAGES (2 PAGES)
# ==============================================================================
P2_THEORY_1 = f"""
<div class="chapter-hero">
  <span class="ch-tag">ส่วนที่ 2 · หน้า 1</span>
  <h2 class="ch-title">รูปทั่วไป {m("y = ax² + bx + c")} การจัดรูป และจุดตัดแกน</h2>
  <p class="ch-lead">ในข้อสอบส่วนใหญ่มักให้สมการพาราโบลาในรูปทั่วไป เราสามารถหาจุดยอดได้ 2 วิธี คือจัดเป็นกำลังสองสมบูรณ์ หรือใช้สูตรหาจุดยอดโดยตรง พร้อมหาจุดตัดแกน X และแกน Y</p>
</div>

<div class="formula-hero">
  <div class="fh-eq">{m("h = −" + frac("b", "2a"))} &nbsp;&nbsp;,&nbsp;&nbsp; {m("k = " + frac("4ac − b²", "4a"))}</div>
  <div class="fh-meta">
    <b>สูตรหาจุดยอด {m("(h, k)")} จากรูปทั่วไป {m("y = ax² + bx + c")} (เมื่อ {m("a ≠ 0")})</b>
    <div class="fh-note">วิธีที่เร็วและพลาดน้อยกว่า: หา {m("h = −" + frac("b", "2a"))} ก่อน แล้วนำค่า {m("x = h")} แทนกลับลงในสมการเดิมเพื่อหาค่า {m("k")}</div>
  </div>
</div>

<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">จุดตัดแกน Y</span>
    <div class="mr-title">แทน {m("x = 0")} ลงในสมการ</div>
    <p>เมื่อแทน {m("x = 0")} ใน {m("y = ax² + bx + c")} จะได้ {m("y = c")}<br>
    ดังนั้นกราฟตัดแกน Y ที่จุด <b>{m("(0, c)")}</b> เสมอ (มี 1 จุดเสมอ)</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">จุดตัดแกน X</span>
    <div class="mr-title">แทน {m("y = 0")} แล้วแก้ {m("ax² + bx + c = 0")}</div>
    <p>ตรวจจำนวนจุดตัดแกน X ได้จากค่า <b>{m("b² − 4ac")}</b>:<br>
    • {m("b² − 4ac > 0")} → ตัดแกน X <b>2 จุด</b><br>
    • {m("b² − 4ac = 0")} → สัมผัสแกน X <b>1 จุด</b> (จุดยอดอยู่บนแกน X)<br>
    • {m("b² − 4ac < 0")} → <b>ไม่ตัดแกน X</b></p>
  </div>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 2.1 · หาจุดยอด จุดตัดแกน Y และจุดตัดแกน X</div>
  <p class="ex-q">กำหนดพาราโบลา {m("y = 2x² − 8x + 6")} จงหาจุดยอด จุดตัดแกน Y และจุดตัดแกน X</p>
  <div class="ex-sol">
    เทียบรูปทั่วไปได้ {m("a = 2, b = −8, c = 6")}<br>
    • <b>จุดยอด:</b> {m("h = −" + frac("−8", "2(2)") + " = " + frac("8", "4") + " = 2")} → แทน {m("x = 2")} ได้ {m("k = 2(2)² − 8(2) + 6 = 8 − 16 + 6 = −2")} → จุดยอดคือ {m("(2, −2)")}<br>
    • <b>จุดตัดแกน Y:</b> แทน {m("x = 0")} ได้ {m("y = 6")} → จุดตัดแกน Y คือ {m("(0, 6)")}<br>
    • <b>จุดตัดแกน X:</b> แทน {m("y = 0")} → {m("2x² − 8x + 6 = 0")} → หาร 2 ตลอดได้ {m("x² − 4x + 3 = 0")} → {m("(x − 1)(x − 3) = 0")}<br>
    <span class="ans-highlight">จุดยอด {m("(2, −2)")} &nbsp;|&nbsp; ตัดแกน Y ที่ {m("(0, 6)")} &nbsp;|&nbsp; ตัดแกน X ที่ {m("(1, 0)")} และ {m("(3, 0)")}</span>
  </div>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 2.2 · จัดรูปทั่วไปเป็นรูปมาตรฐานโดยทำเป็นกำลังสองสมบูรณ์</div>
  <p class="ex-q">จงจัดสมการ {m("y = −x² + 6x − 5")} ให้อยู่ในรูปมาตรฐาน {m("y = a(x − h)² + k")} แล้วระบุค่าสูงสุด</p>
  <div class="ex-sol">
    ขั้นที่ 1 ดึงสัมประสิทธิ์หน้า {m("x²")} (คือ {m("−1")}) ออกจากสองพจน์แรก: {m("y = −(x² − 6x) − 5")}<br>
    ขั้นที่ 2 เติม {m("(−3)² = 9")} ในวงเล็บ (ค่าจริงเปลี่ยนไป {m("(−1)(9) = −9")}) จึงบวก {m("+9")} คืนด้านนอก:<br>
    &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;{m("y = −(x² − 6x + 9) − 5 + 9 = −(x − 3)² + 4")}<br>
    <span class="ans-highlight">รูปมาตรฐานคือ {m("y = −(x − 3)² + 4")} · จุดยอด {m("(3, 4)")} · ค่าสูงสุดคือ {m("4")}</span>
  </div>
</div>
"""

P2_THEORY_2 = f"""
<div class="chapter-hero">
  <span class="ch-tag">ส่วนที่ 2 · หน้า 2</span>
  <h2 class="ch-title">การประยุกต์พาราโบลาหาค่าสูงสุด–ต่ำสุด (ระดับ ม.3)</h2>
  <p class="ch-lead">โจทย์ปัญหาที่ต้องการหา "พื้นที่มากที่สุด", "รายได้สูงสุด" หรือ "ความสูงสูงสุด" ล้วนจัดรูปเป็นฟังก์ชันกำลังสอง แล้วหาคำตอบจากจุดยอดของพาราโบลาได้โดยตรง</p>
</div>

<div class="formula-box">
  <div class="fb-row"><b>4 ขั้นตอนแก้โจทย์ประยุกต์ค่าสูงสุด–ต่ำสุด:</b></div>
  <div class="fb-row">
    <b>1.</b> กำหนดตัวแปร {m("x")} แทนสิ่งที่ปรับเปลี่ยนได้ &nbsp;→&nbsp;
    <b>2.</b> เขียนปริมาณที่ต้องการหาในรูป {m("y = ax² + bx + c")}
  </div>
  <div class="fb-row">
    <b>3.</b> หาตำแหน่งจุดยอด {m("h = −" + frac("b", "2a"))} &nbsp;→&nbsp;
    <b>4.</b> แทน {m("x = h")} หาค่าสูงสุดหรือต่ำสุด {m("k")} แล้วทวนว่าโจทย์ถาม {m("x")} หรือ {m("y")}
  </div>
</div>

{SVG_FENCE_APP}

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 2.3 · โจทย์ล้อมรั้วติดกำแพงให้ได้พื้นที่มากที่สุด</div>
  <p class="ex-q">มีรั้วยาว 40 เมตร ต้องการล้อมแปลงผักรูปสี่เหลี่ยมผืนผ้าติดกำแพงบ้าน (ล้อมเพียง 3 ด้าน) จะล้อมได้พื้นที่มากที่สุดกี่ตารางเมตร</p>
  <div class="ex-sol">
    ให้ด้านกว้าง (2 ด้าน) ยาวด้านละ {m("x")} เมตร → ด้านยาวฝั่งตรงข้ามกำแพงจะเหลือยาว {m("40 − 2x")} เมตร<br>
    สร้างฟังก์ชันพื้นที่: {m("A = x(40 − 2x) = −2x² + 40x")} (พาราโบลาคว่ำ {m("a = −2 < 0")} จึงมีค่าสูงสุด)<br>
    หาจุดยอด: {m("x = −" + frac("40", "2(−2)") + " = " + frac("40", "4") + " = 10")} เมตร (ด้านยาวคือ {m("40 − 2(10) = 20")} เมตร)<br>
    พื้นที่มากที่สุด: {m("A = 10 × 20 = 200")} ตารางเมตร<br>
    <span class="ans-highlight">ล้อมได้พื้นที่มากที่สุด 200 ตารางเมตร (กว้าง 10 เมตร ยาว 20 เมตร)</span>
  </div>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 2.4 · โจทย์การตั้งราคาเพื่อให้มีรายได้สูงสุด</div>
  <p class="ex-q">ร้านชานมขายแก้วละ 40 บาท ขายได้วันละ 120 แก้ว ถ้าขึ้นราคาทุก 1 บาท ยอดขายจะลดลง 2 แก้ว ต้องตั้งราคาแก้วละกี่บาทจึงจะมีรายได้สูงสุด และรายได้สูงสุดเป็นกี่บาท</p>
  <div class="ex-sol">
    สมมติขึ้นราคา {m("x")} บาท → ราคาใหม่คือ {m("40 + x")} บาท และยอดขายใหม่คือ {m("120 − 2x")} แก้ว<br>
    รายได้รวม: {m("R = (40 + x)(120 − 2x) = 4800 − 80x + 120x − 2x² = −2x² + 40x + 4800")}<br>
    หาตำแหน่งจุดยอด: {m("x = −" + frac("40", "2(−2)") + " = 10")} บาท → ราคาขายที่เหมาะสมคือ {m("40 + 10 = 50")} บาท<br>
    ยอดขายที่ราคานี้คือ {m("120 − 2(10) = 100")} แก้ว → รายได้สูงสุดคือ {m("50 × 100 = 5,000")} บาท<br>
    <span class="ans-highlight">ต้องตั้งราคาแก้วละ 50 บาท จะมีรายได้สูงสุดวันละ 5,000 บาท</span>
  </div>
</div>
"""


# ==============================================================================
# PART 2: EXERCISES (Q11–Q20)
# ==============================================================================
P2_QUESTIONS = [
    {
        "num": 11,
        "tag": "พื้นฐาน · จัดรูปกำลังสองสมบูรณ์",
        "body": f"จงจัดสมการพาราโบลา {m('y = x² − 6x + 11')} ให้อยู่ในรูปมาตรฐาน {m('y = a(x − h)² + k')} แล้วระบุจุดยอดและค่าต่ำสุดของฟังก์ชัน",
        "short_ans": f"{m('y = (x − 3)² + 2')}, จุดยอด {m('(3, 2)')}, ต่ำสุด {m('2')}",
        "sol_html": (
            f"จัดสองพจน์แรกเป็นกำลังสองสมบูรณ์ โดยครึ่งหนึ่งของ {m('−6')} คือ {m('−3')} จึงเติม {m('(−3)² = 9')} และลบ {m('9')} ออก:<br>"
            f"{m('y = (x² − 6x + 9) + 11 − 9')}<br>"
            f"{m('y = (x − 3)² + 2')}<br>"
            f"เทียบกับรูปมาตรฐานได้ {m('a = 1 > 0')} (หงาย), จุดยอดคือ {m('(3, 2)')} และค่าต่ำสุดคือ {m('2')}"
        ),
    },
    {
        "num": 12,
        "tag": "พื้นฐาน · สูตรจุดยอดพาราโบลาคว่ำ",
        "body": f"กำหนดพาราโบลา {m('y = −2x² + 12x − 13')} จงหาจุดยอด แกนสมมาตร และค่าสูงสุดของฟังก์ชัน",
        "short_ans": f"จุดยอด {m('(3, 5)')}, แกน {m('x = 3')}, สูงสุด {m('5')}",
        "sol_html": (
            f"เทียบกับ {m('y = ax² + bx + c')} ได้ {m('a = −2, b = 12, c = −13')}<br>"
            f"หาค่า {m('h')}: {m('h = −' + frac('b', '2a') + ' = −' + frac('12', '2(−2)') + ' = ' + frac('12', '4') + ' = 3')}<br>"
            f"แทน {m('x = 3')} เพื่อหาค่า {m('k')}: {m('k = −2(3)² + 12(3) − 13 = −18 + 36 − 13 = 5')}<br>"
            f"เนื่องจาก {m('a = −2 < 0')} (พาราโบลาคว่ำ) จึงได้จุดยอด {m('(3, 5)')}, แกนสมมาตร {m('x = 3')} และค่าสูงสุดคือ {m('5')}"
        ),
    },
    {
        "num": 13,
        "tag": "มาตรฐาน · จุดตัดแกน X และแกน Y",
        "body": f"จงหาจุดตัดแกน X และจุดตัดแกน Y ของกราฟพาราโบลา {m('y = x² − 5x − 6')}",
        "short_ans": f"ตัด Y: {m('(0, −6)')} · ตัด X: {m('(−1, 0), (6, 0)')}",
        "sol_html": (
            f"• <b>หาจุดตัดแกน Y</b> (แทน {m('x = 0')}): {m('y = 0² − 5(0) − 6 = −6')} → จุดตัดแกน Y คือ {m('(0, −6)')}<br>"
            f"• <b>หาจุดตัดแกน X</b> (แทน {m('y = 0')}): {m('x² − 5x − 6 = 0')}<br>"
            f"แยกตัวประกอบได้ {m('(x − 6)(x + 1) = 0')} → {m('x = 6')} หรือ {m('x = −1')}<br>"
            f"ดังนั้นจุดตัดแกน X คือ {m('(−1, 0)')} และ {m('(6, 0)')}"
        ),
    },
    {
        "num": 14,
        "tag": "มาตรฐาน · กราฟสัมผัสแกน X",
        "body": f"จงหาค่าของ {m('c')} ที่ทำให้กราฟพาราโบลา {m('y = x² − 8x + c')} สัมผัสแกน X พอดี (ตัดแกน X เพียง 1 จุด) พร้อมระบุพิกัดของจุดสัมผัสนั้น",
        "short_ans": f"{m('c = 16')}, จุดสัมผัส {m('(4, 0)')}",
        "sol_html": (
            f"กราฟสัมผัสแกน X พอดีเมื่อสมการ {m('x² − 8x + c = 0')} มีคำตอบเดียว นั่นคือ {m('b² − 4ac = 0')}:<br>"
            f"{m('(−8)² − 4(1)(c) = 0')} → {m('64 − 4c = 0')} → {m('c = 16')}<br>"
            f"สมการคือ {m('y = x² − 8x + 16 = (x − 4)²')}<br>"
            f"ดังนั้นจุดสัมผัสแกน X (ซึ่งเป็นจุดยอดพอดี) คือ {m('(4, 0)')}"
        ),
    },
    {
        "num": 15,
        "tag": "มาตรฐาน · หาค่าคงตัวจากค่าต่ำสุด",
        "body": f"พาราโบลา {m('y = 3x² − 12x + k')} มีค่าต่ำสุดเท่ากับ {m('5')} จงหาค่าของ {m('k')}",
        "short_ans": f"{m('k = 17')}",
        "sol_html": (
            f"เทียบได้ {m('a = 3, b = −12, c = k')}<br>"
            f"ตำแหน่งแกนสมมาตรคือ {m('h = −' + frac('−12', '2(3)') + ' = ' + frac('12', '6') + ' = 2')}<br>"
            f"ค่าต่ำสุดเกิดเมื่อ {m('x = 2')} และมีค่าเท่ากับ {m('5')} แทนค่าลงในสมการ:<br>"
            f"{m('3(2)² − 12(2) + k = 5')} → {m('12 − 24 + k = 5')} → {m('−12 + k = 5')}<br>"
            f"ดังนั้น {m('k = 5 + 12 = 17')}"
        ),
    },
    {
        "num": 16,
        "tag": "มาตรฐาน · ประยุกต์ผลคูณมากสุด",
        "body": "จำนวนจริงสองจำนวนมีผลบวกเท่ากับ 24 จงหาผลคูณที่มากที่สุดที่เป็นไปได้ของจำนวนทั้งสองนี้",
        "short_ans": "144",
        "sol_html": (
            f"ให้จำนวนหนึ่งคือ {m('x')} อีกจำนวนหนึ่งจะเป็น {m('24 − x')}<br>"
            f"ฟังก์ชันผลคูณคือ {m('P = x(24 − x) = −x² + 24x')} (พาราโบลาคว่ำ {m('a = −1 < 0')})<br>"
            f"ตำแหน่งที่ให้ค่าสูงสุดคือ {m('x = −' + frac('24', '2(−1)') + ' = 12')} (อีกจำนวนคือ {m('24 − 12 = 12')})<br>"
            f"ดังนั้นผลคูณที่มากที่สุดคือ {m('12 × 12 = 144')}"
        ),
    },
    {
        "num": 17,
        "tag": "มาตรฐาน · ล้อมรั้ว 4 ด้าน",
        "body": "เกษตรกรมีลวดหนามยาว 60 เมตร ต้องการล้อมคอกสัตว์รูปสี่เหลี่ยมผืนผ้าครบทั้ง 4 ด้าน จะล้อมได้พื้นที่มากที่สุดกี่ตารางเมตร และคอกสัตว์มีขนาดกว้าง–ยาวด้านละกี่เมตร",
        "short_ans": "225 ตร.ม. (กว้าง 15 ม. ยาว 15 ม.)",
        "sol_html": (
            f"ให้ด้านกว้างยาว {m('x')} เมตร จากความยาวรอบรูป {m('2x + 2l = 60')} จะได้ด้านยาว {m('l = 30 − x')} เมตร<br>"
            f"ฟังก์ชันพื้นที่: {m('A = x(30 − x) = −x² + 30x')}<br>"
            f"หาจุดยอด: {m('x = −' + frac('30', '2(−1)') + ' = 15')} เมตร และด้านยาว {m('30 − 15 = 15')} เมตร<br>"
            f"พื้นที่มากที่สุดคือ {m('15 × 15 = 225')} ตารางเมตร (เป็นรูปสี่เหลี่ยมจัตุรัสขนาด 15 × 15 เมตร)"
        ),
    },
    {
        "num": 18,
        "tag": "มาตรฐาน · ล้อมรั้วติดริมคลอง",
        "body": "ต้องการใช้ตาข่ายยาว 80 เมตร ล้อมแปลงเกษตรรูปสี่เหลี่ยมผืนผ้าโดยให้ด้านยาวด้านหนึ่งติดริมคลอง (ไม่ต้องขึงตาข่ายด้านติดคลอง) จงหาพื้นที่มากที่สุดที่ล้อมได้",
        "short_ans": "800 ตารางเมตร",
        "sol_html": (
            f"ให้ด้านกว้าง (2 ด้าน) ยาวด้านละ {m('x')} เมตร → ด้านยาวฝั่งตรงข้ามคลองเหลือยาว {m('80 − 2x')} เมตร<br>"
            f"ฟังก์ชันพื้นที่: {m('A = x(80 − 2x) = −2x² + 80x')}<br>"
            f"หาจุดยอด: {m('x = −' + frac('80', '2(−2)') + ' = 20')} เมตร และด้านยาว {m('80 − 2(20) = 40')} เมตร<br>"
            f"ดังนั้นพื้นที่มากที่สุดที่ล้อมได้คือ {m('20 × 40 = 800')} ตารางเมตร"
        ),
    },
    {
        "num": 19,
        "tag": "ท้าทาย · วิถีการโยนลูกบอล",
        "body": f"นักกีฬาขว้างลูกบอลขึ้นไปในอากาศ โดยความสูง {m('h')} (เมตร) จากพื้นดินที่เวลา {m('t')} (วินาที) เป็นไปตามสมการ {m('h = −5t² + 20t + 1')} จงหาว่าลูกบอลขึ้นไปได้สูงสุดกี่เมตร และใช้เวลากี่วินาทีจึงจะถึงจุดสูงสุดนั้น",
        "short_ans": "สูงสุด 21 เมตร (ที่เวลา 2 วินาที)",
        "sol_html": (
            f"สมการ {m('h = −5t² + 20t + 1')} มี {m('a = −5 < 0')} เป็นพาราโบลาคว่ำ จึงมีจุดสูงสุดที่จุดยอด<br>"
            f"เวลาที่ถึงจุดสูงสุด: {m('t = −' + frac('20', '2(−5)') + ' = ' + frac('20', '10') + ' = 2')} วินาที<br>"
            f"แทน {m('t = 2')} เพื่อหาความสูงสูงสุด:<br>"
            f"{m('h = −5(2)² + 20(2) + 1 = −20 + 40 + 1 = 21')} เมตร<br>"
            f"ดังนั้นลูกบอลขึ้นไปได้สูงสุด 21 เมตร โดยใช้เวลา 2 วินาที"
        ),
    },
    {
        "num": 20,
        "tag": "ท้าทาย · โจทย์รายได้สูงสุด",
        "body": "โรงละครแห่งหนึ่งขายบัตรใบละ 200 บาท มีผู้ชมรอบละ 300 คน หากลดราคาบัตรลงทุก 10 บาท จะมีผู้ชมเพิ่มขึ้นรอบละ 25 คน จงหาว่าควรตั้งราคาบัตรใบละกี่บาทจึงจะมีรายได้ต่อรอบมากที่สุด และรายได้สูงสุดนั้นเป็นกี่บาท",
        "short_ans": "ใบละ 160 บาท, รายได้สูงสุด 64,000 บาท",
        "sol_html": (
            f"สมมติลดราคาบัตรลง {m('x')} ครั้ง (ครั้งละ 10 บาท):<br>"
            f"• ราคาบัตรใหม่ = {m('200 − 10x')} บาท &nbsp;|&nbsp; จำนวนผู้ชมใหม่ = {m('300 + 25x')} คน<br>"
            f"• รายได้รวม: {m('R = (200 − 10x)(300 + 25x) = 60,000 + 5,000x − 3,000x − 250x²')}<br>"
            f"&nbsp;&nbsp;จัดรูปได้ {m('R = −250x² + 2,000x + 60,000')}<br>"
            f"• ตำแหน่งจุดยอด: {m('x = −' + frac('2,000', '2(−250)') + ' = ' + frac('2,000', '500') + ' = 4')} ครั้ง<br>"
            f"• ราคาบัตรที่เหมาะสมคือ {m('200 − 10(4) = 160')} บาท (ผู้ชม {m('300 + 25(4) = 400')} คน)<br>"
            f"ดังนั้นรายได้สูงสุดคือ {m('160 × 400 = 64,000')} บาท"
        ),
    },
]


# ==============================================================================
# BUILD HANDOUT SPEC & RENDER PDF
# ==============================================================================
CHAPTER_SPEC = {
    "chapter_no": "17",
    "kicker": "คณิตศาสตร์ ม.ต้น · บทที่ 17",
    "title_main": "ฟังก์ชันกำลังสอง (พาราโบลา)",
    "title_accent": "(Quadratic Functions)",
    "subtitle": (
        "สรุปครบเรื่องกราฟพาราโบลา ระดับ ม.3 ตั้งแต่รูปมาตรฐาน y = a(x − h)² + k ทิศทางหงาย–คว่ำ "
        "จุดยอด แกนสมมาตร ความกว้างจาก |a| รูปทั่วไป y = ax² + bx + c จุดตัดแกน "
        "ไปจนถึงโจทย์ประยุกต์หาค่าสูงสุด–ต่ำสุด พร้อมแบบฝึกหัด 20 ข้อและเฉลยละเอียดทุกขั้น"
    ),
    "parts": [
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "กราฟพาราโบลา รูปมาตรฐาน y = a(x − h)² + k (หงาย/คว่ำ, จุดยอด, แกนสมมาตร, ค่าสูงสุด/ต่ำสุด)",
            "toc_desc": "รูปมาตรฐาน, การอ่านจุดยอด (h, k), แกนสมมาตร, ค่าสูงสุด–ต่ำสุด, ความกว้างจาก |a| และการเลื่อนกราฟ",
            "theory_pages": [
                {
                    "title": "รูปมาตรฐาน ทิศทางหงาย–คว่ำ จุดยอด และค่าสูงสุด/ต่ำสุด",
                    "toc_title": "กราฟพาราโบลารูปมาตรฐาน y = a(x − h)² + k และวิธีอ่านจุดยอด",
                    "toc_desc": "ภาพเปรียบเทียบพาราโบลาหงาย (a > 0) และคว่ำ (a < 0) วิธีอ่านค่า h, k และตัวอย่าง",
                    "html": P1_THEORY_1,
                },
                {
                    "title": "ความกว้างจาก |a| การเลื่อนขนาน และการหาสมการพาราโบลา",
                    "toc_title": "เปรียบเทียบความกว้างจาก |a| การเลื่อนกราฟ และสมบัติความสมมาตร",
                    "toc_desc": "แผนภาพเปรียบเทียบความกว้าง–แคบ วิธีหาสมการจากจุดยอดและจุดผ่าน และข้อควรระวัง",
                    "html": P1_THEORY_2,
                },
            ],
            "questions": P1_QUESTIONS,
            "ex_per_page": 3,
        },
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "รูปทั่วไป y = ax² + bx + c การจัดรูป จุดตัดแกน และการประยุกต์หาค่าสูงสุด–ต่ำสุด",
            "toc_desc": "สูตรหาจุดยอด h = −b/(2a), การจัดกำลังสองสมบูรณ์, จุดตัดแกน X–Y และโจทย์ประยุกต์ ม.3",
            "theory_pages": [
                {
                    "title": "รูปทั่วไป สูตรหาจุดยอด การจัดรูป และจุดตัดแกน X–Y",
                    "toc_title": "รูปทั่วไป y = ax² + bx + c สูตรจุดยอด และจุดตัดแกน X, แกน Y",
                    "toc_desc": "สูตร h = −b/(2a) การตรวจจำนวนจุดตัดแกน X จาก b² − 4ac และวิธีทำเป็นกำลังสองสมบูรณ์",
                    "html": P2_THEORY_1,
                },
                {
                    "title": "โจทย์ประยุกต์หาค่าสูงสุด–ต่ำสุด (ล้อมรั้ว, รายได้, วิถีโยน)",
                    "toc_title": "การประยุกต์พาราโบลาหาค่าสูงสุด–ต่ำสุด ระดับ ม.3",
                    "toc_desc": "4 ขั้นตอนแก้โจทย์ประยุกต์ ตัวอย่างล้อมรั้วติดกำแพงและตั้งราคาให้ได้รายได้สูงสุด",
                    "html": P2_THEORY_2,
                },
            ],
            "questions": P2_QUESTIONS,
            "ex_per_page": 3,
        },
    ],
}

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/ม.ต้น/WannBreeze_มต้น_บทที่17_ฟังก์ชันกำลังสองพาราโบลา.pdf"


if __name__ == "__main__":
    verify_all_math()
    build_handout_pdf(CHAPTER_SPEC, OUTPUT_PDF)
