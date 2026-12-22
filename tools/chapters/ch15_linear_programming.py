#!/usr/bin/env python3
"""
WannBreeze Math Handout บทที่ 15 : กำหนดการเชิงเส้น (Linear Programming)
--------------------------------------------------------------------------
- ส่วนที่ 1 : ระบบอสมการเชิงเส้น อาณาบริเวณคำตอบ (Feasible Region) และจุดมุม
              (2 หน้าเนื้อหา + SVG แรเงาอสมการและอาณาบริเวณคำตอบ + แบบฝึกหัด 10 ข้อ)
- ส่วนที่ 2 : ฟังก์ชันจุดประสงค์ การหาค่าสูงสุด–ต่ำสุด และโจทย์ปัญหาธุรกิจ/การผลิต
              (2 หน้าเนื้อหา + SVG เส้นระดับฟังก์ชันจุดประสงค์/กรณีหลายคำตอบ + แบบฝึกหัด 10 ข้อ)
- ตรวจจุดมุม จุดตัดเส้นตรง พื้นที่ และคำตอบครบทั้ง 20 ข้อ (+ ตัวอย่าง 4 ข้อ) ด้วย Python Fraction assert ก่อนสร้าง PDF
"""
import sys
from fractions import Fraction
from itertools import combinations

sys.path.insert(0, "/Users/pongsakron/Documents/WannBreeze/tools")
from wannbreeze_handout_engine import build_handout_pdf, frac, m

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/WannBreeze_บทที่15_กำหนดการเชิงเส้น.pdf"


# ==============================================================================
# 0. EXACT FRACTION GEOMETRY HELPERS FOR VERIFICATION
# ==============================================================================
def satisfies(pt, constraints):
    """Check if pt=(x, y) of Fractions satisfies all (a, b, op, c) constraints."""
    x, y = pt
    for a, b, op, c in constraints:
        lhs = a * x + b * y
        if op == "<=" and not (lhs <= c):
            return False
        elif op == ">=" and not (lhs >= c):
            return False
        elif op == "==" and not (lhs == c):
            return False
    return True


def find_corner_points(constraints):
    """Find all exact Fraction corner points (vertices) of a 2D linear system."""
    lines = [(Fraction(a), Fraction(b), Fraction(c)) for a, b, _, c in constraints]
    cons = [(Fraction(a), Fraction(b), op, Fraction(c)) for a, b, op, c in constraints]
    pts = set()
    for (a1, b1, c1), (a2, b2, c2) in combinations(lines, 2):
        det = a1 * b2 - a2 * b1
        if det == 0:
            continue
        x = (c1 * b2 - c2 * b1) / det
        y = (a1 * c2 - a2 * c1) / det
        if satisfies((x, y), cons):
            pts.add((x, y))
    return sorted(pts)


def polygon_area(vertices):
    """Exact polygon area using Shoelace formula after sorting vertices CCW around centroid."""
    n = len(vertices)
    assert n >= 3
    cx = sum(p[0] for p in vertices) / n
    cy = sum(p[1] for p in vertices) / n

    import math
    ordered = sorted(vertices, key=lambda p: math.atan2(float(p[1] - cy), float(p[0] - cx)))
    s = Fraction(0)
    for i in range(n):
        x1, y1 = ordered[i]
        x2, y2 = ordered[(i + 1) % n]
        s += x1 * y2 - x2 * y1
    return abs(s) / 2


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL 20 PROBLEMS + 4 WORKED EXAMPLES)
# ==============================================================================
def verify_all_answers():
    # ------------------ WORKED EXAMPLES CHECK ------------------
    # Example 1: 2x + 3y <= 12, x >= 0, y >= 0
    c_ex1 = [(2, 3, "<=", 12), (1, 0, ">=", 0), (0, 1, ">=", 0)]
    v_ex1 = find_corner_points(c_ex1)
    assert v_ex1 == [(0, 0), (0, 4), (6, 0)]
    assert satisfies((Fraction(2), Fraction(2)), c_ex1)
    assert not satisfies((Fraction(4), Fraction(2)), c_ex1)

    # Example 2 & 3: x + y <= 6, 2x + y <= 8, x >= 0, y >= 0
    c_ex2 = [(1, 1, "<=", 6), (2, 1, "<=", 8), (1, 0, ">=", 0), (0, 1, ">=", 0)]
    v_ex2 = find_corner_points(c_ex2)
    assert v_ex2 == [(0, 0), (0, 6), (2, 4), (4, 0)]
    assert polygon_area(v_ex2) == Fraction(14)
    # Example 3: P = 3x + 2y (max 14 at (2,4)), Q = 4x + 4y (max 24 at (2,4) & (0,6))
    p_ex3 = {pt: 3 * pt[0] + 2 * pt[1] for pt in v_ex2}
    assert max(p_ex3.values()) == 14
    assert [pt for pt, val in p_ex3.items() if val == 14] == [(2, 4)]
    q_ex3 = {pt: 4 * pt[0] + 4 * pt[1] for pt in v_ex2}
    assert max(q_ex3.values()) == 24
    assert sorted([pt for pt, val in q_ex3.items() if val == 24]) == [(0, 6), (2, 4)]

    # Example 4: Bakery 2x + 3y <= 30, 2x + y <= 18, x >= 0, y >= 0, Max P = 120x + 150y
    c_ex4 = [(2, 3, "<=", 30), (2, 1, "<=", 18), (1, 0, ">=", 0), (0, 1, ">=", 0)]
    v_ex4 = find_corner_points(c_ex4)
    assert v_ex4 == [(0, 0), (0, 10), (6, 6), (9, 0)]
    p_ex4 = {pt: 120 * pt[0] + 150 * pt[1] for pt in v_ex4}
    assert p_ex4[(6, 6)] == 1620 and max(p_ex4.values()) == 1620

    # ------------------ PART 1: FEASIBLE REGION & CORNER POINTS (10 Qs) ------------------
    # P1-Q1: 2x + y <= 10, x + 3y <= 12, x >= 1, y >= 1; test A(3,3), B(4,2), C(2,4), D(5,1)
    c1_1 = [(2, 1, "<=", 10), (1, 3, "<=", 12), (1, 0, ">=", 1), (0, 1, ">=", 1)]
    test_pts = {"A": (3, 3), "B": (4, 2), "C": (2, 4), "D": (5, 1)}
    ok_pts = [k for k, pt in test_pts.items() if satisfies((Fraction(pt[0]), Fraction(pt[1])), c1_1)]
    assert ok_pts == ["A", "B"]

    # P1-Q2: x + 2y <= 10, 3x + y <= 15, x >= 0, y >= 0 -> vertices (0,0), (5,0), (4,3), (0,5)
    c1_2 = [(1, 2, "<=", 10), (3, 1, "<=", 15), (1, 0, ">=", 0), (0, 1, ">=", 0)]
    v1_2 = find_corner_points(c1_2)
    assert v1_2 == [(0, 0), (0, 5), (4, 3), (5, 0)]

    # P1-Q3: x + y <= 10, x + y >= 4, x <= 6, x >= 0, y >= 0 -> 5 vertices, area = 34
    c1_3 = [(1, 1, "<=", 10), (1, 1, ">=", 4), (1, 0, "<=", 6), (1, 0, ">=", 0), (0, 1, ">=", 0)]
    v1_3 = find_corner_points(c1_3)
    assert v1_3 == [(0, 4), (0, 10), (4, 0), (6, 0), (6, 4)]
    assert len(v1_3) == 5 and polygon_area(v1_3) == Fraction(34)

    # P1-Q4: x + y <= 9, 2x + y <= 14, y <= 6, x >= 0, y >= 0 -> 5 vertices, non-axis: (3,6) & (5,4)
    c1_4 = [(1, 1, "<=", 9), (2, 1, "<=", 14), (0, 1, "<=", 6), (1, 0, ">=", 0), (0, 1, ">=", 0)]
    v1_4 = find_corner_points(c1_4)
    assert v1_4 == [(0, 0), (0, 6), (3, 6), (5, 4), (7, 0)]
    non_axis_4 = [pt for pt in v1_4 if pt[0] > 0 and pt[1] > 0]
    assert non_axis_4 == [(3, 6), (5, 4)]

    # P1-Q5: y <= 2x, x <= 2y, x + y <= 12 -> vertices (0,0), (4,8), (8,4), area = 24
    c1_5 = [(-2, 1, "<=", 0), (1, -2, "<=", 0), (1, 1, "<=", 12)]
    v1_5 = find_corner_points(c1_5)
    assert v1_5 == [(0, 0), (4, 8), (8, 4)]
    assert polygon_area(v1_5) == Fraction(24)

    # P1-Q6: Count integer lattice points (x, y) in x + 2y <= 6, x >= 0, y >= 0 -> 16 points
    lattice_6 = [
        (x, y)
        for x in range(0, 7)
        for y in range(0, 7)
        if x + 2 * y <= 6
    ]
    assert len(lattice_6) == 16

    # P1-Q7: Unbounded region x + y >= 6, x + 3y >= 10, x >= 0, y >= 0 -> (0,6), (4,2), (10,0)
    c1_7 = [(1, 1, ">=", 6), (1, 3, ">=", 10), (1, 0, ">=", 0), (0, 1, ">=", 0)]
    v1_7 = find_corner_points(c1_7)
    assert v1_7 == [(0, 6), (4, 2), (10, 0)]
    # Verify unboundedness: arbitrarily large (100, 100) satisfies all constraints
    assert satisfies((Fraction(100), Fraction(100)), c1_7)

    # P1-Q8: Triangle with vertices (0,0), (6,0), (2,4) -> y >= 0, y <= 2x, x + y <= 6
    c1_8 = [(0, 1, ">=", 0), (-2, 1, "<=", 0), (1, 1, "<=", 6)]
    v1_8 = find_corner_points(c1_8)
    assert v1_8 == [(0, 0), (2, 4), (6, 0)]

    # P1-Q9: 2x + y <= 12, x + 2y <= k, x >= 0, y >= 0; (4,4) is corner -> k = 12, area = 24
    k_9 = 4 + 2 * 4
    assert k_9 == 12
    c1_9 = [(2, 1, "<=", 12), (1, 2, "<=", k_9), (1, 0, ">=", 0), (0, 1, ">=", 0)]
    v1_9 = find_corner_points(c1_9)
    assert v1_9 == [(0, 0), (0, 6), (4, 4), (6, 0)]
    assert polygon_area(v1_9) == Fraction(24)

    # P1-Q10: x + y <= 10, 2x + y >= 13, x - y <= 2, x >= 0, y >= 0 -> (3,7), (5,3), (6,4), area = 3
    c1_10 = [(1, 1, "<=", 10), (2, 1, ">=", 13), (1, -1, "<=", 2), (1, 0, ">=", 0), (0, 1, ">=", 0)]
    v1_10 = find_corner_points(c1_10)
    assert v1_10 == [(3, 7), (5, 3), (6, 4)]
    assert polygon_area(v1_10) == Fraction(3)

    # ------------------ PART 2: OBJECTIVE FUNCTION & WORD PROBLEMS (10 Qs) ------------------
    # P2-Q1: Max P = 5x + 4y s.t. x + y <= 7, 2x + y <= 10, x >= 0, y >= 0 -> 31 at (3, 4)
    c2_1 = [(1, 1, "<=", 7), (2, 1, "<=", 10), (1, 0, ">=", 0), (0, 1, ">=", 0)]
    v2_1 = find_corner_points(c2_1)
    assert v2_1 == [(0, 0), (0, 7), (3, 4), (5, 0)]
    p2_1 = {pt: 5 * pt[0] + 4 * pt[1] for pt in v2_1}
    assert max(p2_1.values()) == 31 and p2_1[(3, 4)] == 31

    # P2-Q2: Min C = 4x + 5y s.t. x + y >= 6, x + 2y >= 8, x >= 0, y >= 0 -> 26 at (4, 2)
    c2_2 = [(1, 1, ">=", 6), (1, 2, ">=", 8), (1, 0, ">=", 0), (0, 1, ">=", 0)]
    v2_2 = find_corner_points(c2_2)
    assert v2_2 == [(0, 6), (4, 2), (8, 0)]
    val2_2 = {pt: 4 * pt[0] + 5 * pt[1] for pt in v2_2}
    assert min(val2_2.values()) == 26 and val2_2[(4, 2)] == 26

    # P2-Q3: Z = 3x + 2y s.t. x + y <= 10, x + y >= 4, x <= 6, y <= 7, x >= 0, y >= 0 -> Max 26, Min 8, diff 18
    c2_3 = [
        (1, 1, "<=", 10), (1, 1, ">=", 4), (1, 0, "<=", 6),
        (0, 1, "<=", 7), (1, 0, ">=", 0), (0, 1, ">=", 0),
    ]
    v2_3 = find_corner_points(c2_3)
    assert v2_3 == [(0, 4), (0, 7), (3, 7), (4, 0), (6, 0), (6, 4)]
    val2_3 = {pt: 3 * pt[0] + 2 * pt[1] for pt in v2_3}
    assert max(val2_3.values()) == 26 and min(val2_3.values()) == 8
    assert max(val2_3.values()) - min(val2_3.values()) == 18

    # P2-Q4: Max P = 4x + 6y s.t. 2x + 3y <= 24, x + y <= 10, x >= 0, y >= 0 -> 48 along (0,8)-(6,4); 3 int pts
    c2_4 = [(2, 3, "<=", 24), (1, 1, "<=", 10), (1, 0, ">=", 0), (0, 1, ">=", 0)]
    v2_4 = find_corner_points(c2_4)
    assert v2_4 == [(0, 0), (0, 8), (6, 4), (10, 0)]
    val2_4 = {pt: 4 * pt[0] + 6 * pt[1] for pt in v2_4}
    assert max(val2_4.values()) == 48
    int_opt_4 = [
        (x, y)
        for x in range(11)
        for y in range(11)
        if satisfies((Fraction(x), Fraction(y)), c2_4) and 4 * x + 6 * y == 48
    ]
    assert int_opt_4 == [(0, 8), (3, 6), (6, 4)] and len(int_opt_4) == 3

    # P2-Q5: P = ax + 3y (a > 0) s.t. x + y <= 8, 2x + y <= 12, x >= 0, y >= 0;
    # Max achieved at both (4, 4) and (6, 0) -> a = 6, P_max = 36
    c2_5 = [(1, 1, "<=", 8), (2, 1, "<=", 12), (1, 0, ">=", 0), (0, 1, ">=", 0)]
    v2_5 = find_corner_points(c2_5)
    assert v2_5 == [(0, 0), (0, 8), (4, 4), (6, 0)]
    a_5 = Fraction(6)
    val2_5 = {pt: a_5 * pt[0] + 3 * pt[1] for pt in v2_5}
    assert val2_5[(4, 4)] == 36 and val2_5[(6, 0)] == 36 and max(val2_5.values()) == 36

    # P2-Q6: Tables (x) & Chairs (y): 4x + 2y <= 40, 3x + 4y <= 40, x>=0, y>=0; Max P = 500x + 400y
    c2_6 = [(4, 2, "<=", 40), (3, 4, "<=", 40), (1, 0, ">=", 0), (0, 1, ">=", 0)]
    v2_6 = find_corner_points(c2_6)
    assert v2_6 == [(0, 0), (0, 10), (8, 4), (10, 0)]
    val2_6 = {pt: 500 * pt[0] + 400 * pt[1] for pt in v2_6}
    assert max(val2_6.values()) == 5600 and val2_6[(8, 4)] == 5600

    # P2-Q7: Animal feed A (x kg) & B (y kg): 2x + y >= 10, x + 2y >= 11, x>=0, y>=0; Min C = 30x + 40y
    c2_7 = [(2, 1, ">=", 10), (1, 2, ">=", 11), (1, 0, ">=", 0), (0, 1, ">=", 0)]
    v2_7 = find_corner_points(c2_7)
    assert v2_7 == [(0, 10), (3, 4), (11, 0)]
    val2_7 = {pt: 30 * pt[0] + 40 * pt[1] for pt in v2_7}
    assert min(val2_7.values()) == 250 and val2_7[(3, 4)] == 250

    # P2-Q8: Field trip buses (x) & vans (y): 40x + 10y >= 220, x + y <= 10, x <= 5, x>=0, y>=0; Min C = 5000x + 2000y
    c2_8 = [(40, 10, ">=", 220), (1, 1, "<=", 10), (1, 0, "<=", 5), (1, 0, ">=", 0), (0, 1, ">=", 0)]
    v2_8 = find_corner_points(c2_8)
    assert v2_8 == [(4, 6), (5, 2), (5, 5)]
    val2_8 = {pt: 5000 * pt[0] + 2000 * pt[1] for pt in v2_8}
    assert min(val2_8.values()) == 29000 and val2_8[(5, 2)] == 29000

    # P2-Q9: Investment (in 100k baht): x + y <= 6, x >= 1, y <= 2x, y >= 0; Max R = 5000x + 11000y
    c2_9 = [(1, 1, "<=", 6), (1, 0, ">=", 1), (-2, 1, "<=", 0), (0, 1, ">=", 0)]
    v2_9 = find_corner_points(c2_9)
    assert v2_9 == [(1, 0), (1, 2), (2, 4), (6, 0)]
    val2_9 = {pt: 5000 * pt[0] + 11000 * pt[1] for pt in v2_9}
    assert max(val2_9.values()) == 54000 and val2_9[(2, 4)] == 54000

    # P2-Q10: Integer LP x + 2y <= 11, 2x + y <= 11, x>=0, y>=0, x,y in Z; Max P = 30x + 40y
    c2_10 = [(1, 2, "<=", 11), (2, 1, "<=", 11), (1, 0, ">=", 0), (0, 1, ">=", 0)]
    v2_10 = find_corner_points(c2_10)
    assert v2_10 == [(0, 0), (0, Fraction(11, 2)), (Fraction(11, 3), Fraction(11, 3)), (Fraction(11, 2), 0)]
    int_pts_10 = [
        (x, y)
        for x in range(12)
        for y in range(12)
        if satisfies((Fraction(x), Fraction(y)), c2_10)
    ]
    best_int_10 = max(int_pts_10, key=lambda pt: 30 * pt[0] + 40 * pt[1])
    assert best_int_10 == (3, 4) and 30 * best_int_10[0] + 40 * best_int_10[1] == 250
    # Verify uniqueness of best integer point
    all_best_10 = [pt for pt in int_pts_10 if 30 * pt[0] + 40 * pt[1] == 250]
    assert all_best_10 == [(3, 4)]

    print("MATH CHECK PASSED: All 20 problems + 4 worked examples verified with exact Fractions!")


# ==============================================================================
# 2. CRISP INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE, ZERO OVERLAP)
# ==============================================================================
SVG_HALFPLANE_EX1 = """
<svg viewBox="0 0 245 178" width="228" height="166" xmlns="http://www.w3.org/2000/svg" style="display:block;">
  <defs>
    <linearGradient id="hpFill" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#F472B6" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#38BDF8" stop-opacity="0.28"/>
    </linearGradient>
    <marker id="axArr1" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M 0 1.5 L 8.5 5 L 0 8.5 z" fill="#475569"/>
    </marker>
  </defs>
  <rect x="2" y="2" width="241" height="174" rx="10" fill="#FFFFFF" stroke="#D9E8F7" stroke-width="1.2"/>

  <!-- Shaded feasible triangle: O(40,145), (6,0)->(196,145), (0,4)->(40,41) -->
  <polygon points="40,145 196,145 40,41" fill="url(#hpFill)"/>

  <!-- Axes -->
  <line x1="26" y1="145" x2="226" y2="145" stroke="#475569" stroke-width="1.4" marker-end="url(#axArr1)"/>
  <line x1="40" y1="160" x2="40" y2="18" stroke="#475569" stroke-width="1.4" marker-end="url(#axArr1)"/>
  <text x="232" y="149" font-size="11" font-weight="700" fill="#334155">x</text>
  <text x="36" y="12" font-size="11" font-weight="700" fill="#334155">y</text>

  <!-- Boundary line 2x + 3y = 12 -->
  <line x1="40" y1="41" x2="196" y2="145" stroke="#E05A9A" stroke-width="2.4"/>
  <text x="148" y="82" font-size="11" font-weight="700" fill="#BE3B78">2x + 3y = 12</text>

  <!-- Intercept dots & labels -->
  <circle cx="40" cy="41" r="4" fill="#3B9EE3" stroke="#FFFFFF" stroke-width="1.2"/>
  <text x="47" y="36" font-size="10.5" font-weight="700" fill="#256BA8">(0, 4)</text>

  <circle cx="196" cy="145" r="4" fill="#E05A9A" stroke="#FFFFFF" stroke-width="1.2"/>
  <text x="196" y="162" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">(6, 0)</text>

  <!-- Test point (0,0) & (2,2) vs (4,2) -->
  <circle cx="40" cy="145" r="4" fill="#254B73" stroke="#FFFFFF" stroke-width="1.2"/>
  <text x="23" y="162" text-anchor="middle" font-size="10" font-weight="700" fill="#254B73">(0,0)</text>

  <circle cx="92" cy="93" r="3.5" fill="#256BA8"/>
  <text x="77" y="110" font-size="9.5" font-weight="700" fill="#256BA8">(2,2) ✓</text>

  <circle cx="144" cy="93" r="3.5" fill="#E11D48"/>
  <text x="144" y="108" font-size="9.5" font-weight="700" fill="#E11D48">(4,2) ✕</text>
</svg>
"""

SVG_FEASIBLE_REGION = """
<svg viewBox="0 0 620 246" width="100%" height="232" xmlns="http://www.w3.org/2000/svg"
     style="display:block; margin: 2px auto 6px auto;">
  <defs>
    <linearGradient id="frGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#F472B6" stop-opacity="0.33"/>
      <stop offset="55%" stop-color="#C084FC" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="#38BDF8" stop-opacity="0.34"/>
    </linearGradient>
    <marker id="axArr2" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1.5 L 8.5 5 L 0 8.5 z" fill="#475569"/>
    </marker>
  </defs>

  <!-- Outer card -->
  <rect x="2" y="2" width="616" height="242" rx="12" fill="#FAFBFD" stroke="#D9E8F7" stroke-width="1.3"/>

  <!-- Left panel: Coordinate plane (Origin at (66, 210), sx=38, sy=22) -->
  <!-- Subtle grid lines -->
  <g stroke="#E6EEF7" stroke-width="0.9">
    <line x1="104" y1="28" x2="104" y2="210"/>
    <line x1="142" y1="28" x2="142" y2="210"/>
    <line x1="180" y1="28" x2="180" y2="210"/>
    <line x1="218" y1="28" x2="218" y2="210"/>
    <line x1="256" y1="28" x2="256" y2="210"/>
    <line x1="294" y1="28" x2="294" y2="210"/>
    <line x1="66" y1="166" x2="332" y2="166"/>
    <line x1="66" y1="122" x2="332" y2="122"/>
    <line x1="66" y1="78" x2="332" y2="78"/>
    <line x1="66" y1="34" x2="332" y2="34"/>
  </g>

  <!-- Shaded Feasible Region Polygon: A(0,0)->(66,210), B(4,0)->(218,210), C(2,4)->(142,122), D(0,6)->(66,78) -->
  <polygon points="66,210 218,210 142,122 66,78" fill="url(#frGrad)" stroke="#9333EA" stroke-opacity="0.25" stroke-width="1"/>

  <!-- Axes -->
  <line x1="50" y1="210" x2="346" y2="210" stroke="#334155" stroke-width="1.6" marker-end="url(#axArr2)"/>
  <line x1="66" y1="224" x2="66" y2="18" stroke="#334155" stroke-width="1.6" marker-end="url(#axArr2)"/>
  <text x="353" y="214" font-size="12" font-weight="700" fill="#254B73">x</text>
  <text x="62" y="14" font-size="12" font-weight="700" fill="#254B73">y</text>

  <!-- Line 1: x + y = 6 from D(0,6)->(66,78) to (6,0)->(294,210) -->
  <line x1="66" y1="78" x2="142" y2="122" stroke="#E05A9A" stroke-width="2.6"/>
  <line x1="142" y1="122" x2="294" y2="210" stroke="#E05A9A" stroke-width="1.8" stroke-dasharray="5,4"/>
  <rect x="234" y="148" width="76" height="20" rx="6" fill="#FFF0F6" stroke="#F7C2DA" stroke-width="1"/>
  <text x="272" y="162" text-anchor="middle" font-size="11" font-weight="700" fill="#BE3B78">x + y = 6</text>

  <!-- Line 2: 2x + y = 8 from (0,8)->(66,34) to B(4,0)->(218,210) -->
  <line x1="66" y1="34" x2="142" y2="122" stroke="#3B9EE3" stroke-width="1.8" stroke-dasharray="5,4"/>
  <line x1="142" y1="122" x2="218" y2="210" stroke="#3B9EE3" stroke-width="2.6"/>
  <rect x="136" y="42" width="82" height="20" rx="6" fill="#EFF8FF" stroke="#BAE0FA" stroke-width="1"/>
  <text x="177" y="56" text-anchor="middle" font-size="11" font-weight="700" fill="#256BA8">2x + y = 8</text>

  <!-- Region Center Label -->
  <text x="122" y="166" text-anchor="middle" font-size="11.5" font-weight="800" fill="#254B73">อาณาบริเวณคำตอบ</text>
  <text x="122" y="181" text-anchor="middle" font-size="10" font-weight="600" fill="#475569">(Feasible Region)</text>

  <!-- Non-feasible intercepts (faded gray) -->
  <circle cx="294" cy="210" r="3.5" fill="#94A3B8"/>
  <text x="294" y="227" text-anchor="middle" font-size="10" fill="#64748B">(6, 0) ✕</text>
  <circle cx="66" cy="34" r="3.5" fill="#94A3B8"/>
  <text x="36" y="38" text-anchor="middle" font-size="10" fill="#64748B">(0, 8) ✕</text>

  <!-- Corner Point Dots & Badges -->
  <circle cx="66" cy="210" r="4.8" fill="#254B73" stroke="#FFFFFF" stroke-width="1.5"/>
  <text x="46" y="227" text-anchor="middle" font-size="10.8" font-weight="700" fill="#254B73">A(0, 0)</text>

  <circle cx="218" cy="210" r="4.8" fill="#3B9EE3" stroke="#FFFFFF" stroke-width="1.5"/>
  <text x="218" y="227" text-anchor="middle" font-size="10.8" font-weight="700" fill="#256BA8">B(4, 0)</text>

  <circle cx="142" cy="122" r="5.4" fill="#EC4899" stroke="#FFFFFF" stroke-width="1.6"/>
  <rect x="152" y="109" width="58" height="20" rx="6" fill="#FFFFFF" stroke="#EC74A8" stroke-width="1.3"/>
  <text x="181" y="123" text-anchor="middle" font-size="11" font-weight="800" fill="#BE3B78">C(2, 4)</text>

  <circle cx="66" cy="78" r="4.8" fill="#E05A9A" stroke="#FFFFFF" stroke-width="1.5"/>
  <text x="36" y="82" text-anchor="middle" font-size="10.8" font-weight="700" fill="#BE3B78">D(0, 6)</text>

  <!-- Right Panel: Corner Point Summary Box -->
  <rect x="374" y="16" width="232" height="214" rx="10" fill="#FFFFFF" stroke="#DCE7F5" stroke-width="1.3"/>
  <rect x="374" y="16" width="232" height="30" rx="10" fill="#EEF8FF"/>
  <rect x="374" y="34" width="232" height="12" fill="#EEF8FF"/>
  <text x="490" y="35" text-anchor="middle" font-size="12" font-weight="800" fill="#254B73">จุดมุมของอาณาบริเวณ (4 จุด)</text>

  <circle cx="392" cy="66" r="4.5" fill="#254B73"/>
  <text x="404" y="70" font-size="11.3" font-weight="700" fill="#1E293B">A(0, 0) : <tspan font-weight="500" fill="#475569">จุดตัดแกน x = 0, y = 0</tspan></text>

  <circle cx="392" cy="92" r="4.5" fill="#3B9EE3"/>
  <text x="404" y="96" font-size="11.3" font-weight="700" fill="#256BA8">B(4, 0) : <tspan font-weight="500" fill="#475569">จุดตัดแกน X ของ 2x+y = 8</tspan></text>

  <circle cx="392" cy="118" r="4.5" fill="#EC4899"/>
  <text x="404" y="122" font-size="11.3" font-weight="700" fill="#BE3B78">C(2, 4) : <tspan font-weight="500" fill="#475569">จุดตัดเส้นตรงทั้งสองเส้น</tspan></text>

  <circle cx="392" cy="144" r="4.5" fill="#E05A9A"/>
  <text x="404" y="148" font-size="11.3" font-weight="700" fill="#BE3B78">D(0, 6) : <tspan font-weight="500" fill="#475569">จุดตัดแกน Y ของ x+y = 6</tspan></text>

  <!-- Warning sub-box inside right panel -->
  <rect x="385" y="166" width="210" height="52" rx="8" fill="#FFF1F6" stroke="#F7C2DA" stroke-width="1"/>
  <text x="394" y="184" font-size="10.8" font-weight="700" fill="#BE3B78">ทำไม (6, 0) กับ (0, 8) ไม่ใช่จุดมุม?</text>
  <text x="394" y="199" font-size="10.2" fill="#7D234D">• (6, 0) แทน 2x+y ≤ 8 ได้ 12 ≤ 8 (เท็จ)</text>
  <text x="394" y="212" font-size="10.2" fill="#7D234D">• (0, 8) แทน x+y ≤ 6 ได้ 8 ≤ 6 (เท็จ)</text>
</svg>
"""

SVG_OBJECTIVE_LINES = """
<svg viewBox="0 0 620 198" width="100%" height="186" xmlns="http://www.w3.org/2000/svg"
     style="display:block; margin: 2px auto 6px auto;">
  <defs>
    <linearGradient id="objFill" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#F472B6" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="#38BDF8" stop-opacity="0.28"/>
    </linearGradient>
    <marker id="axArr3" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M 0 1.5 L 8.5 5 L 0 8.5 z" fill="#475569"/>
    </marker>
    <marker id="pinkArr" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1.5 L 8.5 5 L 0 8.5 z" fill="#E05A9A"/>
    </marker>
  </defs>

  <rect x="2" y="2" width="616" height="194" rx="12" fill="#FAFBFD" stroke="#D9E8F7" stroke-width="1.3"/>

  <!-- Left Coordinate Plot: Origin at (52, 168), sx=34, sy=20 -->
  <!-- Polygon: A(0,0)->(52,168), B(4,0)->(188,168), C(2,4)->(120,88), D(0,6)->(52,48) -->
  <polygon points="52,168 188,168 120,88 52,48" fill="url(#objFill)"/>

  <!-- Axes -->
  <line x1="38" y1="168" x2="262" y2="168" stroke="#475569" stroke-width="1.5" marker-end="url(#axArr3)"/>
  <line x1="52" y1="180" x2="52" y2="18" stroke="#475569" stroke-width="1.5" marker-end="url(#axArr3)"/>
  <text x="268" y="172" font-size="11.5" font-weight="700" fill="#254B73">x</text>
  <text x="48" y="14" font-size="11.5" font-weight="700" fill="#254B73">y</text>

  <!-- Polygon boundary edges -->
  <line x1="120" y1="88" x2="188" y2="168" stroke="#3B9EE3" stroke-width="2"/>

  <!-- Parallel iso-profit lines for Q = 4x + 4y -->
  <!-- Q = 8 => x + y = 2: (0,2)->(52,128) to (2,0)->(120,168) -->
  <line x1="52" y1="128" x2="120" y2="168" stroke="#64748B" stroke-width="1.4" stroke-dasharray="4,3"/>
  <text x="64" y="159" font-size="9.5" font-weight="700" fill="#475569" paint-order="stroke" stroke="#FAFBFD" stroke-width="3">Q = 8</text>

  <!-- Q = 16 => x + y = 4: (0,4)->(52,88) to (4,0)->(188,168) -->
  <line x1="52" y1="88" x2="188" y2="168" stroke="#3B9EE3" stroke-width="1.6" stroke-dasharray="5,3"/>
  <text x="90" y="135" font-size="9.8" font-weight="700" fill="#256BA8" paint-order="stroke" stroke="#EEF7FF" stroke-width="3.5">Q = 16</text>

  <!-- Q_max = 24 => x + y = 6: highlights entire edge D(0,6)->(52,48) to C(2,4)->(120,88) + dashed tail -->
  <line x1="120" y1="88" x2="256" y2="168" stroke="#E05A9A" stroke-width="1.5" stroke-dasharray="4,3"/>
  <line x1="52" y1="48" x2="120" y2="88" stroke="#E05A9A" stroke-width="4.4" stroke-linecap="round"/>

  <!-- Direction arrow showing increasing Q -->
  <line x1="136" y1="74" x2="162" y2="48" stroke="#E05A9A" stroke-width="2" marker-end="url(#pinkArr)"/>
  <text x="169" y="46" font-size="10.5" font-weight="800" fill="#BE3B78">Q สูงสุด = 24</text>
  <text x="169" y="59" font-size="9.8" font-weight="600" fill="#7D234D">(ขนานขอบ CD พอดี)</text>

  <!-- Vertices -->
  <circle cx="52" cy="48" r="4.5" fill="#E05A9A" stroke="#FFFFFF" stroke-width="1.3"/>
  <text x="26" y="51" text-anchor="middle" font-size="10" font-weight="700" fill="#BE3B78">D(0,6)</text>

  <circle cx="120" cy="88" r="4.5" fill="#E05A9A" stroke="#FFFFFF" stroke-width="1.3"/>
  <rect x="131" y="79" width="44" height="17" rx="5" fill="#FFFFFF" stroke="#EC74A8" stroke-width="1.1"/>
  <text x="153" y="91" text-anchor="middle" font-size="9.8" font-weight="800" fill="#BE3B78">C(2,4)</text>

  <circle cx="188" cy="168" r="4" fill="#3B9EE3" stroke="#FFFFFF" stroke-width="1.2"/>
  <text x="188" y="183" text-anchor="middle" font-size="10" font-weight="700" fill="#256BA8">B(4,0)</text>

  <circle cx="52" cy="168" r="3.5" fill="#254B73"/>
  <text x="36" y="183" text-anchor="middle" font-size="9.5" font-weight="700" fill="#254B73">A(0,0)</text>

  <!-- Right Panel: Comparing Single vs Multiple Optimal Solutions -->
  <rect x="292" y="14" width="314" height="170" rx="10" fill="#FFFFFF" stroke="#DCE7F5" stroke-width="1.3"/>

  <rect x="304" y="25" width="290" height="68" rx="8" fill="#EFF8FF" stroke="#BAE0FA" stroke-width="1"/>
  <text x="315" y="43" font-size="11.5" font-weight="800" fill="#256BA8">แบบที่ 1 : ได้ค่าสูงสุด/ต่ำสุด “จุดเดียว” (พบมากที่สุด)</text>
  <text x="315" y="60" font-size="10.8" fill="#334155">แทนจุดมุมทั้งหมดแล้วมีจุดเดียวที่ชนะขาด (ไม่มีจุดมุมอื่นได้เท่ากัน)</text>
  <text x="315" y="77" font-size="10.8" font-weight="700" fill="#254B73">เช่น P = 3x + 2y → สูงสุด 14 ที่จุด C(2, 4) เพียงจุดเดียว</text>

  <rect x="304" y="103" width="290" height="70" rx="8" fill="#FFF0F6" stroke="#F7C2DA" stroke-width="1"/>
  <text x="315" y="121" font-size="11.5" font-weight="800" fill="#BE3B78">แบบที่ 2 : ได้ค่าสูงสุด/ต่ำสุด “หลายจุดตามแนวขอบ”</text>
  <text x="315" y="138" font-size="10.8" fill="#334155">ถ้าจุดมุมติดกัน 2 จุดให้ค่าสูงสุดเท่ากัน แปลว่าเส้นขนานขอบพอดี</text>
  <text x="315" y="155" font-size="10.8" font-weight="700" fill="#7D234D">→ ทุกจุดบนส่วนของเส้นตรง CD (เช่น (0,6), (1,5), (2,4))</text>
  <text x="327" y="168" font-size="10.5" font-weight="700" fill="#7D234D">ล้วนให้ค่า Q = 4x + 4y สูงสุดเท่ากับ 24 ทั้งหมด</text>
</svg>
"""


# ==============================================================================
# 3. THEORY PAGES (4 CLEAN, BREATHABLE A4 PAGES 2 PER PART)
# ==============================================================================
P1_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 1</div>
  <h2 class="ch-title">กราฟอสมการเชิงเส้น 2 ตัวแปร : วาดไว &amp; แรเงาไม่พลาด</h2>
  <p class="ch-lead">
    หัวใจของ<b>กำหนดการเชิงเส้น</b>คือการเอา “ข้อจำกัดที่มีอยู่” มาวาดเป็นพื้นที่บนกราฟแกน X–Y
    เพื่อมองให้เห็นชัดๆ ว่าขอบเขตที่เราเลือกได้อยู่ตรงไหนบ้าง
  </p>
</div>

<h3 class="sub-h3">3 สเต็ปวาดกราฟอสมการเชิงเส้น {m("ax + by ≤ c")} (หรือ {m("≥")})</h3>
<div class="three-col">
  <div class="mini-rule">
    <span class="mr-badge">สเต็ป 1</span>
    <div class="mr-title">หาจุดตัดแกน X และ Y</div>
    <p>
      เปลี่ยนเครื่องหมายเป็น <b>=</b> ชั่วคราว<br>
      • แทน {m("y = 0")} → ได้จุดตัดแกน X<br>
      • แทน {m("x = 0")} → ได้จุดตัดแกน Y<br>
      แล้วลาก<b>เส้นทึบ</b> (สำหรับ {m("≤, ≥")}) หรือ<b>เส้นประ</b> (สำหรับ {m("&lt;, &gt;")})
    </p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">สเต็ป 2</span>
    <div class="mr-title">ทดสอบด้วยจุด {m("(0, 0)")}</div>
    <p>
      นำ {m("(0, 0)")} แทนในอสมการเดิม:<br>
      • ถ้าได้ประโยค <b>จริง ✓</b> → แรเงาฝั่งที่<b>มี</b> {m("(0, 0)")}<br>
      • ถ้าได้ประโยค <b>เท็จ ✕</b> → แรเงาฝั่ง<b>ตรงข้าม</b> {m("(0, 0)")}
    </p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">สเต็ป 3</span>
    <div class="mr-title">หาพื้นที่ซ้อนทับทั้งหมด</div>
    <p>
      เมื่อมีหลายอสมการ ให้เลือกเฉพาะบริเวณที่<b>ผ่านเงื่อนไขครบทุกข้อ</b>พร้อมกัน
      และอย่าลืมเงื่อนไขพื้นฐาน {m("x ≥ 0, y ≥ 0")} (จตุภาคที่ 1)
    </p>
  </div>
</div>

<div class="formula-box">
  <div class="fb-row"><b>ทริคจำง่าย (ดูเครื่องหมายหน้า y):</b> จัดรูปให้ {m("y")} อยู่ฝั่งซ้าย (สัมประสิทธิ์หน้า {m("y")} เป็นบวก) → ถ้า {m("y ≤ ...")} แรเงา<b>ใต้เส้น</b>, ถ้า {m("y ≥ ...")} แรเงา<b>เหนือเส้น</b></div>
  <div class="fb-row"><b>เส้นแนวตั้ง/แนวนอน:</b> {m("x ≤ k")} แรเงา<b>ซ้าย</b>ของเส้น {m("x = k")} · {m("x ≥ k")} แรเงา<b>ขวา</b> · {m("y ≤ k")} แรเงา<b>ล่าง</b> · {m("y ≥ k")} แรเงา<b>บน</b></div>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 1 · วาดกราฟและทดสอบจุด</div>
  <p class="ex-q">จงวาดกราฟของระบบอสมการ {m("2x + 3y ≤ 12")}, {m("x ≥ 0")}, {m("y ≥ 0")} พร้อมตรวจสอบว่าจุด {m("(2, 2)")} และ {m("(4, 2)")} อยู่ในบริเวณคำตอบหรือไม่</p>
  <div class="ex-split">
    <div class="ex-split-svg">{SVG_HALFPLANE_EX1}</div>
    <div class="ex-split-text">
      <b>ขั้นที่ 1 หาจุดตัดแกนของ {m("2x + 3y = 12")}:</b><br>
      • แทน {m("y = 0 ⇒ 2x = 12 ⇒ x = 6")} ได้จุด {m("(6, 0)")}<br>
      • แทน {m("x = 0 ⇒ 3y = 12 ⇒ y = 4")} ได้จุด {m("(0, 4)")}<br>
      <b>ขั้นที่ 2 ทดสอบจุด {m("(0, 0)")}:</b> แทนลง {m("2(0) + 3(0) ≤ 12")} ได้ {m("0 ≤ 12")} <b>(จริง ✓)</b><br>
      จึงแรเงาฝั่งเข้าหา {m("(0, 0)")} ร่วมกับ {m("x ≥ 0, y ≥ 0")} เป็นสามเหลี่ยมสีชมพู–ฟ้า<br>
      <b>ขั้นที่ 3 ตรวจจุดที่โจทย์ถาม:</b><br>
      • จุด {m("(2, 2)")}: {m("2(2) + 3(2) = 10 ≤ 12")} → <b>จริง ✓ (อยู่ในบริเวณ)</b><br>
      • จุด {m("(4, 2)")}: {m("2(4) + 3(2) = 14 ≤ 12")} → <b>เท็จ ✕ (อยู่นอกบริเวณ)</b>
    </div>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก</b> ถ้าเส้นตรง<b>ผ่านจุดกำเนิด {m("(0, 0)")} พอดี</b> เช่น {m("y ≤ 2x")} หรือ {m("x − 3y ≥ 0")}
  <b>ห้ามใช้ {m("(0, 0)")} ทดสอบ</b> เพราะแทนแล้วจะได้ {m("0 ≤ 0")} เสมอ ทำให้แยกฝั่งไม่ได้
  ให้เปลี่ยนไปใช้จุดง่ายๆ ที่ไม่อยู่บนเส้น เช่น {m("(1, 0)")} หรือ {m("(0, 1)")} แทนทันที
</div>
"""

P1_THEORY_2 = f"""
<h3 class="sub-h3" style="margin-top:0;">อาณาบริเวณคำตอบ (Feasible Region) และจุดมุม (Corner Points)</h3>
<p class="prose">
  เมื่อเรานำอสมการข้อจำกัดทุกข้อมาวาดซ้อนทับกัน บริเวณที่สอดคล้องกับ<b>ทุกอสมการพร้อมกัน</b>เรียกว่า
  <b>อาณาบริเวณคำตอบ (Feasible Region)</b> ซึ่งมักมีรูปร่างเป็นรูปหลายเหลี่ยมนูน และมุมหักทุกมุมรอบขอบเรียกว่า
  <b>จุดมุม (Corner Points)</b> จุดมุมเหล่านี้สำคัญมาก เพราะคำตอบสูงสุด–ต่ำสุดในส่วนที่ 2 จะเกิดที่จุดมุมเสมอ
</p>

{SVG_FEASIBLE_REGION}

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 2 · หาจุดมุมทั้งหมดและพื้นที่อาณาบริเวณคำตอบ</div>
  <p class="ex-q">จากรูปด้านบน จงหาจุดมุมทั้งหมดและพื้นที่ของอาณาบริเวณคำตอบของระบบอสมการ {m("x + y ≤ 6")}, {m("2x + y ≤ 8")}, {m("x ≥ 0")}, {m("y ≥ 0")}</p>
  <div class="ex-sol">
    <b>1) หาจุดตัดของเส้นขอบสองเส้น:</b> แก้ระบบสมการ {m("x + y = 6")} …(1) และ {m("2x + y = 8")} …(2)<br>
    นำ (2) − (1) จะได้ {m("x = 2")} แทนกลับใน (1) ได้ {m("y = 4")} → จุดตัดคือ <b>{m("C(2, 4)")}</b><br>
    <b>2) รวบรวมจุดมุมที่ผ่านทุกอสมการ:</b> ได้แก่ {m("A(0, 0), B(4, 0), C(2, 4)")} และ {m("D(0, 6)")} (รวม 4 จุดมุม)<br>
    <b>3) หาพื้นที่รูปสี่เหลี่ยม {m("ABCD")}:</b> ลากเส้นตั้งฉากจาก {m("C(2, 4)")} ลงมาแกน X ที่ {m("(2, 0)")} แบ่งเป็น 2 รูป:<br>
    • สี่เหลี่ยมคางหมูฝั่งซ้าย (ฐานขนานยาว {m("6")} กับ {m("4")}, สูง {m("2")}): พื้นที่ {m("=")} {frac("1", "2")}{m("(6 + 4)(2) = 10")} ตร.หน่วย<br>
    • สามเหลี่ยมมุมฉากฝั่งขวา (ฐาน {m("4 − 2 = 2")}, สูง {m("4")}): พื้นที่ {m("=")} {frac("1", "2")}{m("(2)(4) = 4")} ตร.หน่วย<br>
    <span class="ans-highlight">ตอบ จุดมุม 4 จุดคือ (0, 0), (4, 0), (2, 4), (0, 6) · พื้นที่รวม = 10 + 4 = 14 ตร.หน่วย</span>
  </div>
</div>

<div class="two-col" style="margin-bottom:0;">
  <div class="tip-card">
    <div class="tip-title">วิธีเช็กจุดมุมแบบไม่พลาดแม้แต่จุดเดียว</div>
    <p>
      1. หาจุดตัดแกน X, Y และจุดตัดระหว่างเส้นตรงทุกคู่<br>
      2. <b>เอาพิกัดทุกจุดลองแทนกลับในอสมการทุกข้อ</b><br>
      3. จุดที่ “ผ่านครบทุกข้อ” เท่านั้นจึงนับเป็น<b>จุดมุมจริง</b>
    </p>
  </div>
  <div class="tip-card">
    <div class="tip-title">อาณาบริเวณมี 2 แบบ (จำไว้ใช้ส่วนที่ 2)</div>
    <p>
      • <b>แบบมีขอบเขต (Bounded):</b> ปิดล้อมเป็นรูปหลายเหลี่ยม (มักเจอจาก {m("≤")}) → มีทั้งค่าสูงสุดและต่ำสุด<br>
      • <b>แบบไม่มีขอบเขต (Unbounded):</b> เปิดกว้างไม่รู้จบ (มักเจอจาก {m("≥")}) → มักมีแค่ค่าต่ำสุด ไม่มีค่าสูงสุด
    </p>
  </div>
</div>
"""

P2_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 1</div>
  <h2 class="ch-title">ฟังก์ชันจุดประสงค์ {m("P = ax + by")} และทฤษฎีจุดมุม</h2>
  <p class="ch-lead">
    เมื่อได้อาณาบริเวณคำตอบและจุดมุมครบแล้ว ขั้นต่อไปคือการหาว่าจุดไหนในอาณาบริเวณจะให้
    <b>กำไรสูงสุด (Maximize)</b> หรือ <b>ต้นทุนต่ำสุด (Minimize)</b> ตามเป้าหมายที่เราตั้งไว้
  </p>
</div>

<div class="formula-hero">
  <div class="fh-eq">{m("P = ax + by")}</div>
  <div class="fh-meta">
    <b>ทฤษฎีจุดมุม (Corner Point Theorem):</b> สำหรับฟังก์ชันจุดประสงค์เชิงเส้น {m("P = ax + by")}
    บนอาณาบริเวณคำตอบ ค่าสูงสุดหรือค่าต่ำสุด (ถ้ามี) <b>จะเกิดขึ้นที่จุดมุม (Corner Point) เสมอ</b>
    <div class="fh-note">ทริค: ไม่ต้องสุ่มแทนจุดด้านใน แค่แทนพิกัดจุดมุมทุกจุดลงตาราง แล้วเลือกค่ามากสุด/น้อยสุดจบเลย</div>
  </div>
</div>

<h3 class="sub-h3">2 กรณีของคำตอบสูงสุด–ต่ำสุด (จุดเดียว vs หลายจุดตามแนวขอบ)</h3>
{SVG_OBJECTIVE_LINES}

<div class="example-box" style="margin-bottom:0;">
  <div class="ex-label">ตัวอย่างที่ 3 · เทียบตารางจุดมุมทั้ง 2 กรณี</div>
  <p class="ex-q">บนอาณาบริเวณคำตอบจากตัวอย่างที่ 2 ({m("x + y ≤ 6, 2x + y ≤ 8, x ≥ 0, y ≥ 0")}) จงหาค่าสูงสุดของ {m("P = 3x + 2y")} และ {m("Q = 4x + 4y")}</p>
  <table class="clean-table" style="margin:4px 0 6px 0;">
    <tr>
      <th>จุดมุม {m("(x, y)")}</th>
      <th>{m("P = 3x + 2y")}</th>
      <th>{m("Q = 4x + 4y")}</th>
    </tr>
    <tr>
      <td>{m("A(0, 0)")}</td>
      <td>{m("3(0) + 2(0) = 0")}</td>
      <td>{m("4(0) + 4(0) = 0")}</td>
    </tr>
    <tr>
      <td>{m("B(4, 0)")}</td>
      <td>{m("3(4) + 2(0) = 12")}</td>
      <td>{m("4(4) + 4(0) = 16")}</td>
    </tr>
    <tr>
      <td><b>{m("C(2, 4)")}</b></td>
      <td><b style="color:#BE3B78;">{m("3(2) + 2(4) = 14")} (สูงสุด)</b></td>
      <td><b style="color:#256BA8;">{m("4(2) + 4(4) = 24")} (สูงสุดร่วม)</b></td>
    </tr>
    <tr>
      <td><b>{m("D(0, 6)")}</b></td>
      <td>{m("3(0) + 2(6) = 12")}</td>
      <td><b style="color:#256BA8;">{m("4(0) + 4(6) = 24")} (สูงสุดร่วม)</b></td>
    </tr>
  </table>
  <div class="ex-sol" style="padding:5px 9px;">
    • <b>{m("P = 3x + 2y")}</b> มีค่าสูงสุดเท่ากับ <b>{m("14")}</b> ที่จุด {m("C(2, 4)")} เพียงจุดเดียว<br>
    • <b>{m("Q = 4x + 4y")}</b> มีค่าสูงสุดเท่ากับ <b>{m("24")}</b> เท่ากันที่ {m("C(2, 4)")} และ {m("D(0, 6)")} → ดังนั้น<b>ทุกจุดบนส่วนของเส้นตรง {m("CD")}</b> (เช่น {m("(1, 5)")}) ล้วนให้ค่าสูงสุดเท่ากับ {m("24")} ทั้งหมด
  </div>
</div>
"""

P2_THEORY_2 = f"""
<h3 class="sub-h3" style="margin-top:0;">4 สเต็ปแปลงโจทย์ปัญหาธุรกิจ / การผลิต เป็นกำหนดการเชิงเส้น</h3>
<div class="cheat-grid">
  <div class="cheat-card">
    <div class="cc-formula">สเต็ป 1 · ตั้งตัวแปร</div>
    <div class="cc-explain">ให้ {m("x")} และ {m("y")} แทนจำนวนสินค้า/วัตถุดิบ 2 ชนิดที่โจทย์อยากรู้ และเขียนเงื่อนไขพื้นฐาน {m("x ≥ 0, y ≥ 0")} ไว้ทันที</div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula">สเต็ป 2 · ฟังก์ชันเป้าหมาย</div>
    <div class="cc-explain">หาประโยคที่บอกเป้าหมาย เช่น “ได้<b>กำไรสูงสุด</b>” ({m("Max P")}) หรือ “เสีย<b>ต้นทุนต่ำสุด</b>” ({m("Min C")}) แล้วเขียนเป็น {m("ax + by")}</div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula">สเต็ป 3 · อสมการข้อจำกัด</div>
    <div class="cc-explain">จัดกลุ่มทรัพยากรทีละชนิด (เช่น วัตถุดิบ, เวลาทำงาน, พื้นที่, สารอาหาร) แล้วแปลงคำพูดเป็น {m("≤")} หรือ {m("≥")}</div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula">สเต็ป 4 · แทนจุดมุม &amp; ตอบ</div>
    <div class="cc-explain">วาดกราฟหาจุดมุมทั้งหมด → แทนลงตารางฟังก์ชันจุดประสงค์ → เช็กว่าโจทย์ถาม<b>ค่าเงิน</b>หรือ<b>จำนวนชิ้น</b></div>
  </div>
</div>

<table class="clean-table" style="margin:5px 0 8px 0;">
  <tr>
    <th style="width:36%;">คำพูดที่เจอบ่อยในโจทย์</th>
    <th style="width:16%;">เครื่องหมาย</th>
    <th>ตัวอย่างการแปลงเป็นอสมการ</th>
  </tr>
  <tr>
    <td>ไม่เกิน / มีอยู่ / อย่างมาก / สูงสุด</td>
    <td><b>{m("≤")}</b></td>
    <td>มีแป้งอยู่ 3,000 กรัม → {m("200x + 300y ≤ 3000")}</td>
  </tr>
  <tr>
    <td>อย่างน้อย / ไม่ต่ำกว่า / ต้องได้ครบ</td>
    <td><b>{m("≥")}</b></td>
    <td>ต้องได้โปรตีนอย่างน้อย 10 หน่วย → {m("2x + y ≥ 10")}</td>
  </tr>
  <tr>
    <td>A ไม่เกิน 2 เท่าของ B / B อย่างน้อยเท่า A</td>
    <td><b>{m("≤ / ≥")}</b></td>
    <td>{m("x ≤ 2y")} หรือ {m("y ≥ x")}</td>
  </tr>
</table>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 4 · โจทย์การผลิตร้านเบเกอรี่</div>
  <p class="ex-q">
    ร้านเบเกอรี่ทำเค้กสตรอว์เบอร์รี ({m("x")} ก้อน) และเค้กบลูเบอร์รี ({m("y")} ก้อน) โดยเค้กสตรอว์เบอร์รีใช้แป้ง 200 กรัม อบ 1 ชม. กำไร 120 บาท
    ส่วนเค้กบลูเบอร์รีใช้แป้ง 300 กรัม อบ 0.5 ชม. กำไร 150 บาท หากมีแป้งไม่เกิน 3,000 กรัม และเตาอบใช้ได้ไม่เกิน 9 ชม. จะได้กำไรสูงสุดกี่บาท?
  </p>
  <div class="ex-sol">
    <b>1) ฟังก์ชันจุดประสงค์:</b> กำไรสูงสุด {m("P = 120x + 150y")}<br>
    <b>2) อสมการข้อจำกัด:</b> แป้ง {m("200x + 300y ≤ 3000 ⇔ 2x + 3y ≤ 30")} · เวลาอบ {m("x + 0.5y ≤ 9 ⇔ 2x + y ≤ 18")} · {m("x ≥ 0, y ≥ 0")}<br>
    <b>3) หาจุดตัดและจุดมุม:</b> นำ {m("(2x + 3y = 30) − (2x + y = 18)")} ได้ {m("2y = 12 ⇒ y = 6, x = 6")} ได้จุดมุม 4 จุดคือ {m("(0,0), (9,0), (6,6), (0,10)")}<br>
    <b>4) แทนค่ากำไร {m("P = 120x + 150y")}:</b> {m("(0,0)→0")} · {m("(9,0)→1,080")} · <b>{m("(6,6)→720+900 = 1,620")}</b> · {m("(0,10)→1,500")}<br>
    <span class="ans-highlight">ตอบ ผลิตสตรอว์เบอร์รี 6 ก้อน และบลูเบอร์รี 6 ก้อน ได้กำไรสูงสุด 1,620 บาท</span>
  </div>
</div>

<div class="warn-strip" style="margin-bottom:0;">
  <b>ระวัง 2 กับดักยอดฮิตในห้องสอบ</b> (1) <b>เช็กหน่วยให้ตรงกันเสมอ</b> เช่น กรัมกับกิโลกรัม หรือ นาทีกับชั่วโมง ก่อนตั้งอสมการ
  (2) ถ้าสินค้าต้องเป็น<b>จำนวนเต็ม</b>แต่จุดมุมที่ให้ค่าสูงสุดติดทศนิยม ห้ามปัดขึ้นจนทะลุขอบเด็ดขาด ต้องเช็กจุดจำนวนเต็มใกล้เคียงที่ยังอยู่ในอาณาบริเวณคำตอบ
</div>
"""


# ==============================================================================
# 4. EXERCISES & DETAILED SOLUTIONS (20 FRESH, PYTHON-VERIFIED PROBLEMS)
# ==============================================================================
P1_QUESTIONS = [
    {
        "num": 1,
        "tag": "ตรวจจุดในอาณาบริเวณ",
        "body": (
            f"กำหนดระบบอสมการ {m('2x + y ≤ 10')}, {m('x + 3y ≤ 12')}, {m('x ≥ 1')} และ {m('y ≥ 1')} "
            f"จงตรวจสอบว่าในบรรดาจุด {m('A(3, 3)')}, {m('B(4, 2)')}, {m('C(2, 4)')} และ {m('D(5, 1)')} "
            "จุดใดบ้างที่อยู่ในอาณาบริเวณคำตอบ"
        ),
        "short_ans": "A(3,3) และ B(4,2)",
        "sol_html": (
            "<p><b>1) แทนทีละจุดในทุกอสมการ:</b> <b>A(3, 3)</b>: 2(3)+3 = 9 ≤ 10, 3+9 = 12 ≤ 12 (✓) · "
            "<b>B(4, 2)</b>: 8+2 = 10 ≤ 10, 4+6 = 10 ≤ 12 (✓)<br>"
            "<b>2) จุดที่ไม่ผ่าน:</b> C(2, 4) ได้ 2+12 = 14 &gt; 12 (✕) และ D(5, 1) ได้ 10+1 = 11 &gt; 10 (✕) → ตอบ <b>A(3, 3) และ B(4, 2)</b></p>"
        ),
    },
    {
        "num": 2,
        "tag": "หาจุดมุมพื้นฐาน",
        "body": (
            f"จงหาพิกัดจุดมุมทั้งหมดของอาณาบริเวณคำตอบที่กำหนดโดยระบบอสมการ "
            f"{m('x + 2y ≤ 10')}, {m('3x + y ≤ 15')}, {m('x ≥ 0')} และ {m('y ≥ 0')}"
        ),
        "short_ans": "(0,0), (5,0), (4,3), (0,5)",
        "sol_html": (
            "<p><b>1) หาจุดตัดแกน:</b> x + 2y = 10 ตัดแกนที่ (10, 0), (0, 5) · 3x + y = 15 ตัดแกนที่ (5, 0), (0, 15)<br>"
            "<b>2) หาจุดตัดสองเส้น:</b> แทน y = 15 − 3x ลง x + 2y = 10 ได้ x + 30 − 6x = 10 ⇒ 5x = 20 ⇒ x = 4, y = 3 คือ <b>(4, 3)</b><br>"
            "<b>3) คัดจุดที่ผ่านครบทุกอสมการ:</b> บนแกน X เลือก (5, 0) และบนแกน Y เลือก (0, 5) → จุดมุม 4 จุดคือ <b>(0, 0), (5, 0), (4, 3), (0, 5)</b></p>"
        ),
    },
    {
        "num": 3,
        "tag": "จุดมุม & พื้นที่ (มีขอบล่าง)",
        "body": (
            f"กำหนดระบบอสมการ {m('x + y ≤ 10')}, {m('x + y ≥ 4')}, {m('x ≤ 6')}, {m('x ≥ 0')} และ {m('y ≥ 0')} "
            "จงหาจำนวนจุดมุมและพื้นที่ของอาณาบริเวณคำตอบ"
        ),
        "short_ans": "5 จุด, พื้นที่ 34",
        "sol_html": (
            "<p><b>1) หาจุดมุม:</b> บนแกน Y ได้ (0, 4), (0, 10) · บนแกน X ได้ (4, 0), (6, 0) · ตัด x = 6 กับ x + y = 10 ได้ (6, 4) → รวม <b>5 จุดมุม</b><br>"
            f"<b>2) หาพื้นที่แบบหักออก:</b> สามเหลี่ยมใหญ่ (x + y ≤ 10) พื้นที่ {frac('1','2')}(10)(10) = 50 "
            f"ลบมุมซ้ายล่าง (x + y &lt; 4) พื้นที่ {frac('1','2')}(4)(4) = 8 "
            f"ลบมุมขวาล่าง (x &gt; 6) พื้นที่ {frac('1','2')}(4)(4) = 8 → เหลือ 50 − 8 − 8 = <b>34 ตร.หน่วย</b></p>"
        ),
    },
    {
        "num": 4,
        "tag": "รูปห้าเหลี่ยมจาก 3 เส้นขอบ",
        "body": (
            f"อาณาบริเวณคำตอบของระบบอสมการ {m('x + y ≤ 9')}, {m('2x + y ≤ 14')}, {m('y ≤ 6')}, {m('x ≥ 0')} และ {m('y ≥ 0')} "
            "มีจุดมุมทั้งหมดกี่จุด และจุดมุมที่<b>ไม่ได้อยู่บนแกนพิกัด</b>มีพิกัดใดบ้าง"
        ),
        "short_ans": "5 จุด; (3,6) และ (5,4)",
        "sol_html": (
            "<p><b>1) จุดมุมบนแกน:</b> (0, 0), (7, 0) จาก 2x + y = 14 และ (0, 6) จาก y = 6<br>"
            "<b>2) จุดตัดนอกแกน:</b> (x+y=9) ∩ (2x+y=14) ⇒ <b>(5, 4)</b> (✓) · (x+y=9) ∩ (y=6) ⇒ <b>(3, 6)</b> (✓) → รวม <b>5 จุด</b></p>"
        ),
    },
    {
        "num": 5,
        "tag": "เส้นผ่านจุดกำเนิด",
        "body": (
            f"กำหนดระบบอสมการ {m('y ≤ 2x')}, {m('x ≤ 2y')} และ {m('x + y ≤ 12')} "
            "จงหาพิกัดจุดมุมทั้ง 3 จุด และพื้นที่ของอาณาบริเวณคำตอบ"
        ),
        "short_ans": "(0,0),(4,8),(8,4); พื้นที่ 24",
        "sol_html": (
            "<p><b>1) หาจุดตัดทีละคู่:</b> y = 2x ตัด x = 2y ที่ <b>(0, 0)</b> · y = 2x ตัด x + y = 12 ได้ 3x = 12 ⇒ <b>(4, 8)</b> "
            "· x = 2y ตัด x + y = 12 ได้ 3y = 12 ⇒ <b>(8, 4)</b> (ทุกจุดผ่านอสมการที่เหลือครบ ✓)<br>"
            f"<b>2) พื้นที่สามเหลี่ยมที่มีมุม (0, 0):</b> ใช้สูตร {frac('1','2')}|x₁y₂ − x₂y₁| = {frac('1','2')}|4(4) − 8(8)| "
            f"= {frac('1','2')}|16 − 64| = <b>24 ตร.หน่วย</b></p>"
        ),
    },
    {
        "num": 6,
        "tag": "นับจุดจำนวนเต็ม (Lattice)",
        "body": (
            f"จงหาจำนวนคู่อันดับ {m('(x, y)')} ทั้งหมด โดยที่ทั้ง {m('x')} และ {m('y')} เป็น<b>จำนวนเต็ม</b> "
            f"และสอดคล้องกับระบบอสมการ {m('x + 2y ≤ 6')}, {m('x ≥ 0')} และ {m('y ≥ 0')}"
        ),
        "short_ans": "16 จุด",
        "sol_html": (
            "<p><b>1) แยกนับตามค่า y ∈ {0, 1, 2, 3}:</b> y = 0 ⇒ x ∈ {0..6} (<b>7</b> จุด) · y = 1 ⇒ x ∈ {0..4} (<b>5</b> จุด)<br>"
            "<b>2) นับต่อ &amp; รวมยอด:</b> y = 2 ⇒ x ∈ {0..2} (<b>3</b> จุด) · y = 3 ⇒ x = 0 (<b>1</b> จุด) → รวม 7 + 5 + 3 + 1 = <b>16 จุด</b></p>"
        ),
    },
    {
        "num": 7,
        "tag": "อาณาบริเวณไม่มีขอบเขต",
        "body": (
            f"กำหนดระบบอสมการ {m('x + y ≥ 6')}, {m('x + 3y ≥ 10')}, {m('x ≥ 0')} และ {m('y ≥ 0')} "
            "จงหาพิกัดจุดมุมทั้งหมดของอาณาบริเวณคำตอบ พร้อมระบุว่าเป็นอาณาบริเวณแบบมีขอบเขตหรือไม่มีขอบเขต"
        ),
        "short_ans": "(10,0),(4,2),(0,6) ไม่มีขอบเขต",
        "sol_html": (
            "<p><b>1) ทดสอบ (0, 0):</b> ทั้งสองอสมการได้เท็จ (0 ≥ 6, 0 ≥ 10) จึงแรเงาเปิดออกไปด้านนอก → <b>แบบไม่มีขอบเขต</b><br>"
            f"<b>2) หาจุดมุม:</b> แกน X ได้ (10, 0) · แกน Y ได้ (0, 6) · จุดตัด (x+3y=10) − (x+y=6) ได้ (4, 2) → <b>(10, 0), (4, 2), (0, 6)</b></p>"
        ),
    },
    {
        "num": 8,
        "tag": "เขียนอสมการย้อนกลับ",
        "body": (
            f"อาณาบริเวณคำตอบรูปสามเหลี่ยมมีจุดมุมอยู่ที่ {m('A(0, 0)')}, {m('B(6, 0)')} และ {m('C(2, 4)')} "
            "จงเขียนระบบอสมการเชิงเส้นที่กำหนดอาณาบริเวณรูปสามเหลี่ยมนี้"
        ),
        "short_ans": "y ≥ 0, y ≤ 2x, x + y ≤ 6",
        "sol_html": (
            "<p><b>1) หาสมการ 3 ด้าน &amp; ทดสอบจุดภายใน (2, 1):</b> ด้าน AB คือ y = 0 ⇒ <b>y ≥ 0</b> · ด้าน AC ความชัน 2 คือ y = 2x ⇒ <b>y ≤ 2x</b><br>"
            "<b>2) ด้าน BC ผ่าน (6, 0), (2, 4):</b> ความชัน −1 คือ x + y = 6 · แทน (2, 1) ได้ 3 ≤ 6 ⇒ <b>x + y ≤ 6</b></p>"
        ),
    },
    {
        "num": 9,
        "tag": "หาพารามิเตอร์ k จากจุดมุม",
        "body": (
            f"กำหนดระบบอสมการ {m('2x + y ≤ 12')}, {m('x + 2y ≤ k')}, {m('x ≥ 0')} และ {m('y ≥ 0')} โดย {m('k > 0')} "
            f"ถ้าจุด {m('(4, 4)')} เป็นจุดมุมหนึ่งของอาณาบริเวณคำตอบ จงหาค่า {m('k')} และพื้นที่ของอาณาบริเวณคำตอบทั้งหมด"
        ),
        "short_ans": "k = 12, พื้นที่ 24",
        "sol_html": (
            "<p><b>1) หา k:</b> จุด (4, 4) อยู่บนเส้น 2x + y = 12 พอดี (8 + 4 = 12) จึงต้องเป็นจุดตัดกับเส้น x + 2y = k ⇒ <b>k = 4 + 2(4) = 12</b><br>"
            "<b>2) หาจุดมุมและพื้นที่:</b> เมื่อ k = 12 ได้จุดมุม (0, 0), (6, 0), (4, 4), (0, 6)<br>"
            f"แบ่งตามเส้นทแยงมุม (0, 0)–(4, 4) เป็นสามเหลี่ยมเท่ากัน 2 รูป ฐาน 6 สูง 4 → พื้นที่ = 2 × {frac('1','2')}(6)(4) = <b>24 ตร.หน่วย</b></p>"
        ),
    },
    {
        "num": 10,
        "tag": "ท้าทาย A-Level · สามเหลี่ยมลอย",
        "body": (
            f"กำหนดระบบอสมการ {m('x + y ≤ 10')}, {m('2x + y ≥ 13')}, {m('x − y ≤ 2')}, {m('x ≥ 0')} และ {m('y ≥ 0')} "
            "จงหาพิกัดจุดมุมทั้ง 3 จุด และพื้นที่ของอาณาบริเวณคำตอบ"
        ),
        "short_ans": "(3,7),(5,3),(6,4); พื้นที่ 3",
        "sol_html": (
            "<p><b>1) หาจุดตัด 3 เส้น</b> (L₁: x+y = 10, L₂: 2x+y = 13, L₃: x−y = 2):<br>"
            "• L₁ ∩ L₂ ได้ <b>(3, 7)</b> (เช็ก 3−7 = −4 ≤ 2 ✓) · L₁ ∩ L₃ ได้ <b>(6, 4)</b> (เช็ก 16 ≥ 13 ✓) · L₂ ∩ L₃ ได้ <b>(5, 3)</b> (เช็ก 8 ≤ 10 ✓)<br>"
            f"<b>2) หาพื้นที่ (สูตรเชือกรองเท้า):</b> {frac('1','2')}|(3·3 + 5·4 + 6·7) − (7·5 + 3·6 + 4·3)| "
            f"= {frac('1','2')}|71 − 65| = <b>3 ตร.หน่วย</b></p>"
        ),
    },
]

P2_QUESTIONS = [
    {
        "num": 1,
        "tag": "หาค่าสูงสุด (Maximize)",
        "body": (
            f"จงหาค่าสูงสุดของฟังก์ชันจุดประสงค์ {m('P = 5x + 4y')} และพิกัดจุดมุมที่ให้ค่าสูงสุดนั้น "
            f"ภายใต้เงื่อนไข {m('x + y ≤ 7')}, {m('2x + y ≤ 10')}, {m('x ≥ 0')} และ {m('y ≥ 0')}"
        ),
        "short_ans": "31 ที่จุด (3, 4)",
        "sol_html": (
            "<p><b>1) หาจุดมุม:</b> แก้ (2x + y = 10) − (x + y = 7) ได้ x = 3, y = 4 → จุดมุม 4 จุดคือ (0, 0), (5, 0), (3, 4), (0, 7)<br>"
            "<b>2) แทนลง P = 5x + 4y:</b> (0,0)→0 · (5,0)→25 · <b>(3,4)→15 + 16 = 31</b> · (0,7)→28<br>"
            "ดังนั้น ค่าสูงสุดของ P คือ <b>31</b> ที่จุด <b>(3, 4)</b></p>"
        ),
    },
    {
        "num": 2,
        "tag": "หาค่าต่ำสุด (Minimize)",
        "body": (
            f"จงหาค่าต่ำสุดของฟังก์ชันจุดประสงค์ {m('C = 4x + 5y')} และพิกัดจุดมุมที่ให้ค่าต่ำสุดนั้น "
            f"ภายใต้เงื่อนไข {m('x + y ≥ 6')}, {m('x + 2y ≥ 8')}, {m('x ≥ 0')} และ {m('y ≥ 0')}"
        ),
        "short_ans": "26 ที่จุด (4, 2)",
        "sol_html": (
            "<p><b>1) หาจุดมุม (อาณาบริเวณเปิดด้านบน):</b> แก้ (x + 2y = 8) − (x + y = 6) ได้ y = 2, x = 4 → จุดมุม 3 จุดคือ (8, 0), (4, 2), (0, 6)<br>"
            "<b>2) แทนลง C = 4x + 5y:</b> (8,0)→32 · <b>(4,2)→16 + 10 = 26</b> · (0,6)→30<br>"
            "ดังนั้น ค่าต่ำสุดของ C คือ <b>26</b> ที่จุด <b>(4, 2)</b></p>"
        ),
    },
    {
        "num": 3,
        "tag": "ผลต่างค่าสูงสุด–ต่ำสุด",
        "body": (
            f"กำหนด {m('Z = 3x + 2y')} ภายใต้ระบบอสมการ {m('x + y ≤ 10')}, {m('x + y ≥ 4')}, {m('x ≤ 6')}, {m('y ≤ 7')}, "
            f"{m('x ≥ 0')} และ {m('y ≥ 0')} จงหาผลต่างระหว่างค่าสูงสุดและค่าต่ำสุดของ {m('Z')}"
        ),
        "short_ans": "18 (Max 26, Min 8)",
        "sol_html": (
            "<p><b>1) จุดมุมทั้ง 6 จุดของรูปหกเหลี่ยม:</b> (4, 0), (6, 0), (6, 4), (3, 7), (0, 7), (0, 4)<br>"
            "<b>2) แทนลง Z = 3x + 2y:</b> (4,0)→12 · (6,0)→18 · <b>(6,4)→26 (Max)</b> · (3,7)→23 · (0,7)→14 · <b>(0,4)→8 (Min)</b><br>"
            "ดังนั้น ผลต่างระหว่างค่าสูงสุดและค่าต่ำสุด = 26 − 8 = <b>18</b></p>"
        ),
    },
    {
        "num": 4,
        "tag": "คำตอบสูงสุดหลายจุดตามขอบ",
        "body": (
            f"กำหนด {m('P = 4x + 6y')} ภายใต้เงื่อนไข {m('2x + 3y ≤ 24')}, {m('x + y ≤ 10')}, {m('x ≥ 0')} และ {m('y ≥ 0')} "
            f"จงหาค่าสูงสุดของ {m('P')} และหาว่ามีจุดพิกัด<b>จำนวนเต็ม</b> {m('(x, y)')} ทั้งหมดกี่จุดที่ให้ค่าสูงสุดนี้"
        ),
        "short_ans": "48; จำนวนเต็ม 3 จุด",
        "sol_html": (
            "<p><b>1) หาจุดมุม:</b> แทน x = 10 − y ใน 2x + 3y = 24 ได้ 20 + y = 24 ⇒ y = 4, x = 6 → จุดมุมคือ (0, 0), (10, 0), (6, 4), (0, 8)<br>"
            "<b>2) แทนลง P = 4x + 6y:</b> (0,0)→0, (10,0)→40, <b>(6,4)→48</b> และ <b>(0,8)→48</b> (สูงสุดเท่ากันตลอดขอบ 2x + 3y = 24)<br>"
            "<b>3) นับจุดจำนวนเต็มบนขอบช่วง 0 ≤ x ≤ 6:</b> ได้แก่ (0, 8), (3, 6), (6, 4) → รวม <b>3 จุด</b></p>"
        ),
    },
    {
        "num": 5,
        "tag": "หาพารามิเตอร์ a (แนว A-Level)",
        "body": (
            f"กำหนดฟังก์ชันจุดประสงค์ {m('P = ax + 3y')} (เมื่อ {m('a > 0')}) ภายใต้เงื่อนไข "
            f"{m('x + y ≤ 8')}, {m('2x + y ≤ 12')}, {m('x ≥ 0')} และ {m('y ≥ 0')} "
            f"ถ้า {m('P')} มีค่าสูงสุดที่จุด {m('(4, 4)')} และจุด {m('(6, 0)')} พร้อมกัน จงหาค่า {m('a')} และค่าสูงสุดของ {m('P')}"
        ),
        "short_ans": "a = 6, P<sub>max</sub> = 36",
        "sol_html": (
            "<p><b>1) ตั้งสมการจากจุดมุมที่ให้ค่าสูงสุดเท่ากัน:</b> จุดมุมคือ (0,0), (6,0), (4,4), (0,8) ⇒ a(4)+3(4) = a(6)+0 ⇒ 2a = 12 ⇒ <b>a = 6</b><br>"
            "<b>2) ตรวจยืนยันด้วย P = 6x + 3y:</b> (0,0)→0, (0,8)→24, (4,4)→36, (6,0)→36 (สูงสุดจริง) → ตอบ <b>a = 6, P<sub>max</sub> = 36</b></p>"
        ),
    },
    {
        "num": 6,
        "tag": "โจทย์ธุรกิจ · ผลิตเฟอร์นิเจอร์",
        "body": (
            "โรงงานเฟอร์นิเจอร์ผลิตโต๊ะและเก้าอี้ต่อสัปดาห์ โต๊ะ 1 ตัวใช้ไม้ 4 แผ่น แรงงาน 3 ชม. กำไร 500 บาท "
            "เก้าอี้ 1 ตัวใช้ไม้ 2 แผ่น แรงงาน 4 ชม. กำไร 400 บาท หากมีไม้ไม่เกิน 40 แผ่น และแรงงานไม่เกิน 40 ชม. "
            "ต้องผลิตอย่างละกี่ตัวจึงจะได้กำไรสูงสุด และได้กำไรสูงสุดกี่บาท"
        ),
        "short_ans": "โต๊ะ 8, เก้าอี้ 4 (5,600 บาท)",
        "sol_html": (
            "<p><b>1) ตั้งแบบจำลอง:</b> โต๊ะ x ตัว, เก้าอี้ y ตัว · P = 500x + 400y · ไม้ 2x + y ≤ 20, แรงงาน 3x + 4y ≤ 40, x,y ≥ 0<br>"
            "<b>2) หาจุดตัด &amp; แทนค่า:</b> แทน y = 20 − 2x ลง 3x + 4y = 40 ได้ (8, 4) · แทน P: (0,0)→0, (10,0)→5,000, <b>(8,4)→5,600</b>, (0,10)→4,000 → <b>5,600 บาท</b></p>"
        ),
    },
    {
        "num": 7,
        "tag": "โจทย์โภชนาการ · ต้นทุนต่ำสุด",
        "body": (
            "ฟาร์มสัตว์ต้องการผสมอาหารสูตร A (ราคา 30 บาท/กก. มีโปรตีน 2 หน่วย คาร์โบไฮเดรต 1 หน่วย) "
            "กับอาหารสูตร B (ราคา 40 บาท/กก. มีโปรตีน 1 หน่วย คาร์โบไฮเดรต 2 หน่วย) "
            "ให้ได้โปรตีนอย่างน้อย 10 หน่วย และคาร์โบไฮเดรตอย่างน้อย 11 หน่วยต่อวัน จงหาค่าอาหารที่ต่ำที่สุดต่อวัน"
        ),
        "short_ans": "250 บาท (A 3, B 4 กก.)",
        "sol_html": (
            "<p><b>1) ตั้งแบบจำลอง:</b> สูตร A x กก., สูตร B y กก. · C = 30x + 40y · โปรตีน 2x + y ≥ 10, คาร์บ x + 2y ≥ 11, x,y ≥ 0<br>"
            "<b>2) หาจุดมุม &amp; แทนค่า:</b> แก้ 2(2x+y=10) − (x+2y=11) ได้ (3, 4) · แทน C: (11,0)→330, <b>(3,4)→250</b>, (0,10)→400 → <b>250 บาท</b></p>"
        ),
    },
    {
        "num": 8,
        "tag": "โจทย์ขนส่ง · เช่ารถทัศนศึกษา",
        "body": (
            "โรงเรียนพานักเรียน 220 คนไปทัศนศึกษา โดยเช่ารถบัส (จุ 40 คน ค่าเช่า 5,000 บาท/คัน) "
            "และรถตู้ (จุ 10 คน ค่าเช่า 2,000 บาท/คัน) แต่มีคนขับรวมไม่เกิน 10 คน และมีรถบัสว่างไม่เกิน 5 คัน "
            "จงหาค่าเช่ารถที่ต่ำที่สุด"
        ),
        "short_ans": "29,000 บาท (บัส 5, ตู้ 2)",
        "sol_html": (
            "<p><b>1) ตั้งแบบจำลอง:</b> บัส x คัน, ตู้ y คัน · C = 5,000x + 2,000y · ที่นั่ง 4x + y ≥ 22, คนขับ x + y ≤ 10, 0 ≤ x ≤ 5, y ≥ 0<br>"
            "<b>2) จุดมุม &amp; แทนค่า:</b> ได้ (4, 6), (5, 2), (5, 5) · แทน C: (4,6)→32,000, <b>(5,2)→29,000</b>, (5,5)→35,000 → <b>29,000 บาท</b></p>"
        ),
    },
    {
        "num": 9,
        "tag": "โจทย์ลงทุน · เงื่อนไขสัดส่วน",
        "body": (
            "นักลงทุนมีเงินไม่เกิน 600,000 บาท แบ่งลงทุนในกองทุนตราสารหนี้ (ผลตอบแทน 5% ต่อปี) "
            "และกองทุนหุ้น (ผลตอบแทน 11% ต่อปี) โดยต้องลงในตราสารหนี้อย่างน้อย 100,000 บาท "
            "และเงินลงทุนในกองทุนหุ้นต้องไม่เกิน 2 เท่าของตราสารหนี้ จงหาผลตอบแทนสูงสุดต่อปี"
        ),
        "short_ans": "54,000 บาท",
        "sol_html": (
            "<p><b>1) ตั้งหน่วยเป็นแสนบาท:</b> ตราสารหนี้ x แสนบาท, หุ้น y แสนบาท · ผลตอบแทน (บาท) R = 5,000x + 11,000y<br>"
            "เงื่อนไข: x + y ≤ 6, x ≥ 1, y ≤ 2x, y ≥ 0 → จุดตัด x + 2x = 6 ได้ (2, 4) · จุดมุม 4 จุดคือ (1, 0), (6, 0), (2, 4), (1, 2)<br>"
            "<b>2) แทนค่า R:</b> (1,0)→5,000 · (6,0)→30,000 · <b>(2,4)→10,000 + 44,000 = 54,000</b> · (1,2)→27,000 → สูงสุด <b>54,000 บาท</b></p>"
        ),
    },
    {
        "num": 10,
        "tag": "ท้าทาย A-Level · คำตอบจำนวนเต็ม",
        "body": (
            "ร้านกาแฟขายกาแฟเย็น (กำไร 30 บาท/แก้ว ใช้กาแฟ 1 ช้อน นม 2 ช้อน) และกาแฟปั่น "
            "(กำไร 40 บาท/แก้ว ใช้กาแฟ 2 ช้อน นม 1 ช้อน) วันนี้มีกาแฟไม่เกิน 11 ช้อน และนมไม่เกิน 11 ช้อน "
            "โดยต้องทำขายเป็น<b>จำนวนเต็มแก้วเท่านั้น</b> จงหากำไรสูงสุดที่เป็นไปได้"
        ),
        "short_ans": "250 บาท (เย็น 3, ปั่น 4)",
        "sol_html": (
            "<p><b>1) ตั้งอสมการ:</b> กาแฟเย็น x แก้ว, ปั่น y แก้ว (x, y ∈ ℤ≥0) · P = 30x + 40y · เงื่อนไข x + 2y ≤ 11 และ 2x + y ≤ 11<br>"
            f"<b>2) ระวังกับดักทศนิยม:</b> จุดตัดเส้นขอบคือ ({frac('11','3')}, {frac('11','3')}) ≈ (3.67, 3.67) ปัดขึ้นเป็น (4, 4) ไม่ได้เพราะ 4+8 = 12 &gt; 11<br>"
            "<b>3) ตรวจจุดจำนวนเต็มรอบๆ:</b> (3,3)→210 · (4,3)→240 · <b>(3,4)→90 + 160 = 250</b> · (1,5)→230 → สูงสุด <b>250 บาท</b> (เย็น 3, ปั่น 4)</p>"
        ),
    },
]


# ==============================================================================
# 5. HANDOUT SPECIFICATION & BUILD
# ==============================================================================
SPEC = {
    "chapter_no": "15",
    "kicker": "คณิตศาสตร์ ม.ปลาย · บทที่ 15",
    "title_main": "กำหนดการเชิงเส้น",
    "title_accent": "(Linear Programming)",
    "subtitle": (
        "เปลี่ยนเงื่อนไขข้อจำกัดในชีวิตจริงและโจทย์ธุรกิจให้กลายเป็นกราฟพื้นที่ที่มองเห็นชัด "
        "ครบตั้งแต่การวาดอสมการ หาอาณาบริเวณคำตอบ จุดมุม ฟังก์ชันจุดประสงค์ กรณีคำตอบหลายจุดตามแนวขอบ "
        "จนถึงโจทย์การผลิตและคำตอบจำนวนเต็ม พร้อมแบบฝึกหัด 20 ข้อและเฉลยละเอียดทุกบรรทัด"
    ),
    "parts": [
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "ระบบอสมการเชิงเส้น อาณาบริเวณคำตอบ และจุดมุม",
            "toc_desc": "วาดเส้นตรงจากจุดตัดแกน ทดสอบจุด (0,0) แรเงาพื้นที่ และหาจุดมุม",
            "theory_pages": [
                {
                    "title": "กราฟอสมการเชิงเส้น 2 ตัวแปร : วาดไว & แรเงาไม่พลาด",
                    "toc_title": "กราฟอสมการเชิงเส้น 2 ตัวแปร และวิธีทดสอบจุด (0, 0)",
                    "toc_desc": "3 สเต็ปหาจุดตัดแกน–ทดสอบจุด–ซ้อนทับพื้นที่ พร้อมข้อควรระวังเส้นผ่านจุดกำเนิด",
                    "html": P1_THEORY_1,
                },
                {
                    "title": "อาณาบริเวณคำตอบ (Feasible Region) และจุดมุม",
                    "toc_title": "อาณาบริเวณคำตอบ (Feasible Region) และจุดมุม (Corner Points)",
                    "toc_desc": "แผนภาพรูปหลายเหลี่ยมคำตอบ การคัดจุดมุมจริง และการหาพื้นที่อาณาบริเวณ",
                    "html": P1_THEORY_2,
                },
            ],
            "questions": P1_QUESTIONS,
            "ex_per_page": 3,
        },
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "ฟังก์ชันจุดประสงค์ การหาค่าสูงสุด–ต่ำสุด และโจทย์ธุรกิจ",
            "toc_desc": "ทฤษฎีจุดมุม P = ax + by, กรณีหลายคำตอบตามขอบ และ 4 สเต็ปแปลโจทย์ปัญหา",
            "theory_pages": [
                {
                    "title": "ฟังก์ชันจุดประสงค์ P = ax + by และทฤษฎีจุดมุม",
                    "toc_title": "ฟังก์ชันจุดประสงค์ P = ax + by และกรณีคำตอบหลายจุดตามขอบ",
                    "toc_desc": "ตารางแทนจุดมุม แผนภาพเส้นระดับฟังก์ชันจุดประสงค์ และจุดสังเกตเมื่อขนานขอบ",
                    "html": P2_THEORY_1,
                },
                {
                    "title": "4 สเต็ปแปลงโจทย์ปัญหาธุรกิจและการผลิต",
                    "toc_title": "4 สเต็ปแปลงโจทย์ปัญหาธุรกิจ/การผลิต เป็นกำหนดการเชิงเส้น",
                    "toc_desc": "ตารางแปลงคำศัพท์อสมการ ตัวอย่างร้านเบเกอรี่ และจุดระวังหน่วย/จำนวนเต็ม",
                    "html": P2_THEORY_2,
                },
            ],
            "questions": P2_QUESTIONS,
            "ex_per_page": 3,
        },
    ],
}


if __name__ == "__main__":
    verify_all_answers()
    spec_str = str(SPEC)
    assert "ฉบับปรับปรุงใหม่" not in spec_str, "Forbidden phrase 'ฉบับปรับปรุงใหม่' found in SPEC!"
    assert "ภาษามนุษย์" not in spec_str, "Forbidden phrase 'ภาษามนุษย์' found in SPEC!"
    result = build_handout_pdf(SPEC, OUTPUT_PDF)
    print(f"BUILT SUCCESSFULLY: {result}")
