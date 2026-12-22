#!/usr/bin/env python3
"""
WannBreeze Math Handout บทที่ 04 : ความสัมพันธ์และฟังก์ชัน (Relations & Functions)
---------------------------------------------------------------------------------
2 ส่วนเนื้อหา + 20 แบบฝึกหัดใหม่ (10 + 10) พร้อม Python assert ตรวจคำตอบจริงครบทุกข้อ
"""
import math
import os
import sys
from fractions import Fraction

# Allow importing shared engine regardless of cwd
TOOLS_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from wannbreeze_handout_engine import build_handout_pdf, frac, m, sqrt

COMP = '<span style="font-family:\'Sukhumvit Set\',sans-serif;font-weight:700;">∘</span>'


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL 20 PROBLEMS)
# ==============================================================================
def verify_all_problems():
    # --- Part 1: Relations, Domain-Range, Inverse Relation (Q1 - Q10) ---

    # Q1: (2x - 3, y + 4) = (x + 5, 3y - 6) => find x + 2y
    x1 = Fraction(5 + 3, 2 - 1)
    y1 = Fraction(4 + 6, 3 - 1)
    assert 2 * x1 - 3 == x1 + 5 and y1 + 4 == 3 * y1 - 6
    assert x1 + 2 * y1 == 18

    # Q2: A = {1,2,3}, B = {2,4,6,8}, r = {(x,y) in AxB | y = 2x + 2}
    A2 = {1, 2, 3}
    B2 = {2, 4, 6, 8}
    r2 = {(x, y) for x in A2 for y in B2 if y == 2 * x + 2}
    assert r2 == {(1, 4), (2, 6), (3, 8)}
    assert len(r2) == 3
    assert 2 ** (len(A2) * len(B2)) == 4096

    # Q3: r = {(x,y) in ZxZ | x^2 + y^2 = 25, x > 0, y >= 0}, sum(D_r) + sum(R_r)
    r3 = {
        (x, y)
        for x in range(1, 26)
        for y in range(0, 26)
        if x * x + y * y == 25
    }
    D3 = {x for x, _ in r3}
    R3 = {y for _, y in r3}
    assert r3 == {(3, 4), (4, 3), (5, 0)}
    assert D3 == {3, 4, 5} and R3 == {0, 3, 4}
    assert sum(D3) + sum(R3) == 19

    # Q4: y = (3x - 5) / (2x + 6) => D_r = R - {-3}, R_r = R - {3/2}
    for xv in [-10, -4, -2, 0, 1, 5, 100]:
        yv = Fraction(3 * xv - 5, 2 * xv + 6)
        assert yv != Fraction(3, 2)
        assert Fraction(-6 * yv - 5, 2 * yv - 3) == xv
    assert Fraction(-6, 2) == -3 and Fraction(3, 2) == Fraction(3, 2)

    # Q5: y = sqrt(x + 4) / (x - 2) => x >= -4 and x != 2
    def in_d5(x):
        return (x + 4 >= 0) and (x - 2 != 0)
    assert not in_d5(-5) and in_d5(-4) and in_d5(0) and not in_d5(2) and in_d5(2.01)

    # Q6: R_{r1} for y = (x-3)^2 + 5 is [5, inf); R_{r2} for y = 12 - |2x+1| is (-inf, 12]
    vals_r1 = [(x / 10 - 3) ** 2 + 5 for x in range(-100, 160)]
    vals_r2 = [12 - abs(2 * (x / 10) + 1) for x in range(-100, 100)]
    assert min(vals_r1) == 5.0 and max(vals_r2) == 12.0

    # Q7: y = sqrt(16 - x^2) => D_r = [-4, 4], R_r = [0, 4]
    xs7 = [i / 4 for i in range(-16, 17)]
    ys7 = [math.sqrt(16 - x * x) for x in xs7]
    assert min(xs7) == -4 and max(xs7) == 4
    assert min(ys7) == 0.0 and max(ys7) == 4.0

    # Q8: r: y = (4x - 1)/(x + 2) => r^-1: y = (2x + 1)/(4 - x), D_{r^-1} = R - {4}
    for xv in [-5, -1, 0, 1, 3, 7]:
        yv = Fraction(4 * xv - 1, xv + 2)
        assert yv != 4
        assert Fraction(2 * yv + 1, 4 - yv) == xv

    # Q9: r: y = 5 + sqrt(2x - 4) => D_r = [2, inf), R_r = [5, inf) => D_{r^-1} = [5, inf), R_{r^-1} = [2, inf)
    assert 5 + math.sqrt(2 * 2 - 4) == 5.0
    for xv in [2, 2.5, 4, 10, 50]:
        assert 5 + math.sqrt(2 * xv - 4) >= 5.0

    # Q10: y = 12 / (x^2 - 4x + 7) = 12 / ((x-2)^2 + 3) => max y = 4 at x = 2, R_r = (0, 4]
    f10 = lambda x: Fraction(12, x * x - 4 * x + 7)
    assert f10(2) == 4
    for x in [Fraction(i, 2) for i in range(-20, 30)]:
        val = f10(x)
        assert 0 < val <= 4

    # --- Part 2: Functions, Composition, Inverse Function, Quadratics (Q11 - Q20) ---

    # Q11: piecewise f(x) = 2x + 3 (x < 1), x^2 - 4x + 5 (x >= 1) => f(-2) + f(1) + f(4)
    def f11(x):
        return 2 * x + 3 if x < 1 else x * x - 4 * x + 5
    assert f11(-2) == -1 and f11(1) == 2 and f11(4) == 5
    assert f11(-2) + f11(1) + f11(4) == 6

    # Q12: f(x) = 3x - 2, g(x) = x^2 - x + 2 => (f + g)(3) - (f * g)(1)
    f12 = lambda x: 3 * x - 2
    g12 = lambda x: x * x - x + 2
    assert f12(3) == 7 and g12(3) == 8 and f12(1) == 1 and g12(1) == 2
    assert (f12(3) + g12(3)) - (f12(1) * g12(1)) == 13

    # Q13: f(x) = 2x + 5, g(x) = x^2 - 3 => (f o g)(3) - (g o f)(-1)
    f13 = lambda x: 2 * x + 5
    g13 = lambda x: x * x - 3
    assert f13(g13(3)) == 17 and g13(f13(-1)) == 6
    assert f13(g13(3)) - g13(f13(-1)) == 11

    # Q14: f(2x - 1) = 4x^2 - 2x + 5 => f(5) + f(-3)
    def f14(u):
        x = Fraction(u + 1, 2)
        return 4 * x * x - 2 * x + 5
    assert f14(5) == 35 and f14(-3) == 11
    assert f14(5) + f14(-3) == 46

    # Q15: f(x) = (5x - 3)/(2x + 1) => f^-1(x) = (x + 3)/(5 - 2x), f^-1(2) = 5
    f15 = lambda x: Fraction(5 * x - 3, 2 * x + 1)
    finv15 = lambda x: Fraction(x + 3, 5 - 2 * x)
    for xv in [-3, 0, 1, 2, 5, 9]:
        assert finv15(f15(xv)) == xv
    assert finv15(2) == 5 and f15(5) == 2

    # Q16: f(x) = 3x - 4, g(x) = (x + 5)/2 => (f o g)^-1(8) = 3
    f16 = lambda x: 3 * x - 4
    g16 = lambda x: Fraction(x + 5, 2)
    assert f16(g16(3)) == 8
    finv16 = lambda y: Fraction(y + 4, 3)
    ginv16 = lambda y: 2 * y - 5
    assert ginv16(finv16(8)) == 3

    # Q17: f(x) = 1/(x - 3), g(x) = sqrt(x + 1) => D_{f o g} = [-1, inf) - {8}
    def in_dfog17(x):
        return (x + 1 >= 0) and (math.sqrt(x + 1) != 3)
    assert not in_dfog17(-2) and in_dfog17(-1) and in_dfog17(0) and not in_dfog17(8) and in_dfog17(15)

    # Q18: f(x) = 2x^2 - 12x + 23 => vertex (3, 5), min = 5, R_f = [5, inf)
    a18, b18, c18 = 2, -12, 23
    h18 = Fraction(-b18, 2 * a18)
    k18 = a18 * h18 * h18 + b18 * h18 + c18
    assert (h18, k18) == (3, 5)
    assert k18 == Fraction(4 * a18 * c18 - b18 * b18, 4 * a18)

    # Q19: Croissant revenue R(x) = (60 - 2x)(100 + 10x) = -20x^2 + 400x + 6000
    a19, b19, c19 = -20, 400, 6000
    h19 = Fraction(-b19, 2 * a19)
    assert h19 == 10
    price19 = 60 - 2 * h19
    qty19 = 100 + 10 * h19
    assert price19 == 40 and qty19 == 200 and price19 * qty19 == 8000
    for dx in range(-5, 31):
        assert (60 - 2 * dx) * (100 + 10 * dx) <= 8000

    # Q20: f(x) = -x^2 + 6x - 5 on [0, 4], g(x) = 2x + 3 => max + min of (g o f)(x)
    f20 = lambda x: -(x * x) + 6 * x - 5
    g20 = lambda u: 2 * u + 3
    h20 = Fraction(-6, 2 * (-1))
    assert 0 <= h20 <= 4
    cand20 = [g20(f20(x)) for x in [0, h20, 4]]
    assert max(cand20) == 11 and min(cand20) == -7
    assert max(cand20) + min(cand20) == 4
    grid20 = [g20(f20(i / 100)) for i in range(0, 401)]
    assert abs(max(grid20) - 11) < 1e-9 and abs(min(grid20) - (-7)) < 1e-9

    print("MATH VERIFIED: All 20 problems passed exact Python assertions!")


# ==============================================================================
# 2. INLINE PASTEL PINK & SKY-BLUE SVG DIAGRAMS
# ==============================================================================

# SVG 1: Comparing Relation (not function) vs Function (not 1-1) vs 1-1 Function
SVG_REL_VS_FUNC = """
<div style="background:#FFFFFF; border:1.5px solid #DCE7F5; border-radius:11px; padding:7px 10px 5px 10px; margin-bottom:9px;">
  <svg viewBox="0 0 640 168" width="100%" height="158" xmlns="http://www.w3.org/2000/svg" style="display:block;">
    <defs>
      <marker id="arr-pink" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
        <path d="M 0 1 L 9 5 L 0 9 z" fill="#E05A9A"/>
      </marker>
      <marker id="arr-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
        <path d="M 0 1 L 9 5 L 0 9 z" fill="#3B9EE3"/>
      </marker>
      <marker id="arr-lav" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
        <path d="M 0 1 L 9 5 L 0 9 z" fill="#8B5CF6"/>
      </marker>
      <linearGradient id="grad-pill" x1="0%" y1="0%" x2="100%" y2="0%">
        <stop offset="0%" stop-color="#EC74A8"/>
        <stop offset="100%" stop-color="#5BB6F0"/>
      </linearGradient>
    </defs>

    <!-- Panel 1: Relation (NOT a function) -->
    <rect x="4" y="4" width="202" height="160" rx="11" fill="#FFF7FB" stroke="#F7C2DA" stroke-width="1.4"/>
    <rect x="16" y="11" width="178" height="22" rx="11" fill="#EC74A8"/>
    <text x="105" y="25.5" text-anchor="middle" font-size="11.2" font-weight="700" fill="#FFFFFF">1. ความสัมพันธ์ (ไม่เป็นฟังก์ชัน)</text>
    <ellipse cx="52" cy="90" rx="26" ry="42" fill="#FFF0F6" stroke="#EC74A8" stroke-width="1.6"/>
    <ellipse cx="158" cy="90" rx="26" ry="42" fill="#EEF8FF" stroke="#5BB6F0" stroke-width="1.6"/>
    <text x="52" y="44" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">A (x)</text>
    <text x="158" y="44" text-anchor="middle" font-size="10.5" font-weight="700" fill="#256BA8">B (y)</text>
    <text x="52" y="71" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">1</text>
    <text x="52" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">2</text>
    <text x="52" y="119" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">3</text>
    <text x="158" y="71" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">a</text>
    <text x="158" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">b</text>
    <text x="158" y="119" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">c</text>
    <line x1="65" y1="67" x2="143" y2="67" stroke="#E05A9A" stroke-width="2" marker-end="url(#arr-pink)"/>
    <line x1="65" y1="70" x2="143" y2="90" stroke="#E05A9A" stroke-width="2" marker-end="url(#arr-pink)"/>
    <line x1="65" y1="115" x2="143" y2="115" stroke="#3B9EE3" stroke-width="1.7" marker-end="url(#arr-blue)"/>
    <text x="105" y="153" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">✗ x = 1 แตก 2 กิ่ง (หลายใจ)</text>

    <!-- Panel 2: Function (NOT 1-1) -->
    <rect x="219" y="4" width="202" height="160" rx="11" fill="#F4FAFF" stroke="#BAE0FA" stroke-width="1.4"/>
    <rect x="236" y="11" width="168" height="22" rx="11" fill="#5BB6F0"/>
    <text x="320" y="25.5" text-anchor="middle" font-size="11.2" font-weight="700" fill="#FFFFFF">2. ฟังก์ชัน (แต่ไม่เป็น 1-1)</text>
    <ellipse cx="267" cy="90" rx="26" ry="42" fill="#FFF0F6" stroke="#EC74A8" stroke-width="1.6"/>
    <ellipse cx="373" cy="90" rx="26" ry="42" fill="#EEF8FF" stroke="#5BB6F0" stroke-width="1.6"/>
    <text x="267" y="44" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">A (x)</text>
    <text x="373" y="44" text-anchor="middle" font-size="10.5" font-weight="700" fill="#256BA8">B (y)</text>
    <text x="267" y="71" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">1</text>
    <text x="267" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">2</text>
    <text x="267" y="119" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">3</text>
    <text x="373" y="71" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">a</text>
    <text x="373" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">b</text>
    <text x="373" y="119" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">c</text>
    <line x1="280" y1="67" x2="358" y2="67" stroke="#3B9EE3" stroke-width="1.8" marker-end="url(#arr-blue)"/>
    <line x1="280" y1="91" x2="358" y2="71" stroke="#3B9EE3" stroke-width="1.8" marker-end="url(#arr-blue)"/>
    <line x1="280" y1="115" x2="358" y2="93" stroke="#3B9EE3" stroke-width="1.8" marker-end="url(#arr-blue)"/>
    <text x="320" y="153" text-anchor="middle" font-size="10.5" font-weight="700" fill="#256BA8">✓ x ไม่ซ้ำ (แต่ y = a ซ้ำได้)</text>

    <!-- Panel 3: 1-1 Function -->
    <rect x="434" y="4" width="202" height="160" rx="11" fill="#FAF7FF" stroke="#D8C7F7" stroke-width="1.4"/>
    <rect x="450" y="11" width="170" height="22" rx="11" fill="url(#grad-pill)"/>
    <text x="535" y="25.5" text-anchor="middle" font-size="11.2" font-weight="700" fill="#FFFFFF">3. ฟังก์ชัน 1-1 (One-to-One)</text>
    <ellipse cx="482" cy="90" rx="26" ry="42" fill="#FFF0F6" stroke="#EC74A8" stroke-width="1.6"/>
    <ellipse cx="588" cy="90" rx="26" ry="42" fill="#EEF8FF" stroke="#5BB6F0" stroke-width="1.6"/>
    <text x="482" y="44" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">A (x)</text>
    <text x="588" y="44" text-anchor="middle" font-size="10.5" font-weight="700" fill="#256BA8">B (y)</text>
    <text x="482" y="71" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">1</text>
    <text x="482" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">2</text>
    <text x="482" y="119" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">3</text>
    <text x="588" y="71" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">a</text>
    <text x="588" y="95" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">b</text>
    <text x="588" y="119" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">c</text>
    <line x1="495" y1="67" x2="573" y2="90" stroke="#8B5CF6" stroke-width="1.8" marker-end="url(#arr-lav)"/>
    <line x1="495" y1="91" x2="573" y2="69" stroke="#8B5CF6" stroke-width="1.8" marker-end="url(#arr-lav)"/>
    <line x1="495" y1="115" x2="573" y2="115" stroke="#8B5CF6" stroke-width="1.8" marker-end="url(#arr-lav)"/>
    <text x="535" y="153" text-anchor="middle" font-size="10.5" font-weight="700" fill="#6D28D9">★ ทั้ง x และ y ไม่ซ้ำ (มี f⁻¹ ได้)</text>
  </svg>
</div>
"""

# SVG 2: Composite Function (f o g) as Two Connected Machines
SVG_MACHINE_FOG = """
<div style="background:#FFFFFF; border:1.5px solid #DCE7F5; border-radius:11px; padding:7px 10px 5px 10px; margin-bottom:9px;">
  <svg viewBox="0 0 640 112" width="100%" height="106" xmlns="http://www.w3.org/2000/svg" style="display:block;">
    <defs>
      <marker id="arr-m1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
        <path d="M 0 1 L 9 5 L 0 9 z" fill="#3B9EE3"/>
      </marker>
      <marker id="arr-m2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
        <path d="M 0 1 L 9 5 L 0 9 z" fill="#E05A9A"/>
      </marker>
    </defs>

    <!-- Input x pill -->
    <rect x="10" y="28" width="66" height="36" rx="18" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.5"/>
    <text x="43" y="44" text-anchor="middle" font-size="10" fill="#64748B">ป้อนเข้า</text>
    <text x="43" y="57" text-anchor="middle" font-size="13.5" font-weight="700" fill="#1E293B">x</text>

    <!-- Arrow 1 -->
    <line x1="78" y1="46" x2="124" y2="46" stroke="#3B9EE3" stroke-width="2.2" marker-end="url(#arr-m1)"/>

    <!-- Machine g (Sky-Blue) -->
    <rect x="130" y="16" width="136" height="60" rx="12" fill="#EEF8FF" stroke="#5BB6F0" stroke-width="2"/>
    <text x="198" y="38" text-anchor="middle" font-size="13" font-weight="800" fill="#256BA8">เครื่องจักร g</text>
    <text x="198" y="56" text-anchor="middle" font-size="11" fill="#3B6E9C">(เข้าตัวหลังก่อน)</text>

    <!-- Arrow 2 with g(x) badge -->
    <line x1="268" y1="46" x2="346" y2="46" stroke="#3B9EE3" stroke-width="2.2" marker-end="url(#arr-m1)"/>
    <rect x="282" y="21" width="52" height="20" rx="10" fill="#E0F2FE" stroke="#7DD3FC" stroke-width="1"/>
    <text x="308" y="34.5" text-anchor="middle" font-size="11.5" font-weight="700" fill="#0369A1">g(x)</text>

    <!-- Machine f (Pastel Pink) -->
    <rect x="352" y="16" width="136" height="60" rx="12" fill="#FFF0F6" stroke="#EC74A8" stroke-width="2"/>
    <text x="420" y="38" text-anchor="middle" font-size="13" font-weight="800" fill="#BE3B78">เครื่องจักร f</text>
    <text x="420" y="56" text-anchor="middle" font-size="11" fill="#9D3566">(แล้วค่อยเข้าตัวหน้า)</text>

    <!-- Arrow 3 -->
    <line x1="490" y1="46" x2="534" y2="46" stroke="#E05A9A" stroke-width="2.2" marker-end="url(#arr-m2)"/>

    <!-- Output f(g(x)) pill -->
    <rect x="540" y="24" width="90" height="44" rx="14" fill="#FFF2F8" stroke="#EC74A8" stroke-width="1.8"/>
    <text x="585" y="42" text-anchor="middle" font-size="10" fill="#BE3B78">ผลลัพธ์สุดท้าย</text>
    <text x="585" y="58" text-anchor="middle" font-size="13.5" font-weight="800" fill="#254B73">f(g(x))</text>

    <!-- Bottom bracket showing f o g -->
    <path d="M 134 83 L 134 91 L 484 91 L 484 83" fill="none" stroke="#8B5CF6" stroke-width="1.6"/>
    <rect x="210" y="83" width="198" height="22" rx="11" fill="#F5F3FF" stroke="#C4B5FD" stroke-width="1.2"/>
    <text x="309" y="98" text-anchor="middle" font-size="11.2" font-weight="700" fill="#5B21B6">รวมร่าง 2 เครื่อง = (f ∘ g)(x)</text>
  </svg>
</div>
"""

# SVG 3: Parabola Opening Up (a > 0) vs Opening Down (a < 0)
SVG_PARABOLA = """
<div style="background:#FFFFFF; border:1.5px solid #DCE7F5; border-radius:11px; padding:7px 10px 5px 10px; margin-bottom:9px;">
  <svg viewBox="0 0 640 144" width="100%" height="136" xmlns="http://www.w3.org/2000/svg" style="display:block;">
    <!-- Left Card: a > 0 (Opens Up / Min) -->
    <rect x="6" y="4" width="306" height="136" rx="11" fill="#F4FAFF" stroke="#BAE0FA" stroke-width="1.4"/>
    <rect x="20" y="12" width="154" height="22" rx="11" fill="#5BB6F0"/>
    <text x="97" y="27" text-anchor="middle" font-size="11.6" font-weight="700" fill="#FFFFFF">กรณี a &gt; 0 : พาราโบลาหงาย</text>
    <line x1="96" y1="42" x2="96" y2="124" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="4 3"/>
    <path d="M 38 48 Q 96 154 154 48" fill="none" stroke="#3B9EE3" stroke-width="2.8" stroke-linecap="round"/>
    <circle cx="96" cy="101" r="4.8" fill="#EC74A8" stroke="#FFFFFF" stroke-width="1.5"/>
    <text x="96" y="120" text-anchor="middle" font-size="11" font-weight="700" fill="#BE3B78">จุดต่ำสุด (h, k)</text>
    <text x="172" y="60" font-size="11.8" font-weight="700" fill="#254B73">• มีค่าต่ำสุด = k</text>
    <text x="180" y="77" font-size="11" fill="#475569">เกิดเมื่อ x = h = -b / 2a</text>
    <text x="172" y="98" font-size="11.8" font-weight="700" fill="#256BA8">• เรนจ์ : R<tspan dy="3" font-size="8.5">f</tspan><tspan dy="-3"> = [k, ∞)</tspan></text>
    <text x="172" y="118" font-size="11" fill="#64748B">(ไม่มีค่าสูงสุด พุ่งขึ้นไม่สิ้นสุด)</text>

    <!-- Right Card: a < 0 (Opens Down / Max) -->
    <rect x="328" y="4" width="306" height="136" rx="11" fill="#FFF7FB" stroke="#F7C2DA" stroke-width="1.4"/>
    <rect x="342" y="12" width="154" height="22" rx="11" fill="#EC74A8"/>
    <text x="419" y="27" text-anchor="middle" font-size="11.6" font-weight="700" fill="#FFFFFF">กรณี a &lt; 0 : พาราโบลาคว่ำ</text>
    <line x1="418" y1="42" x2="418" y2="124" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="4 3"/>
    <path d="M 360 116 Q 418 10 476 116" fill="none" stroke="#E05A9A" stroke-width="2.8" stroke-linecap="round"/>
    <circle cx="418" cy="63" r="4.8" fill="#3B9EE3" stroke="#FFFFFF" stroke-width="1.5"/>
    <text x="418" y="51" text-anchor="middle" font-size="11" font-weight="700" fill="#256BA8">จุดสูงสุด (h, k)</text>
    <text x="494" y="60" font-size="11.8" font-weight="700" fill="#254B73">• มีค่าสูงสุด = k</text>
    <text x="502" y="77" font-size="11" fill="#475569">เกิดเมื่อ x = h = -b / 2a</text>
    <text x="494" y="98" font-size="11.8" font-weight="700" fill="#BE3B78">• เรนจ์ : R<tspan dy="3" font-size="8.5">f</tspan><tspan dy="-3"> = (-∞, k]</tspan></text>
    <text x="494" y="118" font-size="11" fill="#64748B">(ไม่มีค่าต่ำสุด ดิ่งลงไม่สิ้นสุด)</text>
  </svg>
</div>
"""


# ==============================================================================
# 3. CHAPTER 04 SPECIFICATION
# ==============================================================================
SPEC = {
    "chapter_no": "04",
    "kicker": "คณิตศาสตร์ ม.ปลาย · บทที่ 04",
    "title_main": "ความสัมพันธ์และฟังก์ชัน",
    "title_accent": "(Relations & Functions)",
    "subtitle": (
        "สรุปครบจบทั้งความสัมพันธ์ โดเมน-เรนจ์ อินเวอร์ส ฟังก์ชันประกอบ (f ∘ g) ฟังก์ชันผกผัน (f⁻¹) "
        "และพาราโบลาหาค่าสูงสุด-ต่ำสุด พร้อมแบบฝึกหัดใหม่ 20 ข้อ เฉลยละเอียดทุกขั้น"
    ),
    "parts": [
        # ======================================================================
        # PART 1: ความสัมพันธ์ โดเมน-เรนจ์ และอินเวอร์สความสัมพันธ์
        # ======================================================================
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "ความสัมพันธ์ โดเมน-เรนจ์ และอินเวอร์สความสัมพันธ์",
            "toc_desc": "ผลคูณคาร์ทีเซียน ความสัมพันธ์ vs ฟังก์ชัน 1-1, 4 กฎทองหาโดเมน-เรนจ์ และ r⁻¹",
            "theory_pages": [
                # --- Theory Page 1-1 ---
                {
                    "title": "ความสัมพันธ์ คู่อันดับ และความต่างกับฟังก์ชัน 1-1",
                    "toc_title": "ความสัมพันธ์ คู่อันดับ และฟังก์ชัน 1-1",
                    "toc_desc": "ผลคูณคาร์ทีเซียน แผนภาพลูกศรเทียบความสัมพันธ์ vs ฟังก์ชัน vs 1-1",
                    "html": f"""
                      <div class="chapter-hero">
                        <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
                        <h2 class="ch-title">ความสัมพันธ์ คู่อันดับ และฟังก์ชัน 1-1</h2>
                        <p class="ch-lead">มองความสัมพันธ์เป็น "การจับคู่" ระหว่างสมาชิกตัวหน้า {m('(x)')} กับตัวหลัง {m('(y)')} แล้วชีวิตจะง่ายขึ้นทันที</p>
                      </div>

                      <div class="two-col">
                        <div class="mini-rule">
                          <span class="mr-badge">พื้นฐาน 1</span>
                          <div class="mr-title">คู่อันดับ {m('(a, b)')} &amp; ผลคูณคาร์ทีเซียน</div>
                          <p>
                            • <b>ลำดับสำคัญมาก:</b> {m('(a, b) = (c, d)')} ก็ต่อเมื่อ {m('a = c')} และ {m('b = d')}<br>
                            • {m('A × B = {(x, y) | x ∈ A และ y ∈ B}')} (จับคู่ทุกตัว)<br>
                            • จำนวนสมาชิก {m('n(A × B) = n(A) · n(B)')}
                          </p>
                        </div>
                        <div class="mini-rule">
                          <span class="mr-badge">พื้นฐาน 2</span>
                          <div class="mr-title">ความสัมพันธ์ {m('(r)')} คืออะไร?</div>
                          <p>
                            • ความสัมพันธ์จาก {m('A')} ไป {m('B')} คือ <b>สับเซตใด ๆ ของ {m('A × B')}</b><br>
                            • จำนวนความสัมพันธ์ทั้งหมดจาก {m('A')} ไป {m('B')} = <b>{m('2<sup>n(A)·n(B)</sup>')}</b><br>
                            • <b>โดเมน {m('(D<sub>r</sub>)')}</b> = เซตของ {m('x')} ตัวหน้า · <b>เรนจ์ {m('(R<sub>r</sub>)')}</b> = เซตของ {m('y')} ตัวหลัง
                          </p>
                        </div>
                      </div>

                      <h3 class="sub-h3">แยกให้ออกใน 3 วินาที : ความสัมพันธ์ vs ฟังก์ชัน vs ฟังก์ชัน 1-1</h3>
                      <p class="prose">
                        จำง่าย ๆ : <b>ฟังก์ชัน</b> คือความสัมพันธ์ที่ <b>"{m('x')} ตัวเดิมห้ามหลายใจ"</b> (ห้ามจับคู่กับ {m('y')} เกิน 1 ค่า) ส่วน <b>ฟังก์ชัน 1-1</b> คือ <b>"รักเดียวใจเดียวทั้ง 2 ฝั่ง"</b> ({m('x')} ก็ไม่ซ้ำ {m('y')} ก็ไม่ซ้ำ)
                      </p>
                      {SVG_REL_VS_FUNC}

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่างที่ 1 · ผลคูณคาร์ทีเซียนและเช็กฟังก์ชัน</div>
                        <p class="ex-q">กำหนด {m('A = {1, 2, 3}')} และ {m('B = {4, 5}')} จงหาจำนวนความสัมพันธ์ทั้งหมดจาก {m('A')} ไป {m('B')} และตรวจว่า {m('r = {(1, 4), (2, 4), (3, 5)}')} เป็นฟังก์ชันหรือไม่ และเป็นฟังก์ชัน 1-1 หรือไม่</p>
                        <div class="ex-sol">
                          • มี {m('n(A) = 3')} และ {m('n(B) = 2')} จะได้ {m('n(A × B) = 3 × 2 = 6')} ดังนั้นจำนวนความสัมพันธ์ทั้งหมด = {m('2<sup>6</sup> = 64')} ความสัมพันธ์<br>
                          • เช็ก {m('r = {(1, 4), (2, 4), (3, 5)}')}: ตัวหน้า {m('1, 2, 3')} <b>ไม่ซ้ำกันเลย</b> → <span class="ans-highlight">เป็นฟังก์ชัน</span> แต่ตัวหลัง {m('4')} ซ้ำ (ทั้ง {m('1')} และ {m('2')} ชี้ไป {m('4')}) → <b>ไม่เป็นฟังก์ชัน 1-1</b>
                        </div>
                      </div>

                      <div class="warn-strip" style="margin-top:auto;">
                        <b>ระวังโดนหลอก</b> ข้อสอบชอบหลอกว่า {m('{(1, 5), (2, 5)}')} ไม่ใช่ฟังก์ชันเพราะเลข {m('5')} ซ้ำ <b>ผิดนะ</b> ในฟังก์ชันค่า <b>{m('y')} ซ้ำกันได้</b> ที่ห้ามซ้ำคือค่า <b>{m('x')} ตัวหน้า</b> (ถ้าเช็กจากกราฟ: ลากเส้นตรงแนวดิ่งตัดกราฟได้ไม่เกิน 1 จุด = ฟังก์ชัน, ลากเส้นแนวนอนตัดได้ไม่เกิน 1 จุดด้วย = ฟังก์ชัน 1-1)
                      </div>
                    """,
                },
                # --- Theory Page 1-2 ---
                {
                    "title": "4 กฎทองหาโดเมน-เรนจ์ และอินเวอร์สความสัมพันธ์ (r⁻¹)",
                    "toc_title": "4 กฎทองหาโดเมน-เรนจ์ และอินเวอร์สความสัมพันธ์",
                    "toc_desc": "ตัวส่วน≠0, ในรูท≥0, ยกกำลังคู่≥0, ค่าสัมบูรณ์≥0 และสมบัติสลับ x, y ของ r⁻¹",
                    "html": f"""
                      <div class="chapter-hero">
                        <div class="ch-tag">ส่วนที่ 1 · หน้า 2/2</div>
                        <h2 class="ch-title">4 กฎทองหาโดเมน-เรนจ์ และอินเวอร์ส {m('(r<sup>-1</sup>)')}</h2>
                        <p class="ch-lead">หา <b>โดเมน {m('(D<sub>r</sub>)')}</b> จัด {m('y')} ในเทอม {m('x')} แล้วคุม {m('x')} · หา <b>เรนจ์ {m('(R<sub>r</sub>)')}</b> จัด {m('x')} ในเทอม {m('y')} (หรือดูค่าที่เกิดได้ของ {m('y')})</p>
                      </div>

                      <h3 class="sub-h3">4 กฎทองคำที่ออกสอบทุกปี (จำแค่ 4 ข้อนี้ หา {m('D<sub>r</sub>, R<sub>r</sub>')} ได้เกือบหมด)</h3>
                      <div class="two-col">
                        <div class="mini-rule">
                          <span class="mr-badge">กฎทองที่ 1</span>
                          <div class="mr-title">ตัวส่วน {m('≠ 0')}</div>
                          <p>เจอเศษส่วน {frac('A', 'B')} ต้องบังคับ <b>{m('B ≠ 0')}</b> เสมอ<br>
                          เช่น {m('y = ' + frac('3', 'x - 4'))} → ต้องได้ {m('x ≠ 4')}</p>
                        </div>
                        <div class="mini-rule">
                          <span class="mr-badge">กฎทองที่ 2</span>
                          <div class="mr-title">ในรูทอันดับคู่ {m('≥ 0')}</div>
                          <p>เจอ {sqrt('A')} ต้องได้ <b>{m('A ≥ 0')}</b> และผลลัพธ์ <b>{sqrt('A') + m(' ≥ 0')}</b> เสมอ<br>
                          เช่น {m('y = ' + sqrt('x - 2'))} → {m('x ≥ 2')} และ {m('y ≥ 0')}</p>
                        </div>
                        <div class="mini-rule">
                          <span class="mr-badge">กฎทองที่ 3</span>
                          <div class="mr-title">ยกกำลังคู่ {m('≥ 0')}</div>
                          <p>พจน์ {m('(x - h)<sup>2</sup> ≥ 0')} เสมอ ช่วยหาเรนจ์ได้ไวมาก<br>
                          เช่น {m('y = (x - 1)<sup>2</sup> + 4')} → จะได้ {m('y ≥ 4')} ทันที</p>
                        </div>
                        <div class="mini-rule">
                          <span class="mr-badge">กฎทองที่ 4</span>
                          <div class="mr-title">ค่าสัมบูรณ์ {m('≥ 0')}</div>
                          <p>พจน์ {m('|x - h| ≥ 0')} เสมอ (ถ้ามีลบข้างหน้าจะ {m('≤ 0')})<br>
                          เช่น {m('y = 7 - |x + 2|')} → จะได้ {m('y ≤ 7')} ทันที</p>
                        </div>
                      </div>

                      <h3 class="sub-h3">อินเวอร์สของความสัมพันธ์ {m('(r<sup>-1</sup>)')} : สลับโลก {m('x')} กับ {m('y')}</h3>
                      <div class="formula-hero">
                        <div class="fh-eq">{m('r<sup>-1</sup> = {(y, x) | (x, y) ∈ r}')}</div>
                        <div class="fh-meta">
                          <b>วิธีหาสมการ {m('r<sup>-1</sup>')}:</b> สลับตัวอักษร <b>{m('x ↔ y')}</b> ในสมการ แล้วจัดรูป {m('y')} ใหม่<br>
                          <b>สมบัติช่วยชีวิต:</b> <b>{m('D<sub>r⁻¹</sub> = R<sub>r</sub>')}</b> และ <b>{m('R<sub>r⁻¹</sub> = D<sub>r</sub>')}</b>
                          <div class="fh-note">ทริคจำง่าย: กราฟของ r⁻¹ คือภาพสะท้อนของกราฟ r โดยมีเส้นตรง y = x เป็นกระจก</div>
                        </div>
                      </div>

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่างที่ 2 · หาโดเมน เรนจ์ และสมการอินเวอร์สในรวดเดียว</div>
                        <p class="ex-q">กำหนด {m('r = {(x, y) ∈ ℝ × ℝ | y = ' + frac('2x + 1', 'x - 3') + '}')} จงหา {m('D<sub>r</sub>')}, {m('R<sub>r</sub>')} และสมการของ {m('r<sup>-1</sup>')}</p>
                        <div class="ex-sol">
                          • <b>หา {m('D<sub>r</sub>')}:</b> กฎตัวส่วน ≠ 0 จะได้ {m('x - 3 ≠ 0 ⇒ x ≠ 3')} ดังนั้น {m('D<sub>r</sub> = ℝ - {3}')}<br>
                          • <b>หา {m('R<sub>r</sub>')}:</b> จัด {m('x')} ในเทอม {m('y')} → {m('xy - 3y = 2x + 1 ⇒ x(y - 2) = 3y + 1 ⇒ x = ' + frac('3y + 1', 'y - 2'))} ได้ {m('y ≠ 2')} ดังนั้น {m('R<sub>r</sub> = ℝ - {2}')}<br>
                          • <b>หา {m('r<sup>-1</sup>')}:</b> สลับ {m('x ↔ y')} จากบรรทัดบนได้เลย → <span class="ans-highlight">{m('y = ' + frac('3x + 1', 'x - 2'))}</span> (และ {m('D<sub>r⁻¹</sub> = R<sub>r</sub> = ℝ - {2}')})
                        </div>
                      </div>

                      <div class="warn-strip" style="margin-top:auto;">
                        <b>ระวังโดนหลอก</b> เมื่อเจอ {m('y = ' + sqrt('x - 5'))} ห้ามยกกำลังสองแล้วลืมเงื่อนไขเดิมเด็ดขาด เพราะ {m('y<sup>2</sup> = x - 5')} ดูเหมือน {m('y')} เป็นลบได้ แต่จริง ๆ เดิม {m('y = ' + sqrt('…') + ' ≥ 0')} ดังนั้น {m('R<sub>r</sub> = [0, ∞)')} เท่านั้น
                      </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 1,
                    "tag": "พื้นฐาน · คู่อันดับ",
                    "body": f"กำหนดให้คู่อันดับ {m('(2x - 3, y + 4) = (x + 5, 3y - 6)')} จงหาค่าของ {m('x + 2y')}",
                    "short_ans": m("18"),
                    "sol_html": (
                        "จากสมบัติการเท่ากันของคู่อันดับ จับตัวหน้าเท่ากับตัวหน้า และตัวหลังเท่ากับตัวหลัง:<br>"
                        "• ตัวหน้า: 2x - 3 = x + 5 ⇒ x = 8 &nbsp;|&nbsp; ตัวหลัง: y + 4 = 3y - 6 ⇒ 2y = 10 ⇒ y = 5<br>"
                        "ดังนั้น <b>x + 2y = 8 + 2(5) = 18</b>"
                    ),
                },
                {
                    "num": 2,
                    "tag": "พื้นฐาน · ผลคูณคาร์ทีเซียน",
                    "body": f"กำหนด {m('A = {1, 2, 3}')} และ {m('B = {2, 4, 6, 8}')} ให้ {m('r = {(x, y) ∈ A × B | y = 2x + 2}')} จงหาจำนวนสมาชิกของ {m('r')} และจำนวนความสัมพันธ์ทั้งหมดจาก {m('A')} ไป {m('B')}",
                    "short_ans": "3 และ 4,096",
                    "sol_html": (
                        "แทนค่า x ∈ A ในสมการ y = 2x + 2 แล้วตรวจว่า y ∈ B:<br>"
                        "• x = 1 ⇒ y = 4, &nbsp; x = 2 ⇒ y = 6, &nbsp; x = 3 ⇒ y = 8 → ได้ r = {(1, 4), (2, 6), (3, 8)} ดังนั้น <b>n(r) = 3</b><br>"
                        "• จำนวนความสัมพันธ์ทั้งหมดจาก A ไป B = 2<sup>n(A)·n(B)</sup> = 2<sup>3×4</sup> = 2<sup>12</sup> = <b>4,096</b>"
                    ),
                },
                {
                    "num": 3,
                    "tag": "พื้นฐาน · โดเมน-เรนจ์แบบเงื่อนไข",
                    "body": f"กำหนด {m('r = {(x, y) ∈ ℤ × ℤ | x<sup>2</sup> + y<sup>2</sup> = 25, x > 0 และ y ≥ 0}')} จงหาผลบวกของสมาชิกทั้งหมดใน {m('D<sub>r</sub>')} รวมกับผลบวกของสมาชิกทั้งหมดใน {m('R<sub>r</sub>')}",
                    "short_ans": m("19"),
                    "sol_html": (
                        "หาคู่อันดับจำนวนเต็ม (x, y) ที่ x > 0, y ≥ 0 และ x<sup>2</sup> + y<sup>2</sup> = 25:<br>"
                        "• ได้ r = {(3, 4), (4, 3), (5, 0)} → <b>D<sub>r</sub> = {3, 4, 5}</b> (ผลบวก 12) และ <b>R<sub>r</sub> = {0, 3, 4}</b> (ผลบวก 7)<br>"
                        "รวมผลบวกทั้งสองเซตได้ 12 + 7 = <b>19</b>"
                    ),
                },
                {
                    "num": 4,
                    "tag": "ปานกลาง · กฎตัวส่วน ≠ 0",
                    "body": f"กำหนดความสัมพันธ์ {m('r = {(x, y) ∈ ℝ × ℝ | y = ' + frac('3x - 5', '2x + 6') + '}')} จงหาโดเมน {m('(D<sub>r</sub>)')} และเรนจ์ {m('(R<sub>r</sub>)')}",
                    "short_ans": m("D<sub>r</sub> = ℝ - {-3}, R<sub>r</sub> = ℝ - {" + frac("3", "2") + "}"),
                    "sol_html": (
                        "<b>หา D<sub>r</sub>:</b> กฎตัวส่วน ≠ 0 → 2x + 6 ≠ 0 ⇒ x ≠ -3 ดังนั้น <b>D<sub>r</sub> = ℝ - {-3}</b><br>"
                        "<b>หา R<sub>r</sub>:</b> จัด x ในเทอม y → 2xy + 6y = 3x - 5 ⇒ x(2y - 3) = -6y - 5 ⇒ x = "
                        + frac("-6y - 5", "2y - 3") + "<br>"
                        "บังคับตัวส่วน ≠ 0 → 2y - 3 ≠ 0 ⇒ y ≠ " + frac("3", "2") + " ดังนั้น <b>R<sub>r</sub> = ℝ - {" + frac("3", "2") + "}</b>"
                    ),
                },
                {
                    "num": 5,
                    "tag": "ปานกลาง · กฎในรูท ≥ 0 และส่วน ≠ 0",
                    "body": f"กำหนดความสัมพันธ์ {m('r = {(x, y) ∈ ℝ × ℝ | y = ' + frac(sqrt('x + 4'), 'x - 2') + '}')} จงหาโดเมน {m('(D<sub>r</sub>)')}",
                    "short_ans": m("[-4, ∞) - {2}"),
                    "sol_html": (
                        "ข้อนี้ต้องเช็กพร้อมกัน 2 กฎทองแล้วนำเงื่อนไขมาอินเตอร์เซกชันกัน:<br>"
                        "• กฎในรูท ≥ 0: x + 4 ≥ 0 ⇒ x ≥ -4 (ช่วง [-4, ∞)) &nbsp;|&nbsp; กฎตัวส่วน ≠ 0: x - 2 ≠ 0 ⇒ x ≠ 2<br>"
                        "รวมทั้งสองเงื่อนไขจะได้ <b>D<sub>r</sub> = [-4, ∞) - {2}</b> (หรือ [-4, 2) ∪ (2, ∞))"
                    ),
                },
                {
                    "num": 6,
                    "tag": "ปานกลาง · ยกกำลังคู่ & ค่าสัมบูรณ์",
                    "body": f"กำหนด {m('r<sub>1</sub> = {(x, y) | y = (x - 3)<sup>2</sup> + 5}')} และ {m('r<sub>2</sub> = {(x, y) | y = 12 - |2x + 1|}')} จงหาช่วงของ {m('R<sub>r₁</sub> ∩ R<sub>r₂</sub>')}",
                    "short_ans": m("[5, 12]"),
                    "sol_html": (
                        "• <b>หา R<sub>r₁</sub>:</b> จาก (x - 3)<sup>2</sup> ≥ 0 บวก 5 ทั้งสองข้างได้ y ≥ 5 → R<sub>r₁</sub> = [5, ∞)<br>"
                        "• <b>หา R<sub>r₂</sub>:</b> จาก |2x + 1| ≥ 0 จะได้ -|2x + 1| ≤ 0 บวก 12 ได้ y ≤ 12 → R<sub>r₂</sub> = (-∞, 12]<br>"
                        "นำมาอินเตอร์เซกชันกัน: [5, ∞) ∩ (-∞, 12] = <b>[5, 12]</b>"
                    ),
                },
                {
                    "num": 7,
                    "tag": "ปานกลาง · ครึ่งวงกลมในรูท",
                    "body": f"กำหนดความสัมพันธ์ {m('r = {(x, y) ∈ ℝ × ℝ | y = ' + sqrt('16 - x<sup>2</sup>') + '}')} จงหาโดเมน {m('(D<sub>r</sub>)')} และเรนจ์ {m('(R<sub>r</sub>)')}",
                    "short_ans": m("D<sub>r</sub> = [-4, 4], R<sub>r</sub> = [0, 4]"),
                    "sol_html": (
                        "• <b>หา D<sub>r</sub>:</b> ในรูท ≥ 0 → 16 - x<sup>2</sup> ≥ 0 ⇒ x<sup>2</sup> ≤ 16 ⇒ -4 ≤ x ≤ 4 ดังนั้น <b>D<sub>r</sub> = [-4, 4]</b><br>"
                        "• <b>หา R<sub>r</sub>:</b> เมื่อ 0 ≤ x<sup>2</sup> ≤ 16 จะได้ 0 ≤ 16 - x<sup>2</sup> ≤ 16 ถอดรูทได้ 0 ≤ y ≤ 4<br>"
                        "ดังนั้น <b>R<sub>r</sub> = [0, 4]</b> (ระวัง y ติดลบไม่ได้เพราะหน้าเครื่องหมายรูทเป็นบวก)"
                    ),
                },
                {
                    "num": 8,
                    "tag": "ปานกลาง · หาอินเวอร์ส r⁻¹",
                    "body": f"กำหนด {m('r = {(x, y) ∈ ℝ × ℝ | y = ' + frac('4x - 1', 'x + 2') + '}')} จงหาสมการของ {m('r<sup>-1</sup>')} ในรูป {m('y')} เทอม {m('x')} พร้อมระบุ {m('D<sub>r⁻¹</sub>')}",
                    "short_ans": m("y = " + frac("2x + 1", "4 - x") + ", D = ℝ - {4}"),
                    "sol_html": (
                        "<b>ขั้นที่ 1 สลับ x ↔ y:</b> ได้ x = " + frac("4y - 1", "y + 2") + " ⇒ xy + 2x = 4y - 1<br>"
                        "<b>ขั้นที่ 2 จัด y ใหม่:</b> 2x + 1 = 4y - xy ⇒ y(4 - x) = 2x + 1 ⇒ <b>y = " + frac("2x + 1", "4 - x") + "</b><br>"
                        "<b>หา D<sub>r⁻¹</sub>:</b> ตัวส่วน 4 - x ≠ 0 ⇒ x ≠ 4 ดังนั้น <b>D<sub>r⁻¹</sub> = ℝ - {4}</b>"
                    ),
                },
                {
                    "num": 9,
                    "tag": "ท้าทาย · สมบัติ D_{r⁻¹} = R_r",
                    "body": f"กำหนดความสัมพันธ์ {m('r = {(x, y) ∈ ℝ × ℝ | y = 5 + ' + sqrt('2x - 4') + '}')} จงหา {m('D<sub>r⁻¹</sub>')} และ {m('R<sub>r⁻¹</sub>')}",
                    "short_ans": m("D<sub>r⁻¹</sub> = [5, ∞), R<sub>r⁻¹</sub> = [2, ∞)"),
                    "sol_html": (
                        "<b>ทริคประหยัดเวลา:</b> ไม่ต้องจัดรูป r<sup>-1</sup>! หา D<sub>r</sub> กับ R<sub>r</sub> แล้วสลับกันได้เลย:<br>"
                        "• D<sub>r</sub>: 2x - 4 ≥ 0 ⇒ x ≥ 2 ได้ [2, ∞) &nbsp;|&nbsp; R<sub>r</sub>: " + sqrt("2x - 4") + " ≥ 0 ⇒ y ≥ 5 ได้ [5, ∞)<br>"
                        "สลับตามสมบัติอินเวอร์ส: <b>D<sub>r⁻¹</sub> = R<sub>r</sub> = [5, ∞)</b> และ <b>R<sub>r⁻¹</sub> = D<sub>r</sub> = [2, ∞)</b>"
                    ),
                },
                {
                    "num": 10,
                    "tag": "แนว A-Level · เศษส่วนกำลังสอง",
                    "body": f"กำหนดความสัมพันธ์ {m('r = {(x, y) ∈ ℝ × ℝ | y = ' + frac('12', 'x<sup>2</sup> - 4x + 7') + '}')} จงหาค่าสูงสุดของ {m('y')} และเขียนเรนจ์ {m('(R<sub>r</sub>)')} ในรูปช่วง",
                    "short_ans": m("สูงสุด 4, R<sub>r</sub> = (0, 4]"),
                    "sol_html": (
                        "จัดตัวส่วนเป็นกำลังสองสมบูรณ์: x<sup>2</sup> - 4x + 7 = (x - 2)<sup>2</sup> + 3 ≥ 3 เสมอ (ไม่มีวันเป็นศูนย์)<br>"
                        "• ตัวส่วนน้อยสุดคือ 3 (ที่ x = 2) ทำให้ y มากสุดคือ y<sub>max</sub> = " + frac("12", "3") + " = <b>4</b><br>"
                        "• เมื่อ |x| ใหญ่มาก ๆ ค่า y จะเข้าใกล้ 0 แต่เป็นบวกเสมอไม่ถึง 0 → ดังนั้น <b>R<sub>r</sub> = (0, 4]</b>"
                    ),
                },
            ],
        },
        # ======================================================================
        # PART 2: ฟังก์ชัน, f ∘ g, f⁻¹ และฟังก์ชันกำลังสอง
        # ======================================================================
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "ฟังก์ชัน, f ∘ g, f⁻¹ และฟังก์ชันกำลังสอง",
            "toc_desc": "เครื่องจักร f ∘ g, กฎสลับ x, y หา f⁻¹, และจุดยอดพาราโบลาหาค่าสูงสุด-ต่ำสุด",
            "theory_pages": [
                # --- Theory Page 2-1 ---
                {
                    "title": "ฟังก์ชันประกอบ (f ∘ g) แบบเครื่องจักรต่อกัน และฟังก์ชันผกผัน (f⁻¹)",
                    "toc_title": "ฟังก์ชันประกอบ (f ∘ g) และฟังก์ชันผกผัน (f⁻¹)",
                    "toc_desc": "แนวคิดเครื่องจักรต่อกัน กฎสลับ x, y หา f⁻¹ และคีย์ลัดสอบ A-Level",
                    "html": f"""
                      <div class="chapter-hero">
                        <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
                        <h2 class="ch-title">ฟังก์ชันประกอบ (f ∘ g) และฟังก์ชันผกผัน {m('(f<sup>-1</sup>)')}</h2>
                        <p class="ch-lead">มองฟังก์ชันเป็น <b>"เครื่องจักรแปลงค่า"</b> ฟังก์ชันประกอบคือต่อเครื่อง 2 ตัว ส่วนฟังก์ชันผกผันคือเดินเครื่องถอยหลัง</p>
                      </div>

                      <h3 class="sub-h3">ฟังก์ชันประกอบ (f ∘ g)(x) = f(g(x)) : แนวคิด "เครื่องจักรต่อกัน"</h3>
                      <p class="prose">
                        เวลาเจอเครื่องหมายวงกลมเล็ก <b>f {COMP} g</b> ให้อ่านจาก <b>ขวาไปซ้าย (ทำตัวหลังก่อน)</b> คือส่ง {m('x')} เข้าเครื่อง <b>{m('g')}</b> ก่อน แล้วค่อยนำผลลัพธ์ {m('g(x)')} ส่งต่อไปเข้าเครื่อง <b>{m('f')}</b> โดยโดเมนคือ {m('D<sub>f∘g</sub> = {x ∈ D<sub>g</sub> | g(x) ∈ D<sub>f</sub>}')}
                      </p>
                      {SVG_MACHINE_FOG}

                      <h3 class="sub-h3">ฟังก์ชันผกผัน {m('(f<sup>-1</sup>)')} : กฎสลับ {m('x, y')} และคีย์ลัดไม่ต้องหาสูตร</h3>
                      <div class="two-col">
                        <div class="mini-rule">
                          <span class="mr-badge">วิธีหาสูตร f⁻¹(x)</span>
                          <div class="mr-title">กฎ 3 ขั้น (ใช้ได้เมื่อ f เป็น 1-1)</div>
                          <p>
                            1. เปลี่ยน {m('f(x)')} เป็นตัวแปร {m('y')}<br>
                            2. <b>สลับที่ {m('x ↔ y')}</b> ในสมการ<br>
                            3. จัดรูปให้เหลือ {m('y')} ตัวเดียว → นั่นคือ {m('f<sup>-1</sup>(x)')}!
                          </p>
                        </div>
                        <div class="mini-rule">
                          <span class="mr-badge">คีย์ลัดสอบไว</span>
                          <div class="mr-title">สมบัติทองของ {m('f<sup>-1</sup>')} ที่ต้องจำ</div>
                          <p>
                            • <b>{m('f<sup>-1</sup>(a) = b ⇔ f(b) = a')}</b> (แก้สมการเลย ไม่ต้องหาสูตร)<br>
                            • {m('f(f<sup>-1</sup>(x)) = x')} และ {m('f<sup>-1</sup>(f(x)) = x')}<br>
                            • <b>(f {COMP} g)<sup>-1</sup> = g<sup>-1</sup> {COMP} f<sup>-1</sup></b> (สลับลำดับเหมือนถอดรองเท้าก่อนถอดถุงเท้า)
                          </p>
                        </div>
                      </div>

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่างที่ 3 · ใช้เครื่องจักร f ∘ g และคีย์ลัด f⁻¹</div>
                        <p class="ex-q">กำหนด {m('f(x) = 3x - 2')} และ {m('g(x) = x<sup>2</sup> + 1')} จงหาค่าของ (f {COMP} g)(2), (g {COMP} f)(2) และ {m('f<sup>-1</sup>(10)')}</p>
                        <div class="ex-sol">
                          • (f {COMP} g)(2) = {m('f(g(2))')} → เข้า {m('g')} ก่อน: {m('g(2) = 2<sup>2</sup> + 1 = 5')} → เข้า {m('f')}: {m('f(5) = 3(5) - 2 = ')} <span class="ans-highlight">13</span><br>
                          • (g {COMP} f)(2) = {m('g(f(2))')} → เข้า {m('f')} ก่อน: {m('f(2) = 3(2) - 2 = 4')} → เข้า {m('g')}: {m('g(4) = 4<sup>2</sup> + 1 = ')} <span class="ans-highlight">17</span> (เห็นชัดว่า f {COMP} g ≠ g {COMP} f)<br>
                          • หา {m('f<sup>-1</sup>(10)')}: ใช้คีย์ลัด สมมติ {m('f<sup>-1</sup>(10) = k ⇔ f(k) = 10 ⇒ 3k - 2 = 10 ⇒ k = ')} <span class="ans-highlight">4</span>
                        </div>
                      </div>

                      <div class="warn-strip" style="margin-top:auto;">
                        <b>ระวังโดนหลอก</b> {m('f<sup>-1</sup>(x)')} คือ <b>ฟังก์ชันผกผัน</b> <b>ไม่ใช่</b> {frac('1', 'f(x)')}! และอย่าเผลอทำ (f {COMP} g)(x) จากซ้ายไปขวา ท่องไว้เสมอ <b>"ตัวติด x ทำก่อน"</b>
                      </div>
                    """,
                },
                # --- Theory Page 2-2 ---
                {
                    "title": "ฟังก์ชันกำลังสองและพาราโบลา (หาจุดยอด, ค่าสูงสุด-ต่ำสุด)",
                    "toc_title": "ฟังก์ชันกำลังสองและจุดยอดพาราโบลา",
                    "toc_desc": "รูปมาตรฐานจุดยอด (h, k), พาราโบลาหงาย-คว่ำ และการแก้โจทย์ค่าสูงสุด-ต่ำสุด",
                    "html": f"""
                      <div class="chapter-hero">
                        <div class="ch-tag">ส่วนที่ 2 · หน้า 2/2</div>
                        <h2 class="ch-title">ฟังก์ชันกำลังสองและจุดยอดพาราโบลา</h2>
                        <p class="ch-lead">โจทย์ถามหารายได้สูงสุด พื้นที่มากสุด หรือต้นทุนต่ำสุดเมื่อไหร่ ให้คิดถึง <b>"จุดยอดพาราโบลา {m('(h, k)')}"</b> เป็นอันดับแรก</p>
                      </div>

                      <div class="formula-hero">
                        <div class="fh-eq">{m('f(x) = ax<sup>2</sup> + bx + c')}</div>
                        <div class="fh-meta">
                          จัดเป็นรูปจุดยอดได้เป็น <b>{m('f(x) = a(x - h)<sup>2</sup> + k')}</b> โดยที่ {m('a ≠ 0')}<br>
                          พิกัดจุดยอด {m('(h, k)')}: <b>{m('h = -' + frac('b', '2a'))}</b> และ <b>{m('k = f(h) = ' + frac('4ac - b<sup>2</sup>', '4a'))}</b>
                          <div class="fh-note">ทริคจำง่าย: ไม่ต้องท่องสูตร k ให้สับสน แค่หา h = -b/2a แล้วเอาไปแทนค่าใน f(x) ก็ได้ k ทันที</div>
                        </div>
                      </div>

                      {SVG_PARABOLA}

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่างที่ 4 · ประยุกต์จุดยอดพาราโบลาหารายได้สูงสุด</div>
                        <p class="ex-q">ร้านชานม WannBreeze ขายแก้วละ {m('50')} บาท จะขายได้วันละ {m('80')} แก้ว ถ้าเพิ่มราคาขึ้นทีละ {m('5')} บาท ยอดขายจะลดลงวันละ {m('4')} แก้ว ควรตั้งราคาแก้วละกี่บาทจึงจะมีรายได้สูงสุด และได้กี่บาท?</p>
                        <div class="ex-sol">
                          • ให้ขึ้นราคาทั้งหมด {m('x')} ครั้ง → ราคาขาย = {m('50 + 5x')} บาท, จำนวนขาย = {m('80 - 4x')} แก้ว<br>
                          • รายได้ {m('R(x) = (50 + 5x)(80 - 4x) = -20x<sup>2</sup> + 200x + 4,000')} (พาราโบลาคว่ำเพราะ {m('a = -20 < 0')})<br>
                          • จุดยอดเกิดที่ {m('h = -' + frac('200', '2(-20)') + ' = 5')} ครั้ง → ตั้งราคาแก้วละ {m('50 + 5(5) = ')} <span class="ans-highlight">75 บาท</span><br>
                          • รายได้สูงสุด = {m('R(5) = (75)(80 - 20) = 75 × 60 = ')} <span class="ans-highlight">4,500 บาท</span>
                        </div>
                      </div>

                      <div class="tip-card" style="margin-top:auto;">
                        <div class="tip-title">ระวังโดนหลอก โจทย์พาราโบลาบนช่วงจำกัด {m('x ∈ [p, q]')}</div>
                        <p>
                          ถ้าโจทย์กำหนดช่วงของ {m('x')} มาให้ เช่น {m('x ∈ [0, 4]')} <b>ห้ามตอบ {m('k')} ทันทีโดยไม่เช็ก</b><br>
                          • ขั้นที่ 1 เช็กว่าจุดยอด {m('h')} อยู่ในช่วง {m('[p, q]')} หรือไม่ (ถ้าอยู่ → นำ {m('f(h)')} มาเทียบด้วย)<br>
                          • ขั้นที่ 2 แทนค่าขอบทั้งสอง {m('f(p)')} และ {m('f(q)')} แล้วหยิบตัวที่มากสุดเป็นค่าสูงสุด และตัวที่น้อยสุดเป็นค่าต่ำสุด
                        </p>
                      </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 11,
                    "tag": "พื้นฐาน · ฟังก์ชันแยกเงื่อนไข",
                    "body": (
                        f"กำหนดฟังก์ชันแบบแยกเงื่อนไข {m('f(x) = 2x + 3')} เมื่อ {m('x < 1')} และ {m('f(x) = x<sup>2</sup> - 4x + 5')} เมื่อ {m('x ≥ 1')} "
                        f"จงหาค่าของ {m('f(-2) + f(1) + f(4)')}"
                    ),
                    "short_ans": m("6"),
                    "sol_html": (
                        "เลือกสูตรให้ตรงเงื่อนไขของค่า x แต่ละตัว:<br>"
                        "• f(-2) = 2(-2) + 3 = -1 &nbsp;|&nbsp; f(1) = 1<sup>2</sup> - 4(1) + 5 = 2 &nbsp;|&nbsp; f(4) = 4<sup>2</sup> - 4(4) + 5 = 5<br>"
                        "รวมกันได้ (-1) + 2 + 5 = <b>6</b>"
                    ),
                },
                {
                    "num": 12,
                    "tag": "พื้นฐาน · พีชคณิตของฟังก์ชัน",
                    "body": f"กำหนด {m('f(x) = 3x - 2')} และ {m('g(x) = x<sup>2</sup> - x + 2')} จงหาค่าของ {m('(f + g)(3) - (f · g)(1)')}",
                    "short_ans": m("13"),
                    "sol_html": (
                        "หาค่าทีละจุดแล้วนำมาดำเนินการตามนิยาม:<br>"
                        "• ที่ x = 3: f(3) = 7, g(3) = 8 → (f + g)(3) = 15 &nbsp;|&nbsp; ที่ x = 1: f(1) = 1, g(1) = 2 → (f · g)(1) = 2<br>"
                        "ดังนั้น (f + g)(3) - (f · g)(1) = 15 - 2 = <b>13</b>"
                    ),
                },
                {
                    "num": 13,
                    "tag": "พื้นฐาน · เครื่องจักร f ∘ g",
                    "body": f"กำหนด {m('f(x) = 2x + 5')} และ {m('g(x) = x<sup>2</sup> - 3')} จงหาค่าของ (f {COMP} g)(3) - (g {COMP} f)(-1)",
                    "short_ans": m("11"),
                    "sol_html": (
                        "เข้าเครื่องจักรตัวหลังก่อนเสมอ:<br>"
                        "• (f ∘ g)(3) = f(g(3)) = f(9 - 3) = f(6) = 2(6) + 5 = 17<br>"
                        "• (g ∘ f)(-1) = g(f(-1)) = g(3) = 3<sup>2</sup> - 3 = 6 → ลบกันได้ 17 - 6 = <b>11</b>"
                    ),
                },
                {
                    "num": 14,
                    "tag": "ปานกลาง · แทนค่าในวงเล็บ f(ax+b)",
                    "body": f"กำหนดฟังก์ชัน {m('f')} ซึ่งสอดคล้องกับ {m('f(2x - 1) = 4x<sup>2</sup> - 2x + 5')} สำหรับทุกจำนวนจริง {m('x')} จงหาค่าของ {m('f(5) + f(-3)')}",
                    "short_ans": m("46"),
                    "sol_html": (
                        "<b>ทริคไว:</b> ไม่ต้องจัดรูป f(x) แค่จับสิ่งที่อยู่ในวงเล็บเท่ากับเลขที่ต้องการ:<br>"
                        "• หา f(5): ตั้ง 2x - 1 = 5 ⇒ x = 3 → f(5) = 4(9) - 2(3) + 5 = 35<br>"
                        "• หา f(-3): ตั้ง 2x - 1 = -3 ⇒ x = -1 → f(-3) = 4(1) - 2(-1) + 5 = 11 → รวมได้ 35 + 11 = <b>46</b>"
                    ),
                },
                {
                    "num": 15,
                    "tag": "ปานกลาง · หาสูตร f⁻¹(x)",
                    "body": f"กำหนด {m('f(x) = ' + frac('5x - 3', '2x + 1'))} เมื่อ {m('x ≠ -' + frac('1', '2'))} จงหา {m('f<sup>-1</sup>(x)')} และค่าของ {m('f<sup>-1</sup>(2)')}",
                    "short_ans": m("f<sup>-1</sup>(x) = " + frac("x + 3", "5 - 2x") + ", ค่า 5"),
                    "sol_html": (
                        "<b>สลับ x ↔ y:</b> ได้ x = " + frac("5y - 3", "2y + 1") + " ⇒ 2xy + x = 5y - 3 ⇒ y(5 - 2x) = x + 3<br>"
                        "จะได้ <b>f<sup>-1</sup>(x) = " + frac("x + 3", "5 - 2x") + "</b><br>"
                        "แทน x = 2 จะได้ f<sup>-1</sup>(2) = " + frac("2 + 3", "5 - 4") + " = <b>5</b> (ตรวจกลับ: f(5) = 22/11 = 2 !)"
                    ),
                },
                {
                    "num": 16,
                    "tag": "ปานกลาง · สมบัติ (f ∘ g)⁻¹",
                    "body": f"กำหนด {m('f(x) = 3x - 4')} และ {m('g(x) = ' + frac('x + 5', '2'))} จงหาค่าของ (f {COMP} g)<sup>-1</sup>(8)",
                    "short_ans": m("3"),
                    "sol_html": (
                        "<b>วิธีคีย์ลัด:</b> สมมติ (f ∘ g)<sup>-1</sup>(8) = k เทียบเท่ากับ f(g(k)) = 8<br>"
                        "• แก้ชั้นนอก: 3·g(k) - 4 = 8 ⇒ 3·g(k) = 12 ⇒ g(k) = 4<br>"
                        "• แก้ชั้นใน: " + frac("k + 5", "2") + " = 4 ⇒ k + 5 = 8 ⇒ <b>k = 3</b>"
                    ),
                },
                {
                    "num": 17,
                    "tag": "ปานกลาง · โดเมนของ f ∘ g",
                    "body": f"กำหนด {m('f(x) = ' + frac('1', 'x - 3'))} และ {m('g(x) = ' + sqrt('x + 1'))} จงหาโดเมนของฟังก์ชันประกอบ {m('D<sub>f∘g</sub>')}",
                    "short_ans": m("[-1, ∞) - {8}"),
                    "sol_html": (
                        "ใช้ D<sub>f∘g</sub> = {x ∈ D<sub>g</sub> | g(x) ∈ D<sub>f</sub>}:<br>"
                        "• ขั้นที่ 1 หา D<sub>g</sub>: x + 1 ≥ 0 ⇒ x ≥ -1 &nbsp;|&nbsp; ขั้นที่ 2 บังคับ g(x) ≠ 3 ⇒ " + sqrt("x + 1") + " ≠ 3 ⇒ x ≠ 8<br>"
                        "นำทั้งสองเงื่อนไขมาอินเตอร์เซกชันกันได้ <b>D<sub>f∘g</sub> = [-1, ∞) - {8}</b>"
                    ),
                },
                {
                    "num": 18,
                    "tag": "ปานกลาง · จุดยอดพาราโบลา",
                    "body": f"กำหนดฟังก์ชันกำลังสอง {m('f(x) = 2x<sup>2</sup> - 12x + 23')} จงหาพิกัดจุดยอด {m('(h, k)')}, ค่าต่ำสุดของ {m('f')} และเรนจ์ {m('(R<sub>f</sub>)')}",
                    "short_ans": m("ยอด (3, 5), ต่ำสุด 5, [5, ∞)"),
                    "sol_html": (
                        "ได้ a = 2 > 0 (พาราโบลาหงาย มีค่าต่ำสุด), b = -12, c = 23:<br>"
                        "• h = -" + frac("-12", "2(2)") + " = 3 → แทนค่าหา k = f(3) = 2(9) - 12(3) + 23 = 5<br>"
                        "ดังนั้น <b>จุดยอดคือ (3, 5)</b>, <b>ค่าต่ำสุดคือ 5</b> และ <b>R<sub>f</sub> = [5, ∞)</b>"
                    ),
                },
                {
                    "num": 19,
                    "tag": "ท้าทาย · ประยุกต์พาราโบลาหารายได้สูงสุด",
                    "body": (
                        f"ร้านเบเกอรี่ WannBreeze ขายครัวซองต์ชิ้นละ {m('60')} บาท จะขายได้วันละ {m('100')} ชิ้น "
                        f"หากทุก ๆ การลดราคาลงชิ้นละ {m('2')} บาท จะขายได้เพิ่มขึ้นวันละ {m('10')} ชิ้น "
                        f"ร้านควรตั้งราคาขายชิ้นละกี่บาทจึงจะมีรายได้รวมต่อวันสูงสุด และรายได้สูงสุดเป็นกี่บาท"
                    ),
                    "short_ans": "40 บาท, 8,000 บาท",
                    "sol_html": (
                        "สมมติลดราคา x ครั้ง → ราคา 60 - 2x บาท, ขายได้ 100 + 10x ชิ้น:<br>"
                        "• รายได้ R(x) = (60 - 2x)(100 + 10x) = -20x<sup>2</sup> + 400x + 6,000 (พาราโบลาคว่ำ)<br>"
                        "• จุดยอด h = -" + frac("400", "2(-20)") + " = 10 ครั้ง → ราคา <b>40 บาท</b> (200 ชิ้น) รายได้สูงสุด 40×200 = <b>8,000 บาท</b>"
                    ),
                },
                {
                    "num": 20,
                    "tag": "แนว A-Level · พาราโบลาช่วงจำกัด + f ∘ g",
                    "body": (
                        f"กำหนด {m('f(x) = -x<sup>2</sup> + 6x - 5')} เมื่อ {m('x ∈ [0, 4]')} และ {m('g(x) = 2x + 3')} "
                        f"จงหาผลบวกของค่าสูงสุดและค่าต่ำสุดของฟังก์ชัน (g {COMP} f)(x) บนช่วง {m('x ∈ [0, 4]')}"
                    ),
                    "short_ans": m("4"),
                    "sol_html": (
                        "<b>ขั้นที่ 1 หาช่วงของ f(x) บน [0, 4]:</b> จุดยอด h = -" + frac("6", "2(-1)") + " = 3 ∈ [0, 4]<br>"
                        "• เทียบจุดยอดกับขอบ: f(3) = 4, f(0) = -5, f(4) = 3 → ได้ f(x) ∈ [-5, 4]<br>"
                        "<b>ขั้นที่ 2 เข้า g(u) = 2u + 3 (ฟังก์ชันเพิ่ม):</b> สูงสุด g(4) = 11, ต่ำสุด g(-5) = -7 → รวมได้ 11 + (-7) = <b>4</b>"
                    ),
                },
            ],
        },
    ],
}


if __name__ == "__main__":
    verify_all_problems()
    out_pdf = "/Users/pongsakron/Documents/WannBreeze/handouts/WannBreeze_บทที่04_ความสัมพันธ์และฟังก์ชัน.pdf"
    info = build_handout_pdf(SPEC, out_pdf)
    print("BUILD COMPLETE:", info)
