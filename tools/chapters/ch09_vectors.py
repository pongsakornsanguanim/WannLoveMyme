#!/usr/bin/env python3
"""
WannBreeze Math Handout บทที่ 09 : เวกเตอร์ในสามมิติ (Vectors in 3D)
-------------------------------------------------------------------
- ส่วนที่ 1 : เวกเตอร์พื้นฐาน ระบบพิกัด 3 มิติ ขนาด และเวกเตอร์หนึ่งหน่วย
             (2 หน้าเนื้อหา + SVG การบวกเวกเตอร์ + แบบฝึกหัด 10 ข้อ)
- ส่วนที่ 2 : ผลคูณเชิงสเกลาร์ (Dot Product) และผลคูณเชิงเวกเตอร์ (Cross Product)
             (2 หน้าเนื้อหา + SVG มุม/พื้นที่/ตั้งฉาก + แบบฝึกหัด 10 ข้อ)
- ตรวจคำตอบครบทั้ง 20 ข้อด้วย Python assert (dot, cross, norm, volume exact check)
  ก่อนสร้าง PDF
"""
import math
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, "/Users/pongsakron/Documents/WannBreeze/tools")
import wannbreeze_handout_engine as _wb_engine
from wannbreeze_handout_engine import build_handout_pdf, frac, m, sqrt, vec_sym

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/WannBreeze_บทที่09_เวกเตอร์ในสามมิติ.pdf"


# ==============================================================================
# 0. EXACT VECTOR MATH HELPERS (Fraction-based)
# ==============================================================================
def v_add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def v_sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def v_scale(k, a):
    return tuple(k * x for x in a)


def v_dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def v_cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def v_norm2(a):
    return v_dot(a, a)


def v_int_norm(a):
    n2 = v_norm2(a)
    assert isinstance(n2, int) or (isinstance(n2, Fraction) and n2.denominator == 1)
    n2_int = int(n2)
    r = math.isqrt(n2_int)
    assert r * r == n2_int, f"Norm squared {n2_int} is not a perfect square"
    return r


def v_triple(a, b, c):
    return v_dot(a, v_cross(b, c))


# Shorthand HTML helpers for crisp vector typography
vi = vec_sym("i")
vj = vec_sym("j")
vk = vec_sym("k")
vu = vec_sym("u")
vv = vec_sym("v")
vw = vec_sym("w")
va = vec_sym("a")
vb = vec_sym("b")
vc = vec_sym("c")
vAB = vec_sym("AB")
vAC = vec_sym("AC")
vBD = vec_sym("BD")
vBP = vec_sym("BP")
vBA = vec_sym("BA")
vBC = vec_sym("BC")
vAM = vec_sym("AM")
vAP = vec_sym("AP")
vDC = vec_sym("DC")
v0 = vec_sym("0")
sq6 = sqrt("6")


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL 20 PROBLEMS + WORKED EXAMPLES)
# ==============================================================================
def verify_all_answers():
    # ------------------ WORKED EXAMPLES CHECK ------------------
    # Ex 1: A(1, -3, 2), B(3, 3, -1) -> AB = (2, 6, -3), |AB| = 7
    ex1_ab = v_sub((3, 3, -1), (1, -3, 2))
    assert ex1_ab == (2, 6, -3) and v_int_norm(ex1_ab) == 7

    # Ex 2: u = (2, -1, 2) -> |u| = 3, unit same = (2/3, -1/3, 2/3), size 6 opposite = (-4, 2, -4)
    ex2_u = (2, -1, 2)
    assert v_int_norm(ex2_u) == 3
    assert v_scale(-2, ex2_u) == (-4, 2, -4) and v_int_norm((-4, 2, -4)) == 6

    # Ex 3: u = (2, -3, 1), v = (4, k, 2) parallel -> k = -6
    assert v_scale(2, (2, -3, 1)) == (4, -6, 2)

    # Ex 4: u = (1, -2, 2), v = (2, 2, 1) -> dot = 0 (perp), |u|=3, |v|=3, |u+v| = sqrt(18) = 3sqrt(2)
    ex4_u, ex4_v = (1, -2, 2), (2, 2, 1)
    assert v_dot(ex4_u, ex4_v) == 0
    assert v_norm2(v_add(ex4_u, ex4_v)) == 18

    # Ex 5: u = (1, 2, 0), v = (2, 0, 2), w = (0, 1, 3) -> u x v = (4, -2, -4), |u x v| = 6, vol = |u.(vxw)| = 14
    ex5_u, ex5_v, ex5_w = (1, 2, 0), (2, 0, 2), (0, 1, 3)
    ex5_cr = v_cross(ex5_u, ex5_v)
    assert ex5_cr == (4, -2, -4) and v_int_norm(ex5_cr) == 6
    assert abs(v_triple(ex5_u, ex5_v, ex5_w)) == 14

    # ------------------ PART 1: BASIC 3D VECTORS (10 Qs) ------------------
    # Q1: A(2, -1, 5), B(5, 3, -7) -> AB = (3, 4, -12), |AB| = 13
    ab1 = v_sub((5, 3, -7), (2, -1, 5))
    assert ab1 == (3, 4, -12)
    assert v_int_norm(ab1) == 13

    # Q2: u = (3, -2, 1), v = (-4, 7, 4), w = 2u + v = (2, 3, 6) -> |w| = 7
    w2 = v_add(v_scale(2, (3, -2, 1)), (-4, 7, 4))
    assert w2 == (2, 3, 6)
    assert v_int_norm(w2) == 7

    # Q3: a = (6, -2, 3), |a| = 7, opposite direction with length 14 -> (-12, 4, -6)
    a3 = (6, -2, 3)
    assert v_int_norm(a3) == 7
    ans3 = v_scale(-Fraction(14, 7), a3)
    assert ans3 == (-12, 4, -6)
    assert v_int_norm(ans3) == 14
    assert v_dot(a3, ans3) == -7 * 14  # exactly opposite direction

    # Q4: u = (m-1, 6, -9) || v = (2, -4, n+1) -> k = -3/2 -> m = -2, n = 5, m + n = 3
    k4 = Fraction(6, -4)
    assert k4 == Fraction(-3, 2)
    m4 = 1 + k4 * 2
    n4 = Fraction(-9, k4) - 1
    assert (m4, n4) == (-2, 5)
    assert v_cross((m4 - 1, 6, -9), (2, -4, n4 + 1)) == (0, 0, 0)
    assert m4 + n4 == 3

    # Q5: Parallelogram ABCD: A(1,-2,3), B(4,2,-1), C(9,9,1) -> D(6,5,5), |BD| = 7
    A5, B5, C5 = (1, -2, 3), (4, 2, -1), (9, 9, 1)
    D5 = v_sub(v_add(A5, C5), B5)
    assert D5 == (6, 5, 5)
    assert v_sub(B5, A5) == v_sub(C5, D5)  # AB = DC
    assert v_cross(v_sub(B5, A5), v_sub(C5, B5)) != (0, 0, 0)  # non-degenerate
    bd5 = v_sub(D5, B5)
    assert bd5 == (2, 3, 6) and v_int_norm(bd5) == 7

    # Q6: Triangle ABC, AB = u, AC = v, M midpoint of BC, AP:PM = 2:1 -> BP = -2/3 u + 1/3 v
    # Verify on non-degenerate 3D basis vectors u=(3,0,0), v=(0,3,6)
    u6, v6 = (3, 0, 0), (0, 3, 6)
    M6 = v_scale(Fraction(1, 2), v_add(u6, v6))
    P6 = v_scale(Fraction(2, 3), M6)
    BP6 = v_sub(P6, u6)
    assert BP6 == v_add(v_scale(Fraction(-2, 3), u6), v_scale(Fraction(1, 3), v6))

    # Q7: P(-2, 8, 2), Q(8, -2, 7), PR:RQ = 2:3 -> R(2, 4, 4), |OR| = 6
    P7, Q7 = (-2, 8, 2), (8, -2, 7)
    R7 = tuple(Fraction(3 * p + 2 * q, 5) for p, q in zip(P7, Q7))
    assert R7 == (2, 4, 4)
    assert v_int_norm(R7) == 6

    # Q8: |v| = 15, acute angles, cos_alpha = 2/3, cos_beta = 1/3 -> cos_gamma = 2/3 -> v = (10, 5, 10)
    ca8, cb8 = Fraction(2, 3), Fraction(1, 3)
    cg8_sq = 1 - ca8 ** 2 - cb8 ** 2
    assert cg8_sq == Fraction(4, 9)
    cg8 = Fraction(2, 3)  # acute -> positive
    v8 = v_scale(15, (ca8, cb8, cg8))
    assert v8 == (10, 5, 10) and v_int_norm(v8) == 15

    # Q9: Collinear A(1,-2,4), B(3,2,-2), C(a,b,-11) -> a = 6, b = 8, a + b = 14
    A9, B9 = (1, -2, 4), (3, 2, -2)
    ab9 = v_sub(B9, A9)
    k9 = Fraction(-11 - A9[2], ab9[2])
    assert k9 == Fraction(5, 2)
    a9 = A9[0] + k9 * ab9[0]
    b9 = A9[1] + k9 * ab9[1]
    assert (a9, b9) == (6, 8)
    assert v_cross(ab9, v_sub((a9, b9, -11), A9)) == (0, 0, 0)
    assert a9 + b9 == 14

    # Q10: a=(1,1,0), b=(0,1,1), c=(1,0,1), w=(5,3,6) = p*a + q*b + r*c -> p=1,q=2,r=4 -> p^2+q^2+r^2=21
    a10, b10, c10, w10 = (1, 1, 0), (0, 1, 1), (1, 0, 1), (5, 3, 6)
    p10, q10, r10 = 1, 2, 4
    comb10 = v_add(v_add(v_scale(p10, a10), v_scale(q10, b10)), v_scale(r10, c10))
    assert comb10 == w10
    assert p10 ** 2 + q10 ** 2 + r10 ** 2 == 21

    # ------------------ PART 2: DOT & CROSS PRODUCT (10 Qs) ------------------
    # Q1: u=(1,1,2), v=(-1,2,1) -> u.v = 3, |u|=sqrt(6), |v|=sqrt(6), cos(theta)=1/2 -> 60 deg
    u11, v11 = (1, 1, 2), (-1, 2, 1)
    dot11 = v_dot(u11, v11)
    assert dot11 == 3 and v_norm2(u11) == 6 and v_norm2(v11) == 6
    cos11 = Fraction(dot11, 6)
    assert cos11 == Fraction(1, 2)

    # Q2: u=(k, 2, -3) perp v=(3, -(k-1), 2) -> k = 4
    k12 = 4
    assert v_dot((k12, 2, -3), (3, -(k12 - 1), 2)) == 0

    # Q3: |u|=3, |v|=5, theta=60 -> u.v = 15/2, |u+v|=7, |u-v|=sqrt(19)
    dot13 = Fraction(3 * 5, 2)
    plus13_sq = 3 ** 2 + 2 * dot13 + 5 ** 2
    minus13_sq = 3 ** 2 - 2 * dot13 + 5 ** 2
    assert plus13_sq == 49 and math.isqrt(int(plus13_sq)) == 7
    assert minus13_sq == 19

    # Q4: |u+v|=11, |u-v|=7, |u|=7 -> u.v = 18, |v| = 6
    dot14 = Fraction(11 ** 2 - 7 ** 2, 4)
    v14_sq = Fraction(11 ** 2 + 7 ** 2, 2) - 7 ** 2
    assert dot14 == 18 and v14_sq == 36 and math.isqrt(int(v14_sq)) == 6
    assert abs(dot14) < 7 * 6  # strict Cauchy-Schwarz

    # Q5: proj of u=(4,-4,3) onto v=(1,-2,2) -> 2v = (2,-4,4), length = 6
    u15, v15 = (4, -4, 3), (1, -2, 2)
    coeff15 = Fraction(v_dot(u15, v15), v_norm2(v15))
    assert coeff15 == 2
    proj15 = v_scale(coeff15, v15)
    assert proj15 == (2, -4, 4) and v_int_norm(proj15) == 6

    # Q6: u=(1,2,2), v=(2,1,-2) -> u x v = (-6, 6, -3), |u x v| = 9, unit perp = ±(2/3, -2/3, 1/3)
    u16, v16 = (1, 2, 2), (2, 1, -2)
    cr16 = v_cross(u16, v16)
    assert cr16 == (-6, 6, -3)
    assert v_dot(cr16, u16) == 0 and v_dot(cr16, v16) == 0
    assert v_int_norm(cr16) == 9
    unit16 = v_scale(Fraction(1, 9), cr16)
    assert unit16 == (Fraction(-2, 3), Fraction(2, 3), Fraction(-1, 3))
    assert v_norm2(unit16) == 1

    # Q7: Triangle A(1,-1,2), B(3,1,3), C(5,-3,-2) -> Area = 9
    A17, B17, C17 = (1, -1, 2), (3, 1, 3), (5, -3, -2)
    cr17 = v_cross(v_sub(B17, A17), v_sub(C17, A17))
    assert cr17 == (-6, 12, -12) and v_int_norm(cr17) == 18
    area17 = Fraction(v_int_norm(cr17), 2)
    assert area17 == 9

    # Q8: Volume of parallelepiped u=(2,1,-1), v=(1,-3,2), w=(3,2,1) -> 20
    u18, v18, w18 = (2, 1, -1), (1, -3, 2), (3, 2, 1)
    st18 = v_triple(u18, v18, w18)
    assert st18 == -20 and abs(st18) == 20

    # Q9: |u|=5, |v|=4, |u x v|=12, obtuse -> u.v = -16, |u+v| = 3
    dot19_sq = (5 * 4) ** 2 - 12 ** 2
    assert dot19_sq == 256 and math.isqrt(dot19_sq) == 16
    dot19 = -16  # obtuse angle -> cos(theta) < 0
    sum19_sq = 5 ** 2 + 2 * dot19 + 4 ** 2
    assert sum19_sq == 9 and math.isqrt(sum19_sq) == 3

    # Q10: w perp u=(2,0,-1) and v=(0,3,1), w.(1,-1,1) = 22 -> w = (6,-4,12), |w| = 14
    u20, v20 = (2, 0, -1), (0, 3, 1)
    n20 = v_cross(u20, v20)
    assert n20 == (3, -2, 6) and v_int_norm(n20) == 7
    t20 = Fraction(22, v_dot(n20, (1, -1, 1)))
    assert t20 == 2
    w20 = v_scale(t20, n20)
    assert w20 == (6, -4, 12)
    assert v_dot(w20, u20) == 0 and v_dot(w20, v20) == 0
    assert v_dot(w20, (1, -1, 1)) == 22
    assert v_int_norm(w20) == 14


# ==============================================================================
# 2. CLEAN INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE, ZERO TEXT OVERLAP)
# ==============================================================================
SVG_VEC_ADDITION = """
<svg viewBox="0 0 640 192" width="100%" height="184" xmlns="http://www.w3.org/2000/svg"
     style="display:block; margin: 2px auto 8px auto;">
  <defs>
    <marker id="arrPink" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#E05A9A"/>
    </marker>
    <marker id="arrBlue" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#3B9EE3"/>
    </marker>
    <marker id="arrPurp" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#8B5CF6"/>
    </marker>
  </defs>

  <!-- ============ LEFT PANEL: HEAD-TO-TAIL ============ -->
  <rect x="4" y="4" width="308" height="184" rx="11" fill="#FFF9FC" stroke="#F6D2E4" stroke-width="1.3"/>
  <rect x="40" y="11" width="236" height="22" rx="11" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="158" y="26" text-anchor="middle" font-size="11.2" font-weight="700" fill="#BE3B78">วิธีที่ 1 : หัวต่อหาง (เดินต่อกันไปเลย)</text>

  <!-- Vectors: Start(42,150) -> Mid(176,144) -> End(264,62) -->
  <line x1="42" y1="150" x2="172" y2="144" stroke="#E05A9A" stroke-width="3" stroke-linecap="round" marker-end="url(#arrPink)"/>
  <line x1="176" y1="144" x2="261" y2="65" stroke="#3B9EE3" stroke-width="3" stroke-linecap="round" marker-end="url(#arrBlue)"/>
  <line x1="42" y1="150" x2="259" y2="64" stroke="#8B5CF6" stroke-width="3.2" stroke-linecap="round" marker-end="url(#arrPurp)"/>

  <!-- Dots -->
  <circle cx="42" cy="150" r="4" fill="#254B73" stroke="#FFF" stroke-width="1.3"/>
  <circle cx="176" cy="144" r="3.6" fill="#E05A9A" stroke="#FFF" stroke-width="1.2"/>
  <circle cx="264" cy="62" r="4" fill="#8B5CF6" stroke="#FFF" stroke-width="1.3"/>

  <!-- Labels (Zero overlap) -->
  <text x="110" y="164" text-anchor="middle" font-size="12.5" font-weight="700" fill="#BE3B78">ū</text>
  <text x="236" y="116" text-anchor="start" font-size="12.5" font-weight="700" fill="#256BA8">v̄</text>
  <rect x="92" y="75" width="52" height="20" rx="10" fill="#F5F3FF" stroke="#DDD6FE"/>
  <text x="118" y="89" text-anchor="middle" font-size="11.5" font-weight="700" fill="#6D28D9">ū + v̄</text>
  <text x="42" y="170" text-anchor="middle" font-size="9.8" font-weight="600" fill="#475569">จุดเริ่ม</text>
  <text x="196" y="159" text-anchor="start" font-size="9.5" fill="#C94584">หัว ū ต่อหาง v̄</text>
  <text x="266" y="54" text-anchor="middle" font-size="9.8" font-weight="600" fill="#6D28D9">จุดจบ</text>

  <!-- ============ RIGHT PANEL: PARALLELOGRAM ============ -->
  <rect x="328" y="4" width="308" height="184" rx="11" fill="#FAFBFD" stroke="#D9E8F7" stroke-width="1.3"/>
  <rect x="360" y="11" width="244" height="22" rx="11" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="482" y="26" text-anchor="middle" font-size="11.2" font-weight="700" fill="#256BA8">วิธีที่ 2 : สี่เหลี่ยมด้านขนาน (หางชนหาง)</text>

  <!-- Shaded parallelogram: O(366,152), U(510,152), V(434,70), S(578,70) -->
  <polygon points="366,152 510,152 578,70 434,70" fill="rgba(167,139,250,0.09)" stroke="none"/>
  <!-- Dashed parallel helpers -->
  <line x1="510" y1="152" x2="578" y2="70" stroke="#93C5FD" stroke-width="1.6" stroke-dasharray="4 3"/>
  <line x1="434" y1="70" x2="578" y2="70" stroke="#F9A8D4" stroke-width="1.6" stroke-dasharray="4 3"/>

  <!-- Vectors -->
  <line x1="366" y1="152" x2="505" y2="152" stroke="#E05A9A" stroke-width="3" stroke-linecap="round" marker-end="url(#arrPink)"/>
  <line x1="366" y1="152" x2="431" y2="74" stroke="#3B9EE3" stroke-width="3" stroke-linecap="round" marker-end="url(#arrBlue)"/>
  <line x1="366" y1="152" x2="573" y2="72" stroke="#8B5CF6" stroke-width="3.2" stroke-linecap="round" marker-end="url(#arrPurp)"/>

  <!-- Origin dot -->
  <circle cx="366" cy="152" r="4" fill="#254B73" stroke="#FFF" stroke-width="1.3"/>
  <circle cx="578" cy="70" r="3.8" fill="#8B5CF6" stroke="#FFF" stroke-width="1.2"/>

  <!-- Labels (Zero overlap) -->
  <text x="444" y="168" text-anchor="middle" font-size="12.5" font-weight="700" fill="#BE3B78">ū</text>
  <text x="386" y="103" text-anchor="end" font-size="12.5" font-weight="700" fill="#256BA8">v̄</text>
  <rect x="466" y="88" width="52" height="20" rx="10" fill="#FFFFFF" stroke="#DDD6FE"/>
  <text x="492" y="102" text-anchor="middle" font-size="11.5" font-weight="700" fill="#6D28D9">ū + v̄</text>
  <text x="366" y="170" text-anchor="middle" font-size="9.5" font-weight="600" fill="#475569">หางชนหาง</text>
  <text x="580" y="59" text-anchor="middle" font-size="9.5" font-weight="600" fill="#6D28D9">เส้นทแยงมุม</text>
</svg>
"""


SVG_DOT_CROSS_AREA = """
<svg viewBox="0 0 640 198" width="100%" height="190" xmlns="http://www.w3.org/2000/svg"
     style="display:block; margin: 2px auto 8px auto;">
  <defs>
    <marker id="arrPink2" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#E05A9A"/>
    </marker>
    <marker id="arrBlue2" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#3B9EE3"/>
    </marker>
    <marker id="arrPurp2" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#8B5CF6"/>
    </marker>
  </defs>

  <!-- ============ LEFT PANEL: ANGLE & PROJECTION (DOT) ============ -->
  <rect x="4" y="4" width="308" height="190" rx="11" fill="#FAFBFD" stroke="#D9E8F7" stroke-width="1.3"/>
  <rect x="36" y="11" width="244" height="22" rx="11" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="158" y="26" text-anchor="middle" font-size="11.2" font-weight="700" fill="#256BA8">มุม θ ระหว่างเวกเตอร์ &amp; ภาพฉาย (Dot)</text>

  <!-- Projection highlight bar on v -->
  <line x1="56" y1="142" x2="180" y2="142" stroke="#F9A8D4" stroke-width="7" stroke-linecap="round" opacity="0.55"/>

  <!-- Vectors u and v from O(56,142) -->
  <line x1="56" y1="142" x2="278" y2="142" stroke="#3B9EE3" stroke-width="2.8" stroke-linecap="round" marker-end="url(#arrBlue2)"/>
  <line x1="56" y1="142" x2="177" y2="57" stroke="#E05A9A" stroke-width="2.8" stroke-linecap="round" marker-end="url(#arrPink2)"/>

  <!-- Perpendicular drop from (180,55) to (180,142) -->
  <line x1="180" y1="55" x2="180" y2="142" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="4 3"/>
  <polyline points="170,142 170,132 180,132" fill="none" stroke="#64748B" stroke-width="1.3"/>

  <!-- Angle arc theta -->
  <path d="M 96 142 A 40 40 0 0 0 88.8 119.1" fill="none" stroke="#8B5CF6" stroke-width="2"/>
  <text x="103" y="132" font-size="12" font-weight="700" fill="#6D28D9">θ</text>

  <!-- Tail dot -->
  <circle cx="56" cy="142" r="3.8" fill="#254B73" stroke="#FFF" stroke-width="1.2"/>

  <!-- Labels -->
  <text x="105" y="88" text-anchor="end" font-size="12.5" font-weight="700" fill="#BE3B78">ū</text>
  <text x="274" y="130" text-anchor="middle" font-size="12.5" font-weight="700" fill="#256BA8">v̄</text>
  <text x="118" y="159" text-anchor="middle" font-size="10.5" font-weight="700" fill="#C94584">เงา = |ū| cos θ</text>

  <!-- Bottom formula pill -->
  <rect x="46" y="168" width="224" height="19" rx="9" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="158" y="181" text-anchor="middle" font-size="10.3" font-weight="700" fill="#BE3B78">ū · v̄ = |ū||v̄| cos θ   (ตั้งฉาก ⇔ ū · v̄ = 0)</text>

  <!-- ============ RIGHT PANEL: PARALLELOGRAM AREA & CROSS ============ -->
  <rect x="328" y="4" width="308" height="190" rx="11" fill="#FFF9FC" stroke="#F6D2E4" stroke-width="1.3"/>
  <rect x="352" y="11" width="260" height="22" rx="11" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="482" y="26" text-anchor="middle" font-size="11.2" font-weight="700" fill="#BE3B78">พื้นที่สี่เหลี่ยมด้านขนาน &amp; ทิศ ū × v̄ (Cross)</text>

  <!-- Parallelogram in 3D perspective: O(398,150), U(528,150), V(462,108), S(592,108) -->
  <polygon points="398,150 528,150 592,108 462,108" fill="rgba(244,114,182,0.13)" stroke="none"/>
  <line x1="528" y1="150" x2="592" y2="108" stroke="#93C5FD" stroke-width="1.5" stroke-dasharray="4 3"/>
  <line x1="462" y1="108" x2="592" y2="108" stroke="#F9A8D4" stroke-width="1.5" stroke-dasharray="4 3"/>

  <!-- Right-angle markers for u x v perp u and perp v -->
  <polyline points="398,139 409,139 409,150" fill="none" stroke="#8B5CF6" stroke-width="1.3"/>
  <polyline points="398,139 408,132.5 408,143.5" fill="none" stroke="#8B5CF6" stroke-width="1.3"/>

  <!-- Vectors u, v, and vertical u x v -->
  <line x1="398" y1="150" x2="523" y2="150" stroke="#E05A9A" stroke-width="2.8" stroke-linecap="round" marker-end="url(#arrPink2)"/>
  <line x1="398" y1="150" x2="458" y2="111" stroke="#3B9EE3" stroke-width="2.8" stroke-linecap="round" marker-end="url(#arrBlue2)"/>
  <line x1="398" y1="150" x2="398" y2="49" stroke="#8B5CF6" stroke-width="3" stroke-linecap="round" marker-end="url(#arrPurp2)"/>

  <!-- Origin dot -->
  <circle cx="398" cy="150" r="3.8" fill="#254B73" stroke="#FFF" stroke-width="1.2"/>

  <!-- Labels (Zero overlap) -->
  <text x="478" y="164" text-anchor="middle" font-size="12" font-weight="700" fill="#BE3B78">ū</text>
  <text x="444" y="102" text-anchor="middle" font-size="12" font-weight="700" fill="#256BA8">v̄</text>
  <rect x="458" y="121" width="96" height="20" rx="10" fill="#FFFFFF" stroke="#F7C2DA"/>
  <text x="506" y="135" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">พื้นที่ = |ū × v̄|</text>

  <rect x="410" y="45" width="114" height="33" rx="8" fill="#F5F3FF" stroke="#DDD6FE"/>
  <text x="467" y="59" text-anchor="middle" font-size="11.5" font-weight="700" fill="#6D28D9">ū × v̄</text>
  <text x="467" y="72" text-anchor="middle" font-size="9.3" fill="#5B21B6">ตั้งฉากทั้ง ū และ v̄</text>

  <!-- Bottom formula pill -->
  <rect x="348" y="168" width="268" height="19" rx="9" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="482" y="181" text-anchor="middle" font-size="10.2" font-weight="700" fill="#256BA8">พื้นที่ △ = ½|ū × v̄|   |   ปริมาตรทรงสี่เหลี่ยม = |ū · (v̄ × w̄)|</text>
</svg>
"""


# ==============================================================================
# 3. THEORY PAGES (HUMAN-FRIENDLY THAI, CLEAN A4 FIT)
# ==============================================================================
P1_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · ปูพื้นฐาน 3 มิติ</div>
  <h2 class="ch-title">เวกเตอร์พื้นฐาน ระบบพิกัด 3 มิติ และเวกเตอร์บอกตำแหน่ง</h2>
  <p class="ch-lead">คิดง่าย ๆ เวกเตอร์คือ “ลูกศรบอกการเดินทาง” ที่ต้องรู้ทั้ง <b>ไปไกลแค่ไหน (ขนาด)</b> และ <b>ไปทางไหน (ทิศทาง)</b></p>
</div>

<p class="prose">
  ถ้าบอกเพื่อนว่า “เดินไป 5 เมตร” เพื่อนจะงงว่าให้เดินไปทางไหน นั่นคือ <b>ปริมาณสเกลาร์</b> (มีแต่ขนาด)
  แต่ถ้าบอกว่า “เดินไปทางทิศเหนือ 5 เมตร” เพื่อนเดินถูกทันที นั่นแหละคือ <b>เวกเตอร์ (Vector)</b>!
  ในทางคณิตศาสตร์ เวกเตอร์สองตัวจะ <b>เท่ากัน</b> ก็ต่อเมื่อ <u>ยาวเท่ากันและชี้ไปทางเดียวกัน</u> (ย้ายที่วางตรงไหนก็ได้ ไม่จำเป็นต้องอยู่จุดเดิม)
</p>

<h3 class="sub-h3">1. การบวกและลบเวกเตอร์ (มองเป็นแผนที่เดินเรือ)</h3>
{SVG_VEC_ADDITION}

<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">พิกัด 3 มิติ</span>
    <div class="mr-title">แตกเวกเตอร์เป็น 3 แกน ({m(vi)}, {m(vj)}, {m(vk)})</div>
    <p>
      โลกจริงมี 3 ทิศ: <b>แกน X</b> ({m(vi)} = หน้า-หลัง), <b>แกน Y</b> ({m(vj)} = ซ้าย-ขวา) และ <b>แกน Z</b> ({m(vk)} = ขึ้น-ลง)<br>
      เวกเตอร์ {m(f"{vu} = a{vi} + b{vj} + c{vk}")} หรือเขียนย่อเป็น {m("(a, b, c)")}
      แปลว่า เดินตามแกน X ไป {m("a")}, แกน Y ไป {m("b")}, แกน Z ไป {m("c")}
    </p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">สูตรหากินอันดับ 1</span>
    <div class="mr-title">เวกเตอร์จากจุด A ไป B : “ปลาย ลบ ต้น”</div>
    <p>
      ถ้าจุด {m("A(x<sub>1</sub>, y<sub>1</sub>, z<sub>1</sub>)")} และ {m("B(x<sub>2</sub>, y<sub>2</sub>, z<sub>2</sub>)")} จะได้<br>
      {m(f"{vec_sym('AB')} = B − A = (x<sub>2</sub>−x<sub>1</sub>){vi} + (y<sub>2</sub>−y<sub>1</sub>){vj} + (z<sub>2</sub>−z<sub>1</sub>){vk}")}<br>
      และการลบเวกเตอร์ {m(f"{vu} − {vv} = {vu} + (−{vv})")} คือ <b>กลับหัวลูกศร {m(vv)}</b> แล้วบวกตามปกติ
    </p>
  </div>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 1 · หาเวกเตอร์จากจุด 2 จุดและขนาด</div>
  <p class="ex-q">กำหนดจุด {m("A(1, −3, 2)")} และ {m("B(3, 3, −1)")} จงหาเวกเตอร์ {m(vec_sym("AB"))} และความยาวจาก {m("A")} ไป {m("B")}</p>
  <div class="ex-sol">
    • <b>ขั้นที่ 1 (ปลาย ลบ ต้น):</b> {m(f"{vec_sym('AB')} = (3 − 1){vi} + (3 − (−3)){vj} + (−1 − 2){vk} = 2{vi} + 6{vj} − 3{vk}")}<br>
    • <b>ขั้นที่ 2 (หาความยาวด้วยพีทาโกรัส 3 มิติ):</b> {m(f"|{vec_sym('AB')}| = {sqrt('2<sup>2</sup> + 6<sup>2</sup> + (−3)<sup>2</sup>')} = {sqrt('4 + 36 + 9')} = {sqrt('49')} = 7")} หน่วย
    <div><span class="ans-highlight">ตอบ: {m(f"{vec_sym('AB')} = 2{vi} + 6{vj} − 3{vk}")} และยาว {m("7")} หน่วย</span></div>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก</b> การหา {m(vec_sym("AB"))} ต้องเอา <b>พิกัดจุดปลาย (B) ตั้ง ลบด้วย พิกัดจุดต้น (A)</b> เสมอ
  ถ้าเผลอเอา {m("A − B")} จะได้เวกเตอร์ {m(vec_sym("BA"))} ซึ่ง <b>ทิศตรงข้าม</b> (เครื่องหมายผิดหมดทุกตัว)
</div>
"""


P1_THEORY_2 = f"""
<h3 class="sub-h3" style="margin-top:0;">2. สูตรสำคัญของขนาด เวกเตอร์หนึ่งหน่วย การขนาน และจุดแบ่ง</h3>
<div class="formula-box">
  <div class="fb-row">• <b>ขนาด (ความยาว) ของเวกเตอร์:</b> ถ้า {m(f"{vu} = a{vi} + b{vj} + c{vk}")} แล้ว {m(f"|{vu}| = {sqrt('a<sup>2</sup> + b<sup>2</sup> + c<sup>2</sup>')}")} &nbsp;(พีทาโกรัส 3 มิติ)</div>
  <div class="fb-row">• <b>เวกเตอร์หนึ่งหน่วย (Unit Vector):</b> เวกเตอร์ที่ยาว 1 หน่วยพอดี ทิศเดียวกับ {m(vu)} คือ {m(frac(vu, f"|{vu}|"))} &nbsp;|&nbsp; ทิศตรงข้ามคือ {m(f"−{frac(vu, f'|{vu}|')}")}</div>
  <div class="fb-row">• <b>อยากได้เวกเตอร์ยาว {m('k')} หน่วยทิศเดียวกับ {m(vu)}:</b> เอา “เวกเตอร์หนึ่งหน่วย” มาคูณ {m("k")} ได้เลย → {m(f"k · {frac(vu, f'|{vu}|')}")}</div>
  <div class="fb-row">• <b>การขนานกัน ({m(f"{vu} // {vv}")}):</b> ก็ต่อเมื่อมีจำนวนจริง {m("k ≠ 0")} ที่ทำให้ {m(f"{vu} = k{vv}")} (อัตราส่วนแต่ละแกนเท่ากันหมด ถ้า {m("k > 0")} ทิศเดียวกัน, {m("k < 0")} ทิศตรงข้าม)</div>
  <div class="fb-row">• <b>โคไซน์แสดงทิศทาง:</b> ทำมุม {m("α, β, γ")} กับแกน {m("+X, +Y, +Z")} ได้ {m(f"cos α = {frac('a', f'|{vu}|')}, cos β = {frac('b', f'|{vu}|')}, cos γ = {frac('c', f'|{vu}|')}")} โดย <b>{m("cos<sup>2</sup>α + cos<sup>2</sup>β + cos<sup>2</sup>γ = 1")}</b></div>
  <div class="fb-row">• <b>จุดแบ่งส่วนของเส้นตรง {m('PQ')} อัตราส่วน {m('PR : RQ = m : n')}:</b> “คูณไขว้แล้วหารด้วยผลบวก” → {m(f"R = {frac('nP + mQ', 'm + n')}")}</div>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 2 · เวกเตอร์หนึ่งหน่วย และปรับขนาดตามสั่ง</div>
  <p class="ex-q">กำหนด {m(f"{vu} = 2{vi} − {vj} + 2{vk}")} จงหา (1) เวกเตอร์หนึ่งหน่วยที่มีทิศเดียวกับ {m(vu)} และ (2) เวกเตอร์ขนาด {m("6")} หน่วยที่มีทิศตรงข้ามกับ {m(vu)}</p>
  <div class="ex-sol">
    • หาขนาดก่อนเลย: {m(f"|{vu}| = {sqrt('2<sup>2</sup> + (−1)<sup>2</sup> + 2<sup>2</sup>')} = {sqrt('9')} = 3")}<br>
    • <b>(1) เวกเตอร์หนึ่งหน่วยทิศเดียวกัน:</b> ย่อความยาวลง 3 เท่า → {m(f"{frac(vu, '3')} = {frac('2', '3')}{vi} − {frac('1', '3')}{vj} + {frac('2', '3')}{vk}")}<br>
    • <b>(2) ยาว 6 หน่วย ทิศตรงข้าม:</b> เอาเวกเตอร์หนึ่งหน่วยมาติดลบแล้วคูณ 6 → {m(f"−6 · {frac(vu, '3')} = −2{vu} = −4{vi} + 2{vj} − 4{vk}")}
    <div><span class="ans-highlight">ตอบ: (1) {m(f"{frac('2', '3')}{vi} − {frac('1', '3')}{vj} + {frac('2', '3')}{vk}")} &nbsp;|&nbsp; (2) {m(f"−4{vi} + 2{vj} − 4{vk}")}</span></div>
  </div>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 3 · เช็กการขนานกันแบบเทียบอัตราส่วน</div>
  <p class="ex-q">กำหนด {m(f"{vu} = 2{vi} − 3{vj} + {vk}")} และ {m(f"{vv} = 4{vi} + k{vj} + 2{vk}")} ถ้า {m(f"{vu} // {vv}")} จงหาค่า {m("k")}</p>
  <div class="ex-sol">
    • ถ้าขนานกัน อัตราส่วนตัวเลขหน้า {m(f"{vi}, {vj}, {vk}")} ต้องเท่ากันทุกแกน: {m(f"{frac('4', '2')} = {frac('k', '−3')} = {frac('2', '1')}")}<br>
    • เห็นชัด ๆ ว่า {m(vv)} ยาวเป็น 2 เท่าของ {m(vu)} → {m(f"{frac('k', '−3')} = 2 ⇒ k = −6")}
    <div><span class="ans-highlight">ตอบ: {m("k = −6")}</span></div>
  </div>
</div>

<div class="tip-card" style="margin-bottom:9px;">
  <div class="tip-title">ทริคจำง่าย สไตล์ WannBreeze</div>
  <p>
    • <b>เช็ก 3 จุด A, B, C อยู่บนเส้นตรงเดียวกันไหม?</b> แค่สร้างเวกเตอร์ {m(vec_sym("AB"))} กับ {m(vec_sym("AC"))} แล้วเช็กว่า <b>ขนานกัน</b> ({m(f"{vec_sym('AC')} = k{vec_sym('AB')}")}) หรือไม่ ถ้าขนานก็อยู่เส้นตรงเดียวกันชัวร์<br>
    • <b>ชุดเลขพีทาโกรัส 3 มิติที่ออกสอบบ่อยมาก:</b> {m("(1, 2, 2) → ยาว 3")}, &nbsp;{m("(2, 3, 6) → ยาว 7")}, &nbsp;{m("(3, 4, 12) → ยาว 13")}, &nbsp;{m("(2, 4, 4) → ยาว 6")} — จำไว้คิดเลขเร็วปรี๊ด
  </p>
</div>

<div class="warn-strip" style="margin-bottom:0;">
  <b>ระวังโดนหลอก</b> โจทย์ชอบถามว่า “เวกเตอร์หนึ่งหน่วยที่ <b>ขนานกับ</b> {m(vu)}” — คำว่า “ขนาน” ไม่ได้ระบุว่าชี้ทางไหน จึงมีได้ <b>2 คำตอบ</b> คือทั้ง <b>ทิศเดียวกัน (+)</b> และ <b>ทิศตรงข้าม (−)</b> ต้องตอบ {m(f"±{frac(vu, f'|{vu}|')}")} เสมอ
</div>
"""


P2_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · คูณเวกเตอร์ให้คล่อง</div>
  <h2 class="ch-title">ผลคูณเชิงสเกลาร์ (Dot Product) และสูตรกำลังสองของขนาด</h2>
  <p class="ch-lead">การคูณแบบ “ดอท ({m('·')})” คือการจับเวกเตอร์ 2 ตัวมาคูณกันแล้วได้ <b>ตัวเลขธรรมดา (สเกลาร์)</b> เอาไว้เช็กมุมและเช็กตั้งฉาก</p>
</div>

<div class="formula-hero">
  <div class="fh-eq">{m(f"{vu} · {vv} = |{vu}||{vv}| cos θ")}</div>
  <div class="fh-meta">
    ถ้า {m(f"{vu} = x<sub>1</sub>{vi} + y<sub>1</sub>{vj} + z<sub>1</sub>{vk}")} และ {m(f"{vv} = x<sub>2</sub>{vi} + y<sub>2</sub>{vj} + z<sub>2</sub>{vk}")} คิดแบบพิกัดได้ทันทีว่า<br>
    <b>{m(f"{vu} · {vv} = x<sub>1</sub>x<sub>2</sub> + y<sub>1</sub>y<sub>2</sub> + z<sub>1</sub>z<sub>2</sub>")}</b> (จับแกนเดียวกันคูณกัน แล้วเอามาบวกให้หมด)
    <div class="fh-note">กฎทองคำออกสอบทุกปี: &nbsp; {m(f"{vu} ⊥ {vv}")} (ตั้งฉากกัน) &nbsp;⇔&nbsp; {m(f"{vu} · {vv} = 0")} !</div>
  </div>
</div>

<h3 class="sub-h3">1. สูตรทำมาหากินของ Dot Product ที่ต้องคล่องปรื๋อ</h3>
<div class="cheat-grid">
  <div class="cheat-card">
    <div class="cc-formula">{m(f"|{vu} + {vv}|<sup>2</sup> = |{vu}|<sup>2</sup> + 2({vu}·{vv}) + |{vv}|<sup>2</sup>")}<br>{m(f"|{vu} − {vv}|<sup>2</sup> = |{vu}|<sup>2</sup> − 2({vu}·{vv}) + |{vv}|<sup>2</sup>")}</div>
    <div class="cc-explain">
      <b>สูตรกำลังสองของขนาด:</b> จำเหมือน {m("(a ± b)<sup>2</sup>")} ! แค่เปลี่ยน {m("ab")} เป็น {m(f"{vu} · {vv}")}<br>
      • จับ 2 สมการ <b>บวกกัน</b> ได้ {m(f"|{vu}+{vv}|<sup>2</sup> + |{vu}−{vv}|<sup>2</sup> = 2(|{vu}|<sup>2</sup> + |{vv}|<sup>2</sup>)")}<br>
      • จับ 2 สมการ <b>ลบกัน</b> ได้ {m(f"|{vu}+{vv}|<sup>2</sup> − |{vu}−{vv}|<sup>2</sup> = 4({vu} · {vv})")} (เอาไว้หา {m(f"{vu}·{vv}")} ใน 5 วินาที)
    </div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula">{m(f"cos θ = {frac(f'{vu} · {vv}', f'|{vu}||{vv}|')}")}</div>
    <div class="cc-explain">
      <b>หามุม {m("θ")} ระหว่างเวกเตอร์ (ต้องหางชนหาง {m("0° ≤ θ ≤ 180°")}):</b><br>
      • {m(f"{vu} · {vv} &gt; 0")} → มุมแหลม ({m("0° ≤ θ &lt; 90°")})<br>
      • {m(f"{vu} · {vv} = 0")} → มุมฉาก ({m("θ = 90°")}) &nbsp;|&nbsp; {m(f"{vu} · {vv} &lt; 0")} → มุมป้าน ({m("90° &lt; θ ≤ 180°")})
    </div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula">{m(f"proj<sub>{vv}</sub>{vu} = {frac(f'{vu} · {vv}', f'|{vv}|<sup>2</sup>')}{vv}")}</div>
    <div class="cc-explain">
      <b>เวกเตอร์ภาพฉาย (เงาของ {m(vu)} ที่ตกลงบน {m(vv)}):</b><br>
      • เงาตกบนตัวไหน ตัวนั้นเป็น “ฐาน” หารด้วย {m(f"|{vv}|<sup>2</sup>")} แล้วคูณด้วย {m(vv)}<br>
      • <b>ความยาวของเงา</b> = {m(frac(f"|{vu} · {vv}|", f"|{vv}|"))} (ติดค่าสัมบูรณ์ไว้เสมอ ความยาวห้ามติดลบ)
    </div>
  </div>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 4 · ใช้ Dot Product เช็กตั้งฉากและหาขนาดผลบวก</div>
  <p class="ex-q">กำหนด {m(f"{vu} = {vi} − 2{vj} + 2{vk}")} และ {m(f"{vv} = 2{vi} + 2{vj} + {vk}")} จงตรวจสอบว่า {m(vu)} ตั้งฉากกับ {m(vv)} หรือไม่ และหา {m(f"|{vu} + {vv}|")}</p>
  <div class="ex-sol">
    • <b>เช็กตั้งฉาก:</b> {m(f"{vu} · {vv} = (1)(2) + (−2)(2) + (2)(1) = 2 − 4 + 2 = 0")} → <b>ตั้งฉากกัน</b><br>
    • <b>หาขนาดแต่ละตัว:</b> {m(f"|{vu}| = {sqrt('1+4+4')} = 3")} และ {m(f"|{vv}| = {sqrt('4+4+1')} = 3")}<br>
    • <b>ใช้สูตรกำลังสอง:</b> {m(f"|{vu} + {vv}|<sup>2</sup> = 3<sup>2</sup> + 2(0) + 3<sup>2</sup> = 18 ⇒ |{vu} + {vv}| = {sqrt('18')} = 3{sqrt('2')}")}
    <div><span class="ans-highlight">ตอบ: ตั้งฉากกัน และ {m(f"|{vu} + {vv}| = 3{sqrt('2')}")}</span></div>
  </div>
</div>

<div class="warn-strip" style="margin-bottom:0;">
  <b>ระวังโดนหลอก</b> เวลาหามุม {m("θ")} ระหว่างเวกเตอร์ 2 ตัว ต้องจับ <b>“หางชนหาง”</b> เท่านั้น
  ถ้าในสามเหลี่ยม {m("ABC")} โจทย์ให้ {m(vec_sym("AB"))} กับ {m(vec_sym("BC"))} (หัวชนหาง) มุมระหว่างมันไม่ใช่ {m("∠B")} นะ แต่เป็น {m("180° − ∠B")} — ต้องใช้ {m(vec_sym("BA"))} กับ {m(vec_sym("BC"))} ถึงจะได้มุม {m("∠B")} จริง
</div>
"""


P2_THEORY_2 = f"""
<h3 class="sub-h3" style="margin-top:0;">2. ผลคูณเชิงเวกเตอร์ (Cross Product : {m(f"{vu} × {vv}")})</h3>
<div class="formula-box">
  <div class="fb-row">• <b>ความต่างจาก Dot:</b> คูณแบบครอส ({m("×")}) จะได้ผลลัพธ์เป็น <b>เวกเตอร์ตัวใหม่</b> ที่ <u>ตั้งฉากกับทั้ง {m(vu)} และ {m(vv)}</u> พร้อมกัน</div>
  <div class="fb-row">• <b>วิธีคำนวณด้วยดีเทอร์มิแนนต์ 3×3:</b> {m(f"{vu} × {vv} = (y<sub>1</sub>z<sub>2</sub> − z<sub>1</sub>y<sub>2</sub>){vi} − (x<sub>1</sub>z<sub>2</sub> − z<sub>1</sub>x<sub>2</sub>){vj} + (x<sub>1</sub>y<sub>2</sub> − y<sub>1</sub>x<sub>2</sub>){vk}")} &nbsp;(แถว 1 คือ {m(f"{vi}, {vj}, {vk}")}, แถว 2 คือ {m(vu)}, แถว 3 คือ {m(vv)})</div>
  <div class="fb-row">• <b>ขนาดของ Cross Product:</b> {m(f"|{vu} × {vv}| = |{vu}||{vv}| sin θ")} &nbsp;(และจำคู่กัน: {m(f"|{vu}·{vv}|<sup>2</sup> + |{vu}×{vv}|<sup>2</sup> = |{vu}|<sup>2</sup>|{vv}|<sup>2</sup>")})</div>
  <div class="fb-row">• <b>การประยุกต์เรขาคณิต 3 มิติ (ออกสอบบ่อยมาก):</b>
    พื้นที่สี่เหลี่ยมด้านขนาน = <b>{m(f"|{vu} × {vv}|")}</b> &nbsp;|&nbsp;
    พื้นที่สามเหลี่ยม = <b>{m(f"{frac('1','2')}|{vu} × {vv}|")}</b> &nbsp;|&nbsp;
    ปริมาตรทรงสี่เหลี่ยมด้านขนาน = <b>{m(f"|{vu} · ({vv} × {vw})|")}</b>
  </div>
</div>

{SVG_DOT_CROSS_AREA}

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 5 · หาพื้นที่สี่เหลี่ยมด้านขนาน และปริมาตรทรงสี่เหลี่ยมด้านขนาน</div>
  <p class="ex-q">กำหนด {m(f"{vu} = {vi} + 2{vj}")}, {m(f"{vv} = 2{vi} + 2{vk}")} และ {m(f"{vw} = {vj} + 3{vk}")} จงหา (1) พื้นที่สี่เหลี่ยมด้านขนานที่ประกอบจาก {m(vu)}, {m(vv)} และ (2) ปริมาตรทรงสี่เหลี่ยมด้านขนานที่ประกอบจาก {m(vu)}, {m(vv)}, {m(vw)}</p>
  <div class="ex-sol">
    • <b>(1) หา {m(f"{vu} × {vv}")}:</b> ตั้งแถว {m("(1, 2, 0)")} กับ {m("(2, 0, 2)")} →
      {m(f"{vu} × {vv} = (2·2 − 0·0){vi} − (1·2 − 0·2){vj} + (1·0 − 2·2){vk} = 4{vi} − 2{vj} − 4{vk}")}<br>
      พื้นที่สี่เหลี่ยมด้านขนาน = {m(f"|{vu} × {vv}| = {sqrt('4<sup>2</sup> + (−2)<sup>2</sup> + (−4)<sup>2</sup>')} = {sqrt('36')} = 6")} ตารางหน่วย<br>
    • <b>(2) หาปริมาตร:</b> ใช้ {m(f"|({vu} × {vv}) · {vw}|")} ได้เลย (สลับวนรอบได้ค่าเท่าเดิม) →
      {m("|(4)(0) + (−2)(1) + (−4)(3)| = |0 − 2 − 12| = |−14| = 14")} ลูกบาศก์หน่วย
    <div><span class="ans-highlight">ตอบ: (1) พื้นที่ {m("6")} ตารางหน่วย &nbsp;|&nbsp; (2) ปริมาตร {m("14")} ลูกบาศก์หน่วย</span></div>
  </div>
</div>

<div class="tip-card">
  <div class="tip-title">ทริคระวังจุดพลาดของ Cross Product</div>
  <p>
    • <b>สลับที่แล้วเครื่องหมายกลับ</b> {m(f"{vv} × {vu} = −({vu} × {vv})")} ไม่เท่ากันนะ (ทิศพุ่งตรงข้ามตามกฎมือขวา) แต่ขนาดเท่ากัน<br>
    • <b>ขนานกัน ⇔ ครอสได้เวกเตอร์ศูนย์:</b> ถ้า {m(f"{vu} × {vv} = {vec_sym('0')}")} แปลว่า {m(vu)} ขนานกับ {m(vv)} (พื้นที่สี่เหลี่ยมเป็น 0)<br>
    • <b>อย่าลืมใส่ค่าสัมบูรณ์ {m("| · |")} ตอนหาปริมาตร</b> เพราะดีเทอร์มิแนนต์อาจติดลบได้ แต่ปริมาตรต้องเป็นบวกเสมอ
  </p>
</div>
"""


# ==============================================================================
# 4. PART 1 & PART 2 EXERCISES (20 FRESH VERIFIED PROBLEMS)
# ==============================================================================
PART1_QUESTIONS = [
    {
        "num": 1,
        "tag": "เวกเตอร์จากจุด & ขนาด",
        "body": f"กำหนดจุด {m('A(2, −1, 5)')} และ {m('B(5, 3, −7)')} ในระบบพิกัดฉากสามมิติ จงหาเวกเตอร์ {m(vAB)} ในรูป {m(f'{vi}, {vj}, {vk}')} และหาขนาด {m(f'|{vAB}|')}",
        "short_ans": m(f"3{vi}+4{vj}−12{vk}, ยาว 13"),
        "sol_html": f"""
          <p>• ใช้หลัก <b>“ปลาย ลบ ต้น”</b>: {m(f"{vec_sym('AB')} = B − A = (5 − 2){vi} + (3 − (−1)){vj} + (−7 − 5){vk} = 3{vi} + 4{vj} − 12{vk}")}</p>
          <p>• หาขนาดด้วยพีทาโกรัส 3 มิติ: {m(f"|{vec_sym('AB')}| = {sqrt('3<sup>2</sup> + 4<sup>2</sup> + (−12)<sup>2</sup>')} = {sqrt('9 + 16 + 144')} = {sqrt('169')} = 13")} หน่วย</p>
        """,
    },
    {
        "num": 2,
        "tag": "การบวก-คูณสเกลาร์",
        "body": f"กำหนดเวกเตอร์ {m(f'{vu} = 3{vi} − 2{vj} + {vk}')} และ {m(f'{vv} = −4{vi} + 7{vj} + 4{vk}')} จงหาขนาดของเวกเตอร์ {m(f'{vw} = 2{vu} + {vv}')}",
        "short_ans": m("7"),
        "sol_html": f"""
          <p>• คูณ 2 เข้าทุกแกนของ {m(vu)} ก่อน: {m(f"2{vu} = 6{vi} − 4{vj} + 2{vk}")}</p>
          <p>• จับบวกกับ {m(vv)} ทีละแกน: {m(f"{vw} = (6 − 4){vi} + (−4 + 7){vj} + (2 + 4){vk} = 2{vi} + 3{vj} + 6{vk}")}</p>
          <p>• หาขนาด: {m(f"|{vw}| = {sqrt('2<sup>2</sup> + 3<sup>2</sup> + 6<sup>2</sup>')} = {sqrt('4 + 9 + 36')} = {sqrt('49')} = 7")} หน่วย</p>
        """,
    },
    {
        "num": 3,
        "tag": "เวกเตอร์หนึ่งหน่วย",
        "body": f"กำหนด {m(f'{va} = 6{vi} − 2{vj} + 3{vk}')} จงหาเวกเตอร์ที่มี <b>ทิศตรงข้าม</b> กับ {m(va)} และมีขนาดเท่ากับ {m('14')} หน่วย",
        "short_ans": m(f"−12{vi} + 4{vj} − 6{vk}"),
        "sol_html": f"""
          <p>• หาขนาดของ {m(va)} ก่อน: {m(f"|{va}| = {sqrt('6<sup>2</sup> + (−2)<sup>2</sup> + 3<sup>2</sup>')} = {sqrt('36 + 4 + 9')} = {sqrt('49')} = 7")}</p>
          <p>• เวกเตอร์หนึ่งหน่วยที่มี <b>ทิศตรงข้าม</b> กับ {m(va)} คือ {m(f"−{frac(va, '7')}")}</p>
          <p>• ต้องการขนาด 14 หน่วย จึงคูณด้วย 14: {m(f"−14 · {frac(va, '7')} = −2{va} = −2(6{vi} − 2{vj} + 3{vk}) = −12{vi} + 4{vj} − 6{vk}")}</p>
        """,
    },
    {
        "num": 4,
        "tag": "เวกเตอร์ขนานกัน",
        "body": f"กำหนด {m(f'{vu} = (m − 1){vi} + 6{vj} − 9{vk}')} และ {m(f'{vv} = 2{vi} − 4{vj} + (n + 1){vk}')} ถ้า {m(vu)} ขนานกับ {m(vv)} จงหาค่าของ {m('m + n')}",
        "short_ans": m("3"),
        "sol_html": f"""
          <p>• เวกเตอร์ขนานกัน ⇔ อัตราส่วนตัวเลขหน้า {m(f"{vi}, {vj}, {vk}")} เท่ากันทุกแกน: {m(f"{frac('m − 1', '2')} = {frac('6', '−4')} = {frac('−9', 'n + 1')}")}</p>
          <p>• จากคู่กลางได้อัตราส่วน {m(f"{frac('6', '−4')} = −{frac('3', '2')}")}</p>
          <p>• หา {m("m")}: {m(f"{frac('m − 1', '2')} = −{frac('3', '2')} ⇒ m − 1 = −3 ⇒ m = −2")}</p>
          <p>• หา {m("n")}: {m(f"{frac('−9', 'n + 1')} = −{frac('3', '2')} ⇒ n + 1 = 6 ⇒ n = 5")} → ดังนั้น {m("m + n = −2 + 5 = 3")}</p>
        """,
    },
    {
        "num": 5,
        "tag": "รูปสี่เหลี่ยมด้านขนาน 3 มิติ",
        "body": f"รูปสี่เหลี่ยมด้านขนาน {m('ABCD')} (เรียงลำดับจุดยอดตามเข็ม) มีพิกัด {m('A(1, −2, 3)')}, {m('B(4, 2, −1)')} และ {m('C(9, 9, 1)')} จงหาพิกัดจุดยอด {m('D')} และความยาวเส้นทแยงมุม {m('BD')}",
        "short_ans": m("D(6, 5, 5), BD = 7"),
        "sol_html": f"""
          <p>• ในสี่เหลี่ยมด้านขนาน {m("ABCD")} ด้านตรงข้ามยาวเท่ากันและทิศเดียวกัน จึงได้ {m(f"{vec_sym('AB')} = {vec_sym('DC')}")} นั่นคือ {m("B − A = C − D")}</p>
          <p>• ย้ายข้างหาจุด {m("D")}: {m("D = A + C − B = (1+9−4, −2+9−2, 3+1−(−1)) = (6, 5, 5)")}</p>
          <p>• หาเส้นทแยงมุม {m(vec_sym("BD"))}: {m(f"{vec_sym('BD')} = D − B = (6−4, 5−2, 5−(−1)) = (2, 3, 6)")}</p>
          <p>• ความยาว {m(f"BD = |{vec_sym('BD')}| = {sqrt('2<sup>2</sup> + 3<sup>2</sup> + 6<sup>2</sup>')} = {sqrt('49')} = 7")} หน่วย</p>
        """,
    },
    {
        "num": 6,
        "tag": "เรขาคณิตเวกเตอร์",
        "body": f"กำหนดรูปสามเหลี่ยม {m('ABC')} ให้ {m(f'{vAB} = {vu}')} และ {m(f'{vAC} = {vv}')} จุด {m('M')} เป็นจุดกึ่งกลางด้าน {m('BC')} และจุด {m('P')} อยู่บนส่วนของเส้นตรง {m('AM')} โดยที่ {m('AP : PM = 2 : 1')} จงเขียน {m(vBP)} ในรูปของ {m(vu)} และ {m(vv)}",
        "short_ans": m(f"−{frac('2','3')}{vu} + {frac('1','3')}{vv}"),
        "sol_html": f"""
          <p>• จุด {m("M")} เป็นจุดกึ่งกลางของ {m("BC")} จึงได้ {m(f"{vec_sym('AM')} = {frac('1','2')}({vec_sym('AB')} + {vec_sym('AC')}) = {frac('1','2')}({vu} + {vv})")}</p>
          <p>• จุด {m("P")} แบ่ง {m("AM")} เป็น {m("2 : 1")} แปลว่า {m(f"{vec_sym('AP')} = {frac('2','3')}{vec_sym('AM')} = {frac('1','3')}{vu} + {frac('1','3')}{vv}")}</p>
          <p>• เดินทางจาก {m("B → A → P")}: {m(f"{vec_sym('BP')} = {vec_sym('BA')} + {vec_sym('AP')} = −{vu} + {frac('1','3')}{vu} + {frac('1','3')}{vv} = −{frac('2','3')}{vu} + {frac('1','3')}{vv}")}</p>
        """,
    },
    {
        "num": 7,
        "tag": "จุดแบ่งส่วนของเส้นตรง",
        "body": f"กำหนดจุด {m('P(−2, 8, 2)')} และ {m('Q(8, −2, 7)')} ถ้าจุด {m('R')} อยู่บนส่วนของเส้นตรง {m('PQ')} โดยแบ่งเป็นอัตราส่วน {m('PR : RQ = 2 : 3')} จงหาพิกัดจุด {m('R')} และระยะห่างจากจุดกำเนิด {m('O(0, 0, 0)')} ถึงจุด {m('R')}",
        "short_ans": m("R(2, 4, 4), OR = 6"),
        "sol_html": f"""
          <p>• ใช้สูตรแบ่งส่วน “คูณไขว้หารผลบวก” ({m("m = 2, n = 3")}): {m(f"R = {frac('3P + 2Q', '2 + 3')}")}</p>
          <p>• คำนวณทีละแกน: {m(f"x = {frac('3(−2)+2(8)', '5')} = {frac('10','5')} = 2")}, &nbsp;{m(f"y = {frac('3(8)+2(−2)', '5')} = {frac('20','5')} = 4")}, &nbsp;{m(f"z = {frac('3(2)+2(7)', '5')} = {frac('20','5')} = 4")} → ได้ {m("R(2, 4, 4)")}</p>
          <p>• ระยะทาง {m(f"OR = {sqrt('2<sup>2</sup> + 4<sup>2</sup> + 4<sup>2</sup>')} = {sqrt('4 + 16 + 16')} = {sqrt('36')} = 6")} หน่วย</p>
        """,
    },
    {
        "num": 8,
        "tag": "โคไซน์แสดงทิศทาง",
        "body": f"เวกเตอร์ {m(vv)} มีขนาด {m('15')} หน่วย และทำมุมแหลมกับแกน {m('+X, +Y, +Z')} โดยมีโคไซน์แสดงทิศทางเทียบแกน {m('X')} และแกน {m('Y')} เท่ากับ {m(frac('2', '3'))} และ {m(frac('1', '3'))} ตามลำดับ จงหาเวกเตอร์ {m(vv)}",
        "short_ans": m(f"10{vi} + 5{vj} + 10{vk}"),
        "sol_html": f"""
          <p>• จากเอกลักษณ์โคไซน์แสดงทิศทาง {m("cos<sup>2</sup>α + cos<sup>2</sup>β + cos<sup>2</sup>γ = 1")}:</p>
          <p>• แทนค่า: {m(f"({frac('2','3')})<sup>2</sup> + ({frac('1','3')})<sup>2</sup> + cos<sup>2</sup>γ = 1 ⇒ {frac('5','9')} + cos<sup>2</sup>γ = 1 ⇒ cos<sup>2</sup>γ = {frac('4','9')}")}</p>
          <p>• โจทย์ระบุว่าทำ <b>มุมแหลม</b> กับแกน {m("+Z")} ดังนั้น {m(f"cos γ &gt; 0 ⇒ cos γ = {frac('2','3')}")}</p>
          <p>• เวกเตอร์ {m(f"{vv} = |{vv}|(cos α{vi} + cos β{vj} + cos γ{vk}) = 15({frac('2','3')}{vi} + {frac('1','3')}{vj} + {frac('2','3')}{vk}) = 10{vi} + 5{vj} + 10{vk}")}</p>
        """,
    },
    {
        "num": 9,
        "tag": "สามจุดร่วมเส้นตรง (3 มิติ)",
        "body": f"ถ้าจุด {m('A(1, −2, 4)')}, {m('B(3, 2, −2)')} และ {m('C(a, b, −11)')} อยู่บนเส้นตรงเดียวกัน จงหาค่าของ {m('a + b')}",
        "short_ans": m("14"),
        "sol_html": f"""
          <p>• สร้างเวกเตอร์จากจุดเดียวกัน {m("A")}: {m(f"{vec_sym('AB')} = (3−1, 2−(−2), −2−4) = (2, 4, −6)")} และ {m(f"{vec_sym('AC')} = (a−1, b+2, −15)")}</p>
          <p>• จุด {m("A, B, C")} อยู่บนเส้นตรงเดียวกัน ⇔ {m(f"{vec_sym('AC')} = k{vec_sym('AB')}")}</p>
          <p>• เทียบแกน {m("Z")}: {m(f"−15 = −6k ⇒ k = {frac('5','2')}")}</p>
          <p>• เทียบแกน {m("X, Y")}: {m(f"a − 1 = {frac('5','2')}(2) = 5 ⇒ a = 6")} และ {m(f"b + 2 = {frac('5','2')}(4) = 10 ⇒ b = 8")} → ดังนั้น {m("a + b = 14")}</p>
        """,
    },
    {
        "num": 10,
        "tag": "ผลรวมเชิงเส้น (แนว A-Level)",
        "body": f"กำหนด {m(f'{va} = {vi} + {vj}')}, {m(f'{vb} = {vj} + {vk}')}, {m(f'{vc} = {vi} + {vk}')} และ {m(f'{vw} = 5{vi} + 3{vj} + 6{vk}')} ถ้าเขียน {m(f'{vw} = p{va} + q{vb} + r{vc}')} เมื่อ {m('p, q, r ∈ ℝ')} จงหาค่าของ {m('p<sup>2</sup> + q<sup>2</sup> + r<sup>2</sup>')}",
        "short_ans": m("21"),
        "sol_html": f"""
          <p>• กระจายและจัดกลุ่มตามแกน {m(f"{vi}, {vj}, {vk}")}: {m(f"p{va} + q{vb} + r{vc} = (p+r){vi} + (p+q){vj} + (q+r){vk}")}</p>
          <p>• เทียบสัมประสิทธิ์กับ {m(f"{vw} = 5{vi} + 3{vj} + 6{vk}")} ได้ระบบสมการ: {m("p + r = 5")}, &nbsp;{m("p + q = 3")}, &nbsp;{m("q + r = 6")}</p>
          <p>• ทริคไว จับทั้ง 3 สมการบวกกัน: {m("2(p + q + r) = 14 ⇒ p + q + r = 7")}</p>
          <p>• ลบทีละสมการได้ {m("q = 7 − 5 = 2")}, &nbsp;{m("r = 7 − 3 = 4")}, &nbsp;{m("p = 7 − 6 = 1")} → ดังนั้น {m("p<sup>2</sup> + q<sup>2</sup> + r<sup>2</sup> = 1 + 4 + 16 = 21")}</p>
        """,
    },
]


PART2_QUESTIONS = [
    {
        "num": 1,
        "tag": "Dot Product & มุมระหว่างเวกเตอร์",
        "body": f"กำหนด {m(f'{vu} = {vi} + {vj} + 2{vk}')} และ {m(f'{vv} = −{vi} + 2{vj} + {vk}')} จงหาค่าของ {m(f'{vu} · {vv}')} และขนาดของมุม {m('θ')} ระหว่าง {m(vu)} กับ {m(vv)}",
        "short_ans": m("3 และ 60°"),
        "sol_html": f"""
          <p>• คูณทีละแกนแล้วบวกกัน: {m(f"{vu} · {vv} = (1)(−1) + (1)(2) + (2)(1) = −1 + 2 + 2 = 3")}</p>
          <p>• หาขนาดทั้งสองตัว: {m(f"|{vu}| = {sqrt('1+1+4')} = {sqrt('6')}")} และ {m(f"|{vv}| = {sqrt('1+4+1')} = {sqrt('6')}")}</p>
          <p>• แทนในสูตรหามุม: {m(f"cos θ = {frac(f'{vu} · {vv}', f'|{vu}||{vv}|')} = {frac('3', f'{sq6} · {sq6}')} = {frac('3','6')} = {frac('1','2')} ⇒ θ = 60°")}</p>
        """,
    },
    {
        "num": 2,
        "tag": "เงื่อนไขเวกเตอร์ตั้งฉาก",
        "body": f"กำหนด {m(f'{vu} = k{vi} + 2{vj} − 3{vk}')} และ {m(f'{vv} = 3{vi} − (k − 1){vj} + 2{vk}')} ถ้า {m(vu)} ตั้งฉากกับ {m(vv)} จงหาค่าของ {m('k')}",
        "short_ans": m("k = 4"),
        "sol_html": f"""
          <p>• ใช้กฎทองคำ: ตั้งฉากกัน ⇔ {m(f"{vu} · {vv} = 0")}</p>
          <p>• คิดดอททีละแกน: {m("3k − 2(k − 1) + (−3)(2) = 0")}</p>
          <p>• แก้สมการ: {m("3k − 2k + 2 − 6 = 0 ⇒ k − 4 = 0 ⇒ k = 4")}</p>
        """,
    },
    {
        "num": 3,
        "tag": "สูตรกำลังสอง |u ± v|²",
        "body": f"กำหนดให้ {m(f'|{vu}| = 3')}, {m(f'|{vv}| = 5')} และมุมระหว่าง {m(vu)} กับ {m(vv)} เท่ากับ {m('60°')} จงหาค่าของ {m(f'|{vu} + {vv}|')} และ {m(f'|{vu} − {vv}|')}",
        "short_ans": m(f"7 และ {sqrt('19')}"),
        "sol_html": f"""
          <p>• หา {m(f"{vu} · {vv}")} ไว้ก่อนเลย: {m(f"{vu} · {vv} = |{vu}||{vv}| cos 60° = (3)(5)({frac('1','2')}) = {frac('15','2')}")}</p>
          <p>• หา {m(f"|{vu} + {vv}|")}: {m(f"|{vu} + {vv}|<sup>2</sup> = 3<sup>2</sup> + 2({frac('15','2')}) + 5<sup>2</sup> = 9 + 15 + 25 = 49 ⇒ |{vu} + {vv}| = 7")}</p>
          <p>• หา {m(f"|{vu} − {vv}|")}: {m(f"|{vu} − {vv}|<sup>2</sup> = 3<sup>2</sup> − 2({frac('15','2')}) + 5<sup>2</sup> = 9 − 15 + 25 = 19 ⇒ |{vu} − {vv}| = {sqrt('19')}")}</p>
        """,
    },
    {
        "num": 4,
        "tag": "สมบัติคู่บวก-ลบของขนาด",
        "body": f"กำหนดให้ {m(f'|{vu} + {vv}| = 11')}, {m(f'|{vu} − {vv}| = 7')} และ {m(f'|{vu}| = 7')} จงหาค่าของ {m(f'{vu} · {vv}')} และ {m(f'|{vv}|')}",
        "short_ans": m(f"{vu}·{vv} = 18, |{vv}| = 6"),
        "sol_html": f"""
          <p>• สูตรลบกัน: {m(f"4({vu} · {vv}) = |{vu}+{vv}|<sup>2</sup> − |{vu}−{vv}|<sup>2</sup> = 11<sup>2</sup> − 7<sup>2</sup> = 121 − 49 = 72 ⇒ {vu} · {vv} = 18")}</p>
          <p>• สูตรบวกกัน: {m(f"2(|{vu}|<sup>2</sup> + |{vv}|<sup>2</sup>) = |{vu}+{vv}|<sup>2</sup> + |{vu}−{vv}|<sup>2</sup> = 121 + 49 = 170")}</p>
          <p>• หาร 2 ทั้งสองข้าง: {m(f"7<sup>2</sup> + |{vv}|<sup>2</sup> = 85 ⇒ |{vv}|<sup>2</sup> = 85 − 49 = 36 ⇒ |{vv}| = 6")}</p>
        """,
    },
    {
        "num": 5,
        "tag": "ภาพฉายของเวกเตอร์ (Projection)",
        "body": f"กำหนด {m(f'{vu} = 4{vi} − 4{vj} + 3{vk}')} และ {m(f'{vv} = {vi} − 2{vj} + 2{vk}')} จงหา <b>เวกเตอร์ภาพฉาย</b> ของ {m(vu)} บน {m(vv)} และความยาวของภาพฉายนั้น",
        "short_ans": m(f"2{vi}−4{vj}+4{vk}, ยาว 6"),
        "sol_html": f"""
          <p>• หา {m(f"{vu} · {vv} = (4)(1) + (−4)(−2) + (3)(2) = 4 + 8 + 6 = 18")}</p>
          <p>• หา {m(f"|{vv}|<sup>2</sup> = 1<sup>2</sup> + (−2)<sup>2</sup> + 2<sup>2</sup> = 9")} (ดังนั้น {m(f"|{vv}| = 3")})</p>
          <p>• เวกเตอร์ภาพฉาย: {m(f"proj<sub>{vv}</sub>{vu} = {frac(f'{vu} · {vv}', f'|{vv}|<sup>2</sup>')}{vv} = {frac('18', '9')}({vi} − 2{vj} + 2{vk}) = 2{vi} − 4{vj} + 4{vk}")}</p>
          <p>• ความยาวของภาพฉาย = {m(f"{frac('18', '3')} = 6")} หน่วย (เช็กขนาดของ {m(f"2{vi}−4{vj}+4{vk}")} ก็ได้ {m(f"{sqrt('4+16+16')} = 6")} ตรง)</p>
        """,
    },
    {
        "num": 6,
        "tag": "Cross Product & เวกเตอร์ตั้งฉากระนาบ",
        "body": f"กำหนด {m(f'{vu} = {vi} + 2{vj} + 2{vk}')} และ {m(f'{vv} = 2{vi} + {vj} − 2{vk}')} จงหา {m(f'{vu} × {vv}')} และเวกเตอร์หนึ่งหน่วยทั้งหมดที่ตั้งฉากกับทั้ง {m(vu)} และ {m(vv)}",
        "short_ans": m(f"−6{vi}+6{vj}−3{vk}; ±({frac('2','3')}{vi}−{frac('2','3')}{vj}+{frac('1','3')}{vk})"),
        "sol_html": f"""
          <p>• คิดดีเทอร์มิแนนต์ 3×3: {m(f"{vu} × {vv} = (2(−2) − 2(1)){vi} − (1(−2) − 2(2)){vj} + (1(1) − 2(2)){vk} = −6{vi} + 6{vj} − 3{vk}")}</p>
          <p>• หาขนาด: {m(f"|{vu} × {vv}| = {sqrt('(−6)<sup>2</sup> + 6<sup>2</sup> + (−3)<sup>2</sup>')} = {sqrt('36 + 36 + 9')} = {sqrt('81')} = 9")}</p>
          <p>• เวกเตอร์หนึ่งหน่วยที่ตั้งฉากทั้งคู่มี <b>2 ทิศ (พุ่งขึ้นกับพุ่งลง)</b>: {m(f"±{frac(f'{vu} × {vv}', '9')} = ±({frac('2','3')}{vi} − {frac('2','3')}{vj} + {frac('1','3')}{vk})")}</p>
        """,
    },
    {
        "num": 7,
        "tag": "พื้นที่สามเหลี่ยมใน 3 มิติ",
        "body": f"กำหนดรูปสามเหลี่ยม {m('ABC')} มีพิกัดจุดยอด {m('A(1, −1, 2)')}, {m('B(3, 1, 3)')} และ {m('C(5, −3, −2)')} จงหาพื้นที่ของรูปสามเหลี่ยม {m('ABC')}",
        "short_ans": m("9 ตารางหน่วย"),
        "sol_html": f"""
          <p>• สร้างเวกเตอร์ด้านประกอบมุมยอดเดียวกัน (เลือกจุด {m("A")}): {m(f"{vec_sym('AB')} = (2, 2, 1)")} และ {m(f"{vec_sym('AC')} = (4, −2, −4)")}</p>
          <p>• หาผลคูณเชิงเวกเตอร์: {m(f"{vec_sym('AB')} × {vec_sym('AC')} = (2(−4) − 1(−2)){vi} − (2(−4) − 1(4)){vj} + (2(−2) − 2(4)){vk} = −6{vi} + 12{vj} − 12{vk}")}</p>
          <p>• หาขนาด: {m(f"|{vec_sym('AB')} × {vec_sym('AC')}| = {sqrt('36 + 144 + 144')} = {sqrt('324')} = 18")}</p>
          <p>• อย่าลืมคูณ {m(frac("1", "2"))} (เพราะเป็นสามเหลี่ยม): พื้นที่ {m(f"△ABC = {frac('1','2')}(18) = 9")} ตารางหน่วย</p>
        """,
    },
    {
        "num": 8,
        "tag": "ปริมาตรทรงสี่เหลี่ยมด้านขนาน",
        "body": f"จงหาปริมาตรของทรงสี่เหลี่ยมด้านขนาน (Parallelepiped) ที่มีด้านประกอบมุมยอดเป็นเวกเตอร์ {m(f'{vu} = 2{vi} + {vj} − {vk}')}, {m(f'{vv} = {vi} − 3{vj} + 2{vk}')} และ {m(f'{vw} = 3{vi} + 2{vj} + {vk}')}",
        "short_ans": m("20 ลูกบาศก์หน่วย"),
        "sol_html": f"""
          <p>• ขั้นที่ 1 หา {m(f"{vv} × {vw}")}: {m(f"((−3)(1) − (2)(2)){vi} − ((1)(1) − (2)(3)){vj} + ((1)(2) − (−3)(3)){vk} = −7{vi} + 5{vj} + 11{vk}")}</p>
          <p>• ขั้นที่ 2 จับดอทกับ {m(vu)}: {m(f"{vu} · ({vv} × {vw}) = (2)(−7) + (1)(5) + (−1)(11) = −14 + 5 − 11 = −20")}</p>
          <p>• ขั้นที่ 3 ใส่ค่าสัมบูรณ์ (ปริมาตรห้ามติดลบ): ปริมาตร = {m("|−20| = 20")} ลูกบาศก์หน่วย</p>
        """,
    },
    {
        "num": 9,
        "tag": "เชื่อม Dot & Cross (แนว A-Level)",
        "body": f"กำหนดให้ {m(f'|{vu}| = 5')}, {m(f'|{vv}| = 4')} และ {m(f'|{vu} × {vv}| = 12')} โดยที่มุมระหว่าง {m(vu)} และ {m(vv)} เป็น <b>มุมป้าน</b> จงหาค่าของ {m(f'{vu} · {vv}')} และ {m(f'|{vu} + {vv}|')}",
        "short_ans": m(f"{vu}·{vv} = −16, |{vu}+{vv}| = 3"),
        "sol_html": f"""
          <p>• ใช้เอกลักษณ์ {m(f"|{vu}·{vv}|<sup>2</sup> + |{vu}×{vv}|<sup>2</sup> = |{vu}|<sup>2</sup>|{vv}|<sup>2</sup>")}: {m(f"|{vu}·{vv}|<sup>2</sup> + 12<sup>2</sup> = 5<sup>2</sup>·4<sup>2</sup> = 400")}</p>
          <p>• ได้ {m(f"|{vu}·{vv}|<sup>2</sup> = 400 − 144 = 256 ⇒ |{vu}·{vv}| = 16")}</p>
          <p>• <b>จุดดักสำคัญ</b> โจทย์บอกว่ามุมระหว่าง {m(vu)} กับ {m(vv)} เป็น <b>มุมป้าน</b> ({m("cos θ &lt; 0")}) ดังนั้นต้องติดลบ: {m(f"{vu} · {vv} = −16")}</p>
          <p>• หา {m(f"|{vu} + {vv}|")}: {m(f"|{vu} + {vv}|<sup>2</sup> = 5<sup>2</sup> + 2(−16) + 4<sup>2</sup> = 25 − 32 + 16 = 9 ⇒ |{vu} + {vv}| = 3")}</p>
        """,
    },
    {
        "num": 10,
        "tag": "ประยุกต์รวม (แนว A-Level/PAT 1)",
        "body": f"กำหนด {m(f'{vu} = 2{vi} − {vk}')} และ {m(f'{vv} = 3{vj} + {vk}')} ถ้า {m(vw)} เป็นเวกเตอร์ที่ตั้งฉากกับทั้ง {m(vu)} และ {m(vv)} โดยที่ {m(f'{vw} · ({vi} − {vj} + {vk}) = 22')} จงหาขนาด {m(f'|{vw}|')}",
        "short_ans": m("14"),
        "sol_html": f"""
          <p>• เวกเตอร์ที่ตั้งฉากกับทั้ง {m(vu)} และ {m(vv)} ต้องขนานกับ {m(f"{vu} × {vv}")} เสมอ หา {m(f"{vu} × {vv}")} ก่อน:</p>
          <p>• {m(f"{vu} × {vv} = (0(1) − (−1)(3)){vi} − (2(1) − (−1)(0)){vj} + (2(3) − 0(0)){vk} = 3{vi} − 2{vj} + 6{vk}")}</p>
          <p>• ตั้งรูปทั่วไป {m(f"{vw} = t(3{vi} − 2{vj} + 6{vk})")} แล้วแทนในเงื่อนไขดอท: {m("t(3(1) + (−2)(−1) + 6(1)) = 22 ⇒ 11t = 22 ⇒ t = 2")}</p>
          <p>• ได้ {m(f"{vw} = 2(3{vi} − 2{vj} + 6{vk})")} → ขนาด {m(f"|{vw}| = 2 · {sqrt('3<sup>2</sup> + (−2)<sup>2</sup> + 6<sup>2</sup>')} = 2 · {sqrt('49')} = 2 × 7 = 14")} หน่วย</p>
        """,
    },
]


# ==============================================================================
# 5. BUILD HANDOUT SPEC & GENERATE PDF
# ==============================================================================
SPEC = {
    "chapter_no": "09",
    "kicker": "คณิตศาสตร์ ม.ปลาย · บทที่ 09",
    "title_main": "เวกเตอร์ในสามมิติ",
    "title_accent": "(Vectors in 3D)",
    "subtitle": (
        "เข้าใจเวกเตอร์ 3 มิติแบบเห็นภาพจริง พร้อมแผนภาพ ตั้งแต่พื้นฐานระบบพิกัด "
        "ขนาด เวกเตอร์หนึ่งหน่วย ไปจนถึง Dot Product, Cross Product พื้นที่ และปริมาตร พร้อมโจทย์ฝึกครบ 20 ข้อ"
    ),
    "parts": [
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "เวกเตอร์พื้นฐาน ระบบพิกัด 3 มิติ ขนาด และเวกเตอร์หนึ่งหน่วย",
            "toc_desc": "การบวก-ลบเวกเตอร์, พิกัด 3 มิติ, ปลายลบต้น, ขนาด |u|, เวกเตอร์หนึ่งหน่วย, การขนาน & จุดแบ่ง",
            "theory_pages": [
                {
                    "title": "เวกเตอร์พื้นฐานและระบบพิกัด 3 มิติ",
                    "toc_title": "1.1 ความหมาย การบวก-ลบเวกเตอร์ และพิกัด 3 มิติ",
                    "toc_desc": "แผนภาพหัวต่อหาง / สี่เหลี่ยมด้านขนาน + สูตรปลายลบต้น",
                    "html": P1_THEORY_1,
                },
                {
                    "title": "ขนาด เวกเตอร์หนึ่งหน่วย การขนาน และโคไซน์แสดงทิศทาง",
                    "toc_title": "1.2 ขนาด |u|, เวกเตอร์หนึ่งหน่วย, การขนาน & โคไซน์แสดงทิศทาง",
                    "toc_desc": "สูตรสำคัญ + ตัวอย่างประยุกต์ + ทริคจำง่ายและจุดระวัง",
                    "html": P1_THEORY_2,
                },
            ],
            "questions": PART1_QUESTIONS,
            "ex_per_page": 3,
        },
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "ผลคูณเชิงสเกลาร์ (Dot) และผลคูณเชิงเวกเตอร์ (Cross)",
            "toc_desc": "สูตร u·v = |u||v|cosθ, ตั้งฉาก, |u±v|², โปรเจกชัน, u×v หาพื้นที่และปริมาตรทรงสี่เหลี่ยม",
            "theory_pages": [
                {
                    "title": "ผลคูณเชิงสเกลาร์ (Dot Product)",
                    "toc_title": "2.1 ผลคูณเชิงสเกลาร์ (Dot Product), ตั้งฉาก และสูตร |u±v|²",
                    "toc_desc": "หามุมระหว่างเวกเตอร์, เช็กตั้งฉาก และเวกเตอร์ภาพฉาย",
                    "html": P2_THEORY_1,
                },
                {
                    "title": "ผลคูณเชิงเวกเตอร์ (Cross Product)",
                    "toc_title": "2.2 ผลคูณเชิงเวกเตอร์ (Cross Product), พื้นที่ และปริมาตร",
                    "toc_desc": "ดีเทอร์มิแนนต์ 3×3 + แผนภาพพื้นที่ด้านขนาน + ปริมาตร u·(v×w)",
                    "html": P2_THEORY_2,
                },
            ],
            "questions": PART2_QUESTIONS,
            "ex_per_page": 3,
        },
    ],
}


def _stripped_chunk_solutions(questions):
    """Chunk solutions using stripped visible text length so vector HTML tags don't force 1 card/page."""
    chunks = []
    cur = []
    cur_weight = 0.0
    for q in questions:
        sol = q["sol_html"]
        plain = re.sub(r"<[^>]+>", "", sol).strip()
        lines_est = sol.count("<br>") + sol.count("</p>") * 1.35 + len(plain) / 145.0
        w = max(2.2, lines_est)
        if cur and (len(cur) >= 3 or cur_weight + w > 18.0):
            chunks.append(cur)
            cur = [q]
            cur_weight = w
        else:
            cur.append(q)
            cur_weight += w
    if cur:
        chunks.append(cur)
    # Avoid a lonely single card on the last page if previous chunk has 3
    if len(chunks) >= 2 and len(chunks[-1]) == 1 and len(chunks[-2]) == 3:
        chunks[-1].insert(0, chunks[-2].pop())
    return chunks


def main():
    verify_all_answers()
    print("ALL 20 VECTOR ANSWERS & 5 WORKED EXAMPLES VERIFIED BY PYTHON ASSERT!")
    _wb_engine._chunk_solutions = _stripped_chunk_solutions
    info = build_handout_pdf(SPEC, OUTPUT_PDF)
    print(f"BUILT: {info}")


if __name__ == "__main__":
    main()
