#!/usr/bin/env python3
"""
WannBreeze Math Handout บทที่ 03 : ระบบจำนวนจริง (Real Numbers)
Author script with exact Python mathematical verification for all 20 problems.
"""
import math
import os
import sys
from fractions import Fraction

# Allow importing the shared WannBreeze handout engine
TOOLS_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from wannbreeze_handout_engine import build_handout_pdf, frac, m, sqrt  # noqa: E402

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/WannBreeze_บทที่03_ระบบจำนวนจริง.pdf"


# ==============================================================================
# PART 1 & PART 2 MATHEMATICAL VERIFICATION (ALL 20 PROBLEMS)
# ==============================================================================
def verify_all_problems():
    # --------------------------------------------------------------------------
    # PART 1: โครงสร้างจำนวนจริง พหุนาม ทฤษฎีเศษเหลือ และการแยกตัวประกอบ
    # --------------------------------------------------------------------------

    # Q1: A = { -4, 0, 3/5, sqrt(9), sqrt(12), 0.2777..., pi - 1, (sqrt(5)-2)(sqrt(5)+2) }
    # Exact check of rationality
    q1_rational_flags = {
        "-4": True,
        "0": True,
        "3/5": True,
        "sqrt(9)": math.isqrt(9) ** 2 == 9,
        "sqrt(12)": math.isqrt(12) ** 2 == 12,
        "0.27_bar": Fraction(25, 90) == Fraction(5, 18),  # repeating decimal => rational
        "pi-1": False,  # pi is transcendental => pi - 1 is irrational
        "(sqrt(5)-2)(sqrt(5)+2)": (5 - 4) == 1,  # equals 1 => rational
    }
    assert sum(q1_rational_flags.values()) == 6
    assert sum(not v for v in q1_rational_flags.values()) == 2

    # Q2: a = 1 / (sqrt(5) - 2) => additive inverse (-a) + multiplicative inverse (1/a) = -4
    a_val = 1.0 / (math.sqrt(5) - 2.0)
    assert math.isclose(a_val, math.sqrt(5) + 2.0, rel_tol=1e-12)
    assert math.isclose((-a_val) + (1.0 / a_val), -4.0, rel_tol=1e-12)

    # Q3: P(x) = 2x^3 - 3x^2 + kx - 5, P(2) = 7 => find P(-1)
    # 2(8) - 3(4) + 2k - 5 = 7 => 2k - 1 = 7 => k = 4
    k_q3 = Fraction(7 - (2 * 8 - 3 * 4 - 5), 2)
    assert k_q3 == 4
    P_q3 = lambda x: 2 * x**3 - 3 * x**2 + k_q3 * x - 5
    assert P_q3(2) == 7
    assert P_q3(-1) == -14

    # Q4: (2x - 1) is a factor of P(x) = 4x^3 + mx^2 - 11x + 6 => find m and sum of roots
    x0 = Fraction(1, 2)
    # 4*(1/8) + m*(1/4) - 11*(1/2) + 6 = 0 => m/4 + 1 = 0 => m = -4
    m_q4 = -(4 * x0**3 - 11 * x0 + 6) / (x0**2)
    assert m_q4 == -4
    P_q4 = lambda x: 4 * x**3 + m_q4 * x**2 - 11 * x + 6
    roots_q4 = [Fraction(1, 2), Fraction(2, 1), Fraction(-3, 2)]
    assert all(P_q4(r) == 0 for r in roots_q4)
    assert len(set(roots_q4)) == 3
    assert sum(roots_q4) == Fraction(-m_q4, 4) == 1

    # Q5: x^3 - 4x^2 + x + 6 = 0
    P_q5 = lambda x: x**3 - 4 * x**2 + x + 6
    roots_q5 = [-1, 2, 3]
    assert all(P_q5(r) == 0 for r in roots_q5)
    # Check polynomial identity (x + 1)(x - 2)(x - 3) == P_q5(x)
    for t in range(-5, 6):
        assert P_q5(t) == (t + 1) * (t - 2) * (t - 3)

    # Q6: P(1) = 5, P(-2) = -4 => remainder of P(x) / (x^2 + x - 2) is ax + b = 3x + 2
    # Solve a + b = 5, -2a + b = -4
    a_q6 = Fraction(5 - (-4), 1 - (-2))
    b_q6 = 5 - a_q6
    assert (a_q6, b_q6) == (3, 2)
    R_q6 = lambda x: a_q6 * x + b_q6
    assert R_q6(1) == 5 and R_q6(-2) == -4

    # Q7: 2x^2 - 6x + 3 = 0 => alpha^2 + beta^2 = 6, 1/alpha + 1/beta = 2
    disc_q7 = (-6) ** 2 - 4 * 2 * 3
    assert disc_q7 == 12 > 0  # distinct real roots
    alpha = (6 + math.sqrt(disc_q7)) / 4
    beta = (6 - math.sqrt(disc_q7)) / 4
    assert math.isclose(alpha**2 + beta**2, 6.0, rel_tol=1e-12)
    assert math.isclose(1 / alpha + 1 / beta, 2.0, rel_tol=1e-12)
    # Exact Vieta check
    s_q7, p_q7 = Fraction(6, 2), Fraction(3, 2)
    assert s_q7**2 - 2 * p_q7 == 6
    assert s_q7 / p_q7 == 2

    # Q8: x^4 - 2x^2 - 16x - 15 = 0 => sum of REAL roots = 2
    P_q8 = lambda x: x**4 - 2 * x**2 - 16 * x - 15
    for t in range(-5, 6):
        assert P_q8(t) == (t - 3) * (t + 1) * (t**2 + 2 * t + 5)
    # Check quadratic factor x^2 + 2x + 5 has discriminant < 0 (no real roots)
    assert 2**2 - 4 * 1 * 5 == -16 < 0
    real_roots_q8 = [-1, 3]
    assert sum(real_roots_q8) == 2

    # Q9: a, b, c are roots of x^3 - 5x^2 + 2x + 8 = 0 => a^2 + b^2 + c^2 = 21, (a-1)(b-1)(c-1) = -6
    P_q9 = lambda x: x**3 - 5 * x**2 + 2 * x + 8
    roots_q9 = [-1, 2, 4]
    assert all(P_q9(r) == 0 for r in roots_q9)
    for t in range(-4, 6):
        assert P_q9(t) == (t + 1) * (t - 2) * (t - 4)
    assert sum(r**2 for r in roots_q9) == 21
    assert (roots_q9[0] - 1) * (roots_q9[1] - 1) * (roots_q9[2] - 1) == -6
    assert -P_q9(1) == -6

    # Q10: Degree-3 P(x) with P(1)=P(2)=P(3)=4 and P(0)=-8 => P(4) = 16
    # P(x) = a(x-1)(x-2)(x-3) + 4
    a_q10 = Fraction(-8 - 4, (-1) * (-2) * (-3))
    assert a_q10 == 2
    P_q10 = lambda x: a_q10 * (x - 1) * (x - 2) * (x - 3) + 4
    assert P_q10(1) == 4 and P_q10(2) == 4 and P_q10(3) == 4 and P_q10(0) == -8
    assert P_q10(4) == 16

    # --------------------------------------------------------------------------
    # PART 2: ช่วง อสมการพหุนาม/เศษส่วน และค่าสัมบูรณ์
    # --------------------------------------------------------------------------

    # Helper to dense-check real intervals on a grid including critical & nearby points
    def check_ineq_set(pred, expected_pred, critical_pts):
        pts = set()
        for k in range(-120, 121):
            pts.add(Fraction(k, 10))
        for c in critical_pts:
            c = Fraction(c)
            pts.update([c - Fraction(1, 1000), c, c + Fraction(1, 1000)])
        for x in pts:
            assert pred(x) == expected_pred(x), f"Mismatch at x={x}: got {pred(x)}, expected {expected_pred(x)}"

    # Q11 (Part 2 Q1): A = (-3, 4], B = [1, 7) => A ∩ B = [1, 4], A - B = (-3, 1)
    in_A = lambda x: -3 < x <= 4
    in_B = lambda x: 1 <= x < 7
    check_ineq_set(lambda x: in_A(x) and in_B(x), lambda x: 1 <= x <= 4, [-3, 1, 4, 7])
    check_ineq_set(lambda x: in_A(x) and not in_B(x), lambda x: -3 < x < 1, [-3, 1, 4, 7])

    # Q12 (Part 2 Q2): 2x^2 - 5x - 3 <= 0 => [-1/2, 3]
    check_ineq_set(
        lambda x: 2 * x**2 - 5 * x - 3 <= 0,
        lambda x: Fraction(-1, 2) <= x <= 3,
        [Fraction(-1, 2), 3],
    )

    # Q13 (Part 2 Q3): (x - 1)^2 (x - 4)(x + 3) >= 0 => (-inf, -3] U {1} U [4, inf)
    check_ineq_set(
        lambda x: (x - 1) ** 2 * (x - 4) * (x + 3) >= 0,
        lambda x: x <= -3 or x == 1 or x >= 4,
        [-3, 1, 4],
    )

    # Q14 (Part 2 Q4): (2x - 1) / (x - 3) >= 1 => (-inf, -2] U (3, inf)
    check_ineq_set(
        lambda x: (x != 3) and ((2 * x - 1) / (x - 3) >= 1),
        lambda x: x <= -2 or x > 3,
        [-2, 3],
    )

    # Q15 (Part 2 Q5): ((x^2 - 2x + 5)(x - 4)) / (x + 2) <= 0 => (-2, 4], sum of integers = 9
    check_ineq_set(
        lambda x: (x != -2) and (((x**2 - 2 * x + 5) * (x - 4)) / (x + 2) <= 0),
        lambda x: -2 < x <= 4,
        [-2, 4],
    )
    ints_q15 = [n for n in range(-10, 11) if n != -2 and (((n**2 - 2 * n + 5) * (n - 4)) / (n + 2) <= 0)]
    assert ints_q15 == [-1, 0, 1, 2, 3, 4]
    assert sum(ints_q15) == 9

    # Q16 (Part 2 Q6): |x + 4| = 2x - 1 => {5}
    check_ineq_set(
        lambda x: abs(x + 4) == 2 * x - 1,
        lambda x: x == 5,
        [-4, -1, Fraction(1, 2), 5],
    )

    # Q17 (Part 2 Q7): 3 < |2x - 1| <= 7 => [-3, -1) U (2, 4]
    check_ineq_set(
        lambda x: 3 < abs(2 * x - 1) <= 7,
        lambda x: (-3 <= x < -1) or (2 < x <= 4),
        [-3, -1, Fraction(1, 2), 2, 4],
    )

    # Q18 (Part 2 Q8): |x + 2| < |2x - 5| => (-inf, 1) U (7, inf)
    check_ineq_set(
        lambda x: abs(x + 2) < abs(2 * x - 5),
        lambda x: x < 1 or x > 7,
        [-2, 1, Fraction(5, 2), 7],
    )

    # Q19 (Part 2 Q9): |(x + 1)/(x - 2)| >= 2 => [1, 2) U (2, 5], sum of integers = 13
    check_ineq_set(
        lambda x: (x != 2) and (abs(Fraction(x + 1, x - 2)) >= 2),
        lambda x: (1 <= x < 2) or (2 < x <= 5),
        [1, 2, 5],
    )
    ints_q19 = [n for n in range(-10, 11) if n != 2 and abs(Fraction(n + 1, n - 2)) >= 2]
    assert ints_q19 == [1, 3, 4, 5]
    assert sum(ints_q19) == 13

    # Q20 (Part 2 Q10): x^2 - 2x - 2|x - 1| - 7 = 0 => {-3, 5}
    check_ineq_set(
        lambda x: x**2 - 2 * x - 2 * abs(x - 1) - 7 == 0,
        lambda x: x in (-3, 5),
        [-3, 1, 5],
    )

    print("ALL 20 REAL NUMBERS PROBLEMS MATHEMATICALLY VERIFIED (100% PASS)!")


# ==============================================================================
# INLINE PASTEL PINK & SKY-BLUE SVG DIAGRAMS
# ==============================================================================
SVG_REAL_TREE = """
<div style="text-align:center; margin: 4px 0 8px 0;">
<svg viewBox="0 0 660 226" width="100%" style="max-width:650px; height:auto; display:block; margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="wbGrad1" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#EC74A8"/>
      <stop offset="100%" stop-color="#5BB6F0"/>
    </linearGradient>
  </defs>

  <!-- Connector lines -->
  <g stroke="#94A3B8" stroke-width="1.8" fill="none" stroke-linecap="round">
    <!-- Real to Rational / Irrational -->
    <path d="M330,44 L330,56 L185,56 L185,70"/>
    <path d="M330,56 L505,56 L505,70"/>
    <!-- Rational to Integers / Fractions -->
    <path d="M185,114 L185,124 L105,124 L105,134"/>
    <path d="M185,124 L285,124 L285,134"/>
    <!-- Irrational to Examples -->
    <path d="M505,114 L505,134" stroke="#E05A9A" stroke-dasharray="4,3"/>
    <!-- Integers to Z-, 0, Z+ -->
    <path d="M105,172 L105,180 L46,180 L46,188"/>
    <path d="M105,180 L114,180 L114,188"/>
    <path d="M105,180 L186,180 L186,188"/>
  </g>

  <!-- Top: Real Numbers -->
  <rect x="215" y="6" width="230" height="38" rx="19" fill="url(#wbGrad1)"/>
  <text x="330" y="29" text-anchor="middle" fill="#FFFFFF" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="14.5" font-weight="700">จำนวนจริง (ℝ : Real Numbers)</text>

  <!-- Level 2 Left: Rational -->
  <rect x="55" y="70" width="260" height="44" rx="10" fill="#EEF8FF" stroke="#3B9EE3" stroke-width="2"/>
  <text x="185" y="89" text-anchor="middle" fill="#254B73" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="13.5" font-weight="700">จำนวนตรรกยะ (ℚ)</text>
  <text x="185" y="106" text-anchor="middle" fill="#256BA8" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="11">เขียนเป็นเศษส่วน a/b ได้ (a, b ∈ ℤ และ b ≠ 0)</text>

  <!-- Level 2 Right: Irrational -->
  <rect x="375" y="70" width="260" height="44" rx="10" fill="#FFF0F6" stroke="#E05A9A" stroke-width="2"/>
  <text x="505" y="89" text-anchor="middle" fill="#831843" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="13.5" font-weight="700">จำนวนอตรรกยะ (ℚ')</text>
  <text x="505" y="106" text-anchor="middle" fill="#BE3B78" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="11">ทศนิยมไม่ซ้ำ ไม่รู้จบ (เขียน a/b ไม่ได้)</text>

  <!-- Level 3 Right: Irrational examples -->
  <rect x="375" y="134" width="260" height="52" rx="10" fill="#FFF7FB" stroke="#F472B6" stroke-width="1.5" stroke-dasharray="5,3"/>
  <text x="505" y="154" text-anchor="middle" fill="#C94584" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="11.5" font-weight="700">ตัวอย่างที่ออกสอบบ่อย</text>
  <text x="505" y="174" text-anchor="middle" fill="#334155" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="12">√2, √3, −√5, π, e, 0.1010010001…</text>

  <!-- Level 3 Left: Integers -->
  <rect x="20" y="134" width="170" height="38" rx="9" fill="#E0F2FE" stroke="#5BB6F0" stroke-width="1.8"/>
  <text x="105" y="158" text-anchor="middle" fill="#254B73" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="13" font-weight="700">จำนวนเต็ม (ℤ)</text>

  <!-- Level 3 Mid: Non-integer Rationals -->
  <rect x="202" y="134" width="162" height="38" rx="9" fill="#F8FBFF" stroke="#7CC8F8" stroke-width="1.6"/>
  <text x="283" y="150" text-anchor="middle" fill="#254B73" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="11.5" font-weight="700">เศษส่วน / ทศนิยมซ้ำ</text>
  <text x="283" y="165" text-anchor="middle" fill="#475569" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="11">เช่น 3/5, −0.75, 0.3̇</text>

  <!-- Level 4: Z-, {0}, Z+ -->
  <rect x="10" y="188" width="72" height="34" rx="8" fill="#FFFFFF" stroke="#5BB6F0" stroke-width="1.4"/>
  <text x="46" y="203" text-anchor="middle" fill="#256BA8" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="11" font-weight="700">เต็มลบ (ℤ⁻)</text>
  <text x="46" y="216" text-anchor="middle" fill="#475569" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="10">…, −3, −2, −1</text>

  <rect x="88" y="188" width="52" height="34" rx="8" fill="#FFF0F6" stroke="#EC74A8" stroke-width="1.4"/>
  <text x="114" y="203" text-anchor="middle" fill="#BE3B78" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="11" font-weight="700">ศูนย์</text>
  <text x="114" y="216" text-anchor="middle" fill="#475569" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="10">{ 0 }</text>

  <rect x="146" y="188" width="82" height="34" rx="8" fill="#FFFFFF" stroke="#5BB6F0" stroke-width="1.4"/>
  <text x="187" y="203" text-anchor="middle" fill="#256BA8" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="11" font-weight="700">เต็มบวก (ℤ⁺/ℕ)</text>
  <text x="187" y="216" text-anchor="middle" fill="#475569" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="10">1, 2, 3, …</text>
</svg>
</div>
"""

SVG_SIGN_LINE = """
<div style="text-align:center; margin: 4px 0 7px 0;">
<svg viewBox="0 0 660 158" width="100%" style="max-width:650px; height:auto; display:block; margin:0 auto;" xmlns="http://www.w3.org/2000/svg">
  <!-- Soft frame -->
  <rect x="4" y="4" width="652" height="150" rx="12" fill="#FAFBFD" stroke="#D9E8F7" stroke-width="1.5"/>

  <!-- Caption -->
  <text x="330" y="24" text-anchor="middle" fill="#254B73" font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="12.5" font-weight="700">
    ตัวอย่างเส้นจำนวน :  (x − 1)(x + 2)² / (x − 4) ≤ 0   ⇒   เซตคำตอบคือ {−2} ∪ [1, 4)
  </text>

  <!-- Interval arches (pastel guide curves) -->
  <path d="M50,82 Q110,44 170,82" fill="none" stroke="#9BD3F7" stroke-width="1.6" stroke-dasharray="4,3"/>
  <path d="M170,82 Q255,44 340,82" fill="none" stroke="#9BD3F7" stroke-width="1.6" stroke-dasharray="4,3"/>
  <path d="M340,82 Q420,44 500,82" fill="#FFF0F6" fill-opacity="0.8" stroke="#EC74A8" stroke-width="2"/>
  <path d="M500,82 Q555,44 610,82" fill="none" stroke="#9BD3F7" stroke-width="1.6" stroke-dasharray="4,3"/>

  <!-- Sign badges -->
  <g font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="14" font-weight="800" text-anchor="middle">
    <circle cx="110" cy="52" r="13" fill="#EEF8FF" stroke="#3B9EE3" stroke-width="1.6"/>
    <text x="110" y="57" fill="#256BA8">+</text>

    <circle cx="255" cy="52" r="13" fill="#EEF8FF" stroke="#3B9EE3" stroke-width="1.6"/>
    <text x="255" y="57" fill="#256BA8">+</text>

    <circle cx="420" cy="52" r="13" fill="#EC74A8" stroke="#BE3B78" stroke-width="1.6"/>
    <text x="420" y="57" fill="#FFFFFF">−</text>

    <circle cx="555" cy="52" r="13" fill="#EEF8FF" stroke="#3B9EE3" stroke-width="1.6"/>
    <text x="555" y="57" fill="#256BA8">+</text>
  </g>

  <!-- Main horizontal number line -->
  <line x1="36" y1="82" x2="624" y2="82" stroke="#475569" stroke-width="2.4" stroke-linecap="round"/>
  <polygon points="32,82 42,77 42,87" fill="#475569"/>
  <polygon points="628,82 618,77 618,87" fill="#475569"/>

  <!-- Highlighted solution segment [1, 4) -->
  <line x1="340" y1="82" x2="493" y2="82" stroke="#E05A9A" stroke-width="6.5" stroke-linecap="round"/>

  <!-- Halo on isolated point x = -2 -->
  <circle cx="170" cy="82" r="11" fill="#F472B6" fill-opacity="0.25"/>

  <!-- Critical point dots -->
  <!-- x = -2 (closed, even power) -->
  <circle cx="170" cy="82" r="6" fill="#E05A9A" stroke="#FFFFFF" stroke-width="1.8"/>
  <!-- x = 1 (closed, numerator = 0) -->
  <circle cx="340" cy="82" r="6" fill="#E05A9A" stroke="#FFFFFF" stroke-width="1.8"/>
  <!-- x = 4 (open, denominator != 0) -->
  <circle cx="500" cy="82" r="6" fill="#FFFFFF" stroke="#3B9EE3" stroke-width="2.6"/>

  <!-- Critical values -->
  <g font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="13" font-weight="700" text-anchor="middle" fill="#1E293B">
    <text x="170" y="106">−2</text>
    <text x="340" y="106">1</text>
    <text x="500" y="106">4</text>
  </g>

  <!-- Bottom callout labels (well-spaced, zero overlap) -->
  <g font-family="Sukhumvit Set, Thonburi, sans-serif" font-size="10.5" text-anchor="middle">
    <text x="170" y="125" fill="#BE3B78" font-weight="700">กำลังคู่ → ไม่สลับเครื่องหมาย (+ → +)</text>
    <text x="170" y="140" fill="#64748B">แต่เป็นจุดทึบ ● ต้องเก็บ {−2} ด้วย</text>

    <text x="340" y="125" fill="#BE3B78" font-weight="700">จุดทึบ ● (ตัวเศษ = 0)</text>
    <text x="340" y="140" fill="#64748B">อสมการ ≤ รวมจุดนี้ได้</text>

    <text x="500" y="125" fill="#256BA8" font-weight="700">จุดโปร่ง ○ (ตัวส่วน ≠ 0)</text>
    <text x="500" y="140" fill="#64748B">ห้ามรวมเด็ดขาด แม้เป็น ≤</text>
  </g>
</svg>
</div>
"""


# ==============================================================================
# THEORY PAGES HTML
# ==============================================================================
P1_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
  <h2 class="ch-title">โครงสร้างจำนวนจริง &amp; สมบัติพื้นฐานที่ต้องแม่น</h2>
  <p class="ch-lead">ก่อนลุยสมการและอสมการ เรามารู้จัก "ครอบครัวจำนวนจริง" ให้ชัดก่อน จะได้ไม่พลาดเวลาเจอโจทย์หลอก</p>
</div>

<h3 class="sub-h3">1. แผนผังจำแนกจำนวนจริง (มองภาพเดียวจบ)</h3>
{SVG_REAL_TREE}

<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">แยกให้ออกใน 3 วิ</span>
    <div class="mr-title">ตรรกยะ ({m("ℚ")}) vs อตรรกยะ ({m("ℚ'")})</div>
    <p>
      • <b>ตรรกยะ:</b> เขียนเป็นเศษส่วนจำนวนเต็มได้ รวมทั้ง <b>ทศนิยมรู้จบ</b> ({m("0.25")}) และ <b>ทศนิยมซ้ำ</b> ({m("0.7̇ = ") + frac(7, 9)})<br>
      • <b>อตรรกยะ:</b> ถอดรูทไม่ลงตัว ({m(sqrt("2") + ", " + sqrt("12"))}) ค่าคงที่พิเศษ ({m("π, e")}) และทศนิยมไม่ซ้ำไม่รู้จบ
    </p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">ออกสอบบ่อยมาก</span>
    <div class="mr-title">เอกลักษณ์ &amp; อินเวอร์ส (ตัวกลับคืน)</div>
    <p>
      • <b>การบวก:</b> เอกลักษณ์คือ {m("0")} • อินเวอร์สของ {m("a")} คือ {m("−a")} (บวกกันได้ {m("0")})<br>
      • <b>การคูณ:</b> เอกลักษณ์คือ {m("1")} • อินเวอร์สของ {m("a")} ({m("a ≠ 0")}) คือ {frac(1, "a")} (คูณกันได้ {m("1")})<br>
      • <b>สมบัติปิด:</b> ทำโอเปอเรชันแล้วผลลัพธ์ยังอยู่ในเซตเดิม
    </p>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก</b> (1) {m("0")} เป็นจำนวนเต็มคู่ (ไม่ใช่บวกและไม่ใช่ลบ) &nbsp;
  (2) {frac(22, 7)} เป็น<b>ตรรกยะ</b> (แค่ค่าประมาณของ {m("π")}) &nbsp;
  (3) {m(sqrt("9") + " = 3")} เป็น<b>ตรรกยะ</b> &nbsp;
  (4) อตรรกยะ + หรือ × อตรรกยะ <b>อาจเป็นตรรกยะได้</b> เช่น {m("(" + sqrt("3") + ")(−" + sqrt("3") + ") = −3")} หรือ {m("(2 + " + sqrt("5") + ") + (2 − " + sqrt("5") + ") = 4")}
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 1 · ฝึกแยกชนิดจำนวนจริง + คอนจูเกตหาอินเวอร์ส</div>
  <p class="ex-q">กำหนด {m("x = " + frac(2, sqrt("7") + " − " + sqrt("5")))} จงหาอินเวอร์สการคูณของ {m("x")} และเช็กว่า {m("x + " + frac(1, "x"))} เป็นจำนวนตรรกยะหรือไม่</p>
  <div class="ex-sol">
    <b>วิธีคิด:</b> ทำให้ตัวส่วนไม่ติดรูทก่อนด้วยคอนจูเกต → {m("x = " + frac(2, sqrt("7") + " − " + sqrt("5")) + " × " + frac(sqrt("7") + " + " + sqrt("5"), sqrt("7") + " + " + sqrt("5")) + " = " + frac("2(" + sqrt("7") + " + " + sqrt("5") + ")", "7 − 5") + " = " + sqrt("7") + " + " + sqrt("5"))}<br>
    • อินเวอร์สการคูณของ {m("x")} คือ {m(frac(1, "x") + " = " + frac(sqrt("7") + " − " + sqrt("5"), 2))} &nbsp;|&nbsp;
    ดังนั้น {m("x + " + frac(1, "x") + " = " + frac("3" + sqrt("7") + " + " + sqrt("5"), 2))} (ยังติดรูท → <b>เป็นอตรรกยะ</b>)
    <br><span class="ans-highlight">คำตอบ: อินเวอร์สการคูณคือ {frac(sqrt("7") + " − " + sqrt("5"), 2)} และผลบวกเป็นจำนวนอตรรกยะ</span>
  </div>
</div>
"""

P1_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 2/2</div>
  <h2 class="ch-title">พหุนาม ทฤษฎีบทเศษเหลือ การหารสังเคราะห์ &amp; ผลบวก–ผลคูณราก</h2>
  <p class="ch-lead">หัวใจของการแก้สมการพหุนามดีกรีสูง: แทนค่าหาเศษได้ใน 1 บรรทัด แยกตัวประกอบไว และหารากโดยไม่ต้องแก้ทั้งหมด</p>
</div>

<div class="formula-hero">
  <div class="fh-eq">หาร {m("P(x)")} ด้วย {m("x − c")}<br>เหลือเศษ = {m("P(c)")}</div>
  <div class="fh-meta">
    <b>ทฤษฎีบทเศษเหลือ (Remainder Theorem):</b> จับตัวหารเท่ากับ {m("0")} ได้ {m("x = c")} แล้วเอาไปแทนใน {m("P(x)")} จะได้เศษทันที<br>
    <b>ทฤษฎีบทตัวประกอบ (Factor Theorem):</b> ถ้าแทนแล้วได้ {m("P(c) = 0")} แปลว่า <b>{m("x − c")} หารลงตัว (เป็นตัวประกอบ)</b>
    <div class="fh-note">★ ถ้าตัวหารเป็น {m("ax − b")} ให้แทน {m("x = " + frac("b", "a"))} ลงใน {m("P(x)")} เหมือนกันเลย</div>
  </div>
</div>

<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">วิธีแยกตัวประกอบดีกรี ≥ 3</span>
    <div class="mr-title">ทฤษฎีรากตรรกยะ + การหารสังเคราะห์</div>
    <p>
      1. ลองสุ่มรากจาก {m("c = ± " + frac("ตัวประกอบของพจน์ค่าคงตัว", "ตัวประกอบของสัมประสิทธิ์ตัวหน้า"))}<br>
      2. เจอตัวที่ทำให้ {m("P(c) = 0")} → ใช้ <b>หารสังเคราะห์</b> ลดดีกรีลงทีละ 1<br>
      3. <b>ห้ามลืม</b> พจน์ไหนหายไป (เช่น ไม่มี {m("x²")}) ต้องใส่เลข <b>{m("0")}</b> คั่นไว้เสมอ
    </p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">สูตรลัด Vieta (ออกสอบทุกปี)</span>
    <div class="mr-title">ผลบวกและผลคูณรากพหุนาม</div>
    <p>
      • <b>ดีกรี 2</b> ({m("ax² + bx + c = 0")}): {m("r₁ + r₂ = −" + frac("b", "a"))}, &nbsp;{m("r₁r₂ = " + frac("c", "a"))}<br>
      • <b>ดีกรี 3</b> ({m("ax³ + bx² + cx + d = 0")}):<br>
      &nbsp;&nbsp;{m("r₁ + r₂ + r₃ = −" + frac("b", "a"))}, &nbsp;{m("∑r₁r₂ = " + frac("c", "a"))}, &nbsp;{m("r₁r₂r₃ = −" + frac("d", "a"))}<br>
      <b>ทริคจำ:</b> สลับเครื่องหมาย <b>ลบ, บวก, ลบ, บวก…</b> ไล่จากพจน์ถัดไป
    </p>
  </div>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 2 · การหารสังเคราะห์ &amp; ทฤษฎีบทเศษเหลือ</div>
  <p class="ex-q">จงแยกตัวประกอบของ {m("P(x) = x³ − 2x² − 5x + 6")} และหาเศษเมื่อหาร {m("P(x)")} ด้วย {m("x + 3")}</p>
  <div class="ex-sol">
    <b>ขั้นที่ 1 สุ่มรากตัวประกอบของ {m("6")}:</b> ลอง {m("x = 1")} → {m("P(1) = 1 − 2 − 5 + 6 = 0")} แปลว่า {m("x − 1")} หารลงตัว<br>
    <b>ขั้นที่ 2 หารสังเคราะห์ด้วย {m("1")}:</b> สัมประสิทธิ์ {m("1, −2, −5, 6")} → ดึง 1 ลงมา คูณ 1 บวกถัดไปเรื่อยๆ ได้ผลหาร {m("1, −1, −6")} เศษ 0<br>
    จะได้ {m("P(x) = (x − 1)(x² − x − 6) = (x − 1)(x − 3)(x + 2)")}<br>
    <b>ขั้นที่ 3 หาเศษเมื่อหารด้วย {m("x + 3")}:</b> แทน {m("x = −3")} → {m("P(−3) = (−3)³ − 2(−3)² − 5(−3) + 6 = −27 − 18 + 15 + 6 = −24")}
    <br><span class="ans-highlight">คำตอบ: (x − 1)(x − 3)(x + 2) และเศษคือ −24</span>
  </div>
</div>

<div class="tip-card">
  <div class="tip-title">ทริคระวังจุดตายระดับ A-Level (อ่านก่อนทำโจทย์)</div>
  <p>
    • <b>สูตร Vieta</b> ให้ผลบวกของ <b>รากทั้งหมดรวมจำนวนเชิงซ้อน</b> ด้วย ถ้าโจทย์เน้นว่า <b>"ผลบวกของคำตอบที่เป็นจำนวนจริงเท่านั้น"</b> ห้ามรีบใช้ {m("−b/a")} ก่อนเช็กว่าพหุนามที่เหลือมีรากจริงหรือไม่ (เช็ก {m("b² − 4ac ≥ 0")})<br>
    • ถ้าโจทย์หาร {m("P(x)")} ด้วยพหุนาม<b>ดีกรี 2</b> เศษที่เหลือจะมีดีกรีไม่เกิน 1 เสมอ ให้สมมติเศษเป็น {m("R(x) = ax + b")} แล้วแทนรากของตัวหารเพื่อแก้ระบบสมการ
  </p>
</div>
"""

P2_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
  <h2 class="ch-title">ช่วงจำนวนจริง &amp; การแก้อสมการพหุนามและเศษส่วน</h2>
  <p class="ch-lead">เปลี่ยนอสมการที่ดูยุ่งเหยิงให้กลายเป็นภาพเส้นจำนวน <b>+ − +</b> มองปุ๊บตอบปั๊บ พร้อมรู้ทัน 3 กับดักที่คนพลาดมากที่สุด</p>
</div>

<h3 class="sub-h3">1. ตารางสรุปช่วง (Intervals) จำสัญลักษณ์ให้แม่น</h3>
<table class="clean-table">
  <thead>
    <tr>
      <th>ชื่อช่วง</th>
      <th>สัญลักษณ์</th>
      <th>ความหมาย (เซต)</th>
      <th>จุดปลายบนเส้นจำนวน</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>ช่วงเปิด</b></td>
      <td>{m("(a, b)")}</td>
      <td>{m("{ x | a < x < b }")}</td>
      <td>จุดโปร่ง {m("○")} ทั้งสองข้าง (ไม่เอา {m("a, b")})</td>
    </tr>
    <tr>
      <td><b>ช่วงปิด</b></td>
      <td>{m("[a, b]")}</td>
      <td>{m("{ x | a ≤ x ≤ b }")}</td>
      <td>จุดทึบ {m("●")} ทั้งสองข้าง (เอา {m("a, b")} ด้วย)</td>
    </tr>
    <tr>
      <td><b>ช่วงครึ่งเปิด / อนันต์</b></td>
      <td>{m("[a, b), (a, ∞)")}</td>
      <td>{m("a ≤ x < b")}, {m("x > a")}</td>
      <td>ฝั่ง {m("∞")} และ {m("−∞")} ใช้ <b>วงเล็บเปิด ( ) เสมอ</b></td>
    </tr>
  </tbody>
</table>

<h3 class="sub-h3">2. 4 ขั้นตอนแก้อสมการพหุนาม/เศษส่วน ด้วยเส้นจำนวน (+ − +)</h3>
<p class="prose">
  <b>ขั้น 1:</b> ย้ายทุกพจน์มาฝั่งซ้าย ให้ฝั่งขวาเป็น <b>{m("0")}</b> &nbsp;→&nbsp;
  <b>ขั้น 2:</b> แยกตัวประกอบและทำให้สัมประสิทธิ์หน้า {m("x")} ในทุกวงเล็บเป็น<b>บวก</b> (ถ้าคูณลบทั้งสองข้าง <b>ต้องกลับเครื่องหมายอสมการ</b>) &nbsp;→&nbsp;
  <b>ขั้น 3:</b> ลงค่าวิกฤตบนเส้นจำนวน ใส่ <b>{m("+")}</b> ขวาสุดแล้วไล่สลับ <b>{m("+ − + −")}</b> (ยกเว้นเลขชี้กำลังคู่ <b>ไม่สลับ</b>) &nbsp;→&nbsp;
  <b>ขั้น 4:</b> เลือกช่วง <b>{m("+")}</b> ถ้าเป็น {m(">, ≥")} หรือเลือกช่วง <b>{m("−")}</b> ถ้าเป็น {m("<, ≤")}
</p>

{SVG_SIGN_LINE}

<div class="warn-strip">
  <b>3 กับดักมหาโหด</b> (1) <b>ห้ามคูณไขว้ตัวแปร</b> เพราะไม่รู้ว่าเป็นบวกหรือลบ ให้ย้ายข้างมาลบกันแล้วทำส่วนให้เท่ากัน &nbsp;
  (2) ค่าที่ทำให้<b>ตัวส่วน = 0</b> ต้องเป็น<b>จุดโปร่ง ○ เสมอ</b> &nbsp;
  (3) วงเล็บที่เป็น<b>บวกเสมอ</b> (เช่น {m("x² + 4")} หรือ {m("x² − 2x + 5")}) ตัดทิ้งได้ทันทีโดยไม่ต้องกลับเครื่องหมาย
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 3 · แก้อสมการเศษส่วนแบบไม่ติดกับดักคูณไขว้</div>
  <p class="ex-q">จงหาเซตคำตอบของอสมการ {m(frac("x − 3", "x + 1") + " ≤ 2")}</p>
  <div class="ex-sol">
    ย้าย {m("2")} มาลบ (ห้ามคูณ {m("x + 1")} ไขว้เด็ดขาด): {m(frac("x − 3", "x + 1") + " − 2 ≤ 0")} → {m(frac("(x − 3) − 2(x + 1)", "x + 1") + " ≤ 0")} → {m(frac("−x − 5", "x + 1") + " ≤ 0")}<br>
    คูณ {m("−1")} ทั้งสองข้าง (<b>กลับเครื่องหมายเป็น ≥</b>): {m(frac("x + 5", "x + 1") + " ≥ 0")} → ค่าวิกฤตคือ {m("−5")} (จุดทึบ ●) และ {m("−1")} (จุดโปร่ง ○ เพราะส่วน ≠ 0)
    <br><span class="ans-highlight">คำตอบ: (−∞, −5] ∪ (−1, ∞)</span>
  </div>
</div>
"""

P2_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 2/2</div>
  <h2 class="ch-title">ค่าสัมบูรณ์ (Absolute Value) &amp; กฎทอง 4 ข้อที่ออกสอบทุกปี</h2>
  <p class="ch-lead">มองค่าสัมบูรณ์ให้เป็น <b>"ระยะห่างจากศูนย์บนเส้นจำนวน"</b> แล้วทุกสูตรจะเข้าใจเองโดยไม่ต้องท่องจำแบบนกแก้วนกขุนทอง</p>
</div>

<div class="formula-hero">
  <div class="fh-eq">{m("|x| = ")} ระยะห่างจาก {m("0")}</div>
  <div class="fh-meta">
    <b>นิยาม:</b> {m("|x| = x")} เมื่อ {m("x ≥ 0")} &nbsp;และ&nbsp; {m("|x| = −x")} เมื่อ {m("x < 0")} (ดังนั้น <b>{m("|x| ≥ 0")} เสมอ</b>)<br>
    <b>สมบัติสำคัญ:</b> {m("|xy| = |x|·|y|")}, &nbsp;{m("|" + frac("x", "y") + "| = " + frac("|x|", "|y|"))}, &nbsp;{m("|x|² = x²")}, &nbsp;และ <b>{m(sqrt("x²") + " = |x|")}</b>
    <div class="fh-note">★ อสมการสามเหลี่ยม: {m("|x + y| ≤ |x| + |y|")} (เท่ากันเมื่อ {m("x, y")} มีเครื่องหมายเดียวกันหรือเป็น {m("0")})</div>
  </div>
</div>

<h3 class="sub-h3">กฎทอง 4 ข้อของสมการและอสมการค่าสัมบูรณ์ (เมื่อ {m("a > 0")})</h3>
<div class="cheat-grid">
  <div class="cheat-card">
    <div class="cc-formula">1) &nbsp;{m("|A| = a")}</div>
    <div class="cc-explain">
      <b>{m("A = a")} หรือ {m("A = −a")}</b> &nbsp;• ถ้าฝั่งขวาเป็นเลขติดลบ ตอบ <b>{m("∅")}</b> ทันที<br>
      <i>กรณีฝั่งขวามีตัวแปร {m("|A| = B")}:</i> แก้เหมือนเดิม แต่<b>ต้องเช็กเงื่อนไข {m("B ≥ 0")} เสมอ</b>
    </div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula">2) &nbsp;{m("|A| < a")}</div>
    <div class="cc-explain">
      <b>{m("−a < A < a")}</b> (ถ้าเป็น {m("≤")} เปลี่ยนเป็น {m("−a ≤ A ≤ a")})<br>
      <b>ทริคจำ:</b> น้อยกว่า = <b>"หนีบไว้ตรงกลาง"</b> เป็นช่วงเดียวติดกัน (ระยะห่างใกล้ {m("0")})
    </div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula">3) &nbsp;{m("|A| > a")}</div>
    <div class="cc-explain">
      <b>{m("A < −a")} หรือ {m("A > a")}</b> (ถ้าเป็น {m("≥")} เปลี่ยนเป็น {m("A ≤ −a")} หรือ {m("A ≥ a")})<br>
      <b>ทริคจำ:</b> มากกว่า = <b>"ถ่างออกสองข้าง"</b> (ระยะห่างไกลจาก {m("0")})
    </div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula">4) &nbsp;{m("|A| = |B|")} หรือ {m("|A| < |B|")}</div>
    <div class="cc-explain">
      <b>ยกกำลังสองทั้งสองข้างได้เลย</b> เพราะทั้งสองฝั่งไม่ติดลบแน่นอน → {m("A² − B² < 0")}<br>
      ใช้สูตรผลต่างกำลังสอง <b>{m("(A − B)(A + B) < 0")}</b> เร็วกว่าการกระจายกำลังสองเยอะมาก
    </div>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก</b> (1) {m(sqrt("x²") + " = |x|")} <b>ไม่ใช่</b> {m("x")} เฉยๆ (เช่น {m(sqrt("(−4)²") + " = 4 = |−4|")}) &nbsp;
  (2) แก้สมการ {m("|A| = B")} แล้ว<b>ห้ามลืมตรวจคำตอบ</b>ว่าทำให้ {m("B ≥ 0")} จริงไหม &nbsp;
  (3) ถ้าเจอ {m("(x − c)²")} คู่กับ {m("|x − c|")} ให้เปลี่ยน {m("(x − c)² = |x − c|²")} แล้วสมมติตัวแปร {m("u = |x − c| ≥ 0")}!
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 4 · แก้อสมการค่าสัมบูรณ์สองข้างด้วยผลต่างกำลังสอง</div>
  <p class="ex-q">จงหาเซตคำตอบของอสมการ {m("|2x − 3| ≤ |x + 1|")}</p>
  <div class="ex-sol">
    ยกกำลังสองทั้งสองข้างแล้วย้ายมาลบ: {m("(2x − 3)² − (x + 1)² ≤ 0")}<br>
    แยกผลต่างกำลังสอง {m("(หน้า − หลัง)(หน้า + หลัง)")}: {m("[(2x − 3) − (x + 1)][(2x − 3) + (x + 1)] ≤ 0")} → {m("(x − 4)(3x − 2) ≤ 0")}<br>
    ค่าวิกฤตคือ {frac(2, 3)} และ {m("4")} → ช่วงลบ (ปิด) คือ {m("[" + frac(2, 3) + ", 4]")}
    <br><span class="ans-highlight">คำตอบ: [{frac(2, 3)}, 4]</span>
  </div>
</div>
"""


# ==============================================================================
# PART 1 QUESTIONS (10 ข้อ)
# ==============================================================================
P1_QUESTIONS = [
    {
        "num": 1,
        "tag": "พื้นฐาน · ชนิดของจำนวนจริง",
        "body": (
            f"กำหนดเซต {m('A = { −4, 0, ' + frac(3, 5) + ', ' + sqrt('9') + ', ' + sqrt('12') + ', 0.27̇, π − 1, (' + sqrt('5') + ' − 2)(' + sqrt('5') + ' + 2) }')}<br>"
            "จงหาว่าในเซต A มี<b>จำนวนตรรกยะ</b>กี่จำนวน และ<b>จำนวนอตรรกยะ</b>กี่จำนวน"
        ),
        "short_ans": "ตรรกยะ 6, อตรรกยะ 2",
        "sol_html": (
            f"<p>• <b>ตรรกยะ (ℚ):</b> −4, 0, 3/5, √9 = 3, 0.27̇ = 25/90 = 5/18 (ทศนิยมซ้ำ), และ (√5 − 2)(√5 + 2) = 5 − 4 = 1 → รวม <b>6 จำนวน</b></p>"
            f"<p>• <b>อตรรกยะ (ℚ'):</b> √12 = 2√3 (ถอดรูทไม่ลงตัว) และ π − 1 → รวม <b>2 จำนวน</b></p>"
        ),
    },
    {
        "num": 2,
        "tag": "พื้นฐาน · อินเวอร์สการบวกและคูณ",
        "body": (
            f"กำหนด {m('a = ' + frac(1, sqrt('5') + ' − 2'))} จงหาผลรวมของ <b>อินเวอร์สการบวกของ {m('a')}</b> กับ <b>อินเวอร์สการคูณของ {m('a')}</b>"
        ),
        "short_ans": m("−4"),
        "sol_html": (
            f"<p><b>ขั้น 1 คอนจูเกตจัดรูป a:</b> a = {frac(1, '√5 − 2')} × {frac('√5 + 2', '√5 + 2')} = {frac('√5 + 2', '5 − 4')} = √5 + 2</p>"
            f"<p><b>ขั้น 2 หาอินเวอร์สและบวกกัน:</b> อินเวอร์สการบวกคือ −a = −√5 − 2 และอินเวอร์สการคูณคือ 1/a = √5 − 2<br>"
            f"ผลรวม = (−√5 − 2) + (√5 − 2) = <b>−4</b> (รูทตัดกันหมดพอดี)</p>"
        ),
    },
    {
        "num": 3,
        "tag": "พื้นฐาน · ทฤษฎีบทเศษเหลือ",
        "body": (
            f"กำหนดพหุนาม {m('P(x) = 2x³ − 3x² + kx − 5')} เมื่อหาร {m('P(x)')} ด้วย {m('x − 2')} จะเหลือเศษ {m('7')}<br>"
            f"จงหาเศษที่เหลือจากการหาร {m('P(x)')} ด้วย {m('x + 1')}"
        ),
        "short_ans": m("−14"),
        "sol_html": (
            f"<p><b>ขั้น 1 หา k จากทฤษฎีบทเศษเหลือ:</b> หารด้วย x − 2 เหลือเศษ 7 ⇒ P(2) = 7<br>"
            f"2(2)³ − 3(2)² + 2k − 5 = 7 ⇒ 16 − 12 + 2k − 5 = 7 ⇒ 2k − 1 = 7 ⇒ <b>k = 4</b></p>"
            f"<p><b>ขั้น 2 หาเศษเมื่อหารด้วย x + 1:</b> แทน x = −1 ใน P(x) = 2x³ − 3x² + 4x − 5<br>"
            f"P(−1) = 2(−1) − 3(1) + 4(−1) − 5 = −2 − 3 − 4 − 5 = <b>−14</b></p>"
        ),
    },
    {
        "num": 4,
        "tag": "กลาง · ทฤษฎีบทตัวประกอบ & Vieta",
        "body": (
            f"ถ้า {m('2x − 1')} เป็นตัวประกอบของ {m('P(x) = 4x³ + mx² − 11x + 6')}<br>"
            f"จงหาค่าของ {m('m')} และ<b>ผลบวกของรากทั้งหมด</b>ของสมการ {m('P(x) = 0')}"
        ),
        "short_ans": m("m = −4, ผลบวก = 1"),
        "sol_html": (
            f"<p><b>ขั้น 1 หา m:</b> จับ 2x − 1 = 0 ได้ x = 1/2 จากทฤษฎีบทตัวประกอบจะได้ P(1/2) = 0<br>"
            f"4(1/8) + m(1/4) − 11(1/2) + 6 = 0 ⇒ 1/2 − 11/2 + 6 + m/4 = 0 ⇒ 1 + m/4 = 0 ⇒ <b>m = −4</b></p>"
            f"<p><b>ขั้น 2 หาผลบวกรากทั้งหมด:</b> จาก 4x³ − 4x² − 11x + 6 = 0 ใช้สูตร Vieta ได้ −b/a = −(−4)/4 = <b>1</b> (เช็กรากจริงได้ครบ 3 ตัวคือ 1/2, 2, −3/2)</p>"
        ),
    },
    {
        "num": 5,
        "tag": "กลาง · การหารสังเคราะห์",
        "body": f"จงหาเซตคำตอบของสมการพหุนาม {m('x³ − 4x² + x + 6 = 0')}",
        "short_ans": m("{−1, 2, 3}"),
        "sol_html": (
            f"<p><b>ขั้น 1 สุ่มรากจากตัวประกอบของ 6 (±1, ±2, ±3, ±6):</b> ลอง x = −1 ⇒ (−1)³ − 4(−1)² + (−1) + 6 = 0 ✓</p>"
            f"<p><b>ขั้น 2 หารสังเคราะห์ด้วย −1:</b> สัมประสิทธิ์ 1, −4, 1, 6 → ดึง 1 ลงมา คูณ −1 บวกเรื่อยๆ ได้ผลหาร 1, −5, 6 เศษ 0</p>"
            f"<p><b>ขั้น 3 แยกตัวประกอบต่อ:</b> (x + 1)(x² − 5x + 6) = (x + 1)(x − 2)(x − 3) = 0 ⇒ เซตคำตอบคือ <b>{{−1, 2, 3}}</b></p>"
        ),
    },
    {
        "num": 6,
        "tag": "กลาง · หารด้วยพหุนามดีกรี 2",
        "body": (
            f"เมื่อนำพหุนาม {m('P(x)')} หารด้วย {m('x − 1')} เหลือเศษ {m('5')} และเมื่อหารด้วย {m('x + 2')} เหลือเศษ {m('−4')}<br>"
            f"จงหาเศษที่เหลือจากการหาร {m('P(x)')} ด้วย {m('x² + x − 2')}"
        ),
        "short_ans": m("3x + 2"),
        "sol_html": (
            f"<p><b>ขั้น 1 ตั้งสมการการหาร:</b> เพราะ x² + x − 2 = (x − 1)(x + 2) เป็นดีกรี 2 เศษจะมีดีกรีไม่เกิน 1 สมมติ R(x) = ax + b<br>"
            f"เขียนได้เป็น P(x) = (x − 1)(x + 2)Q(x) + (ax + b)</p>"
            f"<p><b>ขั้น 2 แทนค่าที่โจทย์บอก:</b> P(1) = a + b = 5 …(1) และ P(−2) = −2a + b = −4 …(2)<br>"
            f"นำ (1) − (2): 3a = 9 ⇒ a = 3 แทนใน (1) ได้ b = 2 ⇒ เศษที่เหลือคือ <b>3x + 2</b></p>"
        ),
    },
    {
        "num": 7,
        "tag": "กลาง · Vieta สมการกำลังสอง",
        "body": (
            f"กำหนดให้ {m('α')} และ {m('β')} เป็นคำตอบของสมการ {m('2x² − 6x + 3 = 0')}<br>"
            f"จงหาค่าของ {m('α² + β²')} และ {m(frac(1, 'α') + ' + ' + frac(1, 'β'))} โดยไม่ต้องหารากทีละตัว"
        ),
        "short_ans": "6 และ 2",
        "sol_html": (
            f"<p><b>ขั้น 1 ใช้สูตร Vieta:</b> จาก 2x² − 6x + 3 = 0 จะได้ α + β = −(−6)/2 = 3 และ αβ = 3/2 (เช็ก Δ = 36 − 24 = 12 > 0 เป็นรากจริงแน่นอน)</p>"
            f"<p><b>ขั้น 2 แทนค่าลงสูตร:</b> α² + β² = (α + β)² − 2αβ = 3² − 2(3/2) = 9 − 3 = <b>6</b><br>"
            f"และ 1/α + 1/β = (α + β)/(αβ) = 3 ÷ (3/2) = 3 × (2/3) = <b>2</b></p>"
        ),
    },
    {
        "num": 8,
        "tag": "ประยุกต์ · กับดักรากจริงดีกรี 4",
        "body": (
            f"จงหา<b>ผลบวกของคำตอบที่เป็นจำนวนจริงทั้งหมด</b>ของสมการ {m('x⁴ − 2x² − 16x − 15 = 0')}"
        ),
        "short_ans": m("2"),
        "sol_html": (
            f"<p><b>ระวังกับดัก</b> ห้ามรีบใช้ −b/a = 0 เพราะอาจมีรากเชิงซ้อนปนอยู่ ต้องแยกตัวประกอบเช็กก่อน</p>"
            f"<p><b>ขั้น 1 สุ่มรากและหารสังเคราะห์ (อย่าลืมใส่ 0 แทน x³!):</b> แทน x = −1 ได้ 0 และ x = 3 ได้ 0<br>"
            f"หารสังเคราะห์ 2 รอบ แยกได้เป็น (x + 1)(x − 3)(x² + 2x + 5) = 0</p>"
            f"<p><b>ขั้น 2 เช็กวงเล็บท้าย:</b> x² + 2x + 5 มี b² − 4ac = 4 − 20 = −16 < 0 → ไม่มีรากจริง ดังนั้นผลบวกรากจริงคือ (−1) + 3 = <b>2</b></p>"
        ),
    },
    {
        "num": 9,
        "tag": "A-Level · Vieta ดีกรี 3 & ทริค −P(1)",
        "body": (
            f"กำหนดให้ {m('a, b, c')} เป็นคำตอบทั้งสามของสมการ {m('x³ − 5x² + 2x + 8 = 0')}<br>"
            f"จงหาค่าของ {m('a² + b² + c²')} และ {m('(a − 1)(b − 1)(c − 1)')}"
        ),
        "short_ans": "21 และ −6",
        "sol_html": (
            f"<p><b>ขั้น 1 ดึงค่า Vieta:</b> a + b + c = 5, &nbsp;ab + bc + ca = 2, &nbsp;abc = −8<br>"
            f"จะได้ a² + b² + c² = (a + b + c)² − 2(ab + bc + ca) = 5² − 2(2) = <b>21</b></p>"
            f"<p><b>ขั้น 2 ทริคหา (a − 1)(b − 1)(c − 1):</b> จาก P(x) = (x − a)(x − b)(x − c) แทน x = 1 ได้ P(1) = −(a − 1)(b − 1)(c − 1)<br>"
            f"ดังนั้น (a − 1)(b − 1)(c − 1) = −P(1) = −(1 − 5 + 2 + 8) = <b>−6</b></p>"
        ),
    },
    {
        "num": 10,
        "tag": "A-Level / PAT 1 · สร้างพหุนามจากค่าเศษเท่ากัน",
        "body": (
            f"กำหนดให้ {m('P(x)')} เป็นพหุนามดีกรี {m('3')} ที่สอดคล้องกับ {m('P(1) = P(2) = P(3) = 4')} และ {m('P(0) = −8')}<br>"
            f"จงหาค่าของ {m('P(4)')}"
        ),
        "short_ans": m("16"),
        "sol_html": (
            f"<p><b>ขั้น 1 ตั้งรูปพหุนาม:</b> ย้าย 4 มาลบ จะเห็นว่า P(x) − 4 มีรากเป็น 1, 2, 3 ครบทั้ง 3 ตัวพอดี<br>"
            f"จึงเขียนได้เป็น P(x) − 4 = a(x − 1)(x − 2)(x − 3) ⇒ P(x) = a(x − 1)(x − 2)(x − 3) + 4</p>"
            f"<p><b>ขั้น 2 หา a และแทน x = 4:</b> แทน P(0) = −8 ⇒ a(−1)(−2)(−3) + 4 = −8 ⇒ −6a = −12 ⇒ a = 2<br>"
            f"ดังนั้น P(4) = 2(3)(2)(1) + 4 = <b>16</b></p>"
        ),
    },
]


# ==============================================================================
# PART 2 QUESTIONS (10 ข้อ)
# ==============================================================================
P2_QUESTIONS = [
    {
        "num": 1,
        "tag": "พื้นฐาน · การดำเนินการของช่วง",
        "body": (
            f"กำหนดช่วง {m('A = (−3, 4]')} และ {m('B = [1, 7)')}<br>"
            f"จงหาเซต {m('A ∩ B')} และ {m('A − B')} ในรูปช่วงจำนวนจริง"
        ),
        "short_ans": m("[1, 4] และ (−3, 1)"),
        "sol_html": (
            f"<p><b>วาดเส้นจำนวน:</b> A วิ่งจาก −3 (โปร่ง) ถึง 4 (ทึบ) ส่วน B วิ่งจาก 1 (ทึบ) ถึง 7 (โปร่ง)</p>"
            f"<p>• <b>A ∩ B (ส่วนที่ซ้อนกัน):</b> ทับกันตั้งแต่ 1 (ทึบทั้งคู่) ถึง 4 (ทึบใน A และอยู่ใน B) → ตอบ <b>[1, 4]</b><br>"
            f"• <b>A − B (เอา A ตัดส่วนที่ติด B ทิ้ง):</b> เหลือ −3 ถึง 1 แต่ 1 อยู่ใน B จึงถูกตัดออกเป็นจุดโปร่ง → ตอบ <b>(−3, 1)</b></p>"
        ),
    },
    {
        "num": 2,
        "tag": "พื้นฐาน · อสมการพหุนามกำลังสอง",
        "body": f"จงหาเซตคำตอบของอสมการ {m('2x² − 5x − 3 ≤ 0')}",
        "short_ans": m("[−" + frac(1, 2) + ", 3]"),
        "sol_html": (
            f"<p><b>ขั้น 1 แยกตัวประกอบ:</b> (2x + 1)(x − 3) ≤ 0 → ค่าวิกฤตคือ −1/2 และ 3 (จุดทึบทั้งคู่เพราะเป็น ≤)</p>"
            f"<p><b>ขั้น 2 เส้นจำนวน + − +:</b> เลือกช่วงลบ (≤ 0) ได้เซตคำตอบคือ <b>[−{frac(1, 2)}, 3]</b></p>"
        ),
    },
    {
        "num": 3,
        "tag": "กลาง · กับดักเลขชี้กำลังคู่ & จุดโดดเดี่ยว",
        "body": f"จงหาเซตคำตอบของอสมการ {m('(x − 1)²(x − 4)(x + 3) ≥ 0')}",
        "short_ans": m("(−∞, −3] ∪ {1} ∪ [4, ∞)"),
        "sol_html": (
            f"<p><b>ขั้น 1 ไล่เครื่องหมายจากขวาไปซ้าย (ค่าวิกฤต −3, 1, 4):</b> ขวาสุด (> 4) เป็น + → ผ่าน 4 สลับเป็น − → ผ่าน 1 <b>เป็นกำลังคู่ ไม่สลับ</b> ยังเป็น − → ผ่าน −3 สลับเป็น +</p>"
            f"<p><b>ขั้น 2 ระวังจุดตาย</b> เลือกช่วง + ได้ (−∞, −3] ∪ [4, ∞) <b>และห้ามลืมจุด x = 1</b> เพราะแทนแล้วได้ 0 ≥ 0 (จริง) → ตอบ <b>(−∞, −3] ∪ {{1}} ∪ [4, ∞)</b></p>"
        ),
    },
    {
        "num": 4,
        "tag": "กลาง · อสมการเศษส่วน (ห้ามคูณไขว้)",
        "body": f"จงหาเซตคำตอบของอสมการ {m(frac('2x − 1', 'x − 3') + ' ≥ 1')}",
        "short_ans": m("(−∞, −2] ∪ (3, ∞)"),
        "sol_html": (
            f"<p><b>ขั้น 1 ย้ายข้างลบกัน (ห้ามคูณไขว้ x − 3!):</b> {frac('2x − 1', 'x − 3')} − 1 ≥ 0 ⇒ {frac('(2x − 1) − (x − 3)', 'x − 3')} ≥ 0 ⇒ {frac('x + 2', 'x − 3')} ≥ 0</p>"
            f"<p><b>ขั้น 2 ลงเส้นจำนวน + − +:</b> ค่าวิกฤตคือ −2 (จุดทึบ ●) และ 3 (<b>จุดโปร่ง ○</b> เพราะตัวส่วน ≠ 0!) เลือกช่วงบวก → ตอบ <b>(−∞, −2] ∪ (3, ∞)</b></p>"
        ),
    },
    {
        "num": 5,
        "tag": "กลาง · ตัวประกอบบวกเสมอ & เศษส่วน",
        "body": (
            f"จงหา<b>ผลบวกของจำนวนเต็มทั้งหมด</b>ที่เป็นคำตอบของอสมการ {m(frac('(x² − 2x + 5)(x − 4)', 'x + 2') + ' ≤ 0')}"
        ),
        "short_ans": m("9"),
        "sol_html": (
            f"<p><b>ขั้น 1 ตัดพจน์บวกเสมอ:</b> x² − 2x + 5 = (x − 1)² + 4 > 0 เสมอ (b² − 4ac = −16 < 0, a > 0) จึงตัดทิ้งได้เลยโดยไม่กลับเครื่องหมาย</p>"
            f"<p><b>ขั้น 2 แก้ต่อ:</b> {frac('x − 4', 'x + 2')} ≤ 0 → ค่าวิกฤต −2 (จุดโปร่ง ○) และ 4 (จุดทึบ ●) → ได้ช่วง (−2, 4]<br>"
            f"จำนวนเต็มใน (−2, 4] คือ −1, 0, 1, 2, 3, 4 (ไม่เอา −2!) → ผลบวกคือ <b>9</b></p>"
        ),
    },
    {
        "num": 6,
        "tag": "พื้นฐาน · สมการค่าสัมบูรณ์ |A| = B",
        "body": f"จงหาเซตคำตอบของสมการ {m('|x + 4| = 2x − 1')}",
        "short_ans": m("{5}"),
        "sol_html": (
            f"<p><b>ขั้น 1 บังคับเงื่อนไขฝั่งขวา:</b> เพราะ |x + 4| ≥ 0 เสมอ จึงต้องมี 2x − 1 ≥ 0 ⇒ <b>x ≥ 1/2</b></p>"
            f"<p><b>ขั้น 2 แยก 2 กรณี:</b> กรณี 1: x + 4 = 2x − 1 ⇒ x = 5 (ผ่าน 5 ≥ 1/2 ✓)<br>"
            f"กรณี 2: x + 4 = −(2x − 1) ⇒ 3x = −3 ⇒ x = −1 (ไม่ผ่านเงื่อนไขเพราะฝั่งขวาเป็น −3 < 0 ✗) → ตอบ <b>{{5}}</b></p>"
        ),
    },
    {
        "num": 7,
        "tag": "กลาง · อสมการค่าสัมบูรณ์ 2 ชั้น",
        "body": f"จงหาเซตคำตอบของอสมการ {m('3 < |2x − 1| ≤ 7')}",
        "short_ans": m("[−3, −1) ∪ (2, 4]"),
        "sol_html": (
            f"<p><b>1) |2x − 1| ≤ 7 (หนีบตรงกลาง):</b> −7 ≤ 2x − 1 ≤ 7 ⇒ −6 ≤ 2x ≤ 8 ⇒ <b>−3 ≤ x ≤ 4</b></p>"
            f"<p><b>2) |2x − 1| > 3 (ถ่างออกสองข้าง):</b> 2x − 1 < −3 หรือ 2x − 1 > 3 ⇒ <b>x < −1 หรือ x > 2</b><br>"
            f"นำทั้งสองเงื่อนไขมาอินเตอร์เซกชันกัน ได้เซตคำตอบคือ <b>[−3, −1) ∪ (2, 4]</b></p>"
        ),
    },
    {
        "num": 8,
        "tag": "กลาง · อสมการค่าสัมบูรณ์ |A| < |B|",
        "body": f"จงหาเซตคำตอบของอสมการ {m('|x + 2| < |2x − 5|')}",
        "short_ans": m("(−∞, 1) ∪ (7, ∞)"),
        "sol_html": (
            f"<p><b>ขั้น 1 ยกกำลังสองแล้วแยกผลต่างกำลังสอง:</b> (x + 2)² − (2x − 5)² < 0<br>"
            f"[(x + 2) − (2x − 5)][(x + 2) + (2x − 5)] < 0 ⇒ (−x + 7)(3x − 3) < 0</p>"
            f"<p><b>ขั้น 2 ทำให้หน้า x เป็นบวก:</b> คูณ −1 และหาร 3 (กลับเครื่องหมายเป็น >) ⇒ (x − 7)(x − 1) > 0<br>"
            f"ลงเส้นจำนวน + − + เลือกช่วงบวก → เซตคำตอบคือ <b>(−∞, 1) ∪ (7, ∞)</b></p>"
        ),
    },
    {
        "num": 9,
        "tag": "A-Level · อสมการเศษส่วนค่าสัมบูรณ์",
        "body": (
            f"จงหา<b>ผลบวกของจำนวนเต็มทั้งหมด</b>ที่เป็นคำตอบของอสมการ {m('|' + frac('x + 1', 'x − 2') + '| ≥ 2')}"
        ),
        "short_ans": m("13"),
        "sol_html": (
            f"<p><b>ขั้น 1 ล็อกตัวส่วน x ≠ 2:</b> คูณ |x − 2| (บวกเสมอ) ขึ้นไปได้ |x + 1| ≥ |2x − 4|<br>"
            f"ยกกำลังสองแยกผลต่างกำลังสอง: (x + 1)² − (2x − 4)² ≥ 0 ⇒ (−x + 5)(3x − 3) ≥ 0 ⇒ (x − 5)(x − 1) ≤ 0</p>"
            f"<p><b>ขั้น 2 ตัดตัวส่วนออกแล้วรวมจำนวนเต็ม:</b> ได้ [1, 5] ลบ {{2}} = [1, 2) ∪ (2, 5]<br>"
            f"จำนวนเต็มที่เป็นคำตอบคือ 1, 3, 4, 5 (ไม่เอา 2!) → ผลบวกคือ 1 + 3 + 4 + 5 = <b>13</b></p>"
        ),
    },
    {
        "num": 10,
        "tag": "A-Level / PAT 1 · สมการกำลังสองในรูป |x − c|",
        "body": f"จงหาเซตคำตอบของสมการ {m('x² − 2x − 2|x − 1| − 7 = 0')}",
        "short_ans": m("{−3, 5}"),
        "sol_html": (
            f"<p><b>ขั้น 1 จัดกำลังสองสมบูรณ์:</b> มอง x² − 2x = (x − 1)² − 1 = |x − 1|² − 1 แทนลงไปจะได้ |x − 1|² − 2|x − 1| − 8 = 0</p>"
            f"<p><b>ขั้น 2 สมมติ u = |x − 1| ≥ 0:</b> u² − 2u − 8 = 0 ⇒ (u − 4)(u + 2) = 0 ⇒ u = 4 (ตัด u = −2 ทิ้งเพราะติดลบไม่ได้)<br>"
            f"แก้ |x − 1| = 4 ⇒ x − 1 = 4 หรือ −4 ⇒ x = 5 หรือ −3 → ตอบ <b>{{−3, 5}}</b></p>"
        ),
    },
]


# ==============================================================================
# CHAPTER SPECIFICATION
# ==============================================================================
SPEC = {
    "chapter_no": "03",
    "kicker": "คณิตศาสตร์ ม.ปลาย · บทที่ 03",
    "title_main": "ระบบจำนวนจริง",
    "title_accent": "(Real Numbers)",
    "subtitle": (
        "สรุปครบตั้งแต่โครงสร้างจำนวนจริง การแยกตัวประกอบพหุนาม ทฤษฎีบทเศษเหลือ ผลบวก–ผลคูณราก "
        "ไปจนถึงอสมการเศษส่วนและค่าสัมบูรณ์ พร้อมโจทย์ประยุกต์ 20 ข้อและเฉลยละเอียดทุกบรรทัด"
    ),
    "parts": [
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "โครงสร้างจำนวนจริง พหุนาม ทฤษฎีเศษเหลือ และการแยกตัวประกอบ",
            "toc_desc": "แผนผังจำนวนจริง • เศษเหลือ–ตัวประกอบ • การหารสังเคราะห์ • สูตร Vieta",
            "theory_pages": [
                {
                    "title": "โครงสร้างจำนวนจริง & สมบัติพื้นฐาน",
                    "toc_title": "โครงสร้างจำนวนจริงและสมบัติพื้นฐาน",
                    "toc_desc": "แผนผังจำแนกจำนวนจริง • ตรรกยะ vs อตรรกยะ • เอกลักษณ์และอินเวอร์ส",
                    "html": P1_THEORY_1,
                },
                {
                    "title": "พหุนาม ทฤษฎีบทเศษเหลือ การหารสังเคราะห์ และสูตร Vieta",
                    "toc_title": "พหุนาม ทฤษฎีเศษเหลือ–ตัวประกอบ การหารสังเคราะห์ และ Vieta",
                    "toc_desc": "หารสังเคราะห์ลดดีกรี • สูตรผลบวก–ผลคูณราก • ทริคระวังจุดพลาด A-Level",
                    "html": P1_THEORY_2,
                },
            ],
            "questions": P1_QUESTIONS,
            "ex_per_page": 3,
        },
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "ช่วง อสมการพหุนาม/เศษส่วน และค่าสัมบูรณ์",
            "toc_desc": "ช่วงจำนวนจริง • เส้นจำนวน + − + • กับดักตัวส่วน/กำลังคู่ • กฎ 4 ข้อค่าสัมบูรณ์",
            "theory_pages": [
                {
                    "title": "ช่วงและวิธีแก้อสมการพหุนาม/เศษส่วน",
                    "toc_title": "ช่วงจำนวนจริงและอสมการพหุนาม/เศษส่วน",
                    "toc_desc": "เส้นจำนวน + − + จุดโปร่ง/จุดทึบ • 3 กับดักตัวส่วนห้ามเป็น 0 และกำลังคู่",
                    "html": P2_THEORY_1,
                },
                {
                    "title": "ค่าสัมบูรณ์และกฎทอง 4 ข้อ",
                    "toc_title": "ค่าสัมบูรณ์ (Absolute Value) และกฎทอง 4 ข้อ",
                    "toc_desc": "|A| = a, |A| < a, |A| > a, |A| < |B| • วิธียกกำลังสองและตรวจเงื่อนไข",
                    "html": P2_THEORY_2,
                },
            ],
            "questions": P2_QUESTIONS,
            "ex_per_page": 3,
        },
    ],
}


if __name__ == "__main__":
    verify_all_problems()
    info = build_handout_pdf(SPEC, OUTPUT_PDF)
    print(f"BUILT: {info}")
