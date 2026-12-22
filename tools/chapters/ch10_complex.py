#!/usr/bin/env python3
"""
WannBreeze Math Handout บทที่ 10 : จำนวนเชิงซ้อน (Complex Numbers)
--------------------------------------------------------------------
- ส่วนที่ 1 : หน่วยจินตภาพ i, การบวก-คูณ-หาร, สังยุค (Conjugate) และค่าสัมบูรณ์ |z|
              (2 หน้าเนื้อหา + SVG วงจร i^n + สมบัติ 6 ข้อของ |z| + แบบฝึกหัด 10 ข้อ)
- ส่วนที่ 2 : รูปเชิงขั้ว (Polar Form), ทฤษฎีเดอมัวฟ์ (De Moivre), รากที่ n และสมการพหุนามเชิงซ้อน
              (2 หน้าเนื้อหา + SVG ระนาบเชิงซ้อน Argand + แบบฝึกหัด 10 ข้อ)
- ตรวจคำตอบครบทั้ง 20 ข้อ (+ ตัวอย่างในเนื้อหา) ด้วย Python assert (complex, cmath, Fraction) ก่อนสร้าง PDF
"""
import cmath
import math
import sys
from fractions import Fraction

sys.path.insert(0, "/Users/pongsakron/Documents/WannBreeze/tools")
from wannbreeze_handout_engine import build_handout_pdf, frac, m, sqrt

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/WannBreeze_บทที่10_จำนวนเชิงซ้อน.pdf"


def bar(expr):
    """Crisp conjugate overbar that never collides with Thai vowels."""
    return (
        '<span style="border-top:1.1px solid currentColor; padding-top:0.5px; '
        f'display:inline-block; line-height:1.05;">{expr}</span>'
    )


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL 20 PROBLEMS + WORKED EXAMPLES)
# ==============================================================================
def verify_all_answers():
    # ------------------ WORKED EXAMPLES CHECK ------------------
    # Example 1: i^43 + (2 - 3i)(1 + 2i) = -i + (8 + i) = 8
    ex1 = (1j) ** 43 + (2 - 3j) * (1 + 2j)
    assert ex1 == 8 + 0j

    # Example 2: |((3 + 4i)^2 * (1 - i)^2) / (5 - 12i)| = (25 * 2) / 13 = 50/13
    ex2 = abs(((3 + 4j) ** 2 * (1 - 1j) ** 2) / (5 - 12j))
    assert math.isclose(ex2, 50 / 13, rel_tol=1e-12)

    # Example 3: (-1 + sqrt(3)i) * 3 cis 30° = 2 cis 120° * 3 cis 30° = 6 cis 150° = -3*sqrt(3) + 3i
    z_ex3_a = -1 + math.sqrt(3) * 1j
    z_ex3_b = cmath.rect(3, math.radians(30))
    z_ex3_prod = z_ex3_a * z_ex3_b
    assert cmath.isclose(z_ex3_prod, -3 * math.sqrt(3) + 3j, abs_tol=1e-12)

    # Example 4: (sqrt(3) + i)^4 = 16 cis 120° = -8 + 8*sqrt(3)i; quadratic for 2 +- 3i is x^2 - 4x + 13
    assert cmath.isclose((math.sqrt(3) + 1j) ** 4, -8 + 8 * math.sqrt(3) * 1j, abs_tol=1e-12)
    r_ex4 = 2 + 3j
    assert r_ex4 ** 2 - 4 * r_ex4 + 13 == 0

    # ------------------ PART 1: i, OPS, CONJUGATE & |z| (10 Qs) ------------------
    # Q1: sum_{k=19}^{2569} i^k = 1
    q1_sum = sum((1j) ** (k % 4) for k in range(19, 2570))
    assert q1_sum == 1 + 0j

    # Q2: (2x + y) + (x - 3y)i = 7 - 7i => x = 2, y = 3 => x^2 + y^2 = 13
    x2, y2 = Fraction(2), Fraction(3)
    assert 2 * x2 + y2 == 7 and x2 - 3 * y2 == -7
    assert x2 ** 2 + y2 ** 2 == 13

    # Q3: z1 = 3 - 2i, z2 = -1 + 4i, w = sqrt(-9)*sqrt(-16) = (3i)(4i) = -12 => z1*z2 + w = -7 + 14i
    z1_3, z2_3 = 3 - 2j, -1 + 4j
    w_3 = (3j) * (4j)
    assert w_3 == -12 + 0j
    ans_q3 = z1_3 * z2_3 + w_3
    assert ans_q3 == -7 + 14j

    # Q4: z = (11 + 2i)/(2 - i) + (5i)/(1 + 2i) = (4 + 3i) + (2 + i) = 6 + 4i
    part_a4 = (11 + 2j) / (2 - 1j)
    part_b4 = (5j) / (1 + 2j)
    assert part_a4 == 4 + 3j and part_b4 == 2 + 1j
    ans_q4 = part_a4 + part_b4
    assert ans_q4 == 6 + 4j

    # Q5: z = (3 - 4i)^(-1) = (3 + 4i)/25 => 25(Re(z) + Im(z)) = 7
    re5 = Fraction(3, 25)
    im5 = Fraction(4, 25)
    z5 = 1 / (3 - 4j)
    assert math.isclose(z5.real, float(re5), abs_tol=1e-12)
    assert math.isclose(z5.imag, float(im5), abs_tol=1e-12)
    assert 25 * (re5 + im5) == 7

    # Q6: 2z + 3*bar(z) = 15 - 4i => z = 3 + 4i, |z| = 5
    z6 = 3 + 4j
    assert 2 * z6 + 3 * z6.conjugate() == 15 - 4j
    assert abs(z6) == 5.0

    # Q7: |((5 + 12i)*(1 + sqrt(3)i)^3) / ((3 - 4i)*(1 - i)^4)| = 26/5
    num7 = (5 + 12j) * ((1 + math.sqrt(3) * 1j) ** 3)
    den7 = (3 - 4j) * ((1 - 1j) ** 4)
    mod7_exact = Fraction(13 * (2 ** 3), 5 * (2 ** 2))
    assert mod7_exact == Fraction(26, 5)
    assert math.isclose(abs(num7 / den7), float(mod7_exact), rel_tol=1e-12)

    # Q8: |z1| = 4, |z2| = 7, |z1 + z2| = 9 => |z1 - z2| = 7
    # Verify parallelogram law AND construct explicit (z1, z2)
    diff8_sq = 2 * (4 ** 2 + 7 ** 2) - 9 ** 2
    assert diff8_sq == 49 and math.isqrt(diff8_sq) == 7
    z1_8 = 4 + 0j
    z2_8 = 2 + math.sqrt(45) * 1j
    assert math.isclose(abs(z1_8), 4.0) and math.isclose(abs(z2_8), 7.0)
    assert math.isclose(abs(z1_8 + z2_8), 9.0) and math.isclose(abs(z1_8 - z2_8), 7.0)

    # Q9: |z - 3 - 4i| = 2 => max|z| = 7, min|z| = 3 => product = 21
    center9 = 3 + 4j
    d9 = abs(center9)
    assert d9 == 5.0
    max9, min9 = int(d9) + 2, int(d9) - 2
    assert (max9, min9) == (7, 3) and max9 * min9 == 21
    # Check extreme points lie on circle |z - (3+4i)| = 2
    z9_max = center9 + 2 * (center9 / d9)
    z9_min = center9 - 2 * (center9 / d9)
    assert math.isclose(abs(z9_max - center9), 2.0) and math.isclose(abs(z9_max), 7.0)
    assert math.isclose(abs(z9_min - center9), 2.0) and math.isclose(abs(z9_min), 3.0)

    # Q10: bar(z) = 25/z, z + bar(z) = 6, Im(z) > 0 => z = 3 + 4i => z^2 = -7 + 24i
    z10 = 3 + 4j
    assert z10.conjugate() == 25 / z10
    assert z10 + z10.conjugate() == 6 + 0j
    assert z10.imag > 0
    assert z10 ** 2 == -7 + 24j

    # ------------------ PART 2: POLAR, DE MOIVRE, ROOTS & POLYNOMIALS (10 Qs) ------------------
    # Q1: -sqrt(3) + i = 2 cis 150°
    z_p2_1 = -math.sqrt(3) + 1j
    r_p2_1, phi_p2_1 = cmath.polar(z_p2_1)
    deg_p2_1 = math.degrees(phi_p2_1) % 360
    assert math.isclose(r_p2_1, 2.0, abs_tol=1e-12) and math.isclose(deg_p2_1, 150.0, abs_tol=1e-12)
    assert cmath.isclose(cmath.rect(2, math.radians(150)), z_p2_1, abs_tol=1e-12)

    # Q2: 4 cis 315° = 2*sqrt(2) - 2*sqrt(2)i
    z_p2_2 = cmath.rect(4, math.radians(315))
    assert cmath.isclose(z_p2_2, 2 * math.sqrt(2) - 2 * math.sqrt(2) * 1j, abs_tol=1e-12)

    # Q3: (8 cis 170°) / (2 cis 50°) = 4 cis 120° = -2 + 2*sqrt(3)i
    z1_p2_3 = cmath.rect(8, math.radians(170))
    z2_p2_3 = cmath.rect(2, math.radians(50))
    assert cmath.isclose(z1_p2_3 / z2_p2_3, -2 + 2 * math.sqrt(3) * 1j, abs_tol=1e-12)

    # Q4: (1 - sqrt(3)i)^5 = 32 cis 60° = 16 + 16*sqrt(3)i
    z_p2_4 = (1 - math.sqrt(3) * 1j) ** 5
    assert cmath.isclose(z_p2_4, 16 + 16 * math.sqrt(3) * 1j, abs_tol=1e-12)

    # Q5: (1 + i)^8 / (sqrt(3) + i)^3 = 16 / (8i) = -2i
    z_p2_5 = ((1 + 1j) ** 8) / ((math.sqrt(3) + 1j) ** 3)
    assert cmath.isclose(z_p2_5, -2j, abs_tol=1e-12)

    # Q6: Square roots of 5 - 12i are +(3 - 2i) and -(3 - 2i) = -3 + 2i
    r6_a, r6_b = 3 - 2j, -3 + 2j
    assert r6_a ** 2 == 5 - 12j and r6_b ** 2 == 5 - 12j and r6_a + r6_b == 0

    # Q7: Cube roots of -8i are 2i, -sqrt(3) - i, sqrt(3) - i
    roots7 = [2j, -math.sqrt(3) - 1j, math.sqrt(3) - 1j]
    for rk in roots7:
        assert cmath.isclose(rk ** 3, -8j, abs_tol=1e-12)
    assert cmath.isclose(sum(roots7), 0j, abs_tol=1e-12)

    # Q8: 4th roots of -16 form a square of diagonal 4 => area = 8
    roots8 = [cmath.rect(2, math.radians(45 + 90 * k)) for k in range(4)]
    for rk in roots8:
        assert cmath.isclose(rk ** 4, -16 + 0j, abs_tol=1e-12)
    side8 = abs(roots8[1] - roots8[0])
    area8 = side8 ** 2
    assert math.isclose(area8, 8.0, abs_tol=1e-12)

    # Q9: x^3 + ax^2 + bx - 26 = 0 (real a, b), root 2 + 3i => a = -6, b = 21 => a + b = 15
    a9, b9 = -6, 21
    for r in [2 + 3j, 2 - 3j, 2 + 0j]:
        assert r ** 3 + a9 * (r ** 2) + b9 * r - 26 == 0
    assert a9 + b9 == 15

    # Q10: P(x) = x^4 - 6x^3 + 34x^2 - 54x + 225, root 3 + 4i
    # Roots are 3+4i, 3-4i, 3i, -3i => sum of |root| = 5 + 5 + 3 + 3 = 16
    roots10 = [3 + 4j, 3 - 4j, 3j, -3j]
    for r in roots10:
        val = r ** 4 - 6 * (r ** 3) + 34 * (r ** 2) - 54 * r + 225
        assert val == 0
    # Verify Vieta product & sum to guarantee no other roots
    assert sum(roots10) == 6
    prod10 = 1
    for r in roots10:
        prod10 *= r
    assert prod10 == 225
    assert sum(int(round(abs(r))) for r in roots10) == 16

    print("MATH CHECK PASSED: All 20 problems + 4 worked examples verified!")


# ==============================================================================
# 2. CRISP INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE, ZERO OVERLAP)
# ==============================================================================
SVG_I_CYCLE = """
<svg viewBox="0 0 620 128" width="100%" height="122" xmlns="http://www.w3.org/2000/svg"
     style="display:block; margin: 2px auto 6px auto;">
  <defs>
    <marker id="arrP" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#EC74A8"/>
    </marker>
    <marker id="arrB" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#3B9EE3"/>
    </marker>
  </defs>

  <rect x="2" y="2" width="616" height="124" rx="11" fill="#FAFBFD" stroke="#D9E8F7" stroke-width="1.3"/>

  <!-- Top Remainder Labels -->
  <text x="100" y="21" text-anchor="middle" font-size="11" font-weight="700" fill="#BE3B78">หาร 4 เหลือเศษ 1</text>
  <text x="240" y="21" text-anchor="middle" font-size="11" font-weight="700" fill="#256BA8">หาร 4 เหลือเศษ 2</text>
  <text x="380" y="21" text-anchor="middle" font-size="11" font-weight="700" fill="#BE3B78">หาร 4 เหลือเศษ 3</text>
  <text x="520" y="21" text-anchor="middle" font-size="11" font-weight="700" fill="#256BA8">หาร 4 ลงตัว (เศษ 0)</text>

  <!-- Step Arrows -->
  <line x1="128" y1="56" x2="208" y2="56" stroke="#3B9EE3" stroke-width="2" marker-end="url(#arrB)"/>
  <text x="168" y="48" text-anchor="middle" font-size="10.5" font-weight="700" fill="#256BA8">× i</text>

  <line x1="268" y1="56" x2="348" y2="56" stroke="#EC74A8" stroke-width="2" marker-end="url(#arrP)"/>
  <text x="308" y="48" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">× i</text>

  <line x1="408" y1="56" x2="488" y2="56" stroke="#3B9EE3" stroke-width="2" marker-end="url(#arrB)"/>
  <text x="448" y="48" text-anchor="middle" font-size="10.5" font-weight="700" fill="#256BA8">× i</text>

  <!-- 4 Nodes -->
  <circle cx="100" cy="56" r="25" fill="#FFF0F6" stroke="#EC74A8" stroke-width="2.2"/>
  <text x="100" y="61" text-anchor="middle" font-size="14" font-weight="800" fill="#BE3B78">i¹ = i</text>

  <circle cx="240" cy="56" r="25" fill="#EEF8FF" stroke="#3B9EE3" stroke-width="2.2"/>
  <text x="240" y="61" text-anchor="middle" font-size="13.5" font-weight="800" fill="#256BA8">i² = −1</text>

  <circle cx="380" cy="56" r="25" fill="#FFF0F6" stroke="#EC74A8" stroke-width="2.2"/>
  <text x="380" y="61" text-anchor="middle" font-size="13.5" font-weight="800" fill="#BE3B78">i³ = −i</text>

  <circle cx="520" cy="56" r="25" fill="#EEF8FF" stroke="#3B9EE3" stroke-width="2.2"/>
  <text x="520" y="61" text-anchor="middle" font-size="14" font-weight="800" fill="#256BA8">i⁴ = 1</text>

  <!-- Return Loop Arrow -->
  <path d="M 520 83 L 520 104 Q 520 112 510 112 L 110 112 Q 100 112 100 104 L 100 87"
        fill="none" stroke="#EC74A8" stroke-width="1.9" stroke-dasharray="5 3" marker-end="url(#arrP)"/>

  <!-- Center Pill on Return Path -->
  <rect x="160" y="99" width="300" height="22" rx="11" fill="#FFF0F6" stroke="#F7C2DA" stroke-width="1.2"/>
  <text x="310" y="114" text-anchor="middle" font-size="10.8" font-weight="700" fill="#BE3B78">
    วนซ้ำทุก 4 ตัว · และ 4 ตัวติดกันบวกกันได้ 0 เสมอ
  </text>
</svg>
"""

SVG_ARGAND_POLAR = """
<svg viewBox="0 0 640 206" width="100%" height="198" xmlns="http://www.w3.org/2000/svg"
     style="display:block; margin: 2px auto 7px auto;">
  <defs>
    <marker id="arrAx" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#94A3B8"/>
    </marker>
    <marker id="arrVec" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#E05A9A"/>
    </marker>
    <linearGradient id="vecGrad" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#3B9EE3"/>
      <stop offset="100%" stop-color="#E05A9A"/>
    </linearGradient>
  </defs>

  <!-- ============ LEFT PANEL: ARGAND PLANE ============ -->
  <rect x="4" y="4" width="382" height="198" rx="11" fill="#FAFBFD" stroke="#D9E8F7" stroke-width="1.3"/>
  <rect x="65" y="11" width="260" height="21" rx="10" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="195" y="25" text-anchor="middle" font-size="11.2" font-weight="700" fill="#256BA8">
    ระนาบเชิงซ้อน (Argand Plane) : z = a + bi
  </text>

  <!-- Subtle Right-Triangle Fill -->
  <polygon points="90,162 268,162 268,66" fill="rgba(91,182,240,0.08)"/>

  <!-- Axes -->
  <line x1="36" y1="162" x2="366" y2="162" stroke="#94A3B8" stroke-width="1.4" marker-end="url(#arrAx)"/>
  <line x1="90" y1="188" x2="90" y2="42" stroke="#94A3B8" stroke-width="1.4" marker-end="url(#arrAx)"/>
  <text x="330" y="180" text-anchor="middle" font-size="10.5" font-weight="600" fill="#475569">แกนจริง (Re)</text>
  <text x="100" y="48" font-size="10.5" font-weight="600" fill="#475569">แกนจินตภาพ (Im)</text>
  <text x="77" y="176" font-size="10.5" font-weight="600" fill="#64748B">O</text>

  <!-- Legs a and b -->
  <line x1="90" y1="162" x2="268" y2="162" stroke="#3B9EE3" stroke-width="2.7"/>
  <line x1="268" y1="162" x2="268" y2="66" stroke="#E05A9A" stroke-width="2.5" stroke-dasharray="5 3"/>
  <polyline points="256,162 256,150 268,150" fill="none" stroke="#64748B" stroke-width="1.3"/>

  <!-- Angle Arc θ (radius 44 from O(90,162), angle 28.34 deg) -->
  <path d="M 134 162 A 44 44 0 0 0 128.7 141.1" fill="none" stroke="#EC74A8" stroke-width="2.1"/>
  <text x="145" y="155" font-size="12.5" font-weight="800" fill="#C94584">θ</text>

  <!-- Radius Vector r = |z| -->
  <line x1="90" y1="162" x2="262" y2="69" stroke="url(#vecGrad)" stroke-width="3" stroke-linecap="round" marker-end="url(#arrVec)"/>

  <!-- Point z = a + bi -->
  <circle cx="268" cy="66" r="4.8" fill="#E05A9A" stroke="#FFFFFF" stroke-width="1.6"/>
  <circle cx="90" cy="162" r="3" fill="#254B73"/>

  <!-- Clean Non-overlapping Labels -->
  <text x="279" y="61" font-size="12" font-weight="800" fill="#BE3B78">z = a + bi</text>
  <text x="279" y="75" font-size="10.5" font-weight="600" fill="#475569">พิกัด (a, b)</text>

  <rect x="98" y="66" width="122" height="21" rx="10" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="159" y="80" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">r = |z| = √(a² + b²)</text>

  <text x="179" y="179" text-anchor="middle" font-size="11.2" font-weight="700" fill="#256BA8">a = r cos θ</text>
  <text x="278" y="119" font-size="11.2" font-weight="700" fill="#C94584">b = r sin θ</text>

  <!-- ============ RIGHT PANEL: 4-QUADRANT ANGLE GUIDE ============ -->
  <rect x="396" y="4" width="240" height="198" rx="11" fill="#FFF9FC" stroke="#F6D2E4" stroke-width="1.3"/>
  <rect x="424" y="11" width="184" height="21" rx="10" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="516" y="25" text-anchor="middle" font-size="11" font-weight="700" fill="#BE3B78">ทริคหามุม θ ทั้ง 4 จตุภาค</text>

  <!-- Crosshair -->
  <line x1="406" y1="112" x2="626" y2="112" stroke="#CBD5E1" stroke-width="1.3"/>
  <line x1="516" y1="40" x2="516" y2="180" stroke="#CBD5E1" stroke-width="1.3"/>

  <!-- Q2 (Top-Left) -->
  <rect x="408" y="44" width="100" height="60" rx="8" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="458" y="60" text-anchor="middle" font-size="10.5" font-weight="700" fill="#64748B">Q2 (−, +)</text>
  <text x="458" y="78" text-anchor="middle" font-size="12" font-weight="800" fill="#BE3B78">θ = 180° − α</text>
  <text x="458" y="94" text-anchor="middle" font-size="9.3" fill="#64748B">90° &lt; θ &lt; 180°</text>

  <!-- Q1 (Top-Right) -->
  <rect x="524" y="44" width="100" height="60" rx="8" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="574" y="60" text-anchor="middle" font-size="10.5" font-weight="700" fill="#64748B">Q1 (+, +)</text>
  <text x="574" y="78" text-anchor="middle" font-size="12" font-weight="800" fill="#256BA8">θ = α</text>
  <text x="574" y="94" text-anchor="middle" font-size="9.3" fill="#64748B">0° &lt; θ &lt; 90°</text>

  <!-- Q3 (Bottom-Left) -->
  <rect x="408" y="120" width="100" height="60" rx="8" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="458" y="136" text-anchor="middle" font-size="10.5" font-weight="700" fill="#64748B">Q3 (−, −)</text>
  <text x="458" y="154" text-anchor="middle" font-size="12" font-weight="800" fill="#256BA8">θ = 180° + α</text>
  <text x="458" y="170" text-anchor="middle" font-size="9.3" fill="#64748B">180° &lt; θ &lt; 270°</text>

  <!-- Q4 (Bottom-Right) -->
  <rect x="524" y="120" width="100" height="60" rx="8" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="574" y="136" text-anchor="middle" font-size="10.5" font-weight="700" fill="#64748B">Q4 (+, −)</text>
  <text x="574" y="154" text-anchor="middle" font-size="12" font-weight="800" fill="#BE3B78">θ = 360° − α</text>
  <text x="574" y="170" text-anchor="middle" font-size="9.3" fill="#64748B">270° &lt; θ &lt; 360°</text>

  <text x="516" y="195" text-anchor="middle" font-size="9.8" font-weight="600" fill="#334155">
    หามุมอ้างอิง α จาก tan α = |b/a| แล้วลงจตุภาค
  </text>
</svg>
"""


# ==============================================================================
# 3. THEORY PAGES (HUMAN-FRIENDLY THAI, CLEANLY SIZED PER A4 PAGE)
# ==============================================================================
P1_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
  <h2 class="ch-title">หน่วยจินตภาพ {m('i')}, วงจร {m('iⁿ')} และการบวก–ลบ–คูณ</h2>
  <p class="ch-lead">เมื่อก่อนเราเคยถูกสอนว่า "ในรูทห้ามติดลบ" แต่วันนี้เราจะปลดล็อกโลกใหม่ด้วยพระเอกชื่อ <b>{m('i')}</b> ที่ทำให้สมการ {m('x² + 1 = 0')} มีคำตอบได้</p>
</div>

<div class="formula-hero">
  <div class="fh-eq">{m('i = ' + sqrt('−1'))}<br><span style="font-size:15px; color:#C94584;">{m('i² = −1')}</span></div>
  <div class="fh-meta">
    <b>รูปมาตรฐานของจำนวนเชิงซ้อน:</b> {m('z = a + bi')} (โดย {m('a, b ∈ ℝ')})<br>
    • <b>ส่วนจริง</b> {m('Re(z) = a')} (ตัวที่ไม่มี {m('i')}) &nbsp;|&nbsp; <b>ส่วนจินตภาพ</b> {m('Im(z) = b')} (เลขหน้า {m('i')} <b>ไม่เอา {m('i')} มาด้วย</b>)
    <div class="fh-note">★ ทริคจำง่าย: ให้มอง i เหมือนตัวแปร x ตอนบวกลบคูณ แต่พอเจอ i² เมื่อไหร่ ให้รีบเปลี่ยนเป็น −1 ทันที</div>
  </div>
</div>

<h3 class="sub-h3">1. วงจรการยกกำลังของ {m('i')} (เอาเลขชี้กำลังหารด้วย 4 ดูแค่ "เศษ")</h3>
{SVG_I_CYCLE}

<h3 class="sub-h3">2. การเท่ากัน และ การบวก–ลบ–คูณ (ใช้เซนส์พหุนามได้เลย)</h3>
<div class="three-col">
  <div class="mini-rule">
    <span class="mr-badge">การเท่ากัน</span>
    <div class="mr-title">จริงเท่าจริง · จินตภาพเท่าจินตภาพ</div>
    <p>{m('a + bi = c + di')}<br>ก็ต่อเมื่อ <b>{m('a = c')}</b> และ <b>{m('b = d')}</b><br>
    <span style="color:#64748B;">(แยกเทียบ 2 สมการได้เลย)</span></p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">การบวก – ลบ</span>
    <div class="mr-title">รวมพวกเดียวกัน</div>
    <p>{m('(a + bi) ± (c + di)')}<br>{m('= (a ± c) + (b ± d)i')}<br>
    <span style="color:#64748B;">จริงบวกจริง · หน้า i บวกหน้า i</span></p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">การคูณ</span>
    <div class="mr-title">กระจายปกติ แล้วแทน {m('i² = −1')}</div>
    <p>{m('(a + bi)(c + di)')}<br>{m('= (ac − bd) + (ad + bc)i')}<br>
    <span style="color:#64748B;">ไม่ต้องท่องสูตร แค่กระจาย 4 คู่</span></p>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก (จุดพลาดอันดับ 1 ของบทนี้)</b><br>
  1) ถ้า {m('z = 3 − 5i')} แล้ว {m('Im(z) = −5')} (<b>ห้ามตอบ −5i</b> เพราะส่วนจินตภาพคือจำนวนจริงหน้า {m('i')}!)<br>
  2) {m(sqrt('−4') + ' · ' + sqrt('−9') + ' ≠ ' + sqrt('(−4)(−9)') + ' = 6')} — <b>ผิดทันที</b> ต้องดึง {m('i')} ออกมาก่อนเสมอ: {m('(2i)(3i) = 6i² = −6')}
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 1 · รวมมิตรกำลังของ i + การคูณ</div>
  <p class="ex-q">จงหาค่าของ {m('i⁴³ + (2 − 3i)(1 + 2i)')} ในรูป {m('a + bi')}</p>
  <div class="ex-sol">
    <b>ขั้นที่ 1:</b> หา {m('i⁴³')} → เอา {m('43 ÷ 4')} ได้ {m('10')} <b>เหลือเศษ 3</b> ⇒ {m('i⁴³ = i³ = −i')}<br>
    <b>ขั้นที่ 2:</b> กระจาย {m('(2 − 3i)(1 + 2i) = 2 + 4i − 3i − 6i² = 2 + i − 6(−1) = 8 + i')}<br>
    <b>ขั้นที่ 3:</b> จับบวกกัน: {m('(−i) + (8 + i) = 8 + 0i = 8')}<br>
    <span class="ans-highlight">ตอบ: 8 (เป็นจำนวนจริงแท้ๆ เพราะส่วนจินตภาพตัดกันหมด)</span>
  </div>
</div>
"""

P1_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 2/2</div>
  <h2 class="ch-title">สังยุค (Conjugate), การหาร และสมบัติ 6 ข้อของค่าสัมบูรณ์ {m('|z|')}</h2>
  <p class="ch-lead">สองเครื่องมือที่ทำให้เรา "หารจำนวนเชิงซ้อนได้ใน 2 บรรทัด" และ "หาขนาดของก้อนยกกำลังโหดๆ ได้โดยไม่ต้องกระจาย"</p>
</div>

<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">สังยุค (Conjugate)</span>
    <div class="mr-title">สลับเครื่องหมาย "เฉพาะหน้า {m('i')}" → {m(bar('z'))}</div>
    <p>ถ้า {m('z = a + bi')} แล้ว <b>{m(bar('z') + ' = a − bi')}</b><br>
    • ไม้ตาย: {m('z · ' + bar('z') + ' = (a + bi)(a − bi) = a² + b²')} (ได้จำนวนจริงทันที)<br>
    • บาร์กระจายได้ทุกเครื่องหมาย: {m(bar('z₁ ± z₂') + ' = ' + bar('z₁') + ' ± ' + bar('z₂'))}, {m(bar('z₁z₂') + ' = ' + bar('z₁') + bar('z₂'))}, {m(bar('zⁿ') + ' = (' + bar('z') + ')ⁿ')}</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">การหาร &amp; อินเวอร์ส z⁻¹</span>
    <div class="mr-title">ทริค "คูณคอนจูเกตของตัวส่วน บน–ล่าง"</div>
    <p>กฎเหล็ก: <b>ตัวส่วนห้ามติด {m('i')}!</b> ให้คูณด้วยสังยุคของตัวส่วนทั้งเศษและส่วน:<br>
    {m(frac('w', 'z') + ' = ' + frac('w · ' + bar('z'), 'z · ' + bar('z')) + ' = ' + frac('w · ' + bar('z'), 'a² + b²'))} &nbsp;และ&nbsp; {m('z⁻¹ = ' + frac(bar('z'), '|z|²'))}</p>
  </div>
</div>

<div class="formula-hero">
  <div class="fh-eq">{m('|z| = ' + sqrt('a² + b²'))}</div>
  <div class="fh-meta">
    <b>ค่าสัมบูรณ์ (Modulus):</b> คือ <b>"ระยะทางจากจุดกำเนิด (0, 0) ไปยังจุด (a, b)"</b> (พีทาโกรัส)<br>
    • เลขคู่สามเหลี่ยมยอดฮิตที่ควรจำให้ขึ้นใจ: <b>3–4–5</b>, <b>5–12–13</b>, <b>8–15–17</b>, <b>1–1–{m(sqrt('2'))}</b>, <b>1–{m(sqrt('3'))}–2</b>
    <div class="fh-note">★ ระวัง ตอนคิด |a + bi| เอาแค่เลข a และ b มายกกำลังสองบวกกัน ห้ามเอา i เข้าไปยกกำลังสองด้วยเด็ดขาด</div>
  </div>
</div>

<h3 class="sub-h3">สมบัติทองคำ 6 ข้อของสังยุคและ {m('|z|')} (ออกสอบ A-Level ทุกปี)</h3>
<table class="clean-table">
  <thead>
    <tr>
      <th style="width:8%;">ข้อ</th>
      <th style="width:36%;">สูตรที่ต้องแม่น</th>
      <th style="width:56%;">ใช้ตอนไหน</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>1</b></td>
      <td>{m('z · ' + bar('z') + ' = |z|²')}</td>
      <td style="text-align:left;"><b>สูตรจักรวาล</b> เปลี่ยนกำลังสองของขนาดให้เป็นการคูณสังยุค เพื่อกระจายพีชคณิตได้</td>
    </tr>
    <tr>
      <td><b>2</b></td>
      <td>{m('|z₁ · z₂| = |z₁| · |z₂|')}</td>
      <td style="text-align:left;">คูณกันก่อนแล้วใส่ขนาด = <b>แยกหาขนาดทีละก้อนแล้วค่อยคูณ</b> (ไวกว่ามาก)</td>
    </tr>
    <tr>
      <td><b>3</b></td>
      <td>{m('|' + frac('z₁', 'z₂') + '| = ' + frac('|z₁|', '|z₂|'))}</td>
      <td style="text-align:left;">หารกันอยู่ก็ <b>แยกหาขนาดเศษกับส่วนได้เลย</b> ไม่ต้องคูณคอนจูเกตให้เสียเวลา</td>
    </tr>
    <tr>
      <td><b>4</b></td>
      <td>{m('|zⁿ| = |z|ⁿ')}</td>
      <td style="text-align:left;">ยกกำลังเป็นสิบเป็นร้อยก็ <b>หาขนาดก่อนแล้วยกกำลังทีหลัง</b> จบใน 5 วินาที</td>
    </tr>
    <tr>
      <td><b>5</b></td>
      <td>{m('|' + bar('z') + '| = |z| = |−z|')}</td>
      <td style="text-align:left;">สะท้อนข้ามแกนหรือกลับทิศ ระยะทางจากจุดกำเนิดยังคงเท่าเดิม</td>
    </tr>
    <tr>
      <td><b>6</b></td>
      <td>{m('z + ' + bar('z') + ' = 2Re(z)')} &nbsp;|&nbsp; {m('z − ' + bar('z') + ' = 2i·Im(z)')}</td>
      <td style="text-align:left;">เจอบวกสังยุค = เหลือ 2 เท่าส่วนจริง · เจอลบสังยุค = เหลือ 2i เท่าส่วนจินตภาพ</td>
    </tr>
  </tbody>
</table>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 2 · ใช้สมบัติ |z| หาคำตอบใน 2 บรรทัด (ไม่ต้องกระจายเลย)</div>
  <p class="ex-q">จงหาค่าสัมบูรณ์ของ {m('z = ' + frac('(3 + 4i)² · (1 − i)²', '5 − 12i'))}</p>
  <div class="ex-sol">
    กระจายค่าสัมบูรณ์เข้าเศษ–ส่วนและดึงเลขชี้กำลังออกมานอก {m('|·|')}:<br>
    {m('|z| = ' + frac('|3 + 4i|² · |1 − i|²', '|5 − 12i|') + ' = ' + frac('5² · (' + sqrt('2') + ')²', '13') + ' = ' + frac('25 × 2', '13') + ' = ' + frac('50', '13'))}
    &nbsp;<span class="ans-highlight">ตอบ: {m(frac('50', '13'))}</span>
  </div>
</div>

<div class="tip-card">
  <div class="tip-title">ทริคลับจากสมบัติข้อ 1 : กฎสี่เหลี่ยมด้านขนาน (ออกสอบบ่อยมาก)</div>
  <p>จาก {m('|z₁ ± z₂|² = (z₁ ± z₂)(' + bar('z₁') + ' ± ' + bar('z₂') + ') = |z₁|² ± (z₁' + bar('z₂') + ' + ' + bar('z₁') + 'z₂) + |z₂|²')} เมื่อจับสองสมการบวกกัน พจน์กลางตัดหมดเกลี้ยง ได้สูตรลัด:<br>
  <b>{m('|z₁ + z₂|² + |z₁ − z₂|² = 2(|z₁|² + |z₂|²)')}</b> รู้ 3 ตัว หาตัวที่ 4 ได้ทันที</p>
</div>
"""

P2_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
  <h2 class="ch-title">ระนาบเชิงซ้อน (Argand) และรูปเชิงขั้ว (Polar Form)</h2>
  <p class="ch-lead">แทนที่จะบอกตำแหน่งจุดด้วย "เดินขวา {m('a')} ก้าว ขึ้น {m('b')} ก้าว" เราเปลี่ยนมาบอกแบบเรดาร์: <b>"ระยะห่าง {m('r')} หน่วย หันทำมุม {m('θ')} องศา"</b></p>
</div>

{SVG_ARGAND_POLAR}

<div class="formula-hero">
  <div class="fh-eq">{m('z = r(cos θ + i sin θ)')}<br><span style="font-size:14px; color:#256BA8;">เขียนย่อเท่ๆ ว่า {m('r cis θ')}</span></div>
  <div class="fh-meta">
    <b>วิธีแปลงจาก {m('a + bi')} → รูปเชิงขั้ว {m('r cis θ')} (ทำ 2 ขั้นเท่านั้น):</b><br>
    1) หาความยาวรัศมี: {m('r = |z| = ' + sqrt('a² + b²'))}<br>
    2) หามุม {m('θ')} (อาร์กิวเมนต์): หามุมแหลม {m('α')} จาก {m('tan α = |' + frac('b', 'a') + '|')} แล้วค่อยวางลงจตุภาคของจุด {m('(a, b)')}
    <div class="fh-note">★ มุมพิเศษบนแกน: (+จริง) = 0°, (+จินตภาพ) = 90°, (−จริง) = 180°, (−จินตภาพ) = 270°</div>
  </div>
</div>

<h3 class="sub-h3">ทำไมต้องเรียนรูปเชิงขั้ว? เพราะ "คูณ–หาร" ง่ายขึ้น 10 เท่า</h3>
<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">การคูณรูปเชิงขั้ว</span>
    <div class="mr-title">"รัศมีจับคูณ · มุมจับบวก"</div>
    <p>ถ้า {m('z₁ = r₁ cis θ₁')} และ {m('z₂ = r₂ cis θ₂')}<br>
    <b>{m('z₁ · z₂ = (r₁r₂) cis(θ₁ + θ₂)')}</b><br>
    <span style="color:#64748B;">ความหมายเรขาคณิต: ยืดความยาวเป็น {m('r₂')} เท่า แล้วหมุนทวนเข็มเพิ่ม {m('θ₂')}</span></p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">การหารรูปเชิงขั้ว</span>
    <div class="mr-title">"รัศมีจับหาร · มุมจับลบ"</div>
    <p>ถ้า {m('z₂ ≠ 0')} จะได้ทันทีว่า<br>
    <b>{m(frac('z₁', 'z₂') + ' = ' + frac('r₁', 'r₂') + ' cis(θ₁ − θ₂)')}</b><br>
    <span style="color:#64748B;">ถ้ามุมติดลบ ให้บวก {m('360°')} เข้าไปจนอยู่ในช่วง {m('[0°, 360°)')}</span></p>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก</b> หลายคนเจอ {m('z = −1 − i')} แล้วคิดแค่ {m('tan θ = ' + frac('−1', '−1') + ' = 1')} เลยเผลอตอบ {m('θ = 45°')} (ผิดเต็มๆ)
  เพราะจุด {m('(−1, −1)')} อยู่ <b>จตุภาคที่ 3</b> มุมที่ถูกต้องคือ {m('180° + 45° = 225°')} — จำไว้ว่า <b>"เช็กจตุภาคก่อนตอบมุมเสมอ"</b>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 3 · แปลงเป็นรูปเชิงขั้ว แล้วคูณกันแบบสายฟ้าแลบ</div>
  <p class="ex-q">กำหนดให้ {m('z₁ = −1 + ' + sqrt('3') + 'i')} และ {m('z₂ = 3(cos 30° + i sin 30°)')} จงหา {m('z₁ · z₂')} ในรูป {m('a + bi')}</p>
  <div class="ex-sol">
    <b>ขั้นที่ 1:</b> แปลง {m('z₁ = −1 + ' + sqrt('3') + 'i')} (จุดอยู่ <b>Q2</b>): {m('r₁ = ' + sqrt('(−1)² + (' + sqrt('3') + ')²') + ' = 2')}, {m('tan α = ' + sqrt('3') + ' ⇒ α = 60°')} ⇒ ใน Q2 ได้ {m('θ₁ = 180° − 60° = 120°')} ดังนั้น {m('z₁ = 2 cis 120°')}<br>
    <b>ขั้นที่ 2:</b> คูณแบบเชิงขั้ว: {m('z₁ · z₂ = (2 × 3) cis(120° + 30°) = 6 cis 150° = 6(−' + frac(sqrt('3'), '2') + ' + ' + frac('1', '2') + 'i) = −3' + sqrt('3') + ' + 3i')}
    &nbsp;<span class="ans-highlight">ตอบ: {m('−3' + sqrt('3') + ' + 3i')}</span>
  </div>
</div>
"""

P2_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 2/2</div>
  <h2 class="ch-title">ทฤษฎีเดอมัวฟ์ (De Moivre), รากที่ {m('n')} และสมการพหุนามเชิงซ้อน</h2>
  <p class="ch-lead">ปลดล็อกท่าไม้ตายยกกำลังร้อย ถอดรากที่ {m('n')} ให้ครบทุกตัว และแก้สมการพหุนามดีกรี 3–4 ด้วย "สมบัติรากสังยุคมาเป็นคู่"</p>
</div>

<div class="formula-hero">
  <div class="fh-eq">{m('zⁿ = rⁿ cis(nθ)')}</div>
  <div class="fh-meta">
    <b>ทฤษฎีบทของเดอมัวฟ์ (De Moivre's Theorem):</b> สำหรับทุกจำนวนเต็ม {m('n')}<br>
    <b>ความหมาย:</b> "ยกกำลัง {m('n')} = <b>รัศมียกกำลัง {m('n')} · มุมจับคูณ {m('n')}</b>" — เช่น {m('(r cis θ)⁸ = r⁸ cis(8θ)')}<br>
    <div class="fh-note">★ ถ้ามุม nθ เกิน 360° ให้เอา 360° หารออกแล้วใช้แค่เศษมุม (หมุนครบรอบกลับมาที่เดิม)</div>
  </div>
</div>

<h3 class="sub-h3">1. การหารากที่ {m('n')} ของจำนวนเชิงซ้อน {m('z = r cis θ')} (มีครบ {m('n')} คำตอบเสมอ)</h3>
<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">สูตรรากที่ n (k = 0, 1, …, n − 1)</span>
    <div class="mr-title">{m('w<sub>k</sub> = r<sup>1/n</sup> cis(' + frac('θ + 360°k', 'n') + ')')}</div>
    <p><b>ทริคคิดไว 2 สเต็ป:</b><br>
    1) หารากตัวแรก ({m('k = 0')}): ถอดรูทที่ {m('n')} ของ {m('r')} แล้วเอามุม <b>หาร {m('n')}</b><br>
    2) ตัวถัดๆ ไป <b>บวกมุมเพิ่มทีละ {m(frac('360°', 'n'))}</b> ไปเรื่อยๆ จนครบ {m('n')} ตัว</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">สมบัติเรขาคณิตสุดเจ๋ง (ออกสอบบ่อย)</span>
    <div class="mr-title">เรียงตัวสวยบนวงกลมรัศมี {m('r<sup>1/n</sup>')}</div>
    <p>• รากทั้ง {m('n')} ตัวเป็นจุดยอดของ <b>รูป {m('n')} เหลี่ยมด้านเท่ามุมเท่า</b> (เมื่อ {m('n ≥ 3')})<br>
    • <b>ผลบวกของรากที่ {m('n')} ทั้งหมด = 0 เสมอ</b> (แรงดึงสมดุลรอบจุดกำเนิด)<br>
    • <b>รากที่ 2 ของ {m('a + bi')}:</b> {m('±(' + sqrt('(r + a)/2') + ' ± i' + sqrt('(r − a)/2') + ')')} (เครื่องหมายกลางตาม {m('b')})</p>
  </div>
</div>

<h3 class="sub-h3">2. สมการพหุนามสัมประสิทธิ์จำนวนจริง : สมบัติ "รากสังยุคมาเป็นคู่"</h3>
<div class="cheat-grid">
  <div class="cheat-card">
    <div class="cc-formula">ถ้า {m('a + bi')} เป็นราก<br>⇒ <b>{m('a − bi')}</b> เป็นรากด้วย</div>
    <div class="cc-explain">
      <b>ทฤษฎีรากสังยุคคู่กัน:</b> เมื่อสมการพหุนาม {m('P(x) = 0')} มี<b>สัมประสิทธิ์ทุกตัวเป็นจำนวนจริง</b> รากเชิงซ้อนที่ติด {m('i')} จะไม่มีวันอยู่เดี่ยวๆ มันจะควงแขนมากับสังยุค {m('a − bi')} เสมอ
    </div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula">{m('x² − 2ax + (a² + b²)')}</div>
    <div class="cc-explain">
      <b>สูตรสร้างตัวประกอบกำลังสองใน 3 วิ:</b> จากรากคู่ {m('a ± bi')} จะได้ผลบวกราก {m('= 2a')} และผลคูณราก {m('= a² + b²')} นำไปตั้งหารยาวเพื่อหารากที่เหลือได้ทันที
    </div>
  </div>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 4 · ใช้เดอมัวฟ์ + สูตรสร้างตัวประกอบคู่สังยุค</div>
  <p class="ex-q">(ก) จงหาค่า {m('(' + sqrt('3') + ' + i)⁴')} &nbsp;&nbsp; (ข) สร้างพหุนามกำลังสอง สปส.จริงที่มี {m('2 + 3i')} เป็นรากหนึ่ง</p>
  <div class="ex-sol">
    <b>(ก)</b> {m(sqrt('3') + ' + i = 2 cis 30°')} ⇒ {m('(' + sqrt('3') + ' + i)⁴ = 2⁴ cis(4 × 30°) = 16 cis 120° = 16(−' + frac('1', '2') + ' + ' + frac(sqrt('3'), '2') + 'i) = −8 + 8' + sqrt('3') + 'i')}<br>
    <b>(ข)</b> เพราะ สปส.จริง รากอีกตัวคือ {m('2 − 3i')} ⇒ {m('x² − 2(2)x + (2² + 3²) = x² − 4x + 13')}
    &nbsp;<span class="ans-highlight">ตอบ: (ก) {m('−8 + 8' + sqrt('3') + 'i')} &nbsp;|&nbsp; (ข) {m('x² − 4x + 13')}</span>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก</b> สมบัติ "รากสังยุคคู่กัน" ใช้ได้เฉพาะพหุนามที่ <b>สัมประสิทธิ์ทุกตัวเป็นจำนวนจริงเท่านั้น</b> นะ ถ้าโจทย์มีพจน์ติด {m('i')} เป็นสัมประสิทธิ์ เช่น {m('x² − ix = 0')} ห้ามจับคู่สังยุคเด็ดขาด
</div>
"""


# ==============================================================================
# 4. EXERCISES & DETAILED SOLUTIONS (10 + 10 = 20 VERIFIED PROBLEMS)
# ==============================================================================
P1_QUESTIONS = [
    {
        "num": 1,
        "tag": "วงจรกำลังของ i",
        "body": f"จงหาค่าของผลบวก {m('i¹⁹ + i²⁰ + i²¹ + ⋯ + i²⁵⁶⁹')}",
        "short_ans": m("1"),
        "sol_html": (
            "<p><b>1) ไอเดีย &amp; นับพจน์:</b> กำลังของ i เรียงติดกัน <b>4 ตัวใดๆ บวกกันได้ 0 เสมอ</b> • จาก 19 ถึง 2569 มี 2569 − 19 + 1 = 2551 พจน์<br>"
            "<b>2) แบ่งกลุ่มละ 4 &amp; คิดเศษ:</b> 2551 = 4(637) + 3 ตัดทิ้งได้ 637 กลุ่ม เหลือ 3 พจน์แรก: i¹⁹ + i²⁰ + i²¹ = (−i) + 1 + i = <b>1</b></p>"
        ),
    },
    {
        "num": 2,
        "tag": "การเท่ากันของจำนวนเชิงซ้อน",
        "body": f"กำหนดให้ {m('x')} และ {m('y')} เป็นจำนวนจริงที่สอดคล้องกับสมการ {m('(2x + y) + (x − 3y)i = 7 − 7i')} จงหาค่าของ {m('x² + y²')}",
        "short_ans": m("13"),
        "sol_html": (
            "<p><b>1) เทียบส่วนจริง–จินตภาพ:</b> ได้ (1) 2x + y = 7 (y = 7 − 2x) และ (2) x − 3y = −7<br>"
            "<b>2) แทนค่าแก้สมการ:</b> x − 3(7 − 2x) = −7 ⇒ 7x = 14 ⇒ x = 2, y = 3 ดังนั้น x² + y² = 2² + 3² = <b>13</b></p>"
        ),
    },
    {
        "num": 3,
        "tag": "การคูณและกับดัก √(−a)",
        "body": f"กำหนดให้ {m('z₁ = 3 − 2i')}, {m('z₂ = −1 + 4i')} และ {m('w = ' + sqrt('−9') + ' · ' + sqrt('−16'))} จงหาค่าของ {m('z₁ · z₂ + w')} ในรูป {m('a + bi')}",
        "short_ans": m("−7 + 14i"),
        "sol_html": (
            "<p><b>1) คูณ z₁·z₂:</b> (3 − 2i)(−1 + 4i) = −3 + 12i + 2i − 8i² = −3 + 14i + 8 = 5 + 14i<br>"
            "<b>2) หา w (ระวังโดนหลอก):</b> ดึง i ออกก่อนเสมอ w = (3i)(4i) = 12i² = −12 ⇒ ผลบวก = (5 + 14i) − 12 = <b>−7 + 14i</b></p>"
        ),
    },
    {
        "num": 4,
        "tag": "การหารด้วยคอนจูเกต",
        "body": f"จงเขียนจำนวนเชิงซ้อน {m('z = ' + frac('11 + 2i', '2 − i') + ' + ' + frac('5i', '1 + 2i'))} ให้อยู่ในรูป {m('a + bi')}",
        "short_ans": m("6 + 4i"),
        "sol_html": (
            f"<p><b>1) คูณคอนจูเกตบน–ล่างแต่ละก้อน:</b> {frac('(11 + 2i)(2 + i)', '5')} = {frac('20 + 15i', '5')} = 4 + 3i &nbsp;และ&nbsp; {frac('5i(1 − 2i)', '5')} = {frac('10 + 5i', '5')} = 2 + i<br>"
            "<b>2) จับบวกกัน:</b> z = (4 + 3i) + (2 + i) = <b>6 + 4i</b></p>"
        ),
    },
    {
        "num": 5,
        "tag": "อินเวอร์สการคูณ z⁻¹",
        "body": f"กำหนดให้ {m('z = (3 − 4i)⁻¹')} จงหาค่าของ {m('25(Re(z) + Im(z))')}",
        "short_ans": m("7"),
        "sol_html": (
            f"<p><b>1) ใช้สูตรอินเวอร์ส w⁻¹ = z̄/|w|²:</b> |3 − 4i|² = 3² + (−4)² = 25 ⇒ z = {frac('3 + 4i', '25')} ได้ Re(z) = 3/25, Im(z) = 4/25<br>"
            "<b>2) แทนค่า:</b> 25(Re(z) + Im(z)) = 25(3/25 + 4/25) = 3 + 4 = <b>7</b></p>"
        ),
    },
    {
        "num": 6,
        "tag": "สมการที่มีทั้ง z และสังยุค",
        "body": f"จงหาจำนวนเชิงซ้อน {m('z')} และค่าสัมบูรณ์ {m('|z|')} ที่สอดคล้องกับสมการ {m('2z + 3' + bar('z') + ' = 15 − 4i')}",
        "short_ans": m("3 + 4i") + " (" + m("|z| = 5") + ")",
        "sol_html": (
            "<p><b>1) แทน z = a + bi:</b> 2(a + bi) + 3(a − bi) = 15 − 4i ⇒ 5a − bi = 15 − 4i ⇒ a = 3, b = 4<br>"
            "<b>2) สรุป:</b> ได้ <b>z = 3 + 4i</b> และค่าสัมบูรณ์ |z| = √(3² + 4²) = <b>5</b></p>"
        ),
    },
    {
        "num": 7,
        "tag": "สมบัติค่าสัมบูรณ์ |z|",
        "body": f"จงหาค่าสัมบูรณ์ของ {m('z = ' + frac('(5 + 12i) · (1 + ' + sqrt('3') + 'i)³', '(3 − 4i) · (1 − i)⁴'))}",
        "short_ans": m(frac("26", "5")),
        "sol_html": (
            f"<p><b>1) กระจาย |·| (ห้ามกระจายยกกำลัง):</b> |z| = {frac('|5 + 12i| · |1 + √3 i|³', '|3 − 4i| · |1 − i|⁴')} = {frac('13 × 2³', '5 × (√2)⁴')}<br>"
            f"<b>2) คิดเลขตัดทอน:</b> |z| = {frac('13 × 8', '5 × 4')} = <b>{frac('26', '5')}</b></p>"
        ),
    },
    {
        "num": 8,
        "tag": "สมบัติ z·z̄ = |z|² (กฎสี่เหลี่ยมด้านขนาน)",
        "body": f"กำหนดให้ {m('z₁')} และ {m('z₂')} เป็นจำนวนเชิงซ้อน โดยที่ {m('|z₁| = 4')}, {m('|z₂| = 7')} และ {m('|z₁ + z₂| = 9')} จงหาค่าของ {m('|z₁ − z₂|')}",
        "short_ans": m("7"),
        "sol_html": (
            "<p><b>1) กฎสี่เหลี่ยมด้านขนาน (จาก z·สังยุค = |z|²):</b> |z₁ + z₂|² + |z₁ − z₂|² = 2(|z₁|² + |z₂|²)<br>"
            "<b>2) แทนค่า:</b> 9² + |z₁ − z₂|² = 2(4² + 7²) = 130 ⇒ |z₁ − z₂|² = 49 ⇒ <b>|z₁ − z₂| = 7</b></p>"
        ),
    },
    {
        "num": 9,
        "tag": "แนว A-Level : เรขาคณิตของ |z − z₀|",
        "body": f"กำหนดให้ {m('z')} เป็นจำนวนเชิงซ้อนที่สอดคล้องกับ {m('|z − 3 − 4i| = 2')} จงหา<b>ผลคูณ</b>ของค่ามากสุดและค่าน้อยสุดของ {m('|z|')}",
        "short_ans": m("21"),
        "sol_html": (
            "<p><b>1) ตีความเรขาคณิต:</b> |z − (3 + 4i)| = 2 คือ วงกลมศูนย์กลาง C(3, 4) รัศมี R = 2 • ระยะจาก O ถึง C คือ d = √(3² + 4²) = 5<br>"
            "<b>2) ค่ามากสุด–น้อยสุด:</b> max|z| = 5 + 2 = 7 และ min|z| = 5 − 2 = 3 ⇒ ผลคูณ = 7 × 3 = <b>21</b></p>"
        ),
    },
    {
        "num": 10,
        "tag": "แนว PAT 1 : ผสมสังยุคและค่าสัมบูรณ์",
        "body": f"กำหนดให้ {m('z')} เป็นจำนวนเชิงซ้อนที่ไม่เท่ากับ {m('0')} ซึ่งสอดคล้องกับ {m(bar('z') + ' = ' + frac('25', 'z'))} และ {m('z + ' + bar('z') + ' = 6')} ถ้า {m('Im(z) > 0')} จงหาค่าของ {m('z²')} ในรูป {m('a + bi')}",
        "short_ans": m("−7 + 24i"),
        "sol_html": (
            "<p><b>1) สมมติ z = a + bi (b &gt; 0):</b> จากเงื่อนไขแรกได้ |z|² = 25 (a² + b² = 25) • เงื่อนไขสองได้ 2a = 6 ⇒ a = 3 ⇒ b = 4<br>"
            "<b>2) หา z²:</b> z = 3 + 4i ⇒ z² = (3 + 4i)² = 9 + 24i + 16i² = <b>−7 + 24i</b></p>"
        ),
    },
]

P2_QUESTIONS = [
    {
        "num": 1,
        "tag": "แปลงเป็นรูปเชิงขั้ว",
        "body": f"จงเขียนจำนวนเชิงซ้อน {m('z = −' + sqrt('3') + ' + i')} ให้อยู่ในรูปเชิงขั้ว {m('r(cos θ + i sin θ)')} เมื่อ {m('0° ≤ θ < 360°')}",
        "short_ans": m("2 cis 150°"),
        "sol_html": (
            "<p><b>1) เช็กจตุภาค &amp; หารัศมี:</b> จุด (−√3, 1) อยู่ <b>Q2</b> และ r = √((−√3)² + 1²) = 2<br>"
            "<b>2) หามุม θ:</b> tan α = |1/(−√3)| = 1/√3 ⇒ α = 30° ใน Q2 ได้ θ = 180° − 30° = 150° ⇒ <b>2(cos 150° + i sin 150°)</b></p>"
        ),
    },
    {
        "num": 2,
        "tag": "แปลงเชิงขั้วกลับเป็น a + bi",
        "body": f"จงเขียนจำนวนเชิงซ้อน {m('z = 4(cos 315° + i sin 315°)')} ให้อยู่ในรูป {m('a + bi')}",
        "short_ans": m("2" + sqrt("2") + " − 2" + sqrt("2") + "i"),
        "sol_html": (
            f"<p><b>1) มุม 315° อยู่ Q4 (360° − 45°):</b> cos 315° = +√2/2 และ sin 315° = −√2/2<br>"
            f"<b>2) กระจาย 4 เข้าไป:</b> z = 4({frac('√2', '2')} − {frac('√2', '2')}i) = <b>2√2 − 2√2 i</b></p>"
        ),
    },
    {
        "num": 3,
        "tag": "การหารในรูปเชิงขั้ว",
        "body": f"กำหนดให้ {m('z₁ = 8(cos 170° + i sin 170°)')} และ {m('z₂ = 2(cos 50° + i sin 50°)')} จงหาค่าของ {m(frac('z₁', 'z₂'))} ในรูป {m('a + bi')}",
        "short_ans": m("−2 + 2" + sqrt("3") + "i"),
        "sol_html": (
            "<p><b>1) กฎการหารเชิงขั้ว (รัศมีหาร · มุมลบ):</b> z₁/z₂ = (8/2) cis(170° − 50°) = 4 cis 120°<br>"
            f"<b>2) แปลงกลับ (120° อยู่ Q2):</b> 4(−{frac('1', '2')} + {frac('√3', '2')}i) = <b>−2 + 2√3 i</b></p>"
        ),
    },
    {
        "num": 4,
        "tag": "ทฤษฎีบทเดอมัวฟ์",
        "body": f"จงใช้ทฤษฎีบทของเดอมัวฟ์หาค่าของ {m('(1 − ' + sqrt('3') + 'i)⁵')} ในรูป {m('a + bi')}",
        "short_ans": m("16 + 16" + sqrt("3") + "i"),
        "sol_html": (
            "<p><b>1) แปลงฐาน (อยู่ Q4):</b> 1 − √3 i มี r = 2, α = 60° ⇒ θ = 360° − 60° = 300°<br>"
            "<b>2) เดอมัวฟ์ &amp; ลดมุม:</b> (2 cis 300°)⁵ = 32 cis 1500° = 32 cis 60° = 32(1/2 + (√3/2)i) = <b>16 + 16√3 i</b></p>"
        ),
    },
    {
        "num": 5,
        "tag": "เดอมัวฟ์ผสมการหาร",
        "body": f"จงหาค่าของ {m(frac('(1 + i)⁸', '(' + sqrt('3') + ' + i)³'))} ในรูป {m('a + bi')}",
        "short_ans": m("−2i"),
        "sol_html": (
            "<p><b>1) ยกกำลังเศษ–ส่วน:</b> (1 + i)⁸ = (√2 cis 45°)⁸ = 16 cis 0° &nbsp;|&nbsp; (√3 + i)³ = (2 cis 30°)³ = 8 cis 90°<br>"
            "<b>2) จับหารเชิงขั้ว:</b> (16/8) cis(0° − 90°) = 2 cis 270° = 2(0 − i) = <b>−2i</b></p>"
        ),
    },
    {
        "num": 6,
        "tag": "รากที่สองของ a + bi",
        "body": f"จงหารากที่สองทั้งหมดของจำนวนเชิงซ้อน {m('z = 5 − 12i')}",
        "short_ans": m("±(3 − 2i)"),
        "sol_html": (
            "<p><b>1) สูตรลัดรากที่สอง:</b> r = √(5² + (−12)²) = 13 ⇒ x = √((13 + 5)/2) = 3 และ y = √((13 − 5)/2) = 2<br>"
            "<b>2) เครื่องหมายตาม b = −12 &lt; 0:</b> ได้ <b>3 − 2i</b> และ <b>−3 + 2i</b> (เช็ก: (3 − 2i)² = 5 − 12i !)</p>"
        ),
    },
    {
        "num": 7,
        "tag": "รากที่ 3 ด้วยรูปเชิงขั้ว",
        "body": f"จงหารากที่สามทั้งหมดของ {m('z = −8i')} (ตอบในรูป {m('a + bi')})",
        "short_ans": m("2i, −" + sqrt("3") + " − i, " + sqrt("3") + " − i"),
        "sol_html": (
            "<p><b>1) แปลงเป็นเชิงขั้ว:</b> −8i = 8 cis 270° ⇒ รัศมีใหม่ = 8<sup>1/3</sup> = 2, มุมแรก = 270°/3 = 90°, บวกเพิ่มทีละ 360°/3 = 120°<br>"
            "<b>2) ครบ 3 ตัว:</b> 2 cis 90° = <b>2i</b> | 2 cis 210° = <b>−√3 − i</b> | 2 cis 330° = <b>√3 − i</b> (เช็ก: ผลบวก = 0 !)</p>"
        ),
    },
    {
        "num": 8,
        "tag": "แนว A-Level : รากที่ 4 และพื้นที่รูปเรขาคณิต",
        "body": f"กำหนดให้ {m('z₁, z₂, z₃, z₄')} เป็นรากที่สี่ทั้งหมดของ {m('−16')} จงหาพื้นที่ของรูปสี่เหลี่ยมที่มีจุดยอดบนระนาบเชิงซ้อนคือ {m('z₁, z₂, z₃, z₄')}",
        "short_ans": m("8") + " ตารางหน่วย",
        "sol_html": (
            "<p><b>1) รากที่ 4 ของ −16 = 16 cis 180°:</b> วางบนวงกลมรัศมี R = 16<sup>1/4</sup> = 2 มุมห่างทีละ 90° (45°, 135°, 225°, 315°) เป็น <b>สี่เหลี่ยมจัตุรัส</b><br>"
            "<b>2) พื้นที่:</b> เส้นทแยงมุมทั้งคู่ยาว 2R = 4 และตั้งฉากกัน ⇒ พื้นที่ = (1/2) × 4 × 4 = <b>8 ตารางหน่วย</b></p>"
        ),
    },
    {
        "num": 9,
        "tag": "สมการพหุนาม สปส.จริง (ดีกรี 3)",
        "body": f"กำหนดให้สมการพหุนาม {m('x³ + ax² + bx − 26 = 0')} มีสัมประสิทธิ์ {m('a, b')} เป็นจำนวนจริง ถ้า {m('2 + 3i')} เป็นคำตอบหนึ่งของสมการนี้ จงหาค่าของ {m('a + b')}",
        "short_ans": m("15"),
        "sol_html": (
            "<p><b>1) รากสังยุคคู่กัน &amp; รากตัวที่ 3:</b> เพราะ สปส.จริง ⇒ 2 − 3i เป็นรากด้วย • ผลคูณราก (2² + 3²)·r₃ = 26 ⇒ 13r₃ = 26 ⇒ r₃ = 2<br>"
            "<b>2) กระจายเทียบ สปส.:</b> (x − 2)(x² − 4x + 13) = x³ − 6x² + 21x − 26 ⇒ a = −6, b = 21 ⇒ a + b = <b>15</b></p>"
        ),
    },
    {
        "num": 10,
        "tag": "แนว PAT 1 / A-Level : พหุนามดีกรี 4",
        "body": f"กำหนดให้ {m('P(x) = x⁴ − 6x³ + 34x² − 54x + 225')} ถ้าทราบว่า {m('3 + 4i')} เป็นรากหนึ่งของสมการ {m('P(x) = 0')} จงหา<b>ผลบวกของค่าสัมบูรณ์ของรากทั้งหมด</b>ของสมการนี้",
        "short_ans": m("16"),
        "sol_html": (
            "<p><b>1) รากสังยุค &amp; แยกตัวประกอบ:</b> 3 ± 4i สร้างตัวประกอบ x² − 6x + 25 ⇒ P(x) = (x² − 6x + 25)(x² + 9) ได้รากเพิ่มคือ ±3i<br>"
            "<b>2) รวมขนาดของรากทั้ง 4 ตัว:</b> |3 + 4i| + |3 − 4i| + |3i| + |−3i| = 5 + 5 + 3 + 3 = <b>16</b></p>"
        ),
    },
]


# ==============================================================================
# 5. HANDOUT SPECIFICATION & BUILD
# ==============================================================================
SPEC = {
    "chapter_no": "10",
    "kicker": "คณิตศาสตร์ ม.ปลาย · บทที่ 10",
    "title_main": "จำนวนเชิงซ้อน",
    "title_accent": "(Complex Numbers)",
    "subtitle": (
        "เปิดโลกของหน่วยจินตภาพ i ที่ทำให้รูทติดลบหาค่าได้ ครบทุกท่าไม้ตายตั้งแต่ "
        "วงจร iⁿ, สังยุค, สมบัติ 6 ข้อของ |z|, รูปเชิงขั้วบนระนาบ Argand, ทฤษฎีเดอมัวฟ์, "
        "รากที่ n จนถึงสมการพหุนามดีกรีสูง พร้อมแบบฝึกหัดอัปเวล 20 ข้อและเฉลยละเอียดทุกบรรทัด"
    ),
    "parts": [
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "หน่วยจินตภาพ i, สังยุค (Conjugate) และค่าสัมบูรณ์ |z|",
            "toc_desc": "วงจร iⁿ, การบวก-คูณ-หารด้วยคอนจูเกต และสมบัติ 6 ข้อของ |z|",
            "theory_pages": [
                {
                    "title": "หน่วยจินตภาพ i, วงจร iⁿ และการบวก–ลบ–คูณ",
                    "toc_title": "หน่วยจินตภาพ i, วงจร iⁿ และการบวก–ลบ–คูณ",
                    "toc_desc": "i² = −1, แผนภาพวงจรหาร 4 เหลือเศษ, การเท่ากัน และจุดระวัง √(−a)",
                    "html": P1_THEORY_1,
                },
                {
                    "title": "สังยุค (Conjugate), การหาร และสมบัติ 6 ข้อของ |z|",
                    "toc_title": "สังยุค (Conjugate), การหาร และสมบัติ 6 ข้อของ |z|",
                    "toc_desc": "เทคนิคคูณคอนจูเกตบน-ล่าง, อินเวอร์ส z⁻¹, ตารางสมบัติ 6 ข้อ และกฎสี่เหลี่ยมด้านขนาน",
                    "html": P1_THEORY_2,
                },
            ],
            "questions": P1_QUESTIONS,
            "ex_per_page": 3,
        },
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "รูปเชิงขั้ว (Polar Form), เดอมัวฟ์, รากที่ n และพหุนามเชิงซ้อน",
            "toc_desc": "ระนาบเชิงซ้อน Argand, r cis θ, ทฤษฎีเดอมัวฟ์, รากที่ n และรากสังยุคคู่กัน",
            "theory_pages": [
                {
                    "title": "ระนาบเชิงซ้อน (Argand), รูปเชิงขั้ว และการคูณ–หาร",
                    "toc_title": "ระนาบเชิงซ้อน (Argand), รูปเชิงขั้ว และการคูณ–หาร",
                    "toc_desc": "แผนภาพ Argand แสดง (a, b), r และ θ + ทริคหามุมทั้ง 4 จตุภาค",
                    "html": P2_THEORY_1,
                },
                {
                    "title": "ทฤษฎีเดอมัวฟ์, รากที่ n และสมการพหุนามเชิงซ้อน",
                    "toc_title": "ทฤษฎีเดอมัวฟ์, รากที่ n และสมการพหุนามเชิงซ้อน",
                    "toc_desc": "สูตร zⁿ = rⁿ cis(nθ), รากที่ n บนวงกลม และสมบัติรากสังยุคคู่กันในพหุนาม สปส.จริง",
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
    # Double-check zero forbidden phrase anywhere in SPEC
    spec_str = str(SPEC)
    assert "ฉบับปรับปรุงใหม่" not in spec_str, "Forbidden phrase found in SPEC!"
    result = build_handout_pdf(SPEC, OUTPUT_PDF)
    print(f"BUILT SUCCESSFULLY: {result}")
