#!/usr/bin/env python3
"""
WannBreeze Math Handout บทที่ 14 : สถิติ (Statistics)
-------------------------------------------------------
- ส่วนที่ 1 : ค่ากลางข้อมูล (ค่าเฉลี่ยเลขคณิต, มัธยฐาน, ฐานนิยม) และตำแหน่งข้อมูล (ควอร์ไทล์ เปอร์เซ็นไทล์ แผนภาพกล่อง)
              (2 หน้าเนื้อหาเข้าใจง่าย + สมบัติค่าเฉลี่ยรวมและแปลงข้อมูล y=ax+b + SVG แผนภาพกล่อง Box Plot + แบบฝึกหัด 10 ข้อ)
- ส่วนที่ 2 : การวัดการกระจาย (พิสัย, ความแปรปรวน, ส่วนเบี่ยงเบนมาตรฐาน S.D.), ค่ามาตรฐาน (Z-score) และเส้นโค้งปกติ
              (2 หน้าเนื้อหาเข้าใจง่าย + สูตร S.D. และสมบัติเมื่อบวก/คูณข้อมูล + SVG เส้นโค้งปกติ Bell Curve + แบบฝึกหัด 10 ข้อ)
- ตรวจคำตอบครบทั้ง 20 ข้อ (+ ตัวอย่างทั้ง 4 ข้อ) ด้วย Python assert (statistics, Fraction, math.sqrt) ก่อนสร้าง PDF
"""
import math
import statistics
import sys
from fractions import Fraction

sys.path.insert(0, "/Users/pongsakron/Documents/WannBreeze/tools")
from wannbreeze_handout_engine import build_handout_pdf, frac, m, sqrt

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/WannBreeze_บทที่14_สถิติ.pdf"


def overbar(ch):
    """Crisp mean overbar (x-bar, y-bar, z-bar) without colliding with Thai line height."""
    return (
        '<span style="border-top:1.1px solid currentColor; padding-top:0.5px; '
        f'display:inline-block; line-height:1.0;">{ch}</span>'
    )


XBAR = overbar("x")
YBAR = overbar("y")
ZBAR = overbar("z")
XB = '<span class="vec">x</span>'
YB = '<span class="vec">y</span>'


def thai_percentile(data, p):
    """
    Official Thai high-school (สสวท.) ungrouped percentile / quartile formula:
      position = p * (n + 1) / 100
    Exact computation using fractions.Fraction.
    """
    s = sorted(Fraction(v) for v in data)
    n = len(s)
    pos = Fraction(p * (n + 1), 100)
    k = int(pos)  # 1-based lower index
    d = pos - k
    if k <= 0:
        return s[0]
    if k >= n:
        return s[-1]
    if d == 0:
        return s[k - 1]
    return s[k - 1] + d * (s[k] - s[k - 1])


def thai_quartile(data, r):
    return thai_percentile(data, 25 * r)


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL 20 PROBLEMS + 4 WORKED EXAMPLES)
# ==============================================================================
def verify_all_answers():
    # ------------------ WORKED EXAMPLES CHECK ------------------
    # Example 1 (P1 Theory 1): combined mean & shift
    mean_ex1 = Fraction(20 * 72 + 30 * 82, 20 + 30)
    assert mean_ex1 == 78
    assert mean_ex1 + 4 == 82

    # Example 2 (P1 Theory 2): quartiles, IQR, outlier & P80
    ex2_data = [15, 22, 26, 30, 34, 40, 75]
    q1_ex2, q2_ex2, q3_ex2 = thai_quartile(ex2_data, 1), thai_quartile(ex2_data, 2), thai_quartile(ex2_data, 3)
    assert (q1_ex2, q2_ex2, q3_ex2) == (22, 30, 40)
    assert q2_ex2 == statistics.median(ex2_data)
    iqr_ex2 = q3_ex2 - q1_ex2
    assert iqr_ex2 == 18
    upper_fence_ex2 = q3_ex2 + Fraction(3, 2) * iqr_ex2
    assert upper_fence_ex2 == 67 and 75 > upper_fence_ex2
    assert thai_percentile(ex2_data, 80) == 54

    # Example 3 (P2 Theory 1): population variance, SD & linear transform y = 3x - 5
    ex3_data = [4, 6, 8, 10, 12]
    mu_ex3 = Fraction(sum(ex3_data), len(ex3_data))
    var_ex3 = Fraction(sum((x - mu_ex3) ** 2 for x in ex3_data), len(ex3_data))
    assert mu_ex3 == 8 and var_ex3 == 8
    assert math.isclose(statistics.pvariance(ex3_data), float(var_ex3))
    assert math.isclose(statistics.pstdev(ex3_data), 2 * math.sqrt(2))
    ex3_y = [3 * x - 5 for x in ex3_data]
    assert statistics.mean(ex3_y) == 19
    assert math.isclose(statistics.pvariance(ex3_y), 72.0)
    assert math.isclose(statistics.pstdev(ex3_y), 6 * math.sqrt(2))

    # Example 4 (P2 Theory 2): Z-score & normal curve count
    z_ex4 = Fraction(80 - 65, 10)
    assert z_ex4 == Fraction(3, 2)
    p_gt_ex4 = Fraction(1) - Fraction(9332, 10000)
    assert p_gt_ex4 == Fraction(668, 10000)
    assert p_gt_ex4 * 2500 == 167

    # ------------------ PART 1: CENTRAL TENDENCY & POSITION (10 Qs) ------------------
    # Q1: 45, 55, 50, 60, 55, 40, 97, 55, 65 -> mean=58, med=55, mode=55, sum=168
    q1_data = [45, 55, 50, 60, 55, 40, 97, 55, 65]
    q1_mean = Fraction(sum(q1_data), len(q1_data))
    q1_med = statistics.median(q1_data)
    q1_mode = statistics.mode(q1_data)
    assert q1_mean == 58 and q1_med == 55 and q1_mode == 55
    assert q1_mean + q1_med + q1_mode == 168

    # Q2: 15 students mean=74; misrecorded 62 as 26 and 85 as 91 -> correct mean=76
    q2_sum_old = 15 * 74
    q2_sum_new = q2_sum_old - 26 + 62 - 91 + 85
    assert Fraction(q2_sum_new, 15) == 76

    # Q3: 40 members, boys mean=64, girls mean=52, combined mean=56.5 -> boys=15
    n_boys = Fraction(40 * Fraction(565, 10) - 40 * 52, 64 - 52)
    assert n_boys == 15
    assert Fraction(15 * 64 + 25 * 52, 40) == Fraction(565, 10)

    # Q4: Weighted mean (GPA): (3*4.0 + 3*3.5 + 2*3.0 + 2*g)/10 = 3.55 -> g = 3.5
    q4_g = (Fraction(355, 100) * 10 - (3 * Fraction(4) + 3 * Fraction(7, 2) + 2 * Fraction(3))) / 2
    assert q4_g == Fraction(7, 2)

    # Q5: n=12, xbar=18, y_i = 2x_i - 5 -> sum(y_i + 4) = 420
    q5_ybar = 2 * 18 - 5
    q5_ans = 12 * (q5_ybar + 4)
    assert q5_ybar == 31 and q5_ans == 420

    # Q6: Sorted positive integers 10, a, 16, b, 28, 32; unique mode=16, mean=21 -> a=16, b=24, Med=20
    q6_sum_ab = 6 * 21 - (10 + 16 + 28 + 32)
    assert q6_sum_ab == 40
    # Check candidate 1: a = 16 -> b = 24 (valid order: 10 <= 16 <= 16 <= 24 <= 28 <= 32)
    a6, b6 = 16, q6_sum_ab - 16
    q6_data = [10, a6, 16, b6, 28, 32]
    assert q6_data == sorted(q6_data)
    assert statistics.multimode(q6_data) == [16]
    assert statistics.mean(q6_data) == 21
    assert statistics.median(q6_data) == 20
    # Check candidate 2: b = 16 -> a = 24 (violates a <= 16)
    assert (q6_sum_ab - 16) > 16

    # Q7: 11 scores -> Q1=27, Q2=33, Q3=40, IQR=13
    q7_data = [24, 38, 19, 42, 31, 27, 45, 35, 29, 40, 33]
    q7_q1 = thai_quartile(q7_data, 1)
    q7_q2 = thai_quartile(q7_data, 2)
    q7_q3 = thai_quartile(q7_data, 3)
    assert (q7_q1, q7_q2, q7_q3) == (27, 33, 40)
    assert q7_q3 - q7_q1 == 13

    # Q8: 9 values sorted: 12, 15, 18, 20, 24, 28, 32, 36, 45 -> P75 - P32 = 34 - 18.4 = 15.6
    q8_data = [12, 15, 18, 20, 24, 28, 32, 36, 45]
    p75_q8 = thai_percentile(q8_data, 75)
    p32_q8 = thai_percentile(q8_data, 32)
    assert p75_q8 == 34 and p32_q8 == Fraction(184, 10)
    assert p75_q8 - p32_q8 == Fraction(156, 10)

    # Q9: 7 values sorted: 24, 28, 30, 32, 35, 38, k; k is outlier -> k > 53, min int k = 54
    q9_sample = [24, 28, 30, 32, 35, 38, 54]
    q9_q1, q9_q3 = thai_quartile(q9_sample, 1), thai_quartile(q9_sample, 3)
    q9_iqr = q9_q3 - q9_q1
    q9_upper = q9_q3 + Fraction(3, 2) * q9_iqr
    assert (q9_q1, q9_q3, q9_iqr, q9_upper) == (28, 38, 10, 53)
    assert 53 <= q9_upper and 54 > q9_upper

    # Q10: Freq table x=[2,4,6,8,10], f=[3,5,k,4,2], mean=5.7 -> k=6, Med=6
    k10 = 6
    q10_expanded = [2] * 3 + [4] * 5 + [6] * k10 + [8] * 4 + [10] * 2
    assert Fraction(sum(q10_expanded), len(q10_expanded)) == Fraction(57, 10)
    assert statistics.median(q10_expanded) == 6

    # ------------------ PART 2: DISPERSION, Z-SCORE & NORMAL CURVE (10 Qs) ------------------
    # Q1: Population 12, 16, 18, 20, 24 -> mu=18, var=16, sd=4
    p2_q1 = [12, 16, 18, 20, 24]
    assert statistics.mean(p2_q1) == 18
    assert statistics.pvariance(p2_q1) == 16
    assert statistics.pstdev(p2_q1) == 4

    # Q2: Sample 14, 18, 20, 20, 22, 26 -> xbar=20, s^2=16, s=4
    p2_q2 = [14, 18, 20, 20, 22, 26]
    assert statistics.mean(p2_q2) == 20
    assert statistics.variance(p2_q2) == 16
    assert statistics.stdev(p2_q2) == 4

    # Q3: Population N=10, sum(x)=120, sum(x^2)=1690 -> mu=12, sigma^2=25, sigma=5
    mu3 = Fraction(120, 10)
    var3 = Fraction(1690, 10) - mu3 ** 2
    assert mu3 == 12 and var3 == 25 and math.isqrt(int(var3)) == 5

    # Q4: xbar=30, SD=6, y = 100 - 2.5x -> ybar=25, SD(y)=15, Var(y)=225
    ybar4 = 100 - Fraction(5, 2) * 30
    sd4 = abs(Fraction(-5, 2)) * 6
    var4 = sd4 ** 2
    assert (ybar4, sd4, var4) == (25, 15, 225)

    # Q5: C.V. height = 8/160 = 0.05, weight = 4/50 = 0.08 -> weight has larger relative dispersion
    cv_h = Fraction(8, 160)
    cv_w = Fraction(4, 50)
    assert cv_h == Fraction(5, 100) and cv_w == Fraction(8, 100) and cv_w > cv_h

    # Q6: Combined population variance: A(10, mu=20, sd=2), B(10, mu=28, sd=6) -> mu=24, var=36, sd=6
    sum_x2_a = 10 * (2 ** 2 + 20 ** 2)
    sum_x2_b = 10 * (6 ** 2 + 28 ** 2)
    mu_comb = Fraction(10 * 20 + 10 * 28, 20)
    var_comb = Fraction(sum_x2_a + sum_x2_b, 20) - mu_comb ** 2
    assert (sum_x2_a, sum_x2_b, mu_comb, var_comb) == (4040, 8200, 24, 36)
    assert math.isqrt(int(var_comb)) == 6

    # Q7: Z-score comparison: Math (78, mu=66, sd=8) -> 1.5; Chem (82, mu=72, sd=5) -> 2.0 -> Chem better
    z_math = Fraction(78 - 66, 8)
    z_chem = Fraction(82 - 72, 5)
    assert z_math == Fraction(3, 2) and z_chem == 2 and z_chem > z_math

    # Q8: 56 -> z=-0.5, 86 -> z=+2.0 => sigma=12, mu=62; z=+1.25 -> x=77
    sigma8 = Fraction(86 - 56, Fraction(2) - Fraction(-1, 2))
    mu8 = 56 - Fraction(-1, 2) * sigma8
    x8 = mu8 + Fraction(5, 4) * sigma8
    assert (sigma8, mu8, x8) == (12, 62, 77)
    assert Fraction(56 - mu8, sigma8) == Fraction(-1, 2)
    assert Fraction(86 - mu8, sigma8) == 2

    # Q9: Normal(mu=200, sd=15), N=2000, between 185 and 230 with P(Z<=1)=0.8413, P(Z<=2)=0.9772 -> 1637
    z9_lo = Fraction(185 - 200, 15)
    z9_hi = Fraction(230 - 200, 15)
    assert z9_lo == -1 and z9_hi == 2
    p9_lo = Fraction(1) - Fraction(8413, 10000)
    p9_area = Fraction(9772, 10000) - p9_lo
    assert p9_area == Fraction(8185, 10000)
    assert p9_area * 2000 == 1637

    # Q10: Normal(mu=64, var=64 -> sd=8), Top 10% (P(Z<=1.28)=0.90) -> x = 74.24
    sd10 = math.isqrt(64)
    x10 = 64 + Fraction(128, 100) * sd10
    assert sd10 == 8 and x10 == Fraction(7424, 100)


# ==============================================================================
# 2. CLEAN INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE, ZERO LABEL OVERLAP)
# ==============================================================================
SVG_BOX_PLOT = """
<svg viewBox="0 0 640 166" width="100%" height="156" xmlns="http://www.w3.org/2000/svg"
     style="display:block; margin: 2px auto 7px auto;">
  <!-- Background Card -->
  <rect x="4" y="4" width="632" height="158" rx="11" fill="#FAFBFD" stroke="#D9E8F7" stroke-width="1.3"/>

  <!-- Top Title Pill -->
  <rect x="132" y="10" width="376" height="21" rx="10" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="320" y="24" text-anchor="middle" font-size="11.2" font-weight="700" fill="#256BA8">
    แผนภาพกล่อง (Box Plot) แบ่งข้อมูลเป็น 4 ช่วง ช่วงละ 25% เท่าๆ กัน
  </text>

  <!-- IQR Top Bracket (Q1=180 to Q3=410) -->
  <path d="M 180 57 L 180 48 L 410 48 L 410 57" fill="none" stroke="#C94584" stroke-width="1.7"/>
  <rect x="210" y="36" width="170" height="19" rx="9.5" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="295" y="49" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">
    IQR = Q₃ − Q₁ (กลาง 50%)
  </text>

  <!-- Left Whisker (Min=68 to Q1=180) -->
  <line x1="68" y1="84" x2="180" y2="84" stroke="#E05A9A" stroke-width="2.6"/>
  <line x1="68" y1="69" x2="68" y2="99" stroke="#E05A9A" stroke-width="2.6" stroke-linecap="round"/>

  <!-- Right Whisker (Q3=410 to Max=502) -->
  <line x1="410" y1="84" x2="502" y2="84" stroke="#3B9EE3" stroke-width="2.6"/>
  <line x1="502" y1="69" x2="502" y2="99" stroke="#3B9EE3" stroke-width="2.6" stroke-linecap="round"/>

  <!-- Box Left Half: Q1 to Q2 (Pastel Pink) -->
  <rect x="180" y="62" width="115" height="44" rx="4" fill="#FFE4F0" stroke="#EC74A8" stroke-width="2.2"/>
  <!-- Box Right Half: Q2 to Q3 (Pastel Sky-Blue) -->
  <rect x="295" y="62" width="115" height="44" rx="4" fill="#E0F2FE" stroke="#3B9EE3" stroke-width="2.2"/>
  <!-- Median Divider -->
  <line x1="295" y1="60" x2="295" y2="108" stroke="#254B73" stroke-width="3" stroke-linecap="round"/>

  <!-- 25% Labels (4 segments) -->
  <text x="124" y="76" text-anchor="middle" font-size="11.5" font-weight="800" fill="#C94584">25%</text>
  <text x="237" y="88" text-anchor="middle" font-size="12" font-weight="800" fill="#BE3B78">25%</text>
  <text x="352" y="88" text-anchor="middle" font-size="12" font-weight="800" fill="#256BA8">25%</text>
  <text x="456" y="76" text-anchor="middle" font-size="11.5" font-weight="800" fill="#256BA8">25%</text>

  <!-- Outlier Dot -->
  <line x1="508" y1="84" x2="564" y2="84" stroke="#CBD5E1" stroke-width="1.5" stroke-dasharray="4 3"/>
  <circle cx="576" cy="84" r="6" fill="#EC74A8" stroke="#FFFFFF" stroke-width="1.8"/>
  <text x="576" y="68" text-anchor="middle" font-size="10.2" font-weight="700" fill="#BE3B78">ค่านอกเกณฑ์</text>
  <text x="576" y="106" text-anchor="middle" font-size="9.5" font-weight="600" fill="#64748B">(Outlier)</text>

  <!-- Number Line Axis -->
  <line x1="36" y1="122" x2="606" y2="122" stroke="#94A3B8" stroke-width="1.4"/>
  <!-- Ticks -->
  <line x1="68" y1="117" x2="68" y2="127" stroke="#E05A9A" stroke-width="1.8"/>
  <line x1="180" y1="117" x2="180" y2="127" stroke="#E05A9A" stroke-width="1.8"/>
  <line x1="295" y1="117" x2="295" y2="127" stroke="#254B73" stroke-width="2"/>
  <line x1="410" y1="117" x2="410" y2="127" stroke="#3B9EE3" stroke-width="1.8"/>
  <line x1="502" y1="117" x2="502" y2="127" stroke="#3B9EE3" stroke-width="1.8"/>

  <!-- Bottom Labels (2 clean non-overlapping rows) -->
  <text x="68" y="140" text-anchor="middle" font-size="11.2" font-weight="700" fill="#BE3B78">Min</text>
  <text x="68" y="153" text-anchor="middle" font-size="9.4" fill="#64748B">ค่าต่ำสุด</text>

  <text x="180" y="140" text-anchor="middle" font-size="11.5" font-weight="800" fill="#BE3B78">Q₁</text>
  <text x="180" y="153" text-anchor="middle" font-size="9.4" fill="#64748B">(P₂₅)</text>

  <text x="295" y="140" text-anchor="middle" font-size="11.5" font-weight="800" fill="#254B73">Q₂ = Med</text>
  <text x="295" y="153" text-anchor="middle" font-size="9.4" fill="#64748B">(P₅₀)</text>

  <text x="410" y="140" text-anchor="middle" font-size="11.5" font-weight="800" fill="#256BA8">Q₃</text>
  <text x="410" y="153" text-anchor="middle" font-size="9.4" fill="#64748B">(P₇₅)</text>

  <text x="502" y="140" text-anchor="middle" font-size="11.2" font-weight="700" fill="#256BA8">Max</text>
  <text x="502" y="153" text-anchor="middle" font-size="9.4" fill="#64748B">สูงสุดปกติ</text>

  <text x="576" y="140" text-anchor="middle" font-size="9.5" font-weight="700" fill="#C94584">&gt; Q₃+1.5IQR</text>
  <text x="576" y="153" text-anchor="middle" font-size="9.2" fill="#64748B">หรือ &lt; Q₁−1.5IQR</text>
</svg>
"""


def _build_normal_curve_svg():
    """Generate a mathematically exact Gaussian bell curve SVG with 68–95–99.7% rule."""
    cx = 320.0
    sigma_px = 80.0
    y_base = 128.0
    peak_h = 84.0

    def gx(z):
        return cx + z * sigma_px

    def gy(z):
        return y_base - peak_h * math.exp(-0.5 * z * z)

    def area_path(z1, z2, steps=36):
        pts = [f"M {gx(z1):.1f} {y_base:.1f}"]
        for i in range(steps + 1):
            z = z1 + (z2 - z1) * i / steps
            pts.append(f"L {gx(z):.1f} {gy(z):.1f}")
        pts.append(f"L {gx(z2):.1f} {y_base:.1f} Z")
        return " ".join(pts)

    curve_pts = []
    for i in range(137):
        z = -3.4 + 6.8 * i / 136
        cmd = "M" if i == 0 else "L"
        curve_pts.append(f"{cmd} {gx(z):.1f} {gy(z):.1f}")
    curve_d = " ".join(curve_pts)

    # Shaded regions
    mid_1 = area_path(-1.0, 1.0, 40)
    left_2 = area_path(-2.0, -1.0, 24)
    right_2 = area_path(1.0, 2.0, 24)
    left_3 = area_path(-3.0, -2.0, 20)
    right_3 = area_path(2.0, 3.0, 20)

    vlines = []
    for z in [-3, -2, -1, 0, 1, 2, 3]:
        x = gx(z)
        y = gy(z)
        if z == 0:
            vlines.append(
                f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{y_base:.1f}" '
                'stroke="#254B73" stroke-width="1.9" stroke-dasharray="4 3"/>'
            )
        else:
            col = "#EC74A8" if abs(z) == 1 else "#3B9EE3"
            vlines.append(
                f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x:.1f}" y2="{y_base:.1f}" '
                f'stroke="{col}" stroke-width="1.3" stroke-dasharray="3 3" opacity="0.85"/>'
            )

    return f"""
<svg viewBox="0 0 640 214" width="100%" height="202" xmlns="http://www.w3.org/2000/svg"
     style="display:block; margin: 2px auto 7px auto;">
  <defs>
    <linearGradient id="bellStroke" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#3B9EE3"/>
      <stop offset="50%" stop-color="#E05A9A"/>
      <stop offset="100%" stop-color="#3B9EE3"/>
    </linearGradient>
  </defs>

  <!-- Card Background -->
  <rect x="4" y="4" width="632" height="206" rx="11" fill="#FAFBFD" stroke="#D9E8F7" stroke-width="1.3"/>

  <!-- Top Title Pill -->
  <rect x="128" y="9" width="384" height="21" rx="10" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="320" y="23" text-anchor="middle" font-size="11.2" font-weight="700" fill="#BE3B78">
    เส้นโค้งปกติ (Normal Bell Curve) · พื้นที่ใต้โค้งรวม = 1 (100%)
  </text>

  <!-- Shaded Bands -->
  <path d="{left_3}" fill="rgba(167, 139, 250, 0.22)"/>
  <path d="{right_3}" fill="rgba(167, 139, 250, 0.22)"/>
  <path d="{left_2}" fill="rgba(91, 182, 240, 0.25)"/>
  <path d="{right_2}" fill="rgba(91, 182, 240, 0.25)"/>
  <path d="{mid_1}" fill="rgba(236, 116, 168, 0.26)"/>

  <!-- Vertical Guides -->
  {"".join(vlines)}

  <!-- Bell Curve Outline -->
  <path d="{curve_d}" fill="none" stroke="url(#bellStroke)" stroke-width="2.6" stroke-linecap="round"/>

  <!-- Baseline -->
  <line x1="34" y1="128" x2="606" y2="128" stroke="#64748B" stroke-width="1.5"/>

  <!-- Segment Percentage Labels -->
  <text x="280" y="102" text-anchor="middle" font-size="12" font-weight="800" fill="#BE3B78">34%</text>
  <text x="360" y="102" text-anchor="middle" font-size="12" font-weight="800" fill="#BE3B78">34%</text>
  <text x="200" y="116" text-anchor="middle" font-size="10.8" font-weight="800" fill="#256BA8">13.5%</text>
  <text x="440" y="116" text-anchor="middle" font-size="10.8" font-weight="800" fill="#256BA8">13.5%</text>
  <text x="120" y="114" text-anchor="middle" font-size="9.6" font-weight="700" fill="#5B46A8">2.35%</text>
  <text x="520" y="114" text-anchor="middle" font-size="9.6" font-weight="700" fill="#5B46A8">2.35%</text>
  <text x="54" y="118" text-anchor="middle" font-size="8.8" font-weight="600" fill="#64748B">0.15%</text>
  <text x="586" y="118" text-anchor="middle" font-size="8.8" font-weight="600" fill="#64748B">0.15%</text>

  <!-- Z-Score Row -->
  <text x="32" y="142" text-anchor="middle" font-size="10.2" font-weight="800" fill="#C94584">Z:</text>
  <text x="80" y="142" text-anchor="middle" font-size="10.5" font-weight="700" fill="#475569">−3</text>
  <text x="160" y="142" text-anchor="middle" font-size="10.5" font-weight="700" fill="#256BA8">−2</text>
  <text x="240" y="142" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">−1</text>
  <text x="320" y="142" text-anchor="middle" font-size="11" font-weight="800" fill="#254B73">0</text>
  <text x="400" y="142" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">+1</text>
  <text x="480" y="142" text-anchor="middle" font-size="10.5" font-weight="700" fill="#256BA8">+2</text>
  <text x="560" y="142" text-anchor="middle" font-size="10.5" font-weight="700" fill="#475569">+3</text>

  <!-- X-Value Row -->
  <text x="80" y="155" text-anchor="middle" font-size="9.5" fill="#64748B">μ−3σ</text>
  <text x="160" y="155" text-anchor="middle" font-size="9.5" fill="#64748B">μ−2σ</text>
  <text x="240" y="155" text-anchor="middle" font-size="9.5" fill="#64748B">μ−σ</text>
  <text x="320" y="155" text-anchor="middle" font-size="10" font-weight="700" fill="#254B73">μ</text>
  <text x="400" y="155" text-anchor="middle" font-size="9.5" fill="#64748B">μ+σ</text>
  <text x="480" y="155" text-anchor="middle" font-size="9.5" fill="#64748B">μ+2σ</text>
  <text x="560" y="155" text-anchor="middle" font-size="9.5" fill="#64748B">μ+3σ</text>

  <!-- 68% Band -->
  <line x1="240" y1="168" x2="400" y2="168" stroke="#EC74A8" stroke-width="2"/>
  <line x1="240" y1="164" x2="240" y2="172" stroke="#EC74A8" stroke-width="2"/>
  <line x1="400" y1="164" x2="400" y2="172" stroke="#EC74A8" stroke-width="2"/>
  <rect x="275" y="160" width="90" height="15" rx="7.5" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="320" y="171" text-anchor="middle" font-size="9.8" font-weight="800" fill="#BE3B78">≈ 68% (±1σ)</text>

  <!-- 95% Band -->
  <line x1="160" y1="184" x2="480" y2="184" stroke="#3B9EE3" stroke-width="2"/>
  <line x1="160" y1="180" x2="160" y2="188" stroke="#3B9EE3" stroke-width="2"/>
  <line x1="480" y1="180" x2="480" y2="188" stroke="#3B9EE3" stroke-width="2"/>
  <rect x="275" y="176" width="90" height="15" rx="7.5" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="320" y="187" text-anchor="middle" font-size="9.8" font-weight="800" fill="#256BA8">≈ 95% (±2σ)</text>

  <!-- 99.7% Band -->
  <line x1="80" y1="200" x2="560" y2="200" stroke="#7C6AE6" stroke-width="2"/>
  <line x1="80" y1="196" x2="80" y2="204" stroke="#7C6AE6" stroke-width="2"/>
  <line x1="560" y1="196" x2="560" y2="204" stroke="#7C6AE6" stroke-width="2"/>
  <rect x="270" y="192" width="100" height="15" rx="7.5" fill="#F3F0FF" stroke="#D5C8FA"/>
  <text x="320" y="203" text-anchor="middle" font-size="9.8" font-weight="800" fill="#5B46A8">≈ 99.7% (±3σ)</text>
</svg>
"""


SVG_NORMAL_CURVE = _build_normal_curve_svg()


# ==============================================================================
# 3. THEORY PAGES (WARM THAI TUTOR TONE, CLEANLY SIZED PER A4 PAGE)
# ==============================================================================
P1_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
  <h2 class="ch-title">ค่ากลางข้อมูล : ค่าเฉลี่ยเลขคณิต, มัธยฐาน และฐานนิยม</h2>
  <p class="ch-lead">เวลาเรามีข้อมูลเยอะๆ เช่น คะแนนสอบทั้งห้อง 40 คน เราคงไม่มานั่งท่องทีละคน แต่เราจะหา <b>"ตัวแทนของกลุ่ม"</b> แค่ 1 ตัวที่เล่าภาพรวมได้ทันที ตัวแทนนั้นเรียกว่า <b>ค่ากลางข้อมูล</b></p>
</div>

<div class="three-col">
  <div class="mini-rule">
    <span class="mr-badge">1. ค่าเฉลี่ยเลขคณิต ({m(XBAR)} หรือ {m('μ')})</span>
    <div class="mr-title">หารเฉลี่ยเท่าๆ กันทุกคน</div>
    <p>{m(XBAR + ' = ' + frac('x₁ + x₂ + … + xₙ', 'n'))}<br>
    ใช้ข้อมูลทุกตัวมาคิด เหมาะกับข้อมูลที่เกาะกลุ่มดี ไม่มีค่าโดดสูง/ต่ำเกินไป</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">2. มัธยฐาน (Med)</span>
    <div class="mr-title">คนตรงกลางหลังเข้าแถว</div>
    <p>เรียงข้อมูลจาก<b>น้อยไปมาก</b>ก่อน แล้วดูตำแหน่ง {m(frac('n + 1', '2'))}<br>
    ถ้าเป็นจำนวนคู่ ให้เอา 2 ตัวตรงกลางบวกกันหาร 2 <b>ทนต่อค่าโดดได้ดีมาก</b></p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">3. ฐานนิยม (Mode)</span>
    <div class="mr-title">ตัวที่โผล่ซ้ำบ่อยที่สุด</div>
    <p>ไม่ต้องคำนวณ แค่นับความถี่ ใช้ได้แม้กับข้อมูลเชิงคุณภาพ (เช่น ไซส์เสื้อที่ขายดีที่สุด) อาจมีมากกว่า 1 ค่า หรือไม่มีเลยก็ได้</p>
  </div>
</div>

<h3 class="sub-h3">สูตรสำคัญที่ออกสอบบ่อยมาก : ค่าเฉลี่ยรวม, ถ่วงน้ำหนัก และการแปลงข้อมูล</h3>

<div class="cheat-grid">
  <div class="cheat-card">
    <div class="cc-formula">{m(XBAR + '<sub>รวม</sub> = ' + frac('n₁' + XBAR + '₁ + n₂' + XBAR + '₂', 'n₁ + n₂'))}</div>
    <div class="cc-explain"><b>ค่าเฉลี่ยเลขคณิตรวม :</b> คิดง่ายๆ คือ <b>"เอาผลรวมของแต่ละกลุ่มมาบวกกัน แล้วหารด้วยจำนวนคนทั้งหมด"</b> (เช่นเดียวกับเกรดเฉลี่ย GPA ที่ใช้น้ำหนัก {m('wᵢ')} คูณคะแนน {m('xᵢ')} แล้วหารด้วย {m('∑wᵢ')})</div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula">{m('yᵢ = axᵢ + b  ⇒  ' + YBAR + ' = a' + XBAR + ' + b')}</div>
    <div class="cc-explain"><b>สมบัติการแปลงข้อมูลเชิงเส้น :</b> ถ้าเอาข้อมูลทุกตัวมาคูณ {m('a')} แล้วบวก {m('b')} (เช่น ครูแจกคะแนนเพิ่มทุกคนคนละ 5 คะแนน) <b>ค่าเฉลี่ยเลขคณิต มัธยฐาน และฐานนิยม ก็จะเปลี่ยนตามสูตร {m('a(ค่าเดิม) + b')} ทันที</b></div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula">{m('∑(xᵢ − ' + XBAR + ') = 0')}</div>
    <div class="cc-explain"><b>จุดสมดุลของคาน :</b> ผลรวมของระยะห่างจากทุกข้อมูลถึงค่าเฉลี่ยจะหักล้างกันเป็นศูนย์เสมอ และผลรวมกำลังสอง {m('∑(xᵢ − c)²')} จะมีค่าน้อยที่สุดเมื่อ {m('c = ' + XBAR)}</div>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก</b> (1) ห้ามเอาค่าเฉลี่ยของ 2 ห้องมาบวกกันแล้วหาร 2 ทันที ถ้านักเรียนสองห้องมีจำนวนไม่เท่ากัน &nbsp;
  (2) ก่อนหามัธยฐาน <b>ต้องเรียงข้อมูลจากน้อยไปมากทุกครั้ง</b> อย่าเผลอจิ้มตัวกลางจากโจทย์ที่ยังไม่เรียง
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 1 · ค่าเฉลี่ยรวม + การปรับคะแนนทั้งระดับชั้น</div>
  <p class="ex-q">ห้อง ม.6/1 มีนักเรียน 20 คน สอบได้คะแนนเฉลี่ย 72 คะแนน และห้อง ม.6/2 มีนักเรียน 30 คน สอบได้คะแนนเฉลี่ย 82 คะแนน (1) จงหาคะแนนเฉลี่ยรวมของทั้งสองห้อง (2) หากครูบวกคะแนนช่วยทุกคนเพิ่มคนละ 4 คะแนน คะแนนเฉลี่ยรวมใหม่จะเป็นเท่าใด</p>
  <div class="ex-sol">
    (1) หาผลรวมคะแนนของทั้งสองห้อง: ห้องแรกได้ {m('20 × 72 = 1,440')} และห้องสองได้ {m('30 × 82 = 2,460')}<br>
    ดังนั้น {m(XBAR + '<sub>รวม</sub> = ' + frac('1,440 + 2,460', '20 + 30') + ' = ' + frac('3,900', '50') + ' = 78')} คะแนน <i>(สังเกตว่าค่อนไปทาง 82 เพราะห้อง ม.6/2 มีคนเยอะกว่า)</i><br>
    (2) ทุกคนได้เพิ่มคนละ 4 คะแนน ({m('yᵢ = xᵢ + 4')}) ค่าเฉลี่ยใหม่จึงเลื่อนตามทันที: {m(YBAR + ' = 78 + 4 = 82')} คะแนน
    <div><span class="ans-highlight">ตอบ (1) 78 คะแนน &nbsp;·&nbsp; (2) 82 คะแนน</span></div>
  </div>
</div>
"""

P1_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 2/2</div>
  <h2 class="ch-title">ตำแหน่งข้อมูล (ควอร์ไทล์ เปอร์เซ็นไทล์) และแผนภาพกล่อง</h2>
  <p class="ch-lead">ถ้าเพื่อนบอกว่าสอบได้ "เปอร์เซ็นไทล์ที่ 90" แปลว่าเก่งขนาดไหน? หัวข้อนี้จะสอนวิธีบอกตำแหน่งของข้อมูลแต่ละตัวเทียบกับทั้งกลุ่ม พร้อมอ่านกราฟ <b>แผนภาพกล่อง (Box Plot)</b> ให้ขาด</p>
</div>

<div class="formula-box">
  <div class="fb-row"><b>ขั้นที่ 1 :</b> เรียงข้อมูล {m('n')} ตัวจาก <b>น้อย → มาก</b> ทุกครั้ง &nbsp;|&nbsp; <b>ความสัมพันธ์ทองคำ :</b> {m('Q₁ = P₂₅')}, &nbsp;{m('Q₂ = P₅₀ = Med')}, &nbsp;{m('Q₃ = P₇₅')}</div>
  <div class="fb-row"><b>ขั้นที่ 2 :</b> หาตำแหน่งของ <b>ควอร์ไทล์ที่ {m('r')} ({m('Qᵣ')})</b> = {m(frac('r(n + 1)', '4'))} &nbsp;&nbsp;|&nbsp;&nbsp; ตำแหน่งของ <b>เปอร์เซ็นไทล์ที่ {m('r')} ({m('Pᵣ')})</b> = {m(frac('r(n + 1)', '100'))}</div>
  <div class="fb-row"><b>ขั้นที่ 3 :</b> ถ้าตำแหน่งเป็นทศนิยม เช่น {m('6.4')} ให้แทรกค่าเชิงเส้น: <b>ตัวที่ 6 + 0.4 × (ตัวที่ 7 − ตัวที่ 6)</b></div>
</div>

{SVG_BOX_PLOT}

<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">วิธีเช็กค่านอกเกณฑ์ (Outlier)</span>
    <div class="mr-title">ค่าที่โดดห่างจากเพื่อนเกินไป</div>
    <p>หาพิสัยระหว่างควอร์ไทล์ก่อน: <b>{m('IQR = Q₃ − Q₁')}</b><br>
    ข้อมูลใดที่ <b>{m('< Q₁ − 1.5·IQR')}</b> หรือ <b>{m('> Q₃ + 1.5·IQR')}</b> จะถูกจับแยกออกมาเป็น <b>จุดค่านอกเกณฑ์</b> (ไม่ลากหนวดกล่องไปถึง)</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">ดูความเบ้ของข้อมูล</span>
    <div class="mr-title">หางยาวไปทางไหน = เบ้ทางนั้น</div>
    <p>• <b>สมมาตร :</b> ซ้ายขวาเท่ากัน ({m(XBAR + ' = Med = Mode')})<br>
    • <b>เบ้ขวา (หางขวายาว) :</b> {m('Mode < Med < ' + XBAR)}<br>
    • <b>เบ้ซ้าย (หางซ้ายยาว) :</b> {m(XBAR + ' < Med < Mode')}</p>
  </div>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 2 · หาควอร์ไทล์ เปอร์เซ็นไทล์ และตรวจค่านอกเกณฑ์</div>
  <p class="ex-q">เวลาอ่านหนังสือต่อวัน (นาที) ของนักเรียน 7 คน เรียงจากน้อยไปมากคือ 15, 22, 26, 30, 34, 40, 75 จงหา {m('Q₁, Q₂, Q₃')}, ตรวจสอบว่า 75 เป็นค่านอกเกณฑ์หรือไม่ และหา {m('P₈₀')}</p>
  <div class="ex-sol">
    ข้อมูลมี {m('n = 7 ⇒ n + 1 = 8')} ตัว • ตำแหน่ง {m('Q₁ = ' + frac('1(8)', '4') + ' = 2')} ได้ <b>22</b>, ตำแหน่ง {m('Q₂ = 4')} ได้ <b>30</b>, ตำแหน่ง {m('Q₃ = 6')} ได้ <b>40</b><br>
    หาขอบเขตบนค่านอกเกณฑ์: {m('IQR = 40 − 22 = 18')} ⇒ {m('Q₃ + 1.5(18) = 40 + 27 = 67')} • เนื่องจาก {m('75 > 67')} ดังนั้น <b>75 เป็นค่านอกเกณฑ์</b><br>
    หา {m('P₈₀')}: ตำแหน่ง {m('= ' + frac('80(8)', '100') + ' = 6.4')} ⇒ {m('x₆ + 0.4(x₇ − x₆) = 40 + 0.4(75 − 40) = 40 + 14 = 54')} นาที
    <div><span class="ans-highlight">ตอบ Q₁ = 22, Q₂ = 30, Q₃ = 40 · 75 เป็นค่านอกเกณฑ์ · P₈₀ = 54 นาที</span></div>
  </div>
</div>
"""

P2_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
  <h2 class="ch-title">การวัดการกระจาย : พิสัย, ความแปรปรวน และ S.D.</h2>
  <p class="ch-lead">ห้อง A สอบได้ 68, 70, 72 ส่วนห้อง B สอบได้ 30, 70, 110 ทั้งสองห้องมีค่าเฉลี่ย 70 เท่ากันแต่ <b>ความเกาะกลุ่ม</b> ต่างกันลิบลับ เราจึงต้องใช้ <b>ค่าการกระจาย</b> มาวัดความกว้างของข้อมูล</p>
</div>

<table class="clean-table">
  <thead>
    <tr>
      <th style="width:23%;">ค่าวัดการกระจาย</th>
      <th style="width:45%;">สูตรคำนวณ</th>
      <th style="width:32%;">จุดเด่น / ทริคจำง่าย</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>พิสัย ({m('R')})</b></td>
      <td>{m('R = x<sub>max</sub> − x<sub>min</sub>')}</td>
      <td>คิดไวสุด แต่แพ้ค่าโดดมาก</td>
    </tr>
    <tr>
      <td><b>ความแปรปรวนประชากร ({m('σ²')})</b></td>
      <td>{m('σ² = ' + frac('∑(xᵢ − μ)²', 'N') + ' = ' + frac('∑xᵢ²', 'N') + ' − μ²')}</td>
      <td>หาร <b>{m('N')}</b> · สูตรหลังคิดเร็วมาก</td>
    </tr>
    <tr>
      <td><b>ความแปรปรวนกลุ่มตัวอย่าง ({m('s²')})</b></td>
      <td>{m('s² = ' + frac('∑(xᵢ − ' + XBAR + ')²', 'n − 1') + ' = ' + frac('∑xᵢ² − n' + XBAR + '²', 'n − 1'))}</td>
      <td>สุ่มตัวอย่างมาต้องหาร <b>{m('n − 1')}</b> เสมอ</td>
    </tr>
    <tr>
      <td><b>ส่วนเบี่ยงเบนมาตรฐาน (S.D.)</b></td>
      <td>{m('σ = ' + sqrt('σ²'))} &nbsp;หรือ&nbsp; {m('s = ' + sqrt('s²'))}</td>
      <td>ถอดรูทให้หน่วยกลับมาเหมือนข้อมูลเดิม</td>
    </tr>
    <tr>
      <td><b>สัมประสิทธิ์การแปรผัน (C.V.)</b></td>
      <td>{m('C.V. = ' + frac('σ', 'μ'))} &nbsp;หรือ&nbsp; {m(frac('s', XBAR))}</td>
      <td>ใช้เทียบข้อมูลคนละหน่วย (เช่น ซม. กับ กก.)</td>
    </tr>
  </tbody>
</table>

<h3 class="sub-h3">สมบัติทองคำเมื่อแปลงข้อมูลเชิงเส้น : {m('yᵢ = axᵢ + b')}</h3>
<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">บวก/ลบค่าคงที่ (+b)</span>
    <div class="mr-title">การกระจาย "ไม่เปลี่ยนเลย"</div>
    <p>เหมือนทุกคนในแถวเดินไปข้างหน้าพร้อมกัน 5 ก้าว ตำแหน่งเปลี่ยน แต่ <b>ระยะห่างระหว่างเพื่อนยังเท่าเดิม</b> ดังนั้น {m('+b')} ไม่มีผลกับ พิสัย, IQR, S.D. และความแปรปรวน</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">คูณด้วยค่าคงที่ (×a)</span>
    <div class="mr-title">ยืด-หดตามค่าสัมบูรณ์ {m('|a|')}</div>
    <p>• <b>{m('SD(y) = |a| · SD(x)')}</b> (ต้องใส่ค่าสัมบูรณ์)<br>
    • <b>{m('Var(y) = a² · Var(x)')}</b> (ยกกำลังสองตามหน่วย)<br>
    • เช่น {m('y = −3x + 10 ⇒ SD(y) = 3·SD(x)')}</p>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก</b> (1) อ่านโจทย์ให้ดีว่าเป็น <b>ประชากร (หาร N)</b> หรือ <b>กลุ่มตัวอย่าง (หาร n−1)</b> &nbsp;
  (2) ค่า S.D. และความแปรปรวน <b>ห้ามติดลบเด็ดขาด</b> (เป็น 0 ได้กรณีเดียวคือข้อมูลทุกตัวเท่ากันหมด)
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 3 · หาความแปรปรวน S.D. และแปลงข้อมูล y = 3x − 5</div>
  <p class="ex-q">ข้อมูลประชากร 5 จำนวนคือ 4, 6, 8, 10, 12 จงหา {m('μ, σ², σ')} และถ้าสร้างข้อมูลใหม่ {m('yᵢ = 3xᵢ − 5')} จงหาค่าเฉลี่ยและส่วนเบี่ยงเบนมาตรฐานของ {m('y')}</p>
  <div class="ex-sol">
    หาค่าเฉลี่ย: {m('μ = ' + frac('4+6+8+10+12', '5') + ' = 8')} • ระยะห่างจาก 8 คือ {m('−4, −2, 0, +2, +4')}<br>
    ความแปรปรวนประชากร: {m('σ² = ' + frac('(−4)² + (−2)² + 0² + 2² + 4²', '5') + ' = ' + frac('40', '5') + ' = 8')} ⇒ {m('σ = ' + sqrt('8') + ' = 2' + sqrt('2'))}<br>
    แปลงข้อมูล {m('yᵢ = 3xᵢ − 5')}: ค่าเฉลี่ยใหม่ {m('μ<sub>y</sub> = 3(8) − 5 = 19')} และ {m('σ<sub>y</sub> = |3|·(2' + sqrt('2') + ') = 6' + sqrt('2'))} <i>(เลข −5 ไม่กระทบ S.D.!)</i>
    <div><span class="ans-highlight">ตอบ μ = 8, σ² = 8, σ = 2√2 &nbsp;·&nbsp; μ<sub>y</sub> = 19, σ<sub>y</sub> = 6√2</span></div>
  </div>
</div>
"""

P2_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 2/2</div>
  <h2 class="ch-title">ค่ามาตรฐาน (Z-score) และเส้นโค้งปกติ (Normal Curve)</h2>
  <p class="ch-lead">ได้คณิต 75 คะแนน กับภาษาอังกฤษ 80 คะแนน วิชาไหนเก่งกว่ากัน? ดูแค่คะแนนดิบอาจหลอกตาได้ เพราะความยากง่ายไม่เท่ากัน เราจึงต้องแปลงเป็น <b>ค่ามาตรฐาน (Z-score)</b> เพื่อเทียบกันอย่างยุติธรรม</p>
</div>

<div class="formula-hero">
  <div class="fh-eq">{m('Z = ' + frac('x − μ', 'σ'))}<br><span style="font-size:13px; color:#C94584;">(หรือ {m('Z = ' + frac('x − ' + XBAR, 's'))})</span></div>
  <div class="fh-meta">
    <b>ความหมายแบบเข้าใจง่าย :</b> ค่า {m('Z')} บอกว่าคะแนนของเรา <b>"อยู่สูงกว่าหรือต่ำกว่าค่าเฉลี่ยอยู่กี่เท่าของ S.D."</b><br>
    • {m('Z > 0')} สูงกว่าค่าเฉลี่ย · {m('Z = 0')} เท่ากับค่าเฉลี่ย· {m('Z < 0')} ต่ำกว่าค่าเฉลี่ย<br>
    <div class="fh-note">สมบัติเด็ดของ Z : ค่าเฉลี่ย {m(ZBAR + ' = 0')}, ผลรวม {m('∑zᵢ = 0')}, และส่วนเบี่ยงเบนมาตรฐาน {m('SD(z) = 1')} เสมอ</div>
  </div>
</div>

{SVG_NORMAL_CURVE}

<div class="tip-card" style="margin-bottom:8px;">
  <div class="tip-title">ทริคเปิดพื้นที่ใต้เส้นโค้งปกติ (ใช้ความสมมาตรช่วยชีวิต)</div>
  <p>เส้นโค้งปกติสมมาตรซ้าย-ขวาที่ {m('Z = 0')} และพื้นที่รวมเท่ากับ <b>1</b> เสมอ • ถ้าโจทย์ให้ตารางพื้นที่สะสมจากซ้าย {m('P(Z ≤ a)')}:<br>
  • <b>ด้านขวา :</b> {m('P(Z > a) = 1 − P(Z ≤ a)')} &nbsp;|&nbsp; <b>ฝั่งติดลบ :</b> {m('P(Z ≤ −a) = 1 − P(Z ≤ a)')} &nbsp;|&nbsp; <b>ช่วงตรงกลาง :</b> {m('P(a ≤ Z ≤ b) = P(Z ≤ b) − P(Z ≤ a)')}</p>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 4 · คำนวณค่า Z และหาจำนวนคนจากพื้นที่ใต้เส้นโค้งปกติ</div>
  <p class="ex-q">คะแนนสอบคณิตศาสตร์ของนักเรียน 2,500 คน มีการแจกแจงปกติโดย {m('μ = 65')} และ {m('σ = 10')} ถ้าน้องบรีซสอบได้ 80 คะแนน จงหาค่ามาตรฐานของน้องบรีซ และหาว่ามีผู้เข้าสอบได้คะแนนสูงกว่าน้องบรีซกี่คน (กำหนด {m('P(Z ≤ 1.5) = 0.9332')})</p>
  <div class="ex-sol">
    1) หาค่ามาตรฐาน: {m('Z = ' + frac('80 − 65', '10') + ' = ' + frac('15', '10') + ' = +1.5')} (สูงกว่าค่าเฉลี่ยอยู่ 1.5 เท่าของ S.D.)<br>
    2) สัดส่วนคนที่ได้คะแนนสูงกว่าน้องบรีซคือพื้นที่ทางขวาของ {m('Z = 1.5')}: {m('P(Z > 1.5) = 1 − 0.9332 = 0.0668')}<br>
    3) คิดเป็นจำนวนนักเรียน = {m('0.0668 × 2,500 = 167')} คน
    <div><span class="ans-highlight">ตอบ Z = +1.5 &nbsp;·&nbsp; มีผู้ได้คะแนนสูงกว่า 167 คน</span></div>
  </div>
</div>
"""


# ==============================================================================
# 4. EXERCISE QUESTIONS & DETAILED SOLUTIONS (10 + 10 = 20 FRESH PROBLEMS)
# ==============================================================================
P1_QUESTIONS = [
    {
        "num": 1,
        "tag": "ค่ากลาง 3 ชนิด",
        "body": (
            "ร้านชานมไข่มุกบันทึกราคาเครื่องดื่มที่ลูกค้าสั่ง 9 แก้ว (หน่วย: บาท) ดังนี้<br>"
            f"{m('45, 55, 50, 60, 55, 40, 97, 55, 65')}<br>"
            "จงหาผลบวกของ <b>ค่าเฉลี่ยเลขคณิต + มัธยฐาน + ฐานนิยม</b> ของข้อมูลชุดนี้"
        ),
        "short_ans": m("168"),
        "sol_html": (
            f"<p><b>1) เรียงข้อมูล 9 ตัวจากน้อยไปมาก :</b> 40, 45, 50, 55, 55, 55, 60, 65, 97</p>"
            f"<p><b>2) หาค่ากลาง :</b> {XB} = {frac('522', '9')} = <b>58</b> บาท · มัธยฐาน (ตัวที่ 5) = <b>55</b> บาท · ฐานนิยม (ซ้ำ 3 ครั้ง) = <b>55</b> บาท<br>"
            "<b>สรุป :</b> ผลบวกค่ากลางทั้งสาม = 58 + 55 + 55 = <b>168</b> บาท</p>"
        ),
    },
    {
        "num": 2,
        "tag": "แก้ข้อมูลผิดพลาด",
        "body": (
            "การสอบเก็บคะแนนของนักเรียน 15 คน มีค่าเฉลี่ยเลขคณิตเท่ากับ 74 คะแนน ต่อมาครูตรวจพบว่ากรอกคะแนนนักเรียน 2 คนผิดพลาด "
            "โดยกรอกคะแนนจริง <b>62</b> ผิดเป็น <b>26</b> และกรอกคะแนนจริง <b>85</b> ผิดเป็น <b>91</b> จงหาค่าเฉลี่ยเลขคณิตที่ถูกต้อง"
        ),
        "short_ans": "76 คะแนน",
        "sol_html": (
            "<p><b>1) ผลรวมเดิม :</b> ∑x<sub>เดิม</sub> = 15 × 74 = 1,110 คะแนน<br>"
            "<b>2) แก้ไขผลรวม :</b> ลบค่าที่กรอกผิดแล้วบวกค่าจริง ⇒ 1,110 − 26 + 62 − 91 + 85 = <b>1,140</b> คะแนน</p>"
            f"<p><b>3) ค่าเฉลี่ยใหม่ :</b> {XB}<sub>ใหม่</sub> = {frac('1,140', '15')} = <b>76 คะแนน</b></p>"
        ),
    },
    {
        "num": 3,
        "tag": "ค่าเฉลี่ยรวม",
        "body": (
            "ชมรมดนตรีมีสมาชิกชายและหญิงรวมกัน 40 คน โดยค่าเฉลี่ยน้ำหนักของสมาชิกชายเท่ากับ 64 กิโลกรัม "
            "ของสมาชิกหญิงเท่ากับ 52 กิโลกรัม และค่าเฉลี่ยน้ำหนักของสมาชิกทั้งชมรมเท่ากับ 56.5 กิโลกรัม จงหาว่าชมรมนี้มีสมาชิกชายกี่คน"
        ),
        "short_ans": "15 คน",
        "sol_html": (
            "<p><b>1) กำหนดตัวแปร :</b> ให้สมาชิกชายมี n คน จะได้สมาชิกหญิง 40 − n คน<br>"
            f"<b>2) ตั้งสมการค่าเฉลี่ยรวม :</b> {frac('64n + 52(40 − n)', '40')} = 56.5 ⇒ 64n + 2,080 − 52n = 2,260</p>"
            "<p><b>3) แก้สมการ :</b> 12n = 180 ⇒ <b>n = 15 คน</b></p>"
        ),
    },
    {
        "num": 4,
        "tag": "ค่าเฉลี่ยถ่วงน้ำหนัก (GPA)",
        "body": (
            "น้องพลอยลงเรียน 4 รายวิชา ได้แก่ คณิตศาสตร์ (3 หน่วยกิต ได้เกรด 4.0), ฟิสิกส์ (3 หน่วยกิต ได้เกรด 3.5), "
            "ภาษาอังกฤษ (2 หน่วยกิต ได้เกรด 3.0) และศิลปะ (2 หน่วยกิต) "
            "ถ้าน้องพลอยต้องการให้เกรดเฉลี่ยรวม (GPA) ของทั้ง 4 วิชานี้เท่ากับ <b>3.55</b> น้องพลอยต้องได้เกรดวิชาศิลปะเท่าใด"
        ),
        "short_ans": m("3.5"),
        "sol_html": (
            "<p><b>1) หน่วยกิตรวม :</b> ∑w = 3 + 3 + 2 + 2 = 10 หน่วยกิต · ให้เกรดวิชาศิลปะคือ g<br>"
            f"<b>2) ตั้งสมการ GPA :</b> {frac('3(4.0) + 3(3.5) + 2(3.0) + 2g', '10')} = 3.55 ⇒ 28.5 + 2g = 35.5</p>"
            "<p><b>3) แก้สมการ :</b> 2g = 7.0 ⇒ <b>g = 3.5</b></p>"
        ),
    },
    {
        "num": 5,
        "tag": "สมบัติการแปลงข้อมูล",
        "body": (
            f"ข้อมูลชุดหนึ่งมี 12 จำนวน คือ {m('x₁, x₂, …, x₁₂')} โดยมีค่าเฉลี่ยเลขคณิต {m(XBAR + ' = 18')} "
            f"ถ้าสร้างข้อมูลชุดใหม่โดยกำหนด {m('yᵢ = 2xᵢ − 5')} สำหรับทุก {m('i = 1, 2, …, 12')} "
            f"จงหาค่าของ {m('∑<sub>i=1</sub><sup>12</sup> (yᵢ + 4)')}"
        ),
        "short_ans": m("420"),
        "sol_html": (
            f"<p><b>1) ใช้สมบัติแปลงข้อมูล :</b> จาก yᵢ = 2xᵢ − 5 จะได้ {YB} = 2{XB} − 5 = 2(18) − 5 = <b>31</b></p>"
            "<p><b>2) หาผลรวม :</b> ค่าเฉลี่ยของ (yᵢ + 4) คือ 31 + 4 = 35 ⇒ ∑(yᵢ + 4) = 12 × 35 = <b>420</b><br>"
            "<i>(หรือคิดแยกทีละพจน์: ∑yᵢ + 12(4) = 12(31) + 48 = 372 + 48 = 420)</i></p>"
        ),
    },
    {
        "num": 6,
        "tag": "วิเคราะห์ค่ากลาง (A-Level)",
        "body": (
            f"ข้อมูลจำนวนเต็มบวก 6 จำนวน เรียงจากน้อยไปมากคือ {m('10, a, 16, b, 28, 32')} "
            "ถ้าข้อมูลชุดนี้มี <b>ฐานนิยมเท่ากับ 16 เพียงค่าเดียว</b> และมีค่าเฉลี่ยเลขคณิตเท่ากับ 21 จงหามัธยฐานของข้อมูลชุดนี้"
        ),
        "short_ans": m("20"),
        "sol_html": (
            "<p><b>1) หาผลรวม :</b> 10 + a + 16 + b + 28 + 32 = 6 × 21 = 126 ⇒ <b>a + b = 40</b><br>"
            "<b>2) เช็กฐานนิยมเป็น 16 ตัวเดียว :</b> ถ้า b = 16 จะได้ a = 24 ขัดแย้งลำดับ (a ≤ 16) · จึงต้องเป็น <b>a = 16, b = 24</b></p>"
            f"<p><b>3) หามัธยฐาน :</b> ข้อมูลคือ 10, 16, 16, 24, 28, 32 ⇒ Med = {frac('16 + 24', '2')} = <b>20</b></p>"
        ),
    },
    {
        "num": 7,
        "tag": "ควอร์ไทล์และ IQR",
        "body": (
            "คะแนนสอบย่อย (เต็ม 50 คะแนน) ของนักเรียน 11 คน มีดังนี้<br>"
            f"{m('24, 38, 19, 42, 31, 27, 45, 35, 29, 40, 33')}<br>"
            f"จงหาค่าของ {m('Q₁')}, {m('Q₃')} และพิสัยระหว่างควอร์ไทล์ ({m('IQR')})"
        ),
        "short_ans": m("Q₁=27, Q₃=40, IQR=13"),
        "sol_html": (
            "<p><b>1) เรียงข้อมูล 11 ตัว :</b> 19, 24, 27, 29, 31, 33, 35, 38, 40, 42, 45 (n + 1 = 12)<br>"
            "<b>2) หาควอร์ไทล์ :</b> Q₁ ตำแหน่ง 1(12)/4 = 3 คือ <b>27</b> · Q₃ ตำแหน่ง 3(12)/4 = 9 คือ <b>40</b></p>"
            "<p><b>3) หา IQR :</b> IQR = Q₃ − Q₁ = 40 − 27 = <b>13</b></p>"
        ),
    },
    {
        "num": 8,
        "tag": "เปอร์เซ็นไทล์แบบแทรกค่า",
        "body": (
            "ข้อมูลรายได้ต่อวัน (หน่วย: ร้อยบาท) ของร้านค้า 9 ร้าน เรียงจากน้อยไปมากดังนี้<br>"
            f"{m('12, 15, 18, 20, 24, 28, 32, 36, 45')}<br>"
            f"จงหาค่าของ {m('P₇₅ − P₃₂')}"
        ),
        "short_ans": m("15.6"),
        "sol_html": (
            "<p><b>1) หา P₇₅ (n + 1 = 10) :</b> ตำแหน่ง 7.5 ⇒ 32 + 0.5(36 − 32) = <b>34</b><br>"
            "<b>2) หา P₃₂ :</b> ตำแหน่ง 3.2 ⇒ 18 + 0.2(20 − 18) = <b>18.4</b></p>"
            "<p><b>3) หาผลต่าง :</b> P₇₅ − P₃₂ = 34 − 18.4 = <b>15.6</b></p>"
        ),
    },
    {
        "num": 9,
        "tag": "แผนภาพกล่อง & ค่านอกเกณฑ์",
        "body": (
            f"เวลาวิ่ง 5 กม. (นาที) ของนักวิ่ง 7 คน เรียงจากน้อยไปมากคือ {m('24, 28, 30, 32, 35, 38, k')} "
            f"โดย {m('k')} เป็นจำนวนเต็มบวกที่มากที่สุดในชุดข้อมูล และถูกจัดเป็น <b>ค่านอกเกณฑ์ (Outlier)</b> บนแผนภาพกล่อง "
            f"จงหาค่า {m('k')} ที่น้อยที่สุดที่เป็นไปได้"
        ),
        "short_ans": "54 นาที",
        "sol_html": (
            "<p><b>1) หา Q₁, Q₃ และ IQR (n + 1 = 8) :</b> Q₁ (ตัวที่ 2) = 28 · Q₃ (ตัวที่ 6) = 38 ⇒ IQR = 38 − 28 = <b>10</b><br>"
            "<b>2) ขอบเขตบนค่านอกเกณฑ์ :</b> Q₃ + 1.5·IQR = 38 + 1.5(10) = <b>53</b></p>"
            "<p><b>3) สรุป :</b> k เป็นค่านอกเกณฑ์เมื่อ k &gt; 53 ดังนั้นจำนวนเต็มบวกน้อยที่สุดคือ <b>k = 54 นาที</b></p>"
        ),
    },
    {
        "num": 10,
        "tag": "ตารางความถี่ (A-Level)",
        "body": (
            "จำนวนหนังสือที่นักเรียนกลุ่มหนึ่งอ่านใน 1 เดือน แสดงดังตารางความถี่ต่อไปนี้<br>"
            '<table class="clean-table" style="max-width:440px; margin:6px 0;">'
            "<tr><th>จำนวนหนังสือ (เล่ม)</th><td>2</td><td>4</td><td>6</td><td>8</td><td>10</td></tr>"
            f"<tr><th>จำนวนนักเรียน (คน)</th><td>3</td><td>5</td><td><b>{m('k')}</b></td><td>4</td><td>2</td></tr>"
            "</table>"
            "ถ้าค่าเฉลี่ยเลขคณิตของจำนวนหนังสือที่นักเรียนกลุ่มนี้อ่านเท่ากับ <b>5.7 เล่ม</b> จงหาค่าของ "
            f"{m('k')} และมัธยฐานของข้อมูลชุดนี้"
        ),
        "short_ans": m("k = 6, Med = 6"),
        "sol_html": (
            f"<p><b>1) หา k จากค่าเฉลี่ย :</b> ∑f = 14 + k และ ∑fx = 6 + 20 + 6k + 32 + 20 = 78 + 6k<br>"
            f"{frac('78 + 6k', '14 + k')} = 5.7 ⇒ 78 + 6k = 79.8 + 5.7k ⇒ 0.3k = 1.8 ⇒ <b>k = 6</b></p>"
            "<p><b>2) หามัธยฐาน :</b> รวม 20 คน ตำแหน่ง 10.5 · ความถี่สะสม (3, 8, <b>14</b>, 18, 20) ตกชั้น 6 เล่ม ⇒ <b>Med = 6</b></p>"
        ),
    },
]

P2_QUESTIONS = [
    {
        "num": 1,
        "tag": "ความแปรปรวน & S.D. ประชากร",
        "body": (
            "ข้อมูลประชากรชุดหนึ่งประกอบด้วยคะแนนสอบของนักเรียน 5 คน คือ "
            f"{m('12, 16, 18, 20, 24')} จงหาความแปรปรวน ({m('σ²')}) และส่วนเบี่ยงเบนมาตรฐาน ({m('σ')}) ของข้อมูลชุดนี้"
        ),
        "short_ans": m("σ² = 16, σ = 4"),
        "sol_html": (
            f"<p><b>1) ค่าเฉลี่ยประชากร :</b> μ = {frac('12+16+18+20+24', '5')} = {frac('90', '5')} = <b>18</b><br>"
            f"<b>2) ความแปรปรวน (หาร N = 5) :</b> σ² = {frac('(−6)²+(−2)²+0²+2²+6²', '5')} = {frac('80', '5')} = <b>16</b></p>"
            f"<p><b>3) ส่วนเบี่ยงเบนมาตรฐาน :</b> σ = {sqrt('16')} = <b>4</b></p>"
        ),
    },
    {
        "num": 2,
        "tag": "ความแปรปรวนกลุ่มตัวอย่าง",
        "body": (
            "สุ่มเก็บข้อมูล <b>กลุ่มตัวอย่าง</b> เวลาเดินทางไปทำงาน (นาที) ของพนักงาน 6 คน ได้ข้อมูลดังนี้<br>"
            f"{m('14, 18, 20, 20, 22, 26')}<br>"
            f"จงหาความแปรปรวนของกลุ่มตัวอย่าง ({m('s²')}) และส่วนเบี่ยงเบนมาตรฐานของกลุ่มตัวอย่าง ({m('s')})"
        ),
        "short_ans": m("s² = 16, s = 4"),
        "sol_html": (
            f"<p><b>1) ค่าเฉลี่ยกลุ่มตัวอย่าง :</b> {XB} = {frac('14+18+20+20+22+26', '6')} = {frac('120', '6')} = <b>20</b> นาที<br>"
            f"<b>2) ความแปรปรวนตัวอย่าง (หาร n−1 = 5) :</b> s² = {frac('36+4+0+0+4+36', '5')} = {frac('80', '5')} = <b>16</b></p>"
            f"<p><b>3) ส่วนเบี่ยงเบนมาตรฐาน :</b> s = {sqrt('16')} = <b>4 นาที</b></p>"
        ),
    },
    {
        "num": 3,
        "tag": "สูตรลัดความแปรปรวน",
        "body": (
            f"ข้อมูลประชากรชุดหนึ่งมี 10 จำนวน ทราบว่า {m('∑<sub>i=1</sub><sup>10</sup> xᵢ = 120')} "
            f"และ {m('∑<sub>i=1</sub><sup>10</sup> xᵢ² = 1,690')} จงหาส่วนเบี่ยงเบนมาตรฐาน ({m('σ')}) ของข้อมูลชุดนี้"
        ),
        "short_ans": m("σ = 5"),
        "sol_html": (
            f"<p><b>1) หาค่าเฉลี่ย :</b> μ = {frac('120', '10')} = <b>12</b><br>"
            f"<b>2) ใช้สูตรลัด :</b> σ² = {frac('∑xᵢ²', 'N')} − μ² = {frac('1,690', '10')} − 12² = 169 − 144 = <b>25</b></p>"
            f"<p><b>3) ถอดรูท :</b> σ = {sqrt('25')} = <b>5</b></p>"
        ),
    },
    {
        "num": 4,
        "tag": "แปลงข้อมูล y = ax + b",
        "body": (
            "ข้อมูลชุดหนึ่งมีค่าเฉลี่ยเลขคณิตเท่ากับ 30 และส่วนเบี่ยงเบนมาตรฐานเท่ากับ 6 "
            f"ถ้าสร้างข้อมูลชุดใหม่โดยกำหนด {m('yᵢ = 100 − 2.5xᵢ')} จงหาค่าเฉลี่ยเลขคณิต ({m(YBAR)}), "
            "ส่วนเบี่ยงเบนมาตรฐาน และความแปรปรวนของข้อมูลชุดใหม่"
        ),
        "short_ans": m(YBAR + "=25, SD=15, Var=225"),
        "sol_html": (
            f"<p>เทียบ yᵢ = axᵢ + b ได้ a = −2.5, b = 100 ⇒ ค่าเฉลี่ยใหม่ {YB} = 100 − 2.5(30) = <b>25</b></p>"
            "<p><b>ระวังเครื่องหมายลบ</b> SD(y) = |−2.5| × 6 = <b>15</b> และความแปรปรวน Var(y) = 15² = <b>225</b></p>"
        ),
    },
    {
        "num": 5,
        "tag": "สัมประสิทธิ์การแปรผัน (C.V.)",
        "body": (
            "การสำรวจความสูงและน้ำหนักของนักเรียนกลุ่มหนึ่งได้ผลดังนี้<br>"
            "• <b>ความสูง :</b> ค่าเฉลี่ย 160 ซม. และส่วนเบี่ยงเบนมาตรฐาน 8 ซม.<br>"
            "• <b>น้ำหนัก :</b> ค่าเฉลี่ย 50 กก. และส่วนเบี่ยงเบนมาตรฐาน 4 กก.<br>"
            "จงหาสัมประสิทธิ์การแปรผัน (C.V.) ของทั้งสองชุด แล้วสรุปว่าข้อมูลใดมีการกระจายสัมพัทธ์มากกว่ากัน"
        ),
        "short_ans": "0.05 vs 0.08 (น้ำหนักมากกว่า)",
        "sol_html": (
            f"<p>เทียบคนละหน่วยด้วย C.V. = S.D./ค่าเฉลี่ย · ความสูง: {frac('8', '160')} = <b>0.05</b> (5%) · น้ำหนัก: {frac('4', '50')} = <b>0.08</b> (8%)</p>"
            "<p><b>สรุป :</b> 0.08 &gt; 0.05 ดังนั้น <b>น้ำหนักมีการกระจายสัมพัทธ์มากกว่าความสูง</b></p>"
        ),
    },
    {
        "num": 6,
        "tag": "ความแปรปรวนรวม (A-Level)",
        "body": (
            "ข้อมูลประชากร 2 กลุ่ม มีรายละเอียดดังนี้<br>"
            f"• กลุ่ม A มี 10 จำนวน : {m('μ<sub>A</sub> = 20, σ<sub>A</sub> = 2')}<br>"
            f"• กลุ่ม B มี 10 จำนวน : {m('μ<sub>B</sub> = 28, σ<sub>B</sub> = 6')}<br>"
            f"เมื่อนำข้อมูลทั้งสองกลุ่มมารวมกันเป็นประชากรชุดเดียว (20 จำนวน) จงหาความแปรปรวนรวม ({m('σ²<sub>รวม</sub>')}) และ {m('σ<sub>รวม</sub>')}"
        ),
        "short_ans": m("σ² = 36, σ = 6"),
        "sol_html": (
            f"<p><b>1) ค่าเฉลี่ยรวม :</b> μ<sub>รวม</sub> = {frac('10(20)+10(28)', '20')} = <b>24</b> · จาก ∑x² = N(σ² + μ²)<br>"
            "<b>2) หา ∑x² รวม :</b> ∑x<sub>A</sub>² = 10(4+400) = 4,040 และ ∑x<sub>B</sub>² = 10(36+784) = 8,200 ⇒ รวม <b>12,240</b></p>"
            f"<p><b>3) ความแปรปรวนรวม :</b> σ²<sub>รวม</sub> = {frac('12,240', '20')} − 24² = 612 − 576 = <b>36</b> ⇒ <b>σ<sub>รวม</sub> = 6</b></p>"
        ),
    },
    {
        "num": 7,
        "tag": "ค่ามาตรฐาน (Z-score)",
        "body": (
            "น้องฟ้าสอบวิชาคณิตศาสตร์ได้ 78 คะแนน (ค่าเฉลี่ยห้อง 66 คะแนน, S.D. = 8 คะแนน) "
            "และสอบวิชาเคมีได้ 82 คะแนน (ค่าเฉลี่ยห้อง 72 คะแนน, S.D. = 5 คะแนน) "
            "จงหาค่ามาตรฐาน (Z-score) ของทั้งสองวิชา แล้วสรุปว่าน้องฟ้าทำคะแนนเทียบกับเพื่อนในห้องได้ดีกว่าในวิชาใด"
        ),
        "short_ans": "คณิต 1.5, เคมี 2.0 (เคมีดีกว่า)",
        "sol_html": (
            f"<p><b>1) คำนวณค่า Z :</b> คณิต = {frac('78 − 66', '8')} = <b>+1.5</b> · เคมี = {frac('82 − 72', '5')} = <b>+2.0</b></p>"
            "<p><b>2) สรุป :</b> เนื่องจาก Z<sub>เคมี</sub> &gt; Z<sub>คณิต</sub> น้องฟ้าทำคะแนนเทียบกับเพื่อนในห้องได้ดีกว่าใน <b>วิชาเคมี</b></p>"
        ),
    },
    {
        "num": 8,
        "tag": "แก้สมการหา μ และ σ จาก Z",
        "body": (
            "ในการสอบวิชาฟิสิกส์ น้องต้นสอบได้ 56 คะแนน คิดเป็นค่ามาตรฐาน "
            f"{m('Z = −0.5')} และน้องเมฆสอบได้ 86 คะแนน คิดเป็นค่ามาตรฐาน {m('Z = +2.0')} "
            f"ถ้าน้องใบเตยมีค่ามาตรฐานเท่ากับ {m('+1.25')} จงหาคะแนนสอบของน้องใบเตย"
        ),
        "short_ans": "77 คะแนน",
        "sol_html": (
            "<p><b>1) ตั้งสมการ x = μ + Zσ :</b> 56 = μ − 0.5σ …(1) และ 86 = μ + 2.0σ …(2)<br>"
            "<b>2) แก้ระบบสมการ :</b> (2) − (1) ได้ 30 = 2.5σ ⇒ <b>σ = 12</b> แทนกลับได้ <b>μ = 62</b></p>"
            "<p><b>3) คะแนนน้องใบเตย (Z = +1.25) :</b> x = 62 + 1.25(12) = 62 + 15 = <b>77 คะแนน</b></p>"
        ),
    },
    {
        "num": 9,
        "tag": "พื้นที่ใต้เส้นโค้งปกติ",
        "body": (
            "น้ำหนักของแอปเปิลในสวนแห่งหนึ่งมีการแจกแจงปกติ โดยมีค่าเฉลี่ย "
            f"{m('μ = 200')} กรัม และส่วนเบี่ยงเบนมาตรฐาน {m('σ = 15')} กรัม "
            "ถ้าสุ่มเก็บแอปเปิลมา 2,000 ผล จงหาจำนวนแอปเปิลที่มีน้ำหนักอยู่ระหว่าง 185 กรัม ถึง 230 กรัม "
            f"(กำหนด {m('P(Z ≤ 1) = 0.8413')} และ {m('P(Z ≤ 2) = 0.9772')})"
        ),
        "short_ans": "1,637 ผล",
        "sol_html": (
            f"<p><b>1) แปลงเป็นค่า Z :</b> Z₁ = {frac('185 − 200', '15')} = −1 และ Z₂ = {frac('230 − 200', '15')} = +2<br>"
            "<b>2) พื้นที่ใต้โค้ง :</b> P(Z ≤ −1) = 1 − 0.8413 = 0.1587 ⇒ P(−1 ≤ Z ≤ 2) = 0.9772 − 0.1587 = <b>0.8185</b></p>"
            "<p><b>3) จำนวนแอปเปิล :</b> 0.8185 × 2,000 = <b>1,637 ผล</b></p>"
        ),
    },
    {
        "num": 10,
        "tag": "เส้นโค้งปกติย้อนกลับ (A-Level)",
        "body": (
            "คะแนนสอบคัดเลือกเข้าค่ายโอลิมปิกวิชาการมีการแจกแจงปกติ โดยมีค่าเฉลี่ย "
            f"{m('μ = 64')} คะแนน และ<b>ความแปรปรวน</b> {m('σ² = 64')} คะแนน² "
            "คณะกรรมการต้องการคัดเลือกผู้เข้าสอบเฉพาะกลุ่มที่ได้คะแนนสูงสุด <b>10% แรก</b> "
            f"จงหาคะแนนต่ำสุดที่จะผ่านการคัดเลือก (กำหนด {m('P(Z ≤ 1.28) = 0.90')})"
        ),
        "short_ans": "74.24 คะแนน",
        "sol_html": (
            f"<p><b>1) ระวังกับดัก</b> โจทย์ให้ความแปรปรวน σ² = 64 ต้องถอดรูทได้ <b>σ = {sqrt('64')} = 8</b> คะแนน<br>"
            "<b>2) หาค่า Z ของ Top 10% :</b> พื้นที่สะสมทางซ้าย = 1 − 0.10 = 0.90 ตรงกับ <b>Z = +1.28</b></p>"
            "<p><b>3) คะแนนต่ำสุด :</b> x = μ + Zσ = 64 + 1.28(8) = 64 + 10.24 = <b>74.24 คะแนน</b></p>"
        ),
    },
]


# ==============================================================================
# 5. HANDOUT SPECIFICATION & BUILD
# ==============================================================================
SPEC = {
    "chapter_no": "14",
    "kicker": "คณิตศาสตร์ ม.ปลาย · บทที่ 14",
    "title_main": "สถิติ",
    "title_accent": "(Statistics)",
    "subtitle": (
        "สรุปครบตั้งแต่ค่ากลางข้อมูล ควอร์ไทล์ เปอร์เซ็นไทล์ แผนภาพกล่อง การวัดการกระจาย (S.D.) "
        "ค่ามาตรฐาน Z-score ไปจนถึงเส้นโค้งปกติ พร้อมภาพประกอบเข้าใจง่ายและแบบฝึกหัด 20 ข้อ"
    ),
    "parts": [
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "ค่ากลางข้อมูล และตำแหน่งข้อมูล (แผนภาพกล่อง)",
            "toc_desc": "ค่าเฉลี่ย มัธยฐาน ฐานนิยม ค่าเฉลี่ยรวม ควอร์ไทล์ เปอร์เซ็นไทล์ และ Box Plot",
            "theory_pages": [
                {
                    "title": "ค่ากลางข้อมูล : ค่าเฉลี่ยเลขคณิต, มัธยฐาน และฐานนิยม",
                    "toc_title": "ค่ากลางข้อมูล : ค่าเฉลี่ยเลขคณิต, มัธยฐาน และฐานนิยม",
                    "toc_desc": "ความหมายทั้ง 3 ค่า, ค่าเฉลี่ยรวม, ถ่วงน้ำหนัก และการแปลงข้อมูล y = ax + b",
                    "html": P1_THEORY_1,
                },
                {
                    "title": "ตำแหน่งข้อมูล (ควอร์ไทล์ เปอร์เซ็นไทล์) และแผนภาพกล่อง",
                    "toc_title": "ตำแหน่งข้อมูล (ควอร์ไทล์ เปอร์เซ็นไทล์) และแผนภาพกล่อง",
                    "toc_desc": "สูตรตำแหน่ง Qᵣ, Pᵣ, แผนภาพกล่อง Box Plot แสดง IQR และเกณฑ์ค่านอกเกณฑ์",
                    "html": P1_THEORY_2,
                },
            ],
            "questions": P1_QUESTIONS,
            "ex_per_page": 3,
        },
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "การวัดการกระจาย (S.D.), ค่ามาตรฐาน Z-score และเส้นโค้งปกติ",
            "toc_desc": "พิสัย ความแปรปรวน S.D. แปลงข้อมูล C.V. ค่ามาตรฐาน Z และ 68–95–99.7%",
            "theory_pages": [
                {
                    "title": "การวัดการกระจาย : พิสัย, ความแปรปรวน และ S.D.",
                    "toc_title": "การวัดการกระจาย : พิสัย, ความแปรปรวน และ S.D.",
                    "toc_desc": "สูตรประชากร vs กลุ่มตัวอย่าง, สูตรลัด, C.V. และสมบัติเมื่อบวก/คูณข้อมูล",
                    "html": P2_THEORY_1,
                },
                {
                    "title": "ค่ามาตรฐาน (Z-score) และเส้นโค้งปกติ (Normal Curve)",
                    "toc_title": "ค่ามาตรฐาน (Z-score) และเส้นโค้งปกติ (Normal Curve)",
                    "toc_desc": "สูตร Z = (x − μ)/σ, แผนภาพ Bell Curve 68–95–99.7% และทริคอ่านพื้นที่ใต้โค้ง",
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
