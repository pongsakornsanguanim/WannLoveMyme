#!/usr/bin/env python3
"""
WannBreeze Math Handout บทที่ 12 : ลำดับและอนุกรม (Sequences & Series)
-----------------------------------------------------------------------
- ส่วนที่ 1 : ลำดับและอนุกรมจำกัด (เลขคณิต เรขาคณิต และสัญลักษณ์ซิกมา ∑) (2 หน้าเนื้อหา + แบบฝึกหัด 10 ข้อ)
- ส่วนที่ 2 : ลิมิตของลำดับอนันต์ อนุกรมอนันต์ (เรขาคณิตอนันต์, เทเลสโคปิก) และดอกเบี้ยทบต้น/ค่างวด (2 หน้าเนื้อหา + SVG + แบบฝึกหัด 10 ข้อ)
- ตรวจคำตอบครบทั้ง 20 ข้อด้วย Python assert (Fraction, summation check) ก่อนสร้าง PDF
"""
import math
import sys
from fractions import Fraction

sys.path.insert(0, "/Users/pongsakron/Documents/WannBreeze/tools")
from wannbreeze_handout_engine import build_handout_pdf, frac, m, sqrt

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/WannBreeze_บทที่12_ลำดับและอนุกรม.pdf"


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL 20 PROBLEMS)
# ==============================================================================
def verify_all_answers():
    # ------------------ PART 1: FINITE SEQUENCES, SERIES & SIGMA (10 Qs) ------------------
    # Q1: AP with a_3 = 11, a_8 = 31 => d = 4, a_1 = 3, a_20 = 79
    d1 = Fraction(31 - 11, 8 - 3)
    a1_1 = 11 - 2 * d1
    a20_1 = a1_1 + 19 * d1
    assert d1 == 4 and a1_1 == 3 and a20_1 == 79

    # Q2: Sum of integers between 50 and 300 divisible by 7
    nums2 = [k for k in range(51, 300) if k % 7 == 0]
    assert nums2[0] == 56 and nums2[-1] == 294 and len(nums2) == 35
    sum2_formula = Fraction(len(nums2), 2) * (nums2[0] + nums2[-1])
    assert sum(nums2) == sum2_formula == 6125

    # Q3: 3 terms in AP: sum = 24, sum of squares = 242 => product = 312
    a3 = Fraction(24, 3)
    assert a3 == 8
    d3_sq = Fraction(242 - 3 * a3 ** 2, 2)
    assert d3_sq == 25
    for d3 in (-5, 5):
        terms3 = (a3 - d3, a3, a3 + d3)
        assert sum(terms3) == 24
        assert sum(t ** 2 for t in terms3) == 242
        assert terms3[0] * terms3[1] * terms3[2] == 312

    # Q4: Positive GP with a_2 = 6, a_5 = 162 => r = 3, a_1 = 2, a_4 = 54, a_1 + a_4 = 56
    r4 = 3
    a1_4 = Fraction(6, r4)
    assert a1_4 * (r4 ** 1) == 6 and a1_4 * (r4 ** 4) == 162
    a4_4 = a1_4 * (r4 ** 3)
    assert a1_4 == 2 and a4_4 == 54 and a1_4 + a4_4 == 56

    # Q5: Sum of first 7 terms of GP: 4 - 8 + 16 - 32 + ...
    gp5 = [4 * ((-2) ** k) for k in range(7)]
    s5_formula = Fraction(4 * (1 - (-2) ** 7), 1 - (-2))
    assert sum(gp5) == s5_formula == 172

    # Q6: S_n = 2n^2 + 5n => a_1 + a_10 = 50
    def S6(n):
        return 2 * n ** 2 + 5 * n

    a1_6 = S6(1)
    a10_6 = S6(10) - S6(9)
    assert a1_6 == 7 and a10_6 == 43 and a1_6 + a10_6 == 50

    # Q7: sum_{i=1}^{12} (2i^2 - 3i + 4) = 1114
    s7_direct = sum(2 * i ** 2 - 3 * i + 4 for i in range(1, 13))
    n7 = 12
    s7_formula = (
        2 * Fraction(n7 * (n7 + 1) * (2 * n7 + 1), 6)
        - 3 * Fraction(n7 * (n7 + 1), 2)
        + 4 * n7
    )
    assert s7_direct == s7_formula == 1114

    # Q8: sum_{i=4}^{8} (i^3 - 2i) = 1200
    s8_direct = sum(i ** 3 - 2 * i for i in range(4, 9))
    sum_cube = lambda n: (n * (n + 1) // 2) ** 2
    sum_lin = lambda n: n * (n + 1) // 2
    s8_formula = (sum_cube(8) - sum_cube(3)) - 2 * (sum_lin(8) - sum_lin(3))
    assert s8_direct == s8_formula == 1200

    # Q9: sum_{k=1}^{6} (3 * 2^(k-1) + 2k) = 231
    s9_direct = sum(3 * (2 ** (k - 1)) + 2 * k for k in range(1, 7))
    s9_formula = 3 * (2 ** 6 - 1) + 2 * (6 * 7 // 2)
    assert s9_direct == s9_formula == 231

    # Q10: AP (x, y, z) with d != 0, x+y+z = 15, and (x+1, y+4, z+19) is GP => max x = 26
    valid_x10 = []
    for d10 in range(-100, 101):
        if d10 == 0:
            continue
        x10, y10, z10 = 5 - d10, 5, 5 + d10
        g1, g2, g3 = x10 + 1, y10 + 4, z10 + 19
        if g2 ** 2 == g1 * g3:
            valid_x10.append(x10)
    assert sorted(valid_x10) == [2, 26] and max(valid_x10) == 26

    # ------------------ PART 2: LIMITS, INFINITE SERIES & FINANCE (10 Qs) ------------------
    # Q1: lim_{n->inf} [ (6n^2 - 5n + 2)/(3n^2 + 4n - 1) + sqrt(9n^2 + 5n)/(n + 2) ] = 2 + 3 = 5
    def f2_1(n):
        return (6 * n ** 2 - 5 * n + 2) / (3 * n ** 2 + 4 * n - 1) + math.sqrt(9 * n ** 2 + 5 * n) / (n + 2)

    assert math.isclose(f2_1(10 ** 7), 5.0, rel_tol=1e-6)
    assert Fraction(6, 3) + 3 == 5

    # Q2: lim_{n->inf} (4 * 5^(n+1) - 3 * 4^n) / (2 * 5^n + 3^(n+2)) = 10
    n2_2 = 80
    val2_2 = Fraction(4 * (5 ** (n2_2 + 1)) - 3 * (4 ** n2_2), 2 * (5 ** n2_2) + 3 ** (n2_2 + 2))
    assert math.isclose(float(val2_2), 10.0, rel_tol=1e-7)
    assert Fraction(4 * 5, 2) == 10

    # Q3: lim_{n->inf} (sqrt(4n^2 + 12n + 5) - 2n) = 12 / (2 + 2) = 3
    def f2_3(n):
        return (12 * n + 5) / (math.sqrt(4 * n ** 2 + 12 * n + 5) + 2 * n)

    assert math.isclose(f2_3(10 ** 7), 3.0, rel_tol=1e-6)
    assert Fraction(12, 2 + 2) == 3

    # Q4: Infinite GP: 12 - 8 + 16/3 - 32/9 + ... => a1 = 12, r = -2/3 => S_inf = 36/5
    a1_24, r24 = Fraction(12), Fraction(-2, 3)
    assert abs(r24) < 1
    s24 = a1_24 / (1 - r24)
    assert s24 == Fraction(36, 5)
    partial24 = sum(a1_24 * (r24 ** k) for k in range(60))
    assert math.isclose(float(partial24), float(s24), rel_tol=1e-9)

    # Q5: Bouncing ball dropped from 18 m, rebounds to 2/3 each time => total distance = 90 m
    h0, r25 = Fraction(18), Fraction(2, 3)
    first_up = h0 * r25
    total_dist = h0 + 2 * (first_up / (1 - r25))
    assert total_dist == 90

    # Q6: sum_{n=1}^{inf} (2^n + (-3)^n) / 6^n = (1/3)/(1 - 1/3) + (-1/2)/(1 + 1/2) = 1/2 - 1/3 = 1/6
    s26_a = Fraction(1, 3) / (1 - Fraction(1, 3))
    s26_b = Fraction(-1, 2) / (1 - Fraction(-1, 2))
    assert s26_a == Fraction(1, 2) and s26_b == Fraction(-1, 3) and s26_a + s26_b == Fraction(1, 6)
    partial26 = sum(Fraction(2 ** n + (-3) ** n, 6 ** n) for n in range(1, 50))
    assert math.isclose(float(partial26), float(Fraction(1, 6)), rel_tol=1e-9)

    # Q7: Telescopic sum_{n=1}^{inf} 1 / [(2n-1)(2n+1)] = 1/2
    def s27_N(N):
        return sum(Fraction(1, (2 * n - 1) * (2 * n + 1)) for n in range(1, N + 1))

    for N in (5, 20, 50):
        assert s27_N(N) == Fraction(1, 2) * (1 - Fraction(1, 2 * N + 1))
    assert Fraction(1, 2) == Fraction(1, 2)

    # Q8: Telescopic sum_{n=1}^{inf} 6 / [n(n+3)] = 2 * (1 + 1/2 + 1/3) = 11/3
    def s28_N(N):
        return sum(Fraction(6, n * (n + 3)) for n in range(1, N + 1))

    for N in (5, 25, 60):
        exact_closed = 2 * (
            Fraction(1, 1) + Fraction(1, 2) + Fraction(1, 3)
            - Fraction(1, N + 1) - Fraction(1, N + 2) - Fraction(1, N + 3)
        )
        assert s28_N(N) == exact_closed
    s28_inf = 2 * (Fraction(1, 1) + Fraction(1, 2) + Fraction(1, 3))
    assert s28_inf == Fraction(11, 3)

    # Q9: Compound interest: P = 40,000 baht, 10%/yr compounded every 6 months, 1.5 years (3 periods)
    p29 = Fraction(40000)
    i29 = Fraction(10, 100) / 2  # 5% per 6 months
    n29 = 3
    amt29 = p29 * ((1 + i29) ** n29)
    assert amt29 == 46305

    # Q10: Annuity (beginning of each year): deposit 10,000 baht/yr for 4 years at 10%/yr compounded annually
    r210 = Fraction(11, 10)
    amt210_sum = sum(10000 * (r210 ** k) for k in range(1, 5))
    amt210_gp = 10000 * r210 * (r210 ** 4 - 1) / (r210 - 1)
    assert amt210_sum == amt210_gp == 51051

    # Also verify worked examples inside theory pages!
    # Theory 1 Example 1: a4=14, a10=32 => d=3, a1=5, S15=390
    assert Fraction(32 - 14, 6) == 3 and 14 - 9 == 5 and Fraction(15, 2) * (10 + 14 * 3) == 390
    # Theory 2 Example 2: sum_{i=1}^{10} (3i^2 - 4i + 5) = 985
    assert sum(3 * i ** 2 - 4 * i + 5 for i in range(1, 11)) == 985
    # Theory 4 Example 2: sum_{n=1}^{inf} 1/[n(n+2)] = 3/4 and 0.4545... = 5/11
    assert Fraction(1, 2) * (1 + Fraction(1, 2)) == Fraction(3, 4)
    assert Fraction(45, 100) / (1 - Fraction(1, 100)) == Fraction(5, 11)

    print("ALL 20 MATH ASSERTIONS + WORKED EXAMPLES PASSED 100%!")


# ==============================================================================
# 2. CRISP INLINE SVG DIAGRAM (CONVERGENCE OF INFINITE SEQUENCES)
# ==============================================================================
def _build_sequence_limit_svg():
    # Left panel: Monotonic convergence a_n = 2 + 3/n (n = 1..8)
    # Panel x: 4..312, plot origin (46, 158), sx = 29, sy = 21
    ox1, oy1, sx1, sy1 = 46.0, 158.0, 29.0, 21.0
    L_y1 = oy1 - 2.0 * sy1  # y = 116.0
    left_dots = []
    left_stems = []
    for n in range(1, 9):
        an = 2.0 + 3.0 / n
        px = ox1 + n * sx1
        py = oy1 - an * sy1
        left_stems.append(
            f'<line x1="{px:.1f}" y1="{oy1:.1f}" x2="{px:.1f}" y2="{py:.1f}" '
            f'stroke="#BAE0FA" stroke-width="1.2" stroke-dasharray="2 2"/>'
        )
        left_dots.append(
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.1" fill="#3B9EE3" stroke="#FFFFFF" stroke-width="1.4"/>'
        )
        left_dots.append(
            f'<text x="{px:.1f}" y="{oy1 + 12:.1f}" text-anchor="middle" font-size="9" fill="#64748B">{n}</text>'
        )

    # Right panel: Alternating convergence a_n = 2 + 2.4*(-0.65)^(n-1) (n = 1..8)
    # Panel x: 328..636, plot origin (370, 158), sx = 29, sy = 21
    ox2, oy2, sx2, sy2 = 370.0, 158.0, 29.0, 21.0
    L_y2 = oy2 - 2.0 * sy2  # y = 116.0
    right_pts = []
    right_dots = []
    for n in range(1, 9):
        an = 2.0 + 2.4 * ((-0.65) ** (n - 1))
        px = ox2 + n * sx2
        py = oy2 - an * sy2
        right_pts.append(f"{px:.1f},{py:.1f}")
        right_dots.append(
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="4.1" fill="#E05A9A" stroke="#FFFFFF" stroke-width="1.4"/>'
        )
        right_dots.append(
            f'<text x="{px:.1f}" y="{oy2 + 12:.1f}" text-anchor="middle" font-size="9" fill="#64748B">{n}</text>'
        )

    return f"""
<svg viewBox="0 0 640 198" width="100%" height="186" xmlns="http://www.w3.org/2000/svg"
     style="display:block; margin: 2px auto 6px auto;">
  <defs>
    <marker id="arrSeq" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#94A3B8"/>
    </marker>
  </defs>

  <!-- ============ LEFT PANEL: MONOTONIC CONVERGENCE ============ -->
  <rect x="4" y="4" width="308" height="190" rx="11" fill="#FAFBFD" stroke="#D9E8F7" stroke-width="1.3"/>
  <rect x="30" y="10" width="256" height="20" rx="10" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="158" y="23.5" text-anchor="middle" font-size="10.8" font-weight="700" fill="#256BA8">ลู่เข้าทางเดียว : aₙ = 2 + 3/n</text>

  <!-- Soft convergence band around L = 2 -->
  <rect x="46" y="{L_y1 - 8:.1f}" width="248" height="16" fill="#FCE7F3" opacity="0.55"/>

  <!-- Axes -->
  <line x1="36" y1="{oy1:.1f}" x2="296" y2="{oy1:.1f}" stroke="#CBD5E1" stroke-width="1.3" marker-end="url(#arrSeq)"/>
  <line x1="{ox1:.1f}" y1="168" x2="{ox1:.1f}" y2="38" stroke="#CBD5E1" stroke-width="1.3" marker-end="url(#arrSeq)"/>
  <text x="301" y="{oy1 + 3:.1f}" font-size="10" fill="#64748B" font-style="italic">n</text>
  <text x="31" y="44" font-size="10" fill="#64748B" font-style="italic">aₙ</text>

  <!-- Limit Line L = 2 -->
  <line x1="{ox1:.1f}" y1="{L_y1:.1f}" x2="292" y2="{L_y1:.1f}" stroke="#E05A9A" stroke-width="1.7" stroke-dasharray="5 3"/>
  <text x="40" y="{L_y1 + 3.5:.1f}" text-anchor="end" font-size="10" font-weight="700" fill="#BE3B78">2</text>
  <text x="290" y="{L_y1 + 14:.1f}" text-anchor="end" font-size="9.5" font-weight="700" fill="#BE3B78">เส้นลิมิต L = 2</text>

  <!-- Stems & Points -->
  {"".join(left_stems)}
  {"".join(left_dots)}

  <!-- Key Point Labels (Zero overlap) -->
  <text x="84" y="54" font-size="9.8" font-weight="700" fill="#256BA8">a₁ = 5</text>
  <text x="112" y="79" font-size="9.5" font-weight="600" fill="#256BA8">a₂ = 3.5</text>
  <text x="158" y="186" text-anchor="middle" font-size="9.7" font-weight="600" fill="#254B73">ยิ่ง n มาก จุดยิ่งบีบแนบเส้น L = 2  ⇒  lim aₙ = 2</text>

  <!-- ============ RIGHT PANEL: ALTERNATING CONVERGENCE ============ -->
  <rect x="328" y="4" width="308" height="190" rx="11" fill="#FFF9FC" stroke="#F6D2E4" stroke-width="1.3"/>
  <rect x="344" y="10" width="276" height="20" rx="10" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="482" y="23.5" text-anchor="middle" font-size="10.8" font-weight="700" fill="#BE3B78">ลู่เข้าแบบสลับด้าน : aₙ = 2 + 2.4(−0.65)ⁿ⁻¹</text>

  <!-- Soft convergence band around L = 2 -->
  <rect x="370" y="{L_y2 - 8:.1f}" width="248" height="16" fill="#E0F2FE" opacity="0.65"/>

  <!-- Axes -->
  <line x1="360" y1="{oy2:.1f}" x2="620" y2="{oy2:.1f}" stroke="#CBD5E1" stroke-width="1.3" marker-end="url(#arrSeq)"/>
  <line x1="{ox2:.1f}" y1="168" x2="{ox2:.1f}" y2="38" stroke="#CBD5E1" stroke-width="1.3" marker-end="url(#arrSeq)"/>
  <text x="625" y="{oy2 + 3:.1f}" font-size="10" fill="#64748B" font-style="italic">n</text>
  <text x="355" y="44" font-size="10" fill="#64748B" font-style="italic">aₙ</text>

  <!-- Limit Line L = 2 -->
  <line x1="{ox2:.1f}" y1="{L_y2:.1f}" x2="616" y2="{L_y2:.1f}" stroke="#3B9EE3" stroke-width="1.7" stroke-dasharray="5 3"/>
  <text x="364" y="{L_y2 + 3.5:.1f}" text-anchor="end" font-size="10" font-weight="700" fill="#256BA8">2</text>
  <text x="615" y="{L_y2 - 14:.1f}" text-anchor="end" font-size="9.5" font-weight="700" fill="#256BA8">เส้นลิมิต L = 2</text>

  <!-- Zigzag Guide & Points -->
  <polyline points="{' '.join(right_pts)}" fill="none" stroke="#F9A8D4" stroke-width="1.6" stroke-dasharray="3 2"/>
  {"".join(right_dots)}

  <!-- Key Point Labels (Zero overlap) -->
  <text x="408" y="64" font-size="9.5" font-weight="700" fill="#BE3B78">a₁ = 4.4</text>
  <text x="436" y="151" font-size="9.5" font-weight="700" fill="#BE3B78">a₂ = 0.44</text>
  <text x="482" y="186" text-anchor="middle" font-size="9.7" font-weight="600" fill="#7D234D">|r| = 0.65 &lt; 1  ⇒  แกว่งแคบลงจนลู่เข้า 2 เช่นกัน</text>
</svg>
"""


SVG_SEQ_LIMIT = _build_sequence_limit_svg()


# ==============================================================================
# 3. THEORY PAGES (COMFORTABLY SIZED PER A4 PAGE, WARM THAI TUTOR TONE)
# ==============================================================================
P1_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
  <h2 class="ch-title">ลำดับและอนุกรมจำกัด : เทียบชัดๆ เลขคณิต vs เรขาคณิต</h2>
  <p class="ch-lead"><b>ลำดับ</b> คือชุดตัวเลขที่เรียงต่อกันเป็นแถวตามกฎตายตัว ส่วน <b>อนุกรม</b> คือการจับตัวเลขในแถวนั้นมา "บวกสะสม" ตั้งแต่พจน์แรกถึงพจน์ที่ {m('n')}!</p>
</div>

<h3 class="sub-h3">1. ตารางเทียบสูตร ลำดับ–อนุกรมเลขคณิต vs เรขาคณิต</h3>
<table class="clean-table" style="font-size:11.6px; margin-bottom:8px;">
  <thead>
    <tr>
      <th style="width:20%;">หัวข้อเปรียบเทียบ</th>
      <th style="width:40%;">ลำดับ / อนุกรมเลขคณิต (AP)</th>
      <th style="width:40%;">ลำดับ / อนุกรมเรขาคณิต (GP)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>หัวใจหลัก</b></td>
      <td style="text-align:left;"><b>บวกเพิ่มทีละเท่าๆ กัน</b> ด้วยผลต่างร่วม {m('d = a<sub>n+1</sub> − a<sub>n</sub>')}</td>
      <td style="text-align:left;"><b>คูณเพิ่มทีละเท่าๆ กัน</b> ด้วยอัตราส่วนร่วม {m('r = ' + frac('a<sub>n+1</sub>', 'a<sub>n</sub>'))}</td>
    </tr>
    <tr>
      <td><b>พจน์ทั่วไป ({m('a<sub>n</sub>')})</b></td>
      <td><b>{m('a<sub>n</sub> = a<sub>1</sub> + (n − 1)d')}</b></td>
      <td><b>{m('a<sub>n</sub> = a<sub>1</sub> r<sup>n−1</sup>')}</b></td>
    </tr>
    <tr>
      <td><b>สูตรเชื่อม 2 พจน์</b></td>
      <td>{m('a<sub>n</sub> = a<sub>k</sub> + (n − k)d')} <span style="color:#64748B;">(ข้ามกี่ช่อง บวกเท่านั้น {m('d')})</span></td>
      <td>{m('a<sub>n</sub> = a<sub>k</sub> r<sup>n−k</sup>')} <span style="color:#64748B;">(ข้ามกี่ช่อง คูณเท่านั้น {m('r')})</span></td>
    </tr>
    <tr>
      <td><b>3 พจน์เรียงกัน {m('x, y, z')}</b></td>
      <td><b>{m('2y = x + z')}</b> <span style="color:#64748B;">(ตัวกลาง = ค่าเฉลี่ย)</span></td>
      <td><b>{m('y² = xz')}</b> <span style="color:#64748B;">(กลางกำลังสอง = หน้า×หลัง)</span></td>
    </tr>
    <tr>
      <td><b>ผลบวก {m('n')} พจน์ ({m('S<sub>n</sub>')})</b></td>
      <td><b>{m('S<sub>n</sub> = ' + frac('n', '2') + '(a<sub>1</sub> + a<sub>n</sub>) = ' + frac('n', '2') + '[2a<sub>1</sub> + (n − 1)d]')}</b></td>
      <td><b>{m('S<sub>n</sub> = ' + frac('a<sub>1</sub>(1 − r<sup>n</sup>)', '1 − r') + ' = ' + frac('a<sub>1</sub>(r<sup>n</sup> − 1)', 'r − 1'))}</b> <span style="color:#64748B;">(เมื่อ {m('r ≠ 1')})</span></td>
    </tr>
  </tbody>
</table>

<h3 class="sub-h3">2. ทริคเด็ดช่วยลดเวลาทำข้อสอบ</h3>
<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">ทริคสมมติ 3 พจน์</span>
    <div class="mr-title">ตั้งตัวแปรแบบสมมาตร ตัดกันหายเกลี้ยง</div>
    <p>• <b>เลขคณิต 3 พจน์:</b> ตั้งเป็น {m('a − d, a, a + d')} (จับบวกกันได้ {m('3a')} ทันที)<br>
    • <b>เรขาคณิต 3 พจน์:</b> ตั้งเป็น {m(frac('a', 'r') + ', a, ar')} (จับคูณกันได้ {m('a³')} ทันที)</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">ความสัมพันธ์ S<sub>n</sub> กับ a<sub>n</sub></span>
    <div class="mr-title">รู้สูตรผลบวก {m('S<sub>n</sub>')} ⇒ หาพจน์ที่ {m('n')} ได้ทันที</div>
    <p>• พจน์แรก: {m('a<sub>1</sub> = S<sub>1</sub>')}<br>
    • พจน์ที่ {m('n')} (เมื่อ {m('n ≥ 2')}): <b>{m('a<sub>n</sub> = S<sub>n</sub> − S<sub>n−1</sub>')}</b><br>
    <span style="color:#475569;">(ผลบวกถึงตัวที่ {m('n')} ลบผลบวกก่อนหน้า ย่อมเหลือตัวที่ {m('n')} พอดี)</span></p>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก</b> ① ในอนุกรมเรขาคณิต ถ้า {m('r = 1')} ห้ามแทนสูตรเศษส่วนเด็ดขาด (ตัวส่วนเป็น 0!) ให้ตอบ {m('S<sub>n</sub> = n · a<sub>1</sub>')} เลย
  ② ถ้าโจทย์บอกว่า {m('r')} เป็นจำนวนจริงโดยไม่ได้ระบุว่าทุกพจน์เป็นบวก อย่าลืมเช็กกรณี <b>{m('r')} ติดลบ</b> ที่ทำให้เครื่องหมายสลับบวก–ลบด้วยนะ
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 1 · ใช้สูตรเชื่อม 2 พจน์ หาค่าไวไม่ต้องตั้งระบบสมการยาว</div>
  <p class="ex-q">ลำดับเลขคณิตหนึ่งมี {m('a<sub>4</sub> = 14')} และ {m('a<sub>10</sub> = 32')} จงหาผลบวก {m('15')} พจน์แรก ({m('S<sub>15</sub>')})</p>
  <div class="ex-sol">
    <b>ขั้นที่ 1 หา {m('d')} ด้วยสูตรเชื่อม:</b> จาก {m('a<sub>4</sub>')} ไป {m('a<sub>10</sub>')} กระโดด {m('10 − 4 = 6')} ช่อง ⇒ {m('6d = 32 − 14 = 18 ⇒ d = 3')}<br>
    <b>ขั้นที่ 2 ย้อนหา {m('a<sub>1</sub>')}:</b> {m('a<sub>1</sub> = a<sub>4</sub> − 3d = 14 − 3(3) = 5')}<br>
    <b>ขั้นที่ 3 แทนสูตร {m('S<sub>15</sub>')}:</b> {m('S<sub>15</sub> = ' + frac('15', '2') + '[2(5) + (15 − 1)(3)] = ' + frac('15', '2') + '(10 + 42) = ' + frac('15', '2') + '(52) = 15 × 26 = 390')}<br>
    <span class="ans-highlight">ตอบ: S₁₅ = 390</span>
  </div>
</div>
"""

P1_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 2/2</div>
  <h2 class="ch-title">สัญลักษณ์ซิกมา ({m('∑')}) และสูตรผลบวกกำลัง 1, 2, 3</h2>
  <p class="ch-lead">เครื่องหมาย {m('∑')} (ซิกมา) ไม่ได้น่ากลัวอย่างที่คิด มันคือปุ่มย่อคำสั่ง "ให้แทนค่าตัวแปรทีละตัวแล้วจับบวกกันให้หมด" เท่านั้นเอง</p>
</div>

<h3 class="sub-h3">1. สมบัติ 3 ข้อของซิกมา (ใช้จัดรูปก่อนแทนสูตร)</h3>
<div class="three-col">
  <div class="mini-rule">
    <span class="mr-badge">สมบัติ 1</span>
    <div class="mr-title">ซิกมาของค่าคงที่</div>
    <p><b>{m('∑<sub>i=1</sub><sup>n</sup> c = n · c')}</b><br>
    บวกเลข {m('c')} ซ้ำกัน {m('n')} ตัว (ไม่ใช่ได้ {m('c')} ตัวเดียวนะ)</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">สมบัติ 2</span>
    <div class="mr-title">ดึงค่าคงที่ออกได้</div>
    <p><b>{m('∑<sub>i=1</sub><sup>n</sup> c · a<sub>i</sub> = c ∑<sub>i=1</sub><sup>n</sup> a<sub>i</sub>')}</b><br>
    ตัวคูณที่เป็นเลขคงที่ ดึงออกมาพักไว้นอก {m('∑')} ได้เลย</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">สมบัติ 3</span>
    <div class="mr-title">แจกเข้าบวก–ลบได้</div>
    <p><b>{m('∑(a<sub>i</sub> ± b<sub>i</sub>) = ∑a<sub>i</sub> ± ∑b<sub>i</sub>')}</b><br>
    แยกคิดทีละก้อนได้ แต่<b>ห้ามแจกเข้าคูณหรือหาร</b>เด็ดขาด</p>
  </div>
</div>

<h3 class="sub-h3">2. สามสูตรทองของผลบวกมาตรฐาน (ต้องจำให้แม่น)</h3>
<div class="cheat-grid">
  <div class="cheat-card">
    <div class="cc-formula" style="min-width:215px; white-space:nowrap;">{m('∑<sub>i=1</sub><sup>n</sup> i = ' + frac('n(n + 1)', '2'))}</div>
    <div class="cc-explain"><b>ผลบวกกำลังหนึ่ง</b> ({m('1 + 2 + 3 + … + n')}) เหมือนสูตรอนุกรมเลขคณิต เช่น {m('n = 10')} จะได้ {m(frac('10 × 11', '2') + ' = 55')}</div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula" style="min-width:215px; white-space:nowrap;">{m('∑<sub>i=1</sub><sup>n</sup> i² = ' + frac('n(n + 1)(2n + 1)', '6'))}</div>
    <div class="cc-explain"><b>ผลบวกกำลังสอง</b> ({m('1² + 2² + … + n²')}) <b>ทริคจำ:</b> "ตัวท้าย × ตัวถัดไป × (เอาสองตัวแรกบวกกัน)" แล้วหารด้วย {m('6')}!</div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula" style="min-width:215px; white-space:nowrap;">{m('∑<sub>i=1</sub><sup>n</sup> i³ = [' + frac('n(n + 1)', '2') + ']²')}</div>
    <div class="cc-explain"><b>ผลบวกกำลังสาม</b> ({m('1³ + 2³ + … + n³')}) จำง่ายที่สุด เอาสูตรกำลังหนึ่ง {m('∑i')} มา<b>ยกกำลังสองทั้งก้อน</b>ได้เลย</div>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก</b> ① ถ้าซิกมาไม่ได้เริ่มที่ {m('i = 1')} เช่น {m('∑<sub>i=5</sub><sup>12</sup> a<sub>i</sub>')} ให้ใช้ทริค <b>"บวก 1 ถึงตัวบน ลบด้วย 1 ถึงตัวก่อนเริ่ม"</b>
  คือ {m('∑<sub>i=1</sub><sup>12</sup> a<sub>i</sub> − ∑<sub>i=1</sub><sup>4</sup> a<sub>i</sub>')} (ระวัง ลบถึง {m('4')} ไม่ใช่ลบถึง {m('5')} เพราะเราต้องการเก็บพจน์ที่ {m('5')} เอาไว้)
  ② เจอวงเล็บคูณกัน เช่น {m('∑i(i + 2)')} ต้องกระจายเป็น {m('∑(i² + 2i)')} ก่อน ห้ามจับ {m('(∑i)(∑(i+2))')} นะ
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 2 · กระจายซิกมาแล้วแทนสูตรกำลังสองและกำลังหนึ่ง</div>
  <p class="ex-q">จงหาค่าของ {m('∑<sub>i=1</sub><sup>10</sup> (3i² − 4i + 5)')}</p>
  <div class="ex-sol">
    <b>ขั้นที่ 1 แยกซิกมาและดึงค่าคงที่:</b> {m('3∑<sub>i=1</sub><sup>10</sup> i² − 4∑<sub>i=1</sub><sup>10</sup> i + ∑<sub>i=1</sub><sup>10</sup> 5')}<br>
    <b>ขั้นที่ 2 แทนสูตรด้วย {m('n = 10')}:</b>
    {m('= 3(' + frac('10 · 11 · 21', '6') + ') − 4(' + frac('10 · 11', '2') + ') + 5(10)')}<br>
    <b>ขั้นที่ 3 คิดเลขให้เนียน:</b> {m('= 3(385) − 4(55) + 50 = 1,155 − 220 + 50 = 985')}<br>
    <span class="ans-highlight">ตอบ: 985</span>
  </div>
</div>
"""

P2_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
  <h2 class="ch-title">ลิมิตของลำดับอนันต์ : มองปุ๊บรู้ปั๊บว่าลู่เข้าหรือลู่ออก</h2>
  <p class="ch-lead">การหา {m('lim<sub>n→∞</sub> a<sub>n</sub>')} คือการถามว่า "ถ้าเราวิ่งไปดูพจน์ที่ไกลมากๆ จนเกือบอนันต์ ค่า {m('a<sub>n</sub>')} จะเข้าไปเกาะติดเลขตัวไหน?" ถ้าเกาะเลขเดียวชัดเจนเรียกว่า <b>ลู่เข้า (Convergent)</b></p>
</div>

{SVG_SEQ_LIMIT}

<h3 class="sub-h3">ทริคคิดลิมิต 2 รูปแบบหลักที่ออกสอบทุกปี</h3>
<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">แบบที่ 1 · เศษส่วนพหุนาม</span>
    <div class="mr-title">ดู "ดีกรีสูงสุด (ตัวพี่ใหญ่)" ของเศษและส่วน</div>
    <p>พิจารณา {m('lim<sub>n→∞</sub> ' + frac('A n<sup>p</sup> + …', 'B n<sup>q</sup> + …'))}:<br>
    • <b>ดีกรีบน &lt; ล่าง ({m('p < q')}):</b> ตอบ <b>{m('0')}</b> ทันที<br>
    • <b>ดีกรีบน = ล่าง ({m('p = q')}):</b> ตอบ <b>{m(frac('A', 'B'))}</b> (สัมประสิทธิ์หน้าตัวใหญ่หารกัน)<br>
    • <b>ดีกรีบน &gt; ล่าง ({m('p > q')}):</b> <b>ลู่ออก</b> (หาค่าไม่ได้)</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">แบบที่ 2 · เอกซ์โพเนนเชียล r<sup>n</sup></span>
    <div class="mr-title">เทียบขนาด {m('|r|')} กับ {m('1')} (หารด้วยฐานใหญ่สุด)</div>
    <p>• <b>{m('|r| < 1')}</b> ⇒ {m('lim<sub>n→∞</sub> r<sup>n</sup> = 0')} (ยิ่งยกกำลังยิ่งหดหาย)<br>
    • <b>{m('r = 1')}</b> ⇒ {m('lim 1<sup>n</sup> = 1')} &nbsp;|&nbsp; <b>{m('|r| > 1')} หรือ {m('r = −1')}</b> ⇒ ลู่ออก<br>
    • <b>ทริคหลายฐาน:</b> หารบน–ล่างด้วย<b>ฐานที่ใหญ่ที่สุด</b> ฐานเล็กจะกลายเป็น {m('0')} หมด</p>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก</b> เจอลิมิตรูปผลต่างติดรูท เช่น {m('lim<sub>n→∞</sub> (' + sqrt('n² + bn + c') + ' − n)')} ห้ามเดาว่า {m('∞ − ∞ = 0')} นะ
  ให้<b>คูณด้วยสังยุค (คอนจูเกต)</b> ทั้งเศษและส่วน แล้วค่อยเทียบดีกรีสูงสุด (สูตรลัดจำง่าย: {m('lim(' + sqrt('n² + bn + c') + ' − n) = ' + frac('b', '2'))})!
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 1 · เปรียบเทียบดีกรีสูงสุด &amp; หารด้วยฐานใหญ่สุด</div>
  <p class="ex-q">จงหาค่าของ (ก) {m('lim<sub>n→∞</sub> ' + frac('4n² − 5n + 1', '2n² + 7'))} &nbsp;&nbsp;และ&nbsp;&nbsp; (ข) {m('lim<sub>n→∞</sub> ' + frac('3 · 5<sup>n</sup> + 2<sup>n</sup>', '5<sup>n+1</sup> − 4<sup>n</sup>'))}</p>
  <div class="ex-sol">
    <b>(ก) ดีกรีบน = ดีกรีล่าง = 2:</b> หยิบสัมประสิทธิ์หน้า {m('n²')} มาหารกันเลย ⇒ {m(frac('4', '2') + ' = 2')}<br>
    <b>(ข) ฐานใหญ่สุดคือ {m('5<sup>n</sup>')}:</b> แยก {m('5<sup>n+1</sup> = 5 · 5<sup>n</sup>')} แล้วหารทุกพจน์ด้วย {m('5<sup>n</sup>')} ⇒
    {m('lim ' + frac('3 + (2/5)<sup>n</sup>', '5 − (4/5)<sup>n</sup>') + ' = ' + frac('3 + 0', '5 − 0') + ' = ' + frac('3', '5'))}<br>
    <span class="ans-highlight">ตอบ: (ก) 2 &nbsp;|&nbsp; (ข) {frac('3', '5')}</span>
  </div>
</div>
"""

P2_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 2/2</div>
  <h2 class="ch-title">อนุกรมอนันต์ เทเลสโคปิก และดอกเบี้ยทบต้น–ค่างวด</h2>
  <p class="ch-lead">บวกเลขไปเรื่อยๆ ไม่รู้จบแต่ได้คำตอบเป็นตัวเลขสวยๆ ได้ด้วยเหรอ? ได้สิ เมื่อพจน์หลังๆ เล็กลงไวพอ หรือพจน์กลาง "ตัดกันเอง" จนเกลี้ยง</p>
</div>

<div class="formula-hero">
  <div class="fh-eq">{m('S<sub>∞</sub> = ' + frac('a<sub>1</sub>', '1 − r'))}</div>
  <div class="fh-meta">
    <b>อนุกรมเรขาคณิตอนันต์</b> {m('a<sub>1</sub> + a<sub>1</sub>r + a<sub>1</sub>r² + …')} จะ<b>ลู่เข้า (หาผลบวกได้)</b> เมื่อ <b>{m('|r| < 1')}</b> (คือ {m('−1 < r < 1')}) เท่านั้น
    <div class="fh-note">ระวัง ถ้า {m('|r| ≥ 1')} อนุกรมจะลู่ออกทันที ห้ามเผลอเอาไปแทนสูตรนี้เด็ดขาด</div>
  </div>
</div>

<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">อนุกรมเทเลสโคปิก (Telescopic)</span>
    <div class="mr-title">แยกเศษส่วนย่อย ให้พจน์กลางตัดกันเป็นลูกโซ่</div>
    <p>สูตรแยกตัวเก่ง: <b>{m(frac('1', 'k(k + d)') + ' = ' + frac('1', 'd') + '(' + frac('1', 'k') + ' − ' + frac('1', 'k + d') + ')')}</b><br>
    <b>ทริคทำไว:</b> แทน {m('k = 1, 2, 3, …')} เขียนเรียงลงมาแล้วขีดตัดตัวซ้ำ พจน์ท้ายที่ติด {m('1/N')} จะวิ่งเข้า {m('0')} เหลือแค่หัวที่ตัดไม่หมด</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">ดอกเบี้ยทบต้น &amp; ค่างวด</span>
    <div class="mr-title">คณิตศาสตร์การเงิน = อนุกรมเรขาคณิตในชีวิตจริง</div>
    <p>• <b>ดอกเบี้ยทบต้น:</b> <b>{m('S = P(1 + ' + frac('r', 'k') + ')<sup>kn</sup>')}</b><br>
    ({m('P')} เงินต้น, {m('r')} ดอกเบี้ย/ปี, ทบต้น {m('k')} ครั้ง/ปี, นาน {m('n')} ปี)<br>
    • <b>ค่างวด/ออมสม่ำเสมอ:</b> ดูว่าเงินแต่ละก้อนได้ดอกเบี้ยกี่งวด แล้วรวมเป็นอนุกรมเรขาคณิต</p>
  </div>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 2 · เทเลสโคปิกห่าง 2 พจน์ &amp; แปลงทศนิยมซ้ำด้วย {m('S<sub>∞</sub>')}</div>
  <p class="ex-q">(ก) จงหาค่าของ {m('∑<sub>n=1</sub><sup>∞</sup> ' + frac('1', 'n(n + 2)'))} &nbsp;&nbsp;&nbsp; (ข) จงเขียน {m('0.454545…')} ในรูปเศษส่วนอย่างต่ำ</p>
  <div class="ex-sol">
    <b>(ก) แยกเศษส่วนย่อย (ห่างกัน {m('d = 2')}):</b> {m(frac('1', 'n(n+2)') + ' = ' + frac('1', '2') + '(' + frac('1', 'n') + ' − ' + frac('1', 'n+2') + ')')}<br>
    ลองเขียน {m('S<sub>N</sub> = ' + frac('1', '2') + '[(' + frac('1', '1') + ' − ' + frac('1', '3') + ') + (' + frac('1', '2') + ' − ' + frac('1', '4') + ') + (' + frac('1', '3') + ' − ' + frac('1', '5') + ') + … + (' + frac('1', 'N') + ' − ' + frac('1', 'N+2') + ')]')}<br>
    ตัวที่เริ่มตั้งแต่ {m(frac('1', '3'))} ตัดกันหมด เหลือพจน์หัว 2 ตัวคือ {m('1 + ' + frac('1', '2'))} ส่วนหางวิ่งเข้า {m('0')} ⇒
    {m('S<sub>∞</sub> = ' + frac('1', '2') + '(1 + ' + frac('1', '2') + ') = ' + frac('3', '4'))}<br>
    <b>(ข) แยกเป็นอนุกรมเรขาคณิตอนันต์:</b> {m('0.45 + 0.0045 + …')} มี {m('a<sub>1</sub> = 0.45, r = 0.01')} ⇒
    {m('S<sub>∞</sub> = ' + frac('0.45', '1 − 0.01') + ' = ' + frac('45', '99') + ' = ' + frac('5', '11'))}<br>
    <span class="ans-highlight">ตอบ: (ก) {frac('3', '4')} &nbsp;|&nbsp; (ข) {frac('5', '11')}</span>
  </div>
</div>

<div class="tip-card">
  <div class="tip-title">ทริคทำโจทย์ค่างวด–ออมเงินให้100% โดยไม่ต้องท่องสูตรยาว</div>
  <p>เช็ก 2 จุดก่อนตั้งสมการ: ① <b>อัตราดอกเบี้ยต่องวด</b> {m('i = r/k')} และจำนวนงวดรวม {m('N = kn')}
  ② <b>ฝากต้นงวด vs สิ้นงวด:</b> ถ้าฝาก<b>ต้นงวด</b> เงินก้อนสุดท้ายยังได้ดอกเบี้ยอีก {m('1')} งวด (ก้อนแรกได้ {m('N')} งวด) แต่ถ้าฝาก<b>สิ้นงวด</b> ก้อนสุดท้ายเพิ่งวางตอนครบกำหนดจึงไม่ได้ดอกเบี้ย (เริ่มที่ {m('R')})!</p>
</div>
"""


# ==============================================================================
# 4. EXERCISES & DETAILED SOLUTIONS (20 FRESH VERIFIED PROBLEMS: 10 + 10)
# ==============================================================================
P1_QUESTIONS = [
    {
        "num": 1,
        "tag": "ลำดับเลขคณิต",
        "body": f"ลำดับเลขคณิตหนึ่งมีพจน์ที่ {m('3')} เท่ากับ {m('11')} และพจน์ที่ {m('8')} เท่ากับ {m('31')} จงหาพจน์ที่ {m('20')} ({m('a<sub>20</sub>')}) ของลำดับนี้",
        "short_ans": m("79"),
        "sol_html": (
            "<p><b>ขั้นที่ 1 หาผลต่างร่วม (d):</b> ใช้สูตรเชื่อม 2 พจน์ a<sub>8</sub> − a<sub>3</sub> = (8 − 3)d ⇒ 31 − 11 = 5d ⇒ <b>d = 4</b></p>"
            "<p><b>ขั้นที่ 2 หา a<sub>20</sub>:</b> ต่อจาก a<sub>8</sub> ได้เลยคือ a<sub>20</sub> = a<sub>8</sub> + (20 − 8)d = 31 + 12(4) = 31 + 48 = <b>79</b> <i>(เช็กย้อน: a<sub>1</sub> = 3 ⇒ 3 + 19(4) = 79 ตรงกัน)</i></p>"
        ),
    },
    {
        "num": 2,
        "tag": "อนุกรมเลขคณิต",
        "body": f"จงหาผลบวกของจำนวนเต็มทั้งหมดที่อยู่ระหว่าง {m('50')} ถึง {m('300')} ซึ่งหารด้วย {m('7')} ลงตัว",
        "short_ans": m("6,125"),
        "sol_html": (
            "<p><b>ขั้นที่ 1 หาตัวแรกและตัวท้ายที่หาร 7 ลงตัว:</b> ตัวแรกที่เกิน 50 คือ 56 = 7×8 และตัวสุดท้ายที่น้อยกว่า 300 คือ 294 = 7×42</p>"
            "<p><b>ขั้นที่ 2 หาจำนวนพจน์และผลบวก:</b> นับจาก 8 ถึง 42 ได้ n = 42 − 8 + 1 = 35 จำนวน ⇒ S<sub>35</sub> = (35/2)(56 + 294) = 35 × 175 = <b>6,125</b></p>"
        ),
    },
    {
        "num": 3,
        "tag": "3 พจน์เลขคณิต",
        "body": f"จำนวนจริง {m('3')} จำนวนเรียงกันเป็นลำดับเลขคณิต มีผลบวกเท่ากับ {m('24')} และผลบวกของกำลังสองของทั้งสามจำนวนเท่ากับ {m('242')} จงหาผลคูณของทั้งสามจำนวนนี้",
        "short_ans": m("312"),
        "sol_html": (
            "<p><b>ขั้นที่ 1 สมมติ 3 พจน์สมมาตร:</b> ให้เป็น a − d, a, a + d ⇒ บวกกันได้ 3a = 24 ⇒ <b>a = 8</b></p>"
            "<p><b>ขั้นที่ 2 หา d จากผลบวกกำลังสอง:</b> (8 − d)² + 8² + (8 + d)² = 242 ⇒ 192 + 2d² = 242 ⇒ d² = 25 ⇒ d = ±5</p>"
            "<p><b>สรุปคำตอบ:</b> ทั้งสองกรณีได้ตัวเลขชุดเดียวกันคือ 3, 8, 13 ⇒ ผลคูณ = 3 × 8 × 13 = <b>312</b></p>"
        ),
    },
    {
        "num": 4,
        "tag": "ลำดับเรขาคณิต",
        "body": f"ลำดับเรขาคณิตหนึ่งซึ่งทุกพจน์เป็นจำนวนบวก มี {m('a<sub>2</sub> = 6')} และ {m('a<sub>5</sub> = 162')} จงหาค่าของ {m('a<sub>1</sub> + a<sub>4</sub>')}",
        "short_ans": m("56"),
        "sol_html": (
            "<p><b>ขั้นที่ 1 หาอัตราส่วนร่วม (r):</b> จาก a<sub>5</sub>/a<sub>2</sub> = r<sup>5−2</sup> = r³ ⇒ r³ = 162/6 = 27 ⇒ <b>r = 3</b></p>"
            "<p><b>ขั้นที่ 2 หา a<sub>1</sub> และ a<sub>4</sub>:</b> ได้ a<sub>1</sub> = a<sub>2</sub>/r = 6/3 = 2 และ a<sub>4</sub> = a<sub>2</sub>·r² = 6(3²) = 54 ⇒ a<sub>1</sub> + a<sub>4</sub> = 2 + 54 = <b>56</b></p>"
        ),
    },
    {
        "num": 5,
        "tag": "อนุกรมเรขาคณิต",
        "body": f"จงหาผลบวก {m('7')} พจน์แรกของอนุกรมเรขาคณิต {m('4 − 8 + 16 − 32 + …')}",
        "short_ans": m("172"),
        "sol_html": (
            "<p><b>ขั้นที่ 1 ระบุค่าตั้งต้น:</b> พจน์แรก a<sub>1</sub> = 4, อัตราส่วนร่วม r = (−8)/4 = −2 และ n = 7</p>"
            "<p><b>ขั้นที่ 2 แทนสูตร S<sub>n</sub> = a<sub>1</sub>(1 − r<sup>n</sup>)/(1 − r):</b> S<sub>7</sub> = 4[1 − (−2)<sup>7</sup>]/[1 − (−2)] = 4(1 + 128)/3 = 4(43) = <b>172</b> <i>(ระวัง: (−2)<sup>7</sup> = −128!)</i></p>"
        ),
    },
    {
        "num": 6,
        "tag": "ความสัมพันธ์ Sₙ กับ aₙ",
        "body": f"อนุกรมหนึ่งมีผลบวก {m('n')} พจน์แรกเท่ากับ {m('S<sub>n</sub> = 2n² + 5n')} สำหรับทุกจำนวนเต็มบวก {m('n')} จงหาค่าของ {m('a<sub>1</sub> + a<sub>10</sub>')}",
        "short_ans": m("50"),
        "sol_html": (
            "<p><b>ขั้นที่ 1 หา a<sub>1</sub>:</b> ใช้ a<sub>1</sub> = S<sub>1</sub> = 2(1)² + 5(1) = <b>7</b></p>"
            "<p><b>ขั้นที่ 2 หา a<sub>10</sub> จาก S<sub>10</sub> − S<sub>9</sub>:</b> S<sub>10</sub> = 2(100) + 50 = 250 และ S<sub>9</sub> = 2(81) + 45 = 207 ⇒ a<sub>10</sub> = 250 − 207 = 43 ⇒ a<sub>1</sub> + a<sub>10</sub> = 7 + 43 = <b>50</b></p>"
        ),
    },
    {
        "num": 7,
        "tag": "สัญลักษณ์ซิกมา",
        "body": f"จงหาค่าของ {m('∑<sub>i=1</sub><sup>12</sup> (2i² − 3i + 4)')}",
        "short_ans": m("1,114"),
        "sol_html": (
            "<p><b>ขั้นที่ 1 แยกซิกมาและแทนสูตรด้วย n = 12:</b> ∑i² = (12·13·25)/6 = 650, ∑i = (12·13)/2 = 78 และ ∑4 = 12×4 = 48</p>"
            "<p><b>ขั้นที่ 2 รวมคำตอบ:</b> 2(650) − 3(78) + 48 = 1,300 − 234 + 48 = <b>1,114</b></p>"
        ),
    },
    {
        "num": 8,
        "tag": "ซิกมากำลังสาม",
        "body": f"จงหาค่าของ {m('∑<sub>i=4</sub><sup>8</sup> (i³ − 2i)')}",
        "short_ans": m("1,200"),
        "sol_html": (
            "<p><b>ขั้นที่ 1 แปลงช่วงให้เริ่มที่ 1:</b> คิดแบบ (บวก 1 ถึง 8) ลบด้วย (บวก 1 ถึง 3) ระวังอย่าเผลอลบถึง 4!<br>"
            "• n = 8: ∑i = (8·9)/2 = 36 ⇒ ∑i³ = 36² = 1,296 &nbsp;|&nbsp; • n = 3: ∑i = (3·4)/2 = 6 ⇒ ∑i³ = 6² = 36</p>"
            "<p><b>ขั้นที่ 2 แทนค่าคิดเลข:</b> (1,296 − 36) − 2(36 − 6) = 1,260 − 60 = <b>1,200</b></p>"
        ),
    },
    {
        "num": 9,
        "tag": "ซิกมาผสมเรขาคณิต",
        "body": f"จงหาค่าของ {m('∑<sub>k=1</sub><sup>6</sup> (3 · 2<sup>k−1</sup> + 2k)')}",
        "short_ans": m("231"),
        "sol_html": (
            "<p><b>ขั้นที่ 1 แยกคิด 2 ก้อน:</b> ก้อนแรก ∑3·2<sup>k−1</sup> = 3 + 6 + 12 + … (เรขาคณิต a<sub>1</sub> = 3, r = 2, n = 6) ได้ S<sub>6</sub> = 3(2⁶ − 1)/(2 − 1) = 3(63) = 189</p>"
            "<p><b>ขั้นที่ 2 ก้อนหลัง + รวมคำตอบ:</b> 2∑<sub>k=1</sub><sup>6</sup> k = 2·(6·7)/2 = 42 ⇒ รวมทั้งหมด = 189 + 42 = <b>231</b></p>"
        ),
    },
    {
        "num": 10,
        "tag": "ประยุกต์ A-Level",
        "body": (
            f"กำหนดให้จำนวนจริง {m('x, y, z')} เรียงกันเป็นลำดับเลขคณิตที่มีผลต่างร่วมไม่เป็นศูนย์ และมีผลบวกเท่ากับ {m('15')} "
            f"ถ้า {m('x + 1, y + 4, z + 19')} เรียงกันเป็นลำดับเรขาคณิต จงหาค่าของ {m('x')} ที่มากที่สุดที่เป็นไปได้"
        ),
        "short_ans": m("26"),
        "sol_html": (
            "<p><b>ขั้นที่ 1 สมมติเลขคณิต:</b> ให้ x = y − d, y, z = y + d (d ≠ 0) ⇒ 3y = 15 ⇒ y = 5 ได้ x = 5 − d, y = 5, z = 5 + d</p>"
            "<p><b>ขั้นที่ 2 แทนเงื่อนไขเรขาคณิต:</b> สามพจน์ใหม่คือ 6 − d, 9, 24 + d ⇒ 9² = (6 − d)(24 + d) ⇒ d² + 18d − 63 = 0 ⇒ (d + 21)(d − 3) = 0 ⇒ d = −21, 3</p>"
            "<p><b>ขั้นที่ 3 เช็กค่า x = 5 − d:</b> ถ้า d = 3 ได้ x = 2 แต่ถ้า d = −21 ได้ x = 5 − (−21) = 26 ⇒ ค่ามากที่สุดของ x คือ <b>26</b></p>"
        ),
    },
]

P2_QUESTIONS = [
    {
        "num": 1,
        "tag": "ลิมิตพหุนาม & ราก",
        "body": f"จงหาค่าของ {m('lim<sub>n→∞</sub> [' + frac('6n² − 5n + 2', '3n² + 4n − 1') + ' + ' + frac(sqrt('9n² + 5n'), 'n + 2') + ']')}",
        "short_ans": m("5"),
        "sol_html": (
            "<p><b>แยกหาลิมิตทีละก้อนด้วยดีกรีสูงสุด:</b> ก้อนแรกดีกรี 2 เท่ากัน ⇒ 6/3 = <b>2</b> • ก้อนหลัง √(9n² + 5n) มีดีกรีแท้จริงเท่ากับ 1 (√9n² = 3n) เท่าตัวล่าง n ⇒ √9/1 = <b>3</b></p>"
            "<p><b>สรุปคำตอบ:</b> 2 + 3 = <b>5</b></p>"
        ),
    },
    {
        "num": 2,
        "tag": "ลิมิตเอกซ์โพเนนเชียล",
        "body": f"จงหาค่าของ {m('lim<sub>n→∞</sub> ' + frac('4 · 5<sup>n+1</sup> − 3 · 4<sup>n</sup>', '2 · 5<sup>n</sup> + 3<sup>n+2</sup>'))}",
        "short_ans": m("10"),
        "sol_html": (
            "<p><b>ขั้นที่ 1 แตกกำลังให้เหลือกำลัง n:</b> 4·5<sup>n+1</sup> = 20·5<sup>n</sup> และ 3<sup>n+2</sup> = 9·3<sup>n</sup></p>"
            "<p><b>ขั้นที่ 2 หารบน–ล่างด้วยฐานใหญ่สุด (5<sup>n</sup>):</b> ได้ lim [20 − 3(4/5)<sup>n</sup>] / [2 + 9(3/5)<sup>n</sup>] = (20 − 0)/(2 + 0) = <b>10</b> <i>(เพราะ (4/5)<sup>n</sup> → 0 และ (3/5)<sup>n</sup> → 0)</i></p>"
        ),
    },
    {
        "num": 3,
        "tag": "ลิมิตคูณสังยุค",
        "body": f"จงหาค่าของ {m('lim<sub>n→∞</sub> (' + sqrt('4n² + 12n + 5') + ' − 2n)')}",
        "short_ans": m("3"),
        "sol_html": (
            "<p><b>ขั้นที่ 1 คูณด้วยสังยุค √(4n² + 12n + 5) + 2n ทั้งบน–ล่าง:</b> ได้ lim [(4n² + 12n + 5) − 4n²] / [√(4n² + 12n + 5) + 2n] = lim (12n + 5) / [√(4n² + 12n + 5) + 2n]</p>"
            "<p><b>ขั้นที่ 2 เทียบดีกรีสูงสุด (ดีกรี 1 เท่ากัน):</b> สัมประสิทธิ์หน้า n บน–ล่างคือ 12 / (√4 + 2) = 12/4 = <b>3</b></p>"
        ),
    },
    {
        "num": 4,
        "tag": "อนุกรมเรขาคณิตอนันต์",
        "body": f"จงหาผลบวกของอนุกรมอนันต์ {m('12 − 8 + ' + frac('16', '3') + ' − ' + frac('32', '9') + ' + …')}",
        "short_ans": m(frac("36", "5")),
        "sol_html": (
            "<p><b>ขั้นที่ 1 เช็กเงื่อนไขลู่เข้า:</b> พจน์แรก a<sub>1</sub> = 12, อัตราส่วนร่วม r = (−8)/12 = −2/3 • เนื่องจาก |r| = 2/3 &lt; 1 จึงลู่เข้าและใช้สูตร S<sub>∞</sub> ได้</p>"
            "<p><b>ขั้นที่ 2 แทนสูตร S<sub>∞</sub> = a<sub>1</sub>/(1 − r):</b> S<sub>∞</sub> = 12 / [1 − (−2/3)] = 12 / (5/3) = 12 × (3/5) = <b>36/5</b> (หรือ 7.2)</p>"
        ),
    },
    {
        "num": 5,
        "tag": "โจทย์ลูกบอลกระเด้ง",
        "body": f"ปล่อยลูกบอลในแนวดิ่งจากความสูง {m('18')} เมตร เมื่อลูกบอลกระทบพื้นแต่ละครั้งจะกระเด้งขึ้นไปสูงเป็น {m(frac('2', '3'))} ของความสูงเดิมเสมอ จงหาระยะทางทั้งหมดที่ลูกบอลเคลื่อนที่ได้จนกว่าจะหยุดนิ่ง",
        "short_ans": f"{m('90')} เมตร",
        "sol_html": (
            "<p><b>จุดควรระวัง</b> รอบแรกตก<b>ลงอย่างเดียว</b> 18 ม. แต่รอบกระเด้งถัดไปมีทั้ง<b>ขาขึ้น + ขาลง</b> จึงต้องคูณ 2! (ความสูงกระเด้งครั้งแรก = 18 × 2/3 = 12 ม.)</p>"
            "<p><b>คิดระยะทางรวม:</b> 18 + 2(12 + 8 + 16/3 + …) = 18 + 2 · [12 / (1 − 2/3)] = 18 + 2(36) = 18 + 72 = <b>90 เมตร</b></p>"
        ),
    },
    {
        "num": 6,
        "tag": "อนุกรมอนันต์แยกก้อน",
        "body": f"จงหาค่าของ {m('∑<sub>n=1</sub><sup>∞</sup> ' + frac('2<sup>n</sup> + (−3)<sup>n</sup>', '6<sup>n</sup>'))}",
        "short_ans": m(frac("1", "6")),
        "sol_html": (
            "<p><b>ขั้นที่ 1 แยกเป็น 2 อนุกรมเรขาคณิตอนันต์:</b> ∑(2/6)<sup>n</sup> + ∑(−3/6)<sup>n</sup> = ∑(1/3)<sup>n</sup> + ∑(−1/2)<sup>n</sup> (เริ่มที่ n = 1 และ |r| &lt; 1 ทั้งคู่)</p>"
            "<p><b>ขั้นที่ 2 แทนสูตร S<sub>∞</sub> ทีละก้อน:</b> ก้อนแรก = (1/3)/(1 − 1/3) = 1/2 • ก้อนหลัง = (−1/2)/(1 + 1/2) = −1/3 ⇒ รวม = 1/2 − 1/3 = <b>1/6</b></p>"
        ),
    },
    {
        "num": 7,
        "tag": "เทเลสโคปิก (พื้นฐาน)",
        "body": f"จงหาค่าของอนุกรมอนันต์ {m('∑<sub>n=1</sub><sup>∞</sup> ' + frac('1', '(2n − 1)(2n + 1)'))}",
        "short_ans": m(frac("1", "2")),
        "sol_html": (
            "<p><b>ขั้นที่ 1 แยกเศษส่วนย่อย:</b> สองวงเล็บห่างกัน 2 จึงได้ 1/[(2n − 1)(2n + 1)] = (1/2)[1/(2n − 1) − 1/(2n + 1)]</p>"
            "<p><b>ขั้นที่ 2 ตัดกันแล้วเทคลิมิต:</b> S<sub>N</sub> = (1/2)[(1 − 1/3) + (1/3 − 1/5) + … + (1/(2N−1) − 1/(2N+1))] = (1/2)[1 − 1/(2N+1)] ⇒ เมื่อ N → ∞ ได้ S<sub>∞</sub> = <b>1/2</b></p>"
        ),
    },
    {
        "num": 8,
        "tag": "เทเลสโคปิก (ห่าง 3 พจน์)",
        "body": f"จงหาค่าของอนุกรมอนันต์ {m('∑<sub>n=1</sub><sup>∞</sup> ' + frac('6', 'n(n + 3)'))}",
        "short_ans": m(frac("11", "3")),
        "sol_html": (
            "<p><b>ขั้นที่ 1 แยกเศษส่วนย่อย (ห่างกัน d = 3):</b> 6/[n(n + 3)] = (6/3)[1/n − 1/(n + 3)] = 2[1/n − 1/(n + 3)]</p>"
            "<p><b>ขั้นที่ 2 ดูพจน์หัวที่ตัดไม่หมด:</b> S<sub>N</sub> = 2[(1 − 1/4) + (1/2 − 1/5) + (1/3 − 1/6) + (1/4 − 1/7) + …] พจน์ตั้งแต่ 1/4 ตัดกันหมด เหลือหัว 3 ตัวคือ 1 + 1/2 + 1/3 ส่วนหางวิ่งเข้า 0</p>"
            "<p><b>สรุปคำตอบ:</b> S<sub>∞</sub> = 2(1 + 1/2 + 1/3) = 2(11/6) = <b>11/3</b></p>"
        ),
    },
    {
        "num": 9,
        "tag": "ดอกเบี้ยทบต้น",
        "body": (
            f"น้องบรีซนำเงินจำนวน {m('40,000')} บาท ไปฝากธนาคารที่ให้อัตราดอกเบี้ย {m('10%')} ต่อปี "
            f"โดยคิดดอกเบี้ยทบต้นทุก {m('6')} เดือน เป็นระยะเวลา {m('1')} ปี {m('6')} เดือน เมื่อครบกำหนด น้องบรีซจะมีเงินรวมทั้งหมดกี่บาท?"
        ),
        "short_ans": f"{m('46,305')} บาท",
        "sol_html": (
            "<p><b>ขั้นที่ 1 แปลงเป็นงวดละ 6 เดือน:</b> ทบต้นปีละ k = 2 ครั้ง ⇒ ดอกเบี้ยต่องวด i = 10%/2 = 5% = 0.05 • ระยะเวลา 1.5 ปี ⇒ จำนวนงวด N = 2 × 1.5 = 3 งวด</p>"
            "<p><b>ขั้นที่ 2 แทนสูตร S = P(1 + i)<sup>N</sup>:</b> S = 40,000(1.05)³ = 40,000(21/20)³ = 40,000 × (9,261/8,000) = 5 × 9,261 = <b>46,305 บาท</b></p>"
        ),
    },
    {
        "num": 10,
        "tag": "ค่างวด / ออมเงิน (A-Level)",
        "body": (
            f"น้องมินนี่ฝากเงินเข้าบัญชี<b>ทุกต้นปี</b> ปีละ {m('10,000')} บาท ติดต่อกันเป็นเวลา {m('4')} ปี "
            f"ในบัญชีที่ให้อัตราดอกเบี้ย {m('10%')} ต่อปี โดยคิดดอกเบี้ยทบต้นทุกปี เมื่อครบกำหนดสิ้นปีที่ {m('4')} น้องมินนี่จะมีเงินรวมทั้งหมดกี่บาท?"
        ),
        "short_ans": f"{m('51,051')} บาท",
        "sol_html": (
            "<p><b>ขั้นที่ 1 ไล่ดอกเบี้ยทีละก้อน (ฝากต้นปี ⇒ ก้อนสุดท้ายก็ได้ดอกเบี้ย 1 ปี):</b> เงินรวม = 10,000(1.1)¹ + 10,000(1.1)² + 10,000(1.1)³ + 10,000(1.1)⁴</p>"
            "<p><b>ขั้นที่ 2 ใช้สูตรอนุกรมเรขาคณิต (a<sub>1</sub> = 11,000, r = 1.1, n = 4):</b> S<sub>4</sub> = 11,000(1.1⁴ − 1)/(1.1 − 1) = 110,000(0.4641) = <b>51,051 บาท</b> <i>(ตรวจเช็ก: 11,000 + 12,100 + 13,310 + 14,641 = 51,051)</i></p>"
        ),
    },
]


# ==============================================================================
# 5. BUILD SPECIFICATION & RENDER PDF
# ==============================================================================
SPEC = {
    "chapter_no": "12",
    "kicker": "คณิตศาสตร์ ม.ปลาย · บทที่ 12",
    "title_main": "ลำดับและอนุกรม",
    "title_accent": "(Sequences & Series)",
    "subtitle": (
        "ปูพื้นฐานลำดับและอนุกรมจำกัด สัญลักษณ์ซิกมา (∑) ลิมิตของลำดับอนันต์ "
        "อนุกรมอนันต์แบบเรขาคณิตและเทเลสโคปิก ไปจนถึงดอกเบี้ยทบต้น–ค่างวด "
        "พร้อมโจทย์ฝึกมือ 20 ข้อและเฉลยละเอียดทีละขั้น"
    ),
    "parts": [
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "ลำดับและอนุกรมจำกัด (เลขคณิต เรขาคณิต และซิกมา ∑)",
            "toc_desc": "ตารางเทียบเลขคณิต–เรขาคณิต สูตร ∑i, ∑i², ∑i³ และทริคจัดรูป",
            "theory_pages": [
                {
                    "title": "ลำดับเลขคณิต vs ลำดับเรขาคณิต และอนุกรมจำกัด",
                    "toc_title": "ลำดับและอนุกรมเลขคณิต vs เรขาคณิต",
                    "toc_desc": "ตารางเปรียบเทียบครบทุกสูตร + ทริคสมมติ 3 พจน์และ Sₙ − Sₙ₋₁",
                    "html": P1_THEORY_1,
                },
                {
                    "title": "สัญลักษณ์ซิกมา (∑) และสูตรผลบวกมาตรฐาน",
                    "toc_title": "สัญลักษณ์ซิกมา (∑) และสูตร ∑i, ∑i², ∑i³",
                    "toc_desc": "สมบัติ 3 ข้อของซิกมา สูตรกำลัง 1–3 และวิธีแก้ช่วงที่ไม่เริ่มจาก 1",
                    "html": P1_THEORY_2,
                },
            ],
            "questions": P1_QUESTIONS,
            "ex_per_page": 3,
        },
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "ลิมิตของลำดับอนันต์ อนุกรมอนันต์ และดอกเบี้ยทบต้น–ค่างวด",
            "toc_desc": "กราฟการลู่เข้า สูตร S∞ เทเลสโคปิก และการเงิน ม.ปลาย",
            "theory_pages": [
                {
                    "title": "ลิมิตของลำดับอนันต์และกราฟการลู่เข้า",
                    "toc_title": "ลิมิตของลำดับอนันต์ + กราฟการลู่เข้า",
                    "toc_desc": "เทียบดีกรีสูงสุด หารฐานใหญ่สุด และทริคคูณสังยุครากที่สอง",
                    "html": P2_THEORY_1,
                },
                {
                    "title": "อนุกรมอนันต์ เทเลสโคปิก และดอกเบี้ยทบต้น–ค่างวด",
                    "toc_title": "อนุกรมเรขาคณิตอนันต์ เทเลสโคปิก และดอกเบี้ย–ค่างวด",
                    "toc_desc": "สูตร S∞ = a₁/(1−r) วิธีแยกเศษส่วนย่อยตัดกัน และคณิตศาสตร์การเงิน",
                    "html": P2_THEORY_2,
                },
            ],
            "questions": P2_QUESTIONS,
            "ex_per_page": 3,
        },
    ],
}


def verify_no_forbidden_phrases(spec):
    """Ensure forbidden meta-phrases never appear in visible text."""
    forbidden = ["ฉบับปรับปรุงใหม่", "ภาษามนุษย์"]
    blob = str(spec)
    for phrase in forbidden:
        assert phrase not in blob, f"Forbidden phrase found in spec: {phrase}"
    print("FORBIDDEN-PHRASE CHECK PASSED 100%!")


if __name__ == "__main__":
    verify_all_answers()
    verify_no_forbidden_phrases(SPEC)
    result = build_handout_pdf(SPEC, OUTPUT_PDF)
    print("BUILD SUMMARY:", result)
