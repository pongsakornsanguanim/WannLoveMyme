#!/usr/bin/env python3
"""
WannBreeze Math Handout บทที่ 13 : แคลคูลัสเบื้องต้น (Calculus)
--------------------------------------------------------------------
- ส่วนที่ 1 : ลิมิต ความต่อเนื่อง และอนุพันธ์ของฟังก์ชัน (การดิฟ + ประยุกต์ความชันเส้นสัมผัสและค่าสูงสุด–ต่ำสุด)
              (2 หน้าเนื้อหาเข้าใจง่าย + สูตรดิฟผลบวก/ผลคูณ/ผลหาร/กฎลูกโซ่ + SVG กราฟเส้นสัมผัสและจุดสูงสุด–ต่ำสุดสัมพัทธ์ + แบบฝึกหัด 10 ข้อ)
- ส่วนที่ 2 : ปริพันธ์ (การอินทิเกรตไม่จำกัดเขตและจำกัดเขต) และพื้นที่ปิดล้อมด้วยเส้นโค้ง
              (2 หน้าเนื้อหาเข้าใจง่าย + สูตรอินทิเกรต + ทฤษฎีบทหลักมูลแคลคูลัส + SVG พื้นที่เหนือแกน vs ใต้แกน x + แบบฝึกหัด 10 ข้อ)
- ตรวจคำตอบครบทั้ง 20 ข้อ (+ ตัวอย่าง 4 ข้อ) ด้วย Python assert (Fraction + ตรวจอนุพันธ์/ปริพันธ์เชิงตัวเลข) ก่อนสร้าง PDF
"""
import math
import os
import sys
from fractions import Fraction

sys.path.insert(0, "/Users/pongsakron/Documents/WannBreeze/tools")
from wannbreeze_handout_engine import build_handout_pdf, frac, m, sqrt

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/WannBreeze_บทที่13_แคลคูลัสเบื้องต้น.pdf"


# ==============================================================================
# 0. CALCULUS MATH FORMATTING HELPERS (COMPACT CSS CLASSES FOR CLEAN CHUNKING)
# ==============================================================================
CALC_EXTRA_CSS = """
<style>
.lm{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1.02;margin:0 3px -3px 1px;font-family:'STIX Two Text','Times New Roman',serif}
.lm b{font-size:.98em;font-weight:600}
.lm i{font-style:normal;font-size:.68em;margin-top:-1px;white-space:nowrap}
.ii{font-size:1.3em;vertical-align:-.12em;margin-right:2px;font-family:'STIX Two Text','Times New Roman',serif}
.io,.ev{display:inline-flex;align-items:center;vertical-align:middle;margin:0 2px;font-family:'STIX Two Text','Times New Roman',serif}
.io>i{font-style:normal;font-size:1.5em;line-height:.9}
.ev>i{font-style:normal;font-size:1.35em;line-height:.95;font-weight:300}
.io>span,.ev>span{display:inline-flex;flex-direction:column;justify-content:space-between;font-size:.66em;line-height:1.05;margin-left:1px;height:1.9em}
</style>
"""


def lim(sub_txt):
    """Crisp stacked limit operator: lim_{x -> a}."""
    return f'<span class="lm"><b>lim</b><i>{sub_txt}</i></span>'


def int_op(lower=None, upper=None):
    """Crisp integral sign (indefinite or definite with clean bounds)."""
    if lower is None and upper is None:
        return '<span class="ii">∫</span>'
    return f'<span class="io"><i>∫</i><span><span>{upper}</span><span>{lower}</span></span></span>'


def eval_bar(lower, upper):
    """Evaluation bar |_a^b for Fundamental Theorem of Calculus."""
    return f'<span class="ev"><i>|</i><span><span>{upper}</span><span>{lower}</span></span></span>'


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL 20 PROBLEMS + 4 WORKED EXAMPLES)
# ==============================================================================
def _num_deriv(f, x, h=1e-6):
    """Central difference numerical derivative."""
    return (f(x + h) - f(x - h)) / (2.0 * h)


def _simpson(f, a, b, n=2000):
    """Composite Simpson's rule numerical integral."""
    assert n % 2 == 0
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += (4 if i % 2 == 1 else 2) * f(a + i * h)
    return s * h / 3.0


def verify_all_answers():
    # ------------------ WORKED EXAMPLES CHECK ------------------
    # Example 1: lim_{x->3} (x^2 - 9)/(x^2 - 5x + 6) = 6
    f_ex1 = lambda x: (x**2 - 9) / (x**2 - 5 * x + 6)
    assert math.isclose(f_ex1(3 + 1e-7), 6.0, rel_tol=1e-5)
    assert math.isclose(f_ex1(3 - 1e-7), 6.0, rel_tol=1e-5)

    # Example 2: f(x) = x^3 - 3x^2 - 9x + 5 -> local max (-1, 10), local min (3, -22)
    f_ex2 = lambda x: x**3 - 3 * x**2 - 9 * x + 5
    df_ex2 = lambda x: 3 * x**2 - 6 * x - 9
    d2f_ex2 = lambda x: 6 * x - 6
    assert df_ex2(-1) == 0 and d2f_ex2(-1) < 0 and f_ex2(-1) == 10
    assert df_ex2(3) == 0 and d2f_ex2(3) > 0 and f_ex2(3) == -22
    assert math.isclose(_num_deriv(f_ex2, -1), 0.0, abs_tol=1e-7)
    assert math.isclose(_num_deriv(f_ex2, 3), 0.0, abs_tol=1e-7)

    # Example 3: f'(x) = 6x^2 - 4x + 3, f(1) = 8 => f(x) = 2x^3 - 2x^2 + 3x + 5 => f(2) = 19
    f_ex3 = lambda x: 2 * x**3 - 2 * x**2 + 3 * x + 5
    assert f_ex3(1) == 8 and f_ex3(2) == 19
    for t in [0.5, 1.0, 2.5]:
        assert math.isclose(_num_deriv(f_ex3, t), 6 * t**2 - 4 * t + 3, rel_tol=1e-6)

    # Example 4: Area between y = x^2 - 4 and x-axis on [0, 3] = 16/3 + 7/3 = 23/3
    F_ex4 = lambda x: Fraction(x**3, 3) - 4 * x
    a1_ex4 = -(F_ex4(2) - F_ex4(0))
    a2_ex4 = F_ex4(3) - F_ex4(2)
    assert a1_ex4 == Fraction(16, 3) and a2_ex4 == Fraction(7, 3)
    assert a1_ex4 + a2_ex4 == Fraction(23, 3)
    assert math.isclose(_simpson(lambda x: abs(x**2 - 4), 0.0, 3.0), float(Fraction(23, 3)), rel_tol=1e-5)

    # ------------------ PART 1: LIMITS, CONTINUITY & DERIVATIVES (10 Qs) ------------------
    # Q1: lim_{x->2} (x^3 - 8)/(x^2 + x - 6) = 12/5
    f_q1 = lambda x: (x**3 - 8) / (x**2 + x - 6)
    ans_p1_q1 = Fraction(2**2 + 2 * 2 + 4, 2 + 3)
    assert ans_p1_q1 == Fraction(12, 5)
    assert math.isclose(f_q1(2 + 1e-7), float(ans_p1_q1), rel_tol=1e-5)
    assert math.isclose(f_q1(2 - 1e-7), float(ans_p1_q1), rel_tol=1e-5)

    # Q2: lim_{x->5} (sqrt(x + 4) - 3)/(x - 5) = 1/6
    f_q2 = lambda x: (math.sqrt(x + 4) - 3) / (x - 5)
    ans_p1_q2 = Fraction(1, 6)
    assert math.isclose(f_q2(5 + 1e-7), float(ans_p1_q2), rel_tol=1e-5)
    assert math.isclose(f_q2(5 - 1e-7), float(ans_p1_q2), rel_tol=1e-5)

    # Q3: Piecewise continuous on R: 2x+3 (x<1), ax+b (1<=x<=3), x^2-2 (x>3) => a=1, b=4 => a^2+b^2=17
    a3, b3 = Fraction(1), Fraction(4)
    assert 2 * 1 + 3 == a3 * 1 + b3
    assert a3 * 3 + b3 == 3**2 - 2
    assert a3**2 + b3**2 == 17

    # Q4: f(x) = (2x^3 - 5x^2 + 4x)/x + 8*sqrt(x) => f'(4) = 13
    f_q4 = lambda x: (2 * x**3 - 5 * x**2 + 4 * x) / x + 8 * math.sqrt(x)
    df_q4_exact = Fraction(4 * 4 - 5) + Fraction(4, 2)
    assert df_q4_exact == 13
    assert math.isclose(_num_deriv(f_q4, 4.0), 13.0, rel_tol=1e-6)

    # Q5: g(x) = (3x - 1)/(x + 2), h(x) = (x^2 + 1)*g(x) => h'(1) = 26/9
    g_q5 = lambda x: (3 * x - 1) / (x + 2)
    h_q5 = lambda x: (x**2 + 1) * g_q5(x)
    g1 = Fraction(3 * 1 - 1, 1 + 2)
    dg1 = Fraction(7, (1 + 2) ** 2)
    dh1 = 2 * 1 * g1 + (1**2 + 1) * dg1
    assert dh1 == Fraction(26, 9)
    assert math.isclose(_num_deriv(h_q5, 1.0), float(dh1), rel_tol=1e-6)

    # Q6: f(x) = sqrt(3x^2 + 4x + 5) => f'(2) = 8/5
    f_q6 = lambda x: math.sqrt(3 * x**2 + 4 * x + 5)
    df_q6_exact = Fraction(3 * 2 + 2, math.isqrt(3 * 4 + 4 * 2 + 5))
    assert df_q6_exact == Fraction(8, 5)
    assert math.isclose(_num_deriv(f_q6, 2.0), float(df_q6_exact), rel_tol=1e-6)

    # Q7: Tangent to y = x^3 - 4x^2 + 6x - 1 at x = 2 => point (2, 3), slope 2 => y = 2x - 1
    f_q7 = lambda x: x**3 - 4 * x**2 + 6 * x - 1
    y7 = f_q7(2)
    m7 = 3 * (2**2) - 8 * 2 + 6
    c7 = y7 - m7 * 2
    assert (y7, m7, c7) == (3, 2, -1)
    assert math.isclose(_num_deriv(f_q7, 2.0), m7, rel_tol=1e-6)

    # Q8: f(2) = 5, f'(2) = 3 => lim_{h->0} (f(2+4h) - f(2-2h))/(3h) = 2*f'(2) = 6
    f_q8_sample = lambda x: 5 + 3 * (x - 2) + 7 * (x - 2) ** 2  # arbitrary smooth f with f(2)=5, f'(2)=3
    h_eps = 1e-6
    val_q8 = (f_q8_sample(2 + 4 * h_eps) - f_q8_sample(2 - 2 * h_eps)) / (3 * h_eps)
    assert Fraction(4 + 2, 3) * 3 == 6
    assert math.isclose(val_q8, 6.0, rel_tol=1e-5)

    # Q9: f(x) = 2x^3 - 9x^2 + 12x + 4 => local max at x=1 (val 9), local min at x=2 (val 8) => sum = 17
    f_q9 = lambda x: 2 * x**3 - 9 * x**2 + 12 * x + 4
    df_q9 = lambda x: 6 * x**2 - 18 * x + 12
    d2f_q9 = lambda x: 12 * x - 18
    assert df_q9(1) == 0 and d2f_q9(1) < 0 and f_q9(1) == 9
    assert df_q9(2) == 0 and d2f_q9(2) > 0 and f_q9(2) == 8
    assert f_q9(1) + f_q9(2) == 17

    # Q10: Open-top square-base box, surface area x^2 + 4xh = 192 => max volume at x=8, h=4, V=256
    V_q10 = lambda x: 48 * x - (x**3) / 4.0
    assert math.isclose(_num_deriv(V_q10, 8.0), 0.0, abs_tol=1e-6)
    assert V_q10(8.0) == 256.0
    assert V_q10(7.9) < 256.0 and V_q10(8.1) < 256.0
    assert 8**2 + 4 * 8 * 4 == 192 and 8 * 8 * 4 == 256

    # ------------------ PART 2: INTEGRALS & AREA UNDER CURVES (10 Qs) ------------------
    # Q1: int (6x^2 - 4x + 3/sqrt(x)) dx = 2x^3 - 2x^2 + 6*sqrt(x) + C
    F_p2_1 = lambda x: 2 * x**3 - 2 * x**2 + 6 * math.sqrt(x)
    f_p2_1 = lambda x: 6 * x**2 - 4 * x + 3 / math.sqrt(x)
    for t in [1.0, 4.0, 9.0]:
        assert math.isclose(_num_deriv(F_p2_1, t), f_p2_1(t), rel_tol=1e-6)

    # Q2: int 6x*(x^2 + 3)^2 dx = (x^2 + 3)^3 + C
    F_p2_2 = lambda x: (x**2 + 3) ** 3
    f_p2_2 = lambda x: 6 * x * (x**2 + 3) ** 2
    for t in [-2.0, 0.5, 3.0]:
        assert math.isclose(_num_deriv(F_p2_2, t), f_p2_2(t), rel_tol=1e-6)

    # Q3: f'(x) = 3x^2 - 6x + 2, f(2) = 7 => f(x) = x^3 - 3x^2 + 2x + 7 => f(-1) = 1
    f_p2_3 = lambda x: x**3 - 3 * x**2 + 2 * x + 7
    assert f_p2_3(2) == 7 and f_p2_3(-1) == 1
    for t in [-1.0, 0.5, 2.0]:
        assert math.isclose(_num_deriv(f_p2_3, t), 3 * t**2 - 6 * t + 2, rel_tol=1e-6)

    # Q4: f''(x) = 12x - 6, local min at (1, 2) => f(x) = 2x^3 - 3x^2 + 3 => f(3) = 30
    f_p2_4 = lambda x: 2 * x**3 - 3 * x**2 + 3
    df_p2_4 = lambda x: 6 * x**2 - 6 * x
    d2f_p2_4 = lambda x: 12 * x - 6
    assert df_p2_4(1) == 0 and d2f_p2_4(1) > 0 and f_p2_4(1) == 2
    assert f_p2_4(3) == 30

    # Q5: int_1^3 (3x^2 - 2x + 4) dx = [x^3 - x^2 + 4x]_1^3 = 30 - 4 = 26
    F_p2_5 = lambda x: x**3 - x**2 + 4 * x
    assert F_p2_5(3) - F_p2_5(1) == 26
    assert math.isclose(_simpson(lambda x: 3 * x**2 - 2 * x + 4, 1.0, 3.0), 26.0, rel_tol=1e-8)

    # Q6: int_0^2 (3x^2)/sqrt(x^3 + 1) dx = [2*sqrt(x^3 + 1)]_0^2 = 6 - 2 = 4
    ans_p2_6 = 2 * math.isqrt(9) - 2 * math.isqrt(1)
    assert ans_p2_6 == 4
    assert math.isclose(_simpson(lambda x: (3 * x**2) / math.sqrt(x**3 + 1), 0.0, 2.0), 4.0, rel_tol=1e-7)

    # Q7: int_{-1}^4 |x - 2| dx = 9/2 + 2 = 13/2
    ans_p2_7 = Fraction(9, 2) + Fraction(2, 1)
    assert ans_p2_7 == Fraction(13, 2)
    num_p2_7 = _simpson(lambda x: 2 - x, -1.0, 2.0) + _simpson(lambda x: x - 2, 2.0, 4.0)
    assert math.isclose(num_p2_7, float(ans_p2_7), rel_tol=1e-8)

    # Q8: Area bounded by y = x^2 - 2x - 3, x-axis, x=0, x=4 => 9 + 7/3 = 34/3
    F_p2_8 = lambda x: Fraction(x**3, 3) - x**2 - 3 * x
    a1_8 = -(F_p2_8(3) - F_p2_8(0))
    a2_8 = F_p2_8(4) - F_p2_8(3)
    assert a1_8 == 9 and a2_8 == Fraction(7, 3)
    assert a1_8 + a2_8 == Fraction(34, 3)
    num_p2_8 = _simpson(lambda x: -(x**2 - 2 * x - 3), 0.0, 3.0) + _simpson(lambda x: x**2 - 2 * x - 3, 3.0, 4.0)
    assert math.isclose(num_p2_8, float(Fraction(34, 3)), rel_tol=1e-8)

    # Q9: Area bounded by y = 6 - x^2 and y = x => [-3, 2] => 125/6
    F_p2_9 = lambda x: 6 * x - Fraction(x**3, 3) - Fraction(x**2, 2)
    ans_p2_9 = F_p2_9(2) - F_p2_9(-3)
    assert ans_p2_9 == Fraction(125, 6)
    assert math.isclose(_simpson(lambda x: (6 - x**2) - x, -3.0, 2.0), float(ans_p2_9), rel_tol=1e-8)

    # Q10: int_1^5 f = 14, int_3^5 f = 6 => int_1^3 (2f(x)+3)dx = 22;
    #      A = area between y = 2x - x^2 and y = x^2 - 2x on [0, 2] = 8/3 => 3A = 8 => total = 30
    int_1_3_f = 14 - 6
    part1_10 = 2 * int_1_3_f + 3 * (3 - 1)
    F_p2_10 = lambda x: 2 * x**2 - Fraction(2 * x**3, 3)
    A_10 = F_p2_10(2) - F_p2_10(0)
    assert part1_10 == 22 and A_10 == Fraction(8, 3)
    assert part1_10 + 3 * A_10 == 30
    assert math.isclose(_simpson(lambda x: (2 * x - x**2) - (x**2 - 2 * x), 0.0, 2.0), float(A_10), rel_tol=1e-8)

    print("MATH CHECK PASSED: All 20 problems + 4 worked examples verified!")


# ==============================================================================
# 2. MATHEMATICALLY GENERATED INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE)
# ==============================================================================
def _build_svg_deriv_tangent_extrema():
    """
    Plots y = (u^3)/3 - u on u in [-1.92, 1.92] with:
    - Local max at u = -1 (horizontal tangent f'=0, f''<0)
    - Local min at u = +1 (horizontal tangent f'=0, f''>0)
    - Rising tangent line at u = 1.65 (m = f'(a) > 0)
    """
    cx, cy = 220.0, 102.0
    sx, sy = 76.0, 62.0

    def to_xy(u, v):
        return (cx + u * sx, cy - v * sy)

    pts = []
    for k in range(81):
        u = -1.92 + (3.84 * k / 80.0)
        v = (u**3) / 3.0 - u
        x, y = to_xy(u, v)
        pts.append(f"{x:.1f},{y:.1f}")
    curve_pts = " ".join(pts)

    # Local Max (-1, 2/3)
    mx, my = to_xy(-1.0, 2.0 / 3.0)
    # Local Min (1, -2/3)
    nx, ny = to_xy(1.0, -2.0 / 3.0)
    # Rising tangent point at u = 1.55
    u_t = 1.55
    v_t = (u_t**3) / 3.0 - u_t
    slope_t = u_t**2 - 1.0  # 1.4025
    tx, ty = to_xy(u_t, v_t)
    t1x, t1y = to_xy(u_t - 0.36, v_t - 0.36 * slope_t)
    t2x, t2y = to_xy(u_t + 0.36, v_t + 0.36 * slope_t)

    return f"""
<svg viewBox="0 0 640 190" width="100%" height="182" xmlns="http://www.w3.org/2000/svg"
     style="display:block; margin: 2px auto 6px auto;">
  <defs>
    <marker id="axArr1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#94A3B8"/>
    </marker>
    <linearGradient id="curveGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#3B9EE3"/>
      <stop offset="50%" stop-color="#8B7CE8"/>
      <stop offset="100%" stop-color="#E05A9A"/>
    </linearGradient>
  </defs>

  <!-- Left Panel: Graph -->
  <rect x="3" y="3" width="424" height="184" rx="11" fill="#FAFBFD" stroke="#D9E8F7" stroke-width="1.3"/>
  <rect x="16" y="10" width="232" height="20" rx="10" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="132" y="23.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="#256BA8">
    กราฟเส้นสัมผัสและจุดสูงสุด–ต่ำสุดสัมพัทธ์
  </text>

  <!-- Axes -->
  <line x1="46" y1="{cy:.1f}" x2="404" y2="{cy:.1f}" stroke="#CBD5E1" stroke-width="1.3" marker-end="url(#axArr1)"/>
  <line x1="{cx:.1f}" y1="176" x2="{cx:.1f}" y2="34" stroke="#CBD5E1" stroke-width="1.3" marker-end="url(#axArr1)"/>
  <text x="410" y="{cy + 4:.1f}" font-size="10.5" font-weight="700" fill="#64748B">x</text>
  <text x="{cx + 8:.1f}" y="41" font-size="10.5" font-weight="700" fill="#64748B">y</text>

  <!-- Cubic Curve y = f(x) -->
  <polyline points="{curve_pts}" fill="none" stroke="url(#curveGrad)" stroke-width="3" stroke-linecap="round"/>

  <!-- Horizontal Tangent at Local Max -->
  <line x1="{mx - 48:.1f}" y1="{my:.1f}" x2="{mx + 48:.1f}" y2="{my:.1f}" stroke="#E05A9A" stroke-width="2" stroke-dasharray="5 3"/>
  <circle cx="{mx:.1f}" cy="{my:.1f}" r="5" fill="#E05A9A" stroke="#FFFFFF" stroke-width="1.8"/>
  <rect x="64" y="34" width="144" height="20" rx="9" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="136" y="47.5" text-anchor="middle" font-size="10" font-weight="700" fill="#BE3B78">สูงสุดสัมพัทธ์ : f′(x) = 0</text>

  <!-- Horizontal Tangent at Local Min -->
  <line x1="{nx - 48:.1f}" y1="{ny:.1f}" x2="{nx + 48:.1f}" y2="{ny:.1f}" stroke="#3B9EE3" stroke-width="2" stroke-dasharray="5 3"/>
  <circle cx="{nx:.1f}" cy="{ny:.1f}" r="5" fill="#3B9EE3" stroke="#FFFFFF" stroke-width="1.8"/>
  <rect x="220" y="156" width="144" height="20" rx="9" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="292" y="169.5" text-anchor="middle" font-size="10" font-weight="700" fill="#256BA8">ต่ำสุดสัมพัทธ์ : f′(x) = 0</text>

  <!-- Sloped Tangent Line at Rising Point -->
  <line x1="{t1x:.1f}" y1="{t1y:.1f}" x2="{t2x:.1f}" y2="{t2y:.1f}" stroke="#E05A9A" stroke-width="2.2"/>
  <circle cx="{tx:.1f}" cy="{ty:.1f}" r="4.3" fill="#EC74A8" stroke="#FFFFFF" stroke-width="1.5"/>
  <rect x="330" y="114" width="84" height="32" rx="8" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="372" y="128" text-anchor="middle" font-size="9.8" font-weight="700" fill="#BE3B78">เส้นสัมผัส</text>
  <text x="372" y="141" text-anchor="middle" font-size="9.6" font-weight="600" fill="#475569">m = f′(a)</text>

  <!-- Slope Sign Badges on Curve Regions -->
  <text x="86" y="138" text-anchor="middle" font-size="9.8" font-weight="700" fill="#256BA8">กราฟขึ้น</text>
  <text x="86" y="150" text-anchor="middle" font-size="9.5" font-weight="600" fill="#3B9EE3">f′(x) &gt; 0</text>
  <text x="200" y="122" text-anchor="middle" font-size="9.8" font-weight="700" fill="#C94584">กราฟลง</text>
  <text x="200" y="134" text-anchor="middle" font-size="9.5" font-weight="600" fill="#E05A9A">f′(x) &lt; 0</text>

  <!-- Right Panel: Sign Test Summary -->
  <rect x="436" y="3" width="201" height="184" rx="11" fill="#FFF9FC" stroke="#F6D2E4" stroke-width="1.3"/>
  <rect x="454" y="11" width="165" height="20" rx="10" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="536.5" y="24.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">
    เช็กจุดสูงสุด–ต่ำสุดใน 2 วิ
  </text>

  <!-- Card 1: Max -->
  <rect x="447" y="40" width="179" height="63" rx="9" fill="#FFFFFF" stroke="#F7C2DA" stroke-width="1.2"/>
  <text x="457" y="56" font-size="10.8" font-weight="800" fill="#BE3B78">ยอดเขา (สูงสุดสัมพัทธ์)</text>
  <text x="457" y="72" font-size="10" fill="#334155">• ความชันเปลี่ยนจาก (+) → (−)</text>
  <text x="457" y="88" font-size="10" font-weight="700" fill="#254B73">• f′(c) = 0  และ  f″(c) &lt; 0</text>

  <!-- Card 2: Min -->
  <rect x="447" y="112" width="179" height="63" rx="9" fill="#FFFFFF" stroke="#BAE0FA" stroke-width="1.2"/>
  <text x="457" y="128" font-size="10.8" font-weight="800" fill="#256BA8">ก้นเหว (ต่ำสุดสัมพัทธ์)</text>
  <text x="457" y="144" font-size="10" fill="#334155">• ความชันเปลี่ยนจาก (−) → (+)</text>
  <text x="457" y="160" font-size="10" font-weight="700" fill="#254B73">• f′(c) = 0  และ  f″(c) &gt; 0</text>
</svg>
"""


def _build_svg_integral_area():
    """
    Left Panel: Signed area above x-axis (Pastel Sky-Blue A1) vs below x-axis (Pastel Pink A2)
                using y = sin(u) on u in [0.15, 2*pi - 0.15] mapped cleanly.
    Right Panel: Area between two curves (y_top - y_bot) with pastel lens shading.
    """
    # Left panel: x-axis at y0 = 104, u in [0, 2*pi] mapped to x in [56, 366]
    y0 = 106.0
    x_a, x_c, x_b = 76.0, 214.0, 352.0
    amp = 52.0

    def f_left(x):
        # Smooth sine-like curve: zero at x_c, positive on [x_a, x_c], negative on [x_c, x_b]
        t = (x - x_c) / (x_c - x_a) * math.pi  # -pi at x_a, 0 at x_c, +pi at x_b
        return -math.sin(t) * amp  # >0 for t in (-pi, 0), <0 for t in (0, pi)

    # Shaded A1 polygon (x_a to x_c, above axis)
    a1_pts = [f"{x_a:.1f},{y0:.1f}"]
    for k in range(41):
        xk = x_a + (x_c - x_a) * k / 40.0
        yk = y0 - f_left(xk)
        a1_pts.append(f"{xk:.1f},{yk:.1f}")
    a1_pts.append(f"{x_c:.1f},{y0:.1f}")
    poly_a1 = " ".join(a1_pts)

    # Shaded A2 polygon (x_c to x_b, below axis)
    a2_pts = [f"{x_c:.1f},{y0:.1f}"]
    for k in range(41):
        xk = x_c + (x_b - x_c) * k / 40.0
        yk = y0 - f_left(xk)
        a2_pts.append(f"{xk:.1f},{yk:.1f}")
    a2_pts.append(f"{x_b:.1f},{y0:.1f}")
    poly_a2 = " ".join(a2_pts)

    # Full smooth curve slightly beyond [x_a, x_b]
    full_pts = []
    for k in range(91):
        xk = 58.0 + (370.0 - 58.0) * k / 90.0
        yk = y0 - f_left(xk)
        full_pts.append(f"{xk:.1f},{yk:.1f}")
    curve_left = " ".join(full_pts)

    # Right panel: Two curves lens on x in [456, 594]
    # Top curve: y_top(s) = 112 - 44 * (1 - (2s-1)^2) - 10*(2s-1) -> nice arch
    # Bottom curve: y_bot(s) = 112 + 30 * (1 - (2s-1)^2) - 10*(2s-1)
    rx1, rx2 = 454.0, 598.0
    lens_top = []
    lens_bot = []
    for k in range(41):
        s = k / 40.0
        u = 2.0 * s - 1.0  # -1 to 1
        xk = rx1 + (rx2 - rx1) * s
        yt = 112.0 - 40.0 * (1.0 - u * u) - 12.0 * u
        yb = 112.0 + 30.0 * (1.0 - u * u) - 12.0 * u
        lens_top.append((xk, yt))
        lens_bot.append((xk, yb))
    lens_poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in lens_top) + " " + " ".join(
        f"{x:.1f},{y:.1f}" for x, y in reversed(lens_bot)
    )
    top_line = " ".join(f"{x:.1f},{y:.1f}" for x, y in lens_top)
    bot_line = " ".join(f"{x:.1f},{y:.1f}" for x, y in lens_bot)

    return f"""
<svg viewBox="0 0 640 194" width="100%" height="186" xmlns="http://www.w3.org/2000/svg"
     style="display:block; margin: 2px auto 6px auto;">
  <defs>
    <marker id="axArr2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#94A3B8"/>
    </marker>
    <linearGradient id="lensGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#5BB6F0" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#EC74A8" stop-opacity="0.30"/>
    </linearGradient>
  </defs>

  <!-- ============ LEFT PANEL: ABOVE vs BELOW X-AXIS ============ -->
  <rect x="3" y="3" width="396" height="188" rx="11" fill="#FAFBFD" stroke="#D9E8F7" stroke-width="1.3"/>
  <rect x="26" y="10" width="350" height="20" rx="10" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="201" y="23.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="#256BA8">
    พื้นที่เหนือแกน x (ได้ค่าบวก) vs ใต้แกน x (ต้องกลับเครื่องหมาย)
  </text>

  <!-- Shaded Areas -->
  <polygon points="{poly_a1}" fill="rgba(91,182,240,0.28)"/>
  <polygon points="{poly_a2}" fill="rgba(236,116,168,0.28)"/>

  <!-- Axes -->
  <line x1="32" y1="{y0:.1f}" x2="384" y2="{y0:.1f}" stroke="#64748B" stroke-width="1.4" marker-end="url(#axArr2)"/>
  <line x1="48" y1="176" x2="48" y2="38" stroke="#94A3B8" stroke-width="1.3" marker-end="url(#axArr2)"/>
  <text x="387" y="{y0 + 4:.1f}" font-size="10.5" font-weight="700" fill="#475569">x</text>
  <text x="55" y="45" font-size="10.5" font-weight="700" fill="#475569">y</text>

  <!-- Boundary Ticks a, c, b -->
  <line x1="{x_a:.1f}" y1="{y0 - 4:.1f}" x2="{x_a:.1f}" y2="{y0 + 5:.1f}" stroke="#254B73" stroke-width="1.5"/>
  <text x="{x_a:.1f}" y="{y0 + 17:.1f}" text-anchor="middle" font-size="11" font-weight="800" fill="#254B73">a</text>

  <circle cx="{x_c:.1f}" cy="{y0:.1f}" r="3.8" fill="#254B73"/>
  <text x="{x_c:.1f}" y="{y0 + 17:.1f}" text-anchor="middle" font-size="11" font-weight="800" fill="#254B73">c</text>

  <line x1="{x_b:.1f}" y1="{y0 - 4:.1f}" x2="{x_b:.1f}" y2="{y0 + 5:.1f}" stroke="#254B73" stroke-width="1.5"/>
  <text x="{x_b:.1f}" y="{y0 - 9:.1f}" text-anchor="middle" font-size="11" font-weight="800" fill="#254B73">b</text>

  <!-- Curve -->
  <polyline points="{curve_left}" fill="none" stroke="#254B73" stroke-width="2.5" stroke-linecap="round"/>

  <!-- Labels inside shaded areas -->
  <text x="145" y="83" text-anchor="middle" font-size="12.5" font-weight="800" fill="#256BA8">A₁ (+)</text>
  <text x="145" y="96" text-anchor="middle" font-size="9.5" font-weight="600" fill="#256BA8">เหนือแกน x</text>

  <text x="283" y="131" text-anchor="middle" font-size="12.5" font-weight="800" fill="#BE3B78">A₂ (−)</text>
  <text x="283" y="144" text-anchor="middle" font-size="9.5" font-weight="600" fill="#BE3B78">ใต้แกน x</text>

  <!-- Bottom Formula Pill -->
  <rect x="26" y="164" width="350" height="21" rx="10" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="201" y="178" text-anchor="middle" font-size="10.4" font-weight="700" fill="#254B73">
    พื้นที่รวม = A₁ + A₂ = ∫[a→c] f(x)dx  −  ∫[c→b] f(x)dx
  </text>

  <!-- ============ RIGHT PANEL: BETWEEN TWO CURVES ============ -->
  <rect x="408" y="3" width="229" height="188" rx="11" fill="#FFF9FC" stroke="#F6D2E4" stroke-width="1.3"/>
  <rect x="424" y="10" width="197" height="20" rx="10" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="522.5" y="23.5" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">
    พื้นที่ระหว่าง 2 เส้นโค้ง
  </text>

  <!-- Shaded Lens -->
  <polygon points="{lens_poly}" fill="url(#lensGrad)"/>
  <polyline points="{top_line}" fill="none" stroke="#3B9EE3" stroke-width="2.5"/>
  <polyline points="{bot_line}" fill="none" stroke="#E05A9A" stroke-width="2.5"/>

  <!-- Intersection Dots -->
  <circle cx="{lens_top[0][0]:.1f}" cy="{lens_top[0][1]:.1f}" r="4" fill="#254B73"/>
  <circle cx="{lens_top[-1][0]:.1f}" cy="{lens_top[-1][1]:.1f}" r="4" fill="#254B73"/>
  <line x1="{lens_top[0][0]:.1f}" y1="{lens_top[0][1] + 5:.1f}" x2="{lens_top[0][0]:.1f}" y2="152" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="3 3"/>
  <line x1="{lens_top[-1][0]:.1f}" y1="{lens_top[-1][1] + 5:.1f}" x2="{lens_top[-1][0]:.1f}" y2="152" stroke="#94A3B8" stroke-width="1.2" stroke-dasharray="3 3"/>
  <text x="{lens_top[0][0]:.1f}" y="162" text-anchor="middle" font-size="10.5" font-weight="700" fill="#475569">x = α</text>
  <text x="{lens_top[-1][0]:.1f}" y="162" text-anchor="middle" font-size="10.5" font-weight="700" fill="#475569">x = β</text>

  <!-- Labels -->
  <text x="526" y="64" text-anchor="middle" font-size="10.2" font-weight="700" fill="#256BA8">y<tspan dy="2.5" font-size="7.8">บน</tspan><tspan dy="-2.5"> = f(x)</tspan></text>
  <text x="526" y="152" text-anchor="middle" font-size="10.2" font-weight="700" fill="#BE3B78">y<tspan dy="2.5" font-size="7.8">ล่าง</tspan><tspan dy="-2.5"> = g(x)</tspan></text>
  <text x="526" y="114" text-anchor="middle" font-size="12" font-weight="800" fill="#254B73">พื้นที่ A</text>

  <rect x="421" y="166" width="203" height="19" rx="9" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="522.5" y="179" text-anchor="middle" font-size="10" font-weight="700" fill="#256BA8">
    A = ∫[α→β] (เส้นบน − เส้นล่าง) dx
  </text>
</svg>
"""


SVG_DERIV_TANGENT_EXTREMA = _build_svg_deriv_tangent_extrema()
SVG_INTEGRAL_AREA = _build_svg_integral_area()


# ==============================================================================
# 3. THEORY PAGES (NATURAL THAI TUTOR TONE, CLEANLY SIZED PER A4 PAGE)
# ==============================================================================
P1_THEORY_1 = f"""{CALC_EXTRA_CSS}
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
  <h2 class="ch-title">ลิมิต (Limit) และความต่อเนื่องของฟังก์ชัน (Continuity)</h2>
  <p class="ch-lead">ลิมิตไม่ใช่การแทนค่าตรงๆ แต่คือการ <b>"แอบส่อง"</b> ดูว่าเมื่อ {m('x')} ขยับเข้าใกล้ {m('a')} มากๆ (โดยยังไม่แตะ {m('a')}) ค่า {m('f(x)')} วิ่งเข้าหาเลขอะไร</p>
</div>

<div class="formula-hero">
  <div class="fh-eq">{m(lim('x → a') + ' f(x) = L')}</div>
  <div class="fh-meta">
    <b>กฎเหล็กการมีค่าลิมิต:</b> ลิมิตหาค่าได้ก็ต่อเมื่อ <b>"วิ่งเข้าทางซ้าย"</b> กับ <b>"วิ่งเข้าทางขวา"</b> ชนเลขเดียวกัน<br>
    • นั่นคือ {m(lim('x → a⁻') + ' f(x) = ' + lim('x → a⁺') + ' f(x) = L')} (ถ้าซ้าย ≠ ขวา ตอบทันทีว่า <b>"หาค่าไม่ได้"</b>)
    <div class="fh-note">★ ทริคจำง่าย: ลิมิตสนใจแค่ "รอบๆ จุด a" ไม่ได้แคร์ว่าที่จุด x = a จริงๆ กราฟจะโหว่หรือโดดไปไหน</div>
  </div>
</div>

<h3 class="sub-h3">1. แผนที่ 3 สเต็ป ปราบโจทย์ลิมิตได้เกือบทุกข้อ</h3>
<div class="three-col">
  <div class="mini-rule">
    <span class="mr-badge">สเต็ป 1 · แทนตรง</span>
    <div class="mr-title">ลองแทน {m('x = a')} ก่อนเสมอ</div>
    <p>ถ้าได้ตัวเลขจริงสวยๆ (เช่น {m('5')}, {m('0')}, {m(frac('3', '2'))}) ตอบได้เลยทันที<br>
    ถ้าได้ {m(frac('เลข ≠ 0', '0'))} ตอบ <b>หาค่าไม่ได้</b></p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">สเต็ป 2 · เจอ 0/0 พหุนาม</span>
    <div class="mr-title">แยกตัวประกอบแล้วตัด {m('(x − a)')}!</div>
    <p>พอได้ {m(frac('0', '0'))} แปลว่าทั้งเศษและส่วนมี <b>ตัวป่วน {m('(x − a)')}</b> ซ่อนอยู่ ให้แยกแฟกเตอร์ตัดทิ้ง แล้วค่อยแทนค่าใหม่</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">สเต็ป 3 · เจอ 0/0 ติดรูท</span>
    <div class="mr-title">คูณคอนจูเกต (สังยุค) บน–ล่าง</div>
    <p>เจอรูทลบกัน เช่น {m(sqrt('A') + ' − B')} ให้คูณด้วย {m(sqrt('A') + ' + B')} ทั้งเศษ–ส่วน เพื่อเปิดรูทแล้วตัดตัวป่วนออก</p>
  </div>
</div>

<h3 class="sub-h3">2. ความต่อเนื่องของฟังก์ชันที่จุด {m('x = a')} (ต้องผ่านครบทั้ง 3 ด่าน)</h3>
<div class="formula-box">
  <div class="fb-row"><b>ด่านที่ 1:</b> {m('f(a)')} ต้อง <b>หาค่าได้</b> (มีจุดทึบบนกราฟ ไม่ใช่หลุมโหว่หรือส่วนเป็น 0)</div>
  <div class="fb-row"><b>ด่านที่ 2:</b> {m(lim('x → a') + ' f(x)')} ต้อง <b>หาค่าได้</b> (ลิมิตซ้าย {m('x → a⁻')} ต้องเท่ากับ ลิมิตขวา {m('x → a⁺')})</div>
  <div class="fb-row"><b>ด่านที่ 3:</b> <b>{m(lim('x → a') + ' f(x) = f(a)')}</b> (ปลายเส้นซ้าย–ขวาวิ่งมาต่อชนจุดทึบพอดี ลากปากกาต่อได้โดยไม่ต้องยกมือ)</div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก</b> พอเจอเศษส่วนที่แทนค่าแล้วได้ {m(frac('0', '0'))} <b>ห้ามด่วนตอบ 0 หรือ หาค่าไม่ได้เด็ดขาด</b>
  เพราะ {m(frac('0', '0'))} เป็นแค่ "รูปยังไม่กำหนด" ที่ซ่อนคำตอบจริงไว้ข้างหลัง ต้องจัดรูปตัดตัวประกอบก่อนเสมอ
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 1 · ลิมิตรูปแบบ {m(frac('0', '0'))} แบบแยกตัวประกอบ</div>
  <p class="ex-q">จงหาค่าของ {m(lim('x → 3') + ' ' + frac('x² − 9', 'x² − 5x + 6'))}</p>
  <div class="ex-sol">
    <b>ขั้นที่ 1 (ลองแทนค่า):</b> แทน {m('x = 3')} ได้ {m(frac('9 − 9', '9 − 15 + 6') + ' = ' + frac('0', '0'))} ⇒ แปลว่าต้องมีตัวประกอบ {m('(x − 3)')} ซ่อนอยู่ทั้งบนและล่าง<br>
    <b>ขั้นที่ 2 (แยกตัวประกอบแล้วตัด):</b> {m(lim('x → 3') + ' ' + frac('(x − 3)(x + 3)', '(x − 3)(x − 2)') + ' = ' + lim('x → 3') + ' ' + frac('x + 3', 'x − 2'))}<br>
    <b>ขั้นที่ 3 (แทนค่าใหม่):</b> แทน {m('x = 3')} ได้ {m(frac('3 + 3', '3 − 2') + ' = ' + frac('6', '1') + ' = 6')}
    &nbsp;<span class="ans-highlight">ตอบ: 6</span>
  </div>
</div>

<div class="tip-card" style="margin-top:auto;">
  <div class="tip-title">ทริคทำข้อสอบความต่อเนื่องของ "ฟังก์ชันแบ่งช่วง" ให้ไวใน 10 วินาที</div>
  <p>ถ้าโจทย์บอก "ฟังก์ชันต่อเนื่องที่รอยต่อ {m('x = a')}" ให้จับ <b>สูตรฝั่งซ้าย ({m('x < a')}) = สูตรตรงจุด ({m('x = a')}) = สูตรฝั่งขวา ({m('x > a')})</b> แล้วแทน {m('x = a')} ลงไปแก้สมการหาตัวแปร {m('a, b')} ได้ทันที</p>
</div>
"""

P1_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 2/2</div>
  <h2 class="ch-title">อนุพันธ์ของฟังก์ชัน (การดิฟ) · เส้นสัมผัส และค่าสูงสุด–ต่ำสุด</h2>
  <p class="ch-lead">อนุพันธ์ {m('f′(x)')} หรือ {m(frac('dy', 'dx'))} คือ <b>"สูตรหาความชันเส้นสัมผัสเส้นโค้ง ณ จุด x ใดๆ"</b> นิยามจาก {m('f′(x) = ' + lim('h → 0') + ' ' + frac('f(x + h) − f(x)', 'h'))}</p>
</div>

<table class="clean-table">
  <thead>
    <tr>
      <th style="width:22%;">ชื่อกฎการดิฟ</th>
      <th style="width:43%;">สูตรที่ต้องแม่น</th>
      <th style="width:35%;">วิธีจำแบบติวเตอร์</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>ดิฟค่าคงที่ &amp; ยกกำลัง</b></td>
      <td>{m(frac('d', 'dx') + '(c) = 0')} &nbsp;|&nbsp; {m(frac('d', 'dx') + '(xⁿ) = nxⁿ⁻¹')}</td>
      <td style="text-align:left;">ตบกำลังลงมาคูณข้างหน้า แล้วลดกำลังลง 1</td>
    </tr>
    <tr>
      <td><b>ดิฟผลบวก – ลบ</b></td>
      <td>{m('(u ± v)′ = u′ ± v′')}</td>
      <td style="text-align:left;">แยกดิฟทีละพจน์ได้เลย ตรงไปตรงมา</td>
    </tr>
    <tr>
      <td><b>ดิฟผลคูณ</b></td>
      <td>{m('(u · v)′ = u·v′ + v·u′')}</td>
      <td style="text-align:left;"><b>"หน้า ดิฟหลัง + หลัง ดิฟหน้า"</b></td>
    </tr>
    <tr>
      <td><b>ดิฟผลหาร</b></td>
      <td>{m('(' + frac('u', 'v') + ')′ = ' + frac('v·u′ − u·v′', 'v²'))}</td>
      <td style="text-align:left;"><b>"ล่าง ดิฟบน − บน ดิฟล่าง ส่วน ล่างกำลังสอง"</b></td>
    </tr>
    <tr>
      <td><b>กฎลูกโซ่ (ดิฟไส้)</b></td>
      <td>{m(frac('d', 'dx') + '[u(x)]ⁿ = n[u(x)]ⁿ⁻¹ · u′(x)')}</td>
      <td style="text-align:left;">ดิฟก้อนนอกก่อน แล้ว<b>ห้ามลืมคูณดิฟไส้ใน</b></td>
    </tr>
  </tbody>
</table>

{SVG_DERIV_TANGENT_EXTREMA}

<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">ประยุกต์ 1 · เส้นสัมผัสเส้นโค้ง</span>
    <div class="mr-title">รู้จุดสัมผัส {m('(x₁, y₁)')} + ความชัน {m('m = f′(x₁)')}</div>
    <p>สร้างสมการเส้นสัมผัสได้ทันทีจาก:<br>
    <b>{m('y − y₁ = m(x − x₁)')}</b><br>
    <span style="color:#64748B;">(ถ้าถามเส้นตั้งฉาก ใช้ความชัน {m('m<sub>⊥</sub> = −' + frac('1', 'm'))})</span></p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">ประยุกต์ 2 · หาค่าสูงสุด–ต่ำสุดสัมพัทธ์</span>
    <div class="mr-title">3 ขั้นตอนทองคำ (ใช้ได้ทุกโจทย์ปัญหา)</div>
    <p>1) หา {m('f′(x)')} แล้วแก้สมการ <b>{m('f′(x) = 0')}</b> ได้ค่าวิกฤต {m('c')}<br>
    2) เช็ก {m('f″(c)')}: ถ้า <b>{m('< 0')}</b> ได้สูงสุด · ถ้า <b>{m('> 0')}</b> ได้ต่ำสุด<br>
    3) แทน {m('c')} กลับเข้า {m('f(x)')} เพื่อหาค่าสูงสุด/ต่ำสุด</p>
  </div>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 2 · หาจุดสูงสุดสัมพัทธ์และจุดต่ำสุดสัมพัทธ์</div>
  <p class="ex-q">กำหนดให้ {m('f(x) = x³ − 3x² − 9x + 5')} จงหาจุดสูงสุดสัมพัทธ์และจุดต่ำสุดสัมพัทธ์</p>
  <div class="ex-sol">
    <b>ขั้นที่ 1:</b> ดิฟแล้วจับเท่ากับศูนย์: {m('f′(x) = 3x² − 6x − 9 = 3(x − 3)(x + 1) = 0 ⇒ x = −1, 3')}<br>
    <b>ขั้นที่ 2:</b> ดิฟซ้ำเช็กยอดเขา/ก้นเหว: {m('f″(x) = 6x − 6')}<br>
    • ที่ {m('x = −1')}: {m('f″(−1) = −12 < 0')} ⇒ <b>สูงสุดสัมพัทธ์</b> ค่าคือ {m('f(−1) = −1 − 3 + 9 + 5 = 10')} → จุด {m('(−1, 10)')}<br>
    • ที่ {m('x = 3')}: {m('f″(3) = 12 > 0')} ⇒ <b>ต่ำสุดสัมพัทธ์</b> ค่าคือ {m('f(3) = 27 − 27 − 27 + 5 = −22')} → จุด {m('(3, −22)')}
  </div>
</div>

<div class="warn-strip" style="margin-bottom:0;">
  <b>ระวังโดนหลอก</b> คำว่า <b>"ค่าสูงสุดสัมพัทธ์"</b> หมายถึง <b>ค่า {m('y = f(c)')}</b> ส่วน <b>"จุดสูงสุดสัมพัทธ์"</b> หมายถึง <b>คู่อันดับ {m('(c, f(c))')}</b> อ่านโจทย์ให้ดีว่าถามค่า {m('x')}, ค่า {m('y')}, หรือจุด
</div>
"""

P2_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
  <h2 class="ch-title">ปริพันธ์ไม่จำกัดเขต (Indefinite Integral) · ย้อนรอยการดิฟ</h2>
  <p class="ch-lead">ถ้า "การดิฟ" คือการพาฟังก์ชันเดินหน้าไปหาความชัน <b>"การอินทิเกรต"</b> ก็คือการ <b>กดปุ่มย้อนกลับ</b> เพื่อตามหาว่าฟังก์ชันตั้งต้นก่อนดิฟหน้าตาเป็นยังไง</p>
</div>

<div class="formula-hero">
  <div class="fh-eq">{m(int_op() + ' f(x) dx = F(x) + C')}</div>
  <div class="fh-meta">
    <b>ความหมายตรงตัว:</b> หาฟังก์ชัน {m('F(x)')} ที่พอดิฟแล้วกลับมาได้ {m('f(x)')} นั่นคือ <b>{m('F′(x) = f(x)')}</b><br>
    • ทำไมต้องบวก <b>{m('+ C')}</b> เสมอ? เพราะเวลาดิฟค่าคงที่ (เช่น {m('+5')} หรือ {m('−99')}) มันหายกลายเป็น {m('0')} ตอนย้อนกลับจึงต้องใส่ {m('+ C')} ไว้แทนค่าคงที่ปริศนา
    <div class="fh-note">★ ทริคตรวจคำตอบ 100%: อินทิเกรตเสร็จเมื่อไหร่ ลองแอบ "ดิฟคำตอบกลับไป" ถ้าได้โจทย์เดิมแปลว่าถูกชัวร์</div>
  </div>
</div>

<h3 class="sub-h3">1. สูตรอินทิเกรตพื้นฐานที่ต้องจำให้ขึ้นใจ (แค่ 4 สูตรก็เอาอยู่ทั้งบท)</h3>
<table class="clean-table">
  <thead>
    <tr>
      <th style="width:12%;">ข้อ</th>
      <th style="width:42%;">สูตรอินทิเกรต</th>
      <th style="width:46%;">คำอธิบายและตัวอย่างสั้นๆ</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>1</b></td>
      <td>{m(int_op() + ' k dx = kx + C')}</td>
      <td style="text-align:left;">อินทิเกรตค่าคงที่ แค่แปะ {m('x')} ต่อท้าย เช่น {m(int_op() + ' 7 dx = 7x + C')}</td>
    </tr>
    <tr>
      <td><b>2</b></td>
      <td>{m(int_op() + ' xⁿ dx = ' + frac('xⁿ⁺¹', 'n + 1') + ' + C')} &nbsp;({m('n ≠ −1')})</td>
      <td style="text-align:left;"><b>"บวกกำลังเพิ่ม 1 แล้วเอาเลขกำลังใหม่มาหาร"</b> เช่น {m(int_op() + ' x³ dx = ' + frac('x⁴', '4') + ' + C')}</td>
    </tr>
    <tr>
      <td><b>3</b></td>
      <td>{m(int_op() + ' k·f(x) dx = k ' + int_op() + ' f(x) dx')}</td>
      <td style="text-align:left;">ดึงค่าคงที่ออกมานอกเครื่องหมาย {m('∫')} ได้เลย</td>
    </tr>
    <tr>
      <td><b>4</b></td>
      <td>{m(int_op() + ' [f(x) ± g(x)] dx = ' + int_op() + ' f(x) dx ± ' + int_op() + ' g(x) dx')}</td>
      <td style="text-align:left;">บวก–ลบกันอยู่ แยกอินทิเกรตทีละพจน์ได้ทันที</td>
    </tr>
  </tbody>
</table>

<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">เทคนิค 1 · การแทนตัวแปร (u-sub)</span>
    <div class="mr-title">เจอก้อนซ้อนที่มี "ดิฟไส้" ยืนรออยู่ข้างๆ</div>
    <p>1) ตั้ง {m('u =')} ก้อนไส้ในที่ยุ่งยาก<br>
    2) หา {m('du = u′(x) dx')} เพื่อเปลี่ยน {m('dx')}<br>
    3) อินทิเกรตในรูป {m('u')} แล้วแทน {m('u')} กลับเป็น {m('x')}</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">เทคนิค 2 · หา {m('f(x)')} จากความชัน {m('f′(x)')}</span>
    <div class="mr-title">อินทิเกรตหาสูตรติด {m('C')} แล้วแทนจุดผ่าน</div>
    <p>โจทย์จะให้ความชันเส้นโค้ง {m('f′(x)')} และบอกว่าเส้นโค้งผ่านจุด {m('(x₀, y₀)')}<br>
    → อินทิเกรตได้ {m('f(x) = ... + C')} แล้วแทน {m('f(x₀) = y₀')} เพื่อปลดล็อกค่า {m('C')}!</p>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก (จุดพลาดยอดฮิตตอนอินทิเกรต)</b><br>
  1) <b>ห้ามแยกอินทิเกรตผลคูณหรือผลหารเด็ดขาด</b> เช่น {m(int_op() + ' (x·x²) dx ≠ (' + int_op() + ' x dx)(' + int_op() + ' x² dx)')} — ต้องคูณกระจายหรือหารแยกพจน์ให้เป็น {m('xⁿ')} ก่อนเสมอ<br>
  2) เจอรูทหรือตัวส่วน เช่น {m(frac('1', sqrt('x')))} ให้เปลี่ยนเป็นเลขยกกำลัง {m('x⁻¹/²')} ก่อนอินทิเกรตทุกครั้ง
</div>

<div class="example-box" style="margin-bottom:0;">
  <div class="ex-label">ตัวอย่างที่ 3 · หาสมการเส้นโค้งเมื่อรู้ความชันและจุดผ่าน</div>
  <p class="ex-q">กำหนดให้เส้นโค้ง {m('y = f(x)')} มีความชันที่จุด {m('(x, y)')} ใดๆ คือ {m('f′(x) = 6x² − 4x + 3')} และเส้นโค้งผ่านจุด {m('(1, 8)')} จงหาค่าของ {m('f(2)')}</p>
  <div class="ex-sol">
    <b>ขั้นที่ 1 (อินทิเกรตย้อนกลับ):</b> {m('f(x) = ' + int_op() + ' (6x² − 4x + 3) dx = 6(' + frac('x³', '3') + ') − 4(' + frac('x²', '2') + ') + 3x + C = 2x³ − 2x² + 3x + C')}<br>
    <b>ขั้นที่ 2 (แทนจุดผ่านหา C):</b> ผ่านจุด {m('(1, 8)')} ⇒ {m('f(1) = 2(1) − 2(1) + 3(1) + C = 8 ⇒ 3 + C = 8 ⇒ C = 5')}<br>
    <b>ขั้นที่ 3 (แทนหาคำตอบ):</b> ได้ {m('f(x) = 2x³ − 2x² + 3x + 5')} ⇒ {m('f(2) = 2(8) − 2(4) + 3(2) + 5 = 16 − 8 + 6 + 5 = 19')}
    &nbsp;<span class="ans-highlight">ตอบ: 19</span>
  </div>
</div>
"""

P2_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 2/2</div>
  <h2 class="ch-title">ปริพันธ์จำกัดเขต · ทฤษฎีบทหลักมูลแคลคูลัส และพื้นที่ปิดล้อม</h2>
  <p class="ch-lead">เมื่อใส่ขอบเขตล่าง {m('a')} ถึงบน {m('b')} ลงไป เราจะได้ <b>"ตัวเลข"</b> ที่เอาไปคำนวณพื้นที่ใต้เส้นโค้งหรือระหว่างสองเส้นโค้งได้ทันที</p>
</div>

<div class="formula-hero">
  <div class="fh-eq">{m(int_op('a', 'b') + ' f(x) dx = F(b) − F(a)')}</div>
  <div class="fh-meta">
    <b>ทฤษฎีบทหลักมูลแคลคูลัส (FTC):</b> หาปฏิยานุพันธ์ {m('F(x)')} (ไม่ต้องใส่ {m('+ C')} เพราะเดี๋ยวลบกันก็ตัดทิ้ง)<br>
    • นิยมเขียนย่อว่า {m('[F(x)]' + eval_bar('a', 'b') + ' = F(บน) − F(ล่าง)')}
    <div class="fh-note">★ ทริคจำง่าย: เอา "ขอบบน" แทนลงไปก่อน แล้วค่อยลบด้วย "ขอบล่าง" (ระวังใส่เครื่องหมายวงเล็บตอนลบ)</div>
  </div>
</div>

<div class="three-col">
  <div class="mini-rule">
    <span class="mr-badge">สมบัติ 1 · ขอบเท่ากัน</span>
    <div class="mr-title">{m(int_op('a', 'a') + ' f(x) dx = 0')}</div>
    <p>ช่วงกว้างเป็นศูนย์ ไม่มีพื้นที่ เลยได้ {m('0')} ทันที</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">สมบัติ 2 · สลับขอบบน–ล่าง</span>
    <div class="mr-title">{m(int_op('b', 'a') + ' f(x) dx = −' + int_op('a', 'b') + ' f(x) dx')}</div>
    <p>สลับเลขบน–ล่างเมื่อไหร่ ให้เติม <b>เครื่องหมายลบ</b> ข้างหน้า</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">สมบัติ 3 · แบ่งช่วงต่อกัน</span>
    <div class="mr-title">{m(int_op('a', 'b') + ' = ' + int_op('a', 'c') + ' + ' + int_op('c', 'b'))}</div>
    <p>หัวใจของการแยกช่วงกราฟที่ตัดแกน {m('x')} หรือฟังก์ชันค่าสัมบูรณ์</p>
  </div>
</div>

{SVG_INTEGRAL_AREA}

<div class="warn-strip">
  <b>ระวังโดนหลอก (พลาดกันเกินครึ่งห้อง)</b> ค่าอินทิกรัลจำกัดเขตสามารถ <b>ติดลบได้</b> (ถ้ากราฟอยู่ใต้แกน {m('x')}) แต่ <b>"พื้นที่" ต้องเป็นบวกเสมอ</b>
  ดังนั้นก่อนหาพื้นที่ปิดล้อมกับแกน {m('x')} ต้องแก้สมการ {m('f(x) = 0')} หาจุดตัดแกน {m('x')} ที่อยู่ในช่วงโจทย์ก่อนเสมอ แล้วแยกคิดทีละช่วง
</div>

<div class="example-box" style="margin-bottom:0;">
  <div class="ex-label">ตัวอย่างที่ 4 · หาพื้นที่ปิดล้อมที่มีทั้งส่วนใต้แกน x และเหนือแกน x</div>
  <p class="ex-q">จงหาพื้นที่ปิดล้อมด้วยเส้นโค้ง {m('y = x² − 4')}, แกน {m('x')}, เส้นตรง {m('x = 0')} และเส้นตรง {m('x = 3')}</p>
  <div class="ex-sol">
    <b>ขั้นที่ 1 (หาจุดตัดแกน x):</b> แก้ {m('x² − 4 = 0 ⇒ x = −2, 2')} → ในช่วง {m('[0, 3]')} มีจุดตัดที่ <b>{m('x = 2')}</b><br>
    <b>ขั้นที่ 2 (เช็กตำแหน่งกราฟ):</b> ช่วง {m('[0, 2]')} แทน {m('x = 1')} ได้ {m('y = −3 < 0')} (ใต้แกน {m('x')}) · ช่วง {m('[2, 3]')} แทน {m('x = 2.5')} ได้ {m('y > 0')} (เหนือแกน {m('x')})<br>
    <b>ขั้นที่ 3 (แยกอินทิเกรตแล้วจับบวก):</b> ให้ {m('F(x) = ' + frac('x³', '3') + ' − 4x')}<br>
    • ใต้แกน {m('x')}: {m('A₁ = −' + int_op('0', '2') + '(x² − 4)dx = −[F(2) − F(0)] = −[(' + frac('8', '3') + ' − 8) − 0] = ' + frac('16', '3'))}<br>
    • เหนือแกน {m('x')}: {m('A₂ = ' + int_op('2', '3') + '(x² − 4)dx = F(3) − F(2) = (9 − 12) − (−' + frac('16', '3') + ') = −3 + ' + frac('16', '3') + ' = ' + frac('7', '3'))}<br>
    ดังนั้น พื้นที่รวม {m('= ' + frac('16', '3') + ' + ' + frac('7', '3') + ' = ' + frac('23', '3'))} ตารางหน่วย &nbsp;<span class="ans-highlight">ตอบ: {m(frac('23', '3'))} ตารางหน่วย</span>
  </div>
</div>
"""


# ==============================================================================
# 4. PART 1 EXERCISES (10 ORIGINAL, VERIFIED PROBLEMS)
# ==============================================================================
P1_QUESTIONS = [
    {
        "num": 1,
        "tag": "ลิมิตรูปแบบ 0/0",
        "body": f"จงหาค่าของ {m(lim('x → 2') + ' ' + frac('x³ − 8', 'x² + x − 6'))}",
        "short_ans": m(frac("12", "5")),
        "sol_html": (
            f"<p>ลองแทน {m('x = 2')} ก่อน จะได้ {m(frac('8 − 8', '4 + 2 − 6') + ' = ' + frac('0', '0'))} จึงต้องแยกตัวประกอบตัด {m('(x − 2)')} ทิ้ง</p>"
            f"<p>ใช้สูตรผลต่างกำลังสาม {m('x³ − 8 = (x − 2)(x² + 2x + 4)')} และแยกตัวส่วน {m('x² + x − 6 = (x − 2)(x + 3)')}:</p>"
            f"<p>{m(lim('x → 2') + ' ' + frac('(x − 2)(x² + 2x + 4)', '(x − 2)(x + 3)') + ' = ' + lim('x → 2') + ' ' + frac('x² + 2x + 4', 'x + 3') + ' = ' + frac('4 + 4 + 4', '2 + 3') + ' = ' + frac('12', '5'))}</p>"
        ),
    },
    {
        "num": 2,
        "tag": "ลิมิตติดรูท (คอนจูเกต)",
        "body": f"จงหาค่าของ {m(lim('x → 5') + ' ' + frac(sqrt('x + 4') + ' − 3', 'x − 5'))}",
        "short_ans": m(frac("1", "6")),
        "sol_html": (
            f"<p>แทน {m('x = 5')} ได้ {m(frac('3 − 3', '5 − 5') + ' = ' + frac('0', '0'))} และมีรูท จึงคูณคอนจูเกต {m(sqrt('x + 4') + ' + 3')} ทั้งเศษและส่วน:</p>"
            f"<p>{m(lim('x → 5') + ' ' + frac('(x + 4) − 9', '(x − 5)(' + sqrt('x + 4') + ' + 3)') + ' = ' + lim('x → 5') + ' ' + frac('x − 5', '(x − 5)(' + sqrt('x + 4') + ' + 3)'))}</p>"
            f"<p>ตัด {m('(x − 5)')} แล้วแทน {m('x = 5')}: {m(frac('1', sqrt('9') + ' + 3') + ' = ' + frac('1', '3 + 3') + ' = ' + frac('1', '6'))}</p>"
        ),
    },
    {
        "num": 3,
        "tag": "ความต่อเนื่องของฟังก์ชัน",
        "body": (
            f"กำหนดให้ฟังก์ชัน {m('f')} ต่อเนื่องบนเซตของจำนวนจริงทุกค่า โดย<br>"
            f'<div style="margin:5px 0 5px 16px; line-height:1.75;">'
            f"{m('f(x) = 2x + 3')} &nbsp;เมื่อ {m('x < 1')}<br>"
            f"{m('f(x) = ax + b')} &nbsp;เมื่อ {m('1 ≤ x ≤ 3')}<br>"
            f"{m('f(x) = x² − 2')} &nbsp;เมื่อ {m('x > 3')}"
            f"</div>"
            f"จงหาค่าของ {m('a² + b²')}"
        ),
        "short_ans": "17",
        "sol_html": (
            f"<p>เนื่องจาก {m('f')} ต่อเนื่องทุกจุด แสดงว่าต้องต่อเนื่องที่รอยต่อทั้ง 2 จุดคือ {m('x = 1')} และ {m('x = 3')}:</p>"
            f"<p>• ที่ {m('x = 1')}: ลิมิตซ้าย = ค่าฟังก์ชัน ⇒ {m('2(1) + 3 = a(1) + b ⇒ a + b = 5')} &nbsp;...(1)<br>"
            f"• ที่ {m('x = 3')}: ค่าฟังก์ชัน = ลิมิตขวา ⇒ {m('a(3) + b = 3² − 2 ⇒ 3a + b = 7')} &nbsp;...(2)</p>"
            f"<p>นำ (2) − (1): {m('2a = 2 ⇒ a = 1')} แทนกลับใน (1) ได้ {m('b = 4')}<br>"
            f"ดังนั้น {m('a² + b² = 1² + 4² = 1 + 16 = 17')}</p>"
        ),
    },
    {
        "num": 4,
        "tag": "จัดรูปก่อนดิฟ",
        "body": f"กำหนดให้ {m('f(x) = ' + frac('2x³ − 5x² + 4x', 'x') + ' + 8' + sqrt('x'))} สำหรับ {m('x > 0')} จงหาค่าของ {m('f′(4)')}",
        "short_ans": "13",
        "sol_html": (
            f"<p><b>ทริคไว:</b> อย่าเพิ่งใช้สูตรดิฟผลหาร หาร {m('x')} แยกทีละพจน์และเปลี่ยนรูทเป็นเลขชี้กำลังก่อน:</p>"
            f"<p>{m('f(x) = 2x² − 5x + 4 + 8x¹/²')}</p>"
            f"<p>ดิฟทีละพจน์: {m('f′(x) = 4x − 5 + 8(' + frac('1', '2') + ')x⁻¹/² = 4x − 5 + ' + frac('4', sqrt('x')))}</p>"
            f"<p>แทน {m('x = 4')}: {m('f′(4) = 4(4) − 5 + ' + frac('4', '2') + ' = 16 − 5 + 2 = 13')}</p>"
        ),
    },
    {
        "num": 5,
        "tag": "กฎผลคูณและกฎผลหาร",
        "body": f"กำหนดให้ {m('g(x) = ' + frac('3x − 1', 'x + 2'))} สำหรับ {m('x ≠ −2')} และ {m('h(x) = (x² + 1)·g(x)')} จงหาค่าของ {m('h′(1)')}",
        "short_ans": m(frac("26", "9")),
        "sol_html": (
            f"<p><b>ขั้นที่ 1:</b> หา {m('g(1)')} และ {m('g′(1)')} โดยใช้สูตรดิฟผลหาร:<br>"
            f"{m('g(1) = ' + frac('3(1) − 1', '1 + 2') + ' = ' + frac('2', '3'))} และ "
            f"{m('g′(x) = ' + frac('(x + 2)(3) − (3x − 1)(1)', '(x + 2)²') + ' = ' + frac('7', '(x + 2)²'))} ⇒ {m('g′(1) = ' + frac('7', '9'))}</p>"
            f"<p><b>ขั้นที่ 2:</b> ดิฟ {m('h(x)')} ด้วยสูตรผลคูณ: {m('h′(x) = 2x·g(x) + (x² + 1)·g′(x)')}</p>"
            f"<p>แทน {m('x = 1')}: {m('h′(1) = 2(1)(' + frac('2', '3') + ') + (2)(' + frac('7', '9') + ') = ' + frac('4', '3') + ' + ' + frac('14', '9') + ' = ' + frac('12 + 14', '9') + ' = ' + frac('26', '9'))}</p>"
        ),
    },
    {
        "num": 6,
        "tag": "กฎลูกโซ่ (Chain Rule)",
        "body": f"กำหนดให้ {m('f(x) = ' + sqrt('3x² + 4x + 5'))} จงหาค่าของ {m('f′(2)')}",
        "short_ans": m(frac("8", "5")),
        "sol_html": (
            f"<p>เขียนในรูปยกกำลัง: {m('f(x) = (3x² + 4x + 5)¹/²')}</p>"
            f"<p>ใช้กฎลูกโซ่ (ดิฟนอก × ดิฟไส้): {m('f′(x) = ' + frac('1', '2') + '(3x² + 4x + 5)⁻¹/² · (6x + 4) = ' + frac('3x + 2', sqrt('3x² + 4x + 5')))}</p>"
            f"<p>แทน {m('x = 2')}: {m('f′(2) = ' + frac('3(2) + 2', sqrt('3(4) + 4(2) + 5')) + ' = ' + frac('8', sqrt('25')) + ' = ' + frac('8', '5'))}</p>"
        ),
    },
    {
        "num": 7,
        "tag": "สมการเส้นสัมผัสเส้นโค้ง",
        "body": f"จงหาสมการเส้นสัมผัสเส้นโค้ง {m('y = x³ − 4x² + 6x − 1')} ที่จุดซึ่งมี {m('x = 2')} (เขียนคำตอบในรูป {m('y = mx + c')})",
        "short_ans": m("y = 2x − 1"),
        "sol_html": (
            f"<p><b>ขั้นที่ 1 (หาจุดสัมผัส):</b> แทน {m('x = 2')} ในสมการเส้นโค้งได้ {m('y = 2³ − 4(2²) + 6(2) − 1 = 8 − 16 + 12 − 1 = 3')} ⇒ จุดสัมผัสคือ {m('(2, 3)')}</p>"
            f"<p><b>ขั้นที่ 2 (หาความชันเส้นสัมผัส):</b> {m('y′ = 3x² − 8x + 6')} ⇒ แทน {m('x = 2')} ได้ {m('m = 3(4) − 8(2) + 6 = 12 − 16 + 6 = 2')}</p>"
            f"<p><b>ขั้นที่ 3 (สร้างสมการเส้นตรง):</b> {m('y − 3 = 2(x − 2) ⇒ y = 2x − 4 + 3 ⇒ y = 2x − 1')}</p>"
        ),
    },
    {
        "num": 8,
        "tag": "นิยามอนุพันธ์ · แนว A-Level",
        "body": (
            f"กำหนดให้ {m('f')} เป็นฟังก์ชันที่หาอนุพันธ์ได้ที่ {m('x = 2')} โดยมี {m('f(2) = 5')} และ {m('f′(2) = 3')} "
            f"จงหาค่าของ {m(lim('h → 0') + ' ' + frac('f(2 + 4h) − f(2 − 2h)', '3h'))}"
        ),
        "short_ans": "6",
        "sol_html": (
            f"<p>เติมและลบ {m('f(2)')} ที่ตัวเศษเพื่อจัดให้อยู่ในรูปนิยามอนุพันธ์ {m('f′(2) = ' + lim('k → 0') + ' ' + frac('f(2 + k) − f(2)', 'k'))}:</p>"
            f"<p>{m(lim('h → 0') + ' ' + frac('[f(2 + 4h) − f(2)] − [f(2 − 2h) − f(2)]', '3h'))}</p>"
            f"<p>แยกเป็น 2 ก้อนแล้วปรับตัวส่วนให้ตรงกับหน้า {m('h')} ข้างใน:<br>"
            f"{m('= ' + frac('4', '3') + ' · ' + lim('h → 0') + ' ' + frac('f(2 + 4h) − f(2)', '4h') + ' + ' + frac('2', '3') + ' · ' + lim('h → 0') + ' ' + frac('f(2 − 2h) − f(2)', '−2h'))}</p>"
            f"<p>{m('= ' + frac('4', '3') + ' f′(2) + ' + frac('2', '3') + ' f′(2) = 2f′(2) = 2(3) = 6')}</p>"
        ),
    },
    {
        "num": 9,
        "tag": "ค่าสูงสุด–ต่ำสุดสัมพัทธ์",
        "body": f"กำหนดให้ {m('f(x) = 2x³ − 9x² + 12x + 4')} จงหาผลบวกของค่าสูงสุดสัมพัทธ์และค่าต่ำสุดสัมพัทธ์ของฟังก์ชัน {m('f')}",
        "short_ans": "17",
        "sol_html": (
            f"<p><b>ขั้นที่ 1:</b> หาค่าวิกฤตจาก {m('f′(x) = 0')}:<br>"
            f"{m('f′(x) = 6x² − 18x + 12 = 6(x² − 3x + 2) = 6(x − 1)(x − 2) = 0 ⇒ x = 1, 2')}</p>"
            f"<p><b>ขั้นที่ 2:</b> ทดสอบด้วย {m('f″(x) = 12x − 18')}:<br>"
            f"• ที่ {m('x = 1')}: {m('f″(1) = −6 < 0')} ⇒ สูงสุดสัมพัทธ์ที่ {m('x = 1')}, ค่าคือ {m('f(1) = 2 − 9 + 12 + 4 = 9')}<br>"
            f"• ที่ {m('x = 2')}: {m('f″(2) = 6 > 0')} ⇒ ต่ำสุดสัมพัทธ์ที่ {m('x = 2')}, ค่าคือ {m('f(2) = 16 − 36 + 24 + 4 = 8')}</p>"
            f"<p><b>ขั้นที่ 3:</b> ผลบวกของค่าสูงสุดสัมพัทธ์และค่าต่ำสุดสัมพัทธ์คือ {m('9 + 8 = 17')}</p>"
        ),
    },
    {
        "num": 10,
        "tag": "โจทย์ปัญหาค่าสูงสุด (Optimization)",
        "body": (
            f"ร้านเบเกอรี่ต้องการทำกล่องขนมทรงสี่เหลี่ยมมุมฉาก <b>เปิดฝาด้านบน</b> ที่มีฐานเป็นรูปสี่เหลี่ยมจัตุรัสยาวด้านละ {m('x')} ซม. "
            f"และสูง {m('h')} ซม. โดยใช้กระดาษทำกล่อง (พื้นที่ผิวรวม 5 ด้าน) ทั้งหมด {m('192')} ตารางเซนติเมตรพอดี "
            f"จงหาว่ากล่องใบนี้จะมี <b>ปริมาตรมากที่สุด</b> กี่ลูกบาศก์เซนติเมตร"
        ),
        "short_ans": "256 ลบ.ซม.",
        "sol_html": (
            f"<p><b>ขั้นที่ 1 (สร้างสมการเงื่อนไข):</b> พื้นที่ผิว 5 ด้าน (ฐาน 1 + ข้าง 4) คือ {m('x² + 4xh = 192 ⇒ h = ' + frac('192 − x²', '4x'))}</p>"
            f"<p><b>ขั้นที่ 2 (เขียนปริมาตรในตัวแปรเดียว):</b> {m('V(x) = x²h = x²(' + frac('192 − x²', '4x') + ') = 48x − ' + frac('x³', '4'))}</p>"
            f"<p><b>ขั้นที่ 3 (ดิฟจับเท่ากับ 0):</b> {m('V′(x) = 48 − ' + frac('3', '4') + 'x² = 0 ⇒ x² = 64 ⇒ x = 8')} ซม. (เพราะ {m('x > 0')})<br>"
            f"ตรวจซ้ำ: {m('V″(8) = −' + frac('3', '2') + '(8) = −12 < 0')} ⇒ ได้ปริมาตรสูงสุดจริง</p>"
            f"<p>ได้ความสูง {m('h = ' + frac('192 − 64', '32') + ' = 4')} ซม. ⇒ ปริมาตรมากที่สุดคือ {m('V(8) = 8² × 4 = 256')} ลูกบาศก์เซนติเมตร</p>"
        ),
    },
]


# ==============================================================================
# 5. PART 2 EXERCISES (10 ORIGINAL, VERIFIED PROBLEMS)
# ==============================================================================
P2_QUESTIONS = [
    {
        "num": 1,
        "tag": "ปริพันธ์ไม่จำกัดเขตพื้นฐาน",
        "body": f"จงหา {m(int_op() + ' (6x² − 4x + ' + frac('3', sqrt('x')) + ') dx')} เมื่อ {m('x > 0')}",
        "short_ans": m("2x³ − 2x² + 6" + sqrt("x") + " + C"),
        "sol_html": (
            f"<p>แปลงพจน์ติดรูทให้อยู่ในรูปเลขชี้กำลังก่อน: {m(frac('3', sqrt('x')) + ' = 3x⁻¹/²')}</p>"
            f"<p>อินทิเกรตทีละพจน์ (เพิ่มกำลัง 1 แล้วหารด้วยกำลังใหม่):<br>"
            f"{m(int_op() + ' (6x² − 4x + 3x⁻¹/²) dx = 6(' + frac('x³', '3') + ') − 4(' + frac('x²', '2') + ') + 3(' + frac('x¹/²', '1/2') + ') + C')}</p>"
            f"<p>จัดรูปสวยๆ ได้ {m('2x³ − 2x² + 6' + sqrt('x') + ' + C')} (อย่าลืม {m('+ C')} เด็ดขาด)</p>"
        ),
    },
    {
        "num": 2,
        "tag": "การอินทิเกรตโดยแทนตัวแปร",
        "body": f"จงหา {m(int_op() + ' 6x(x² + 3)² dx')}",
        "short_ans": m("(x² + 3)³ + C"),
        "sol_html": (
            f"<p>สังเกตว่าดิฟของก้อนในวงเล็บ {m('x² + 3')} คือ {m('2x')} ซึ่งหน้าตาคล้าย {m('6x')} ข้างนอกพอดี จึงใช้การแทนตัวแปร:</p>"
            f"<p>ให้ {m('u = x² + 3 ⇒ du = 2x dx ⇒ 6x dx = 3 du')}</p>"
            f"<p>แทนลงในอินทิกรัล: {m(int_op() + ' 3u² du = 3(' + frac('u³', '3') + ') + C = u³ + C = (x² + 3)³ + C')}</p>"
        ),
    },
    {
        "num": 3,
        "tag": "หาฟังก์ชันจากความชันและจุดผ่าน",
        "body": (
            f"กำหนดให้เส้นโค้ง {m('y = f(x)')} มีความชันเส้นสัมผัสที่จุด {m('(x, y)')} ใดๆ เท่ากับ {m('3x² − 6x + 2')} "
            f"และเส้นโค้งนี้ผ่านจุด {m('(2, 7)')} จงหาค่าของ {m('f(−1)')}"
        ),
        "short_ans": "1",
        "sol_html": (
            f"<p><b>ขั้นที่ 1:</b> จาก {m('f′(x) = 3x² − 6x + 2')} อินทิเกรตกลับได้:<br>"
            f"{m('f(x) = ' + int_op() + ' (3x² − 6x + 2) dx = x³ − 3x² + 2x + C')}</p>"
            f"<p><b>ขั้นที่ 2:</b> เส้นโค้งผ่านจุด {m('(2, 7)')} ⇒ {m('f(2) = 2³ − 3(2²) + 2(2) + C = 7 ⇒ 8 − 12 + 4 + C = 7 ⇒ C = 7')}</p>"
            f"<p><b>ขั้นที่ 3:</b> ได้ {m('f(x) = x³ − 3x² + 2x + 7')} ⇒ แทน {m('x = −1')}: {m('f(−1) = (−1)³ − 3(1) + 2(−1) + 7 = −1 − 3 − 2 + 7 = 1')}</p>"
        ),
    },
    {
        "num": 4,
        "tag": "อินทิเกรต 2 ชั้นจาก f″(x)",
        "body": (
            f"กำหนดให้ฟังก์ชัน {m('f')} มี {m('f″(x) = 12x − 6')} และมี <b>จุดต่ำสุดสัมพัทธ์</b> อยู่ที่จุด {m('(1, 2)')} "
            f"จงหาค่าของ {m('f(3)')}"
        ),
        "short_ans": "30",
        "sol_html": (
            f"<p><b>ตีความโจทย์:</b> จุดต่ำสุดสัมพัทธ์ที่ {m('(1, 2)')} บอกเงื่อนไข 2 ข้อพร้อมกันคือ <b>{m('f′(1) = 0')}</b> และ <b>{m('f(1) = 2')}</b></p>"
            f"<p><b>ขั้นที่ 1 (อินทิเกรตรอบแรก):</b> {m('f′(x) = ' + int_op() + ' (12x − 6) dx = 6x² − 6x + C₁')}<br>"
            f"แทน {m('f′(1) = 0')}: {m('6(1) − 6(1) + C₁ = 0 ⇒ C₁ = 0')} ⇒ {m('f′(x) = 6x² − 6x')}</p>"
            f"<p><b>ขั้นที่ 2 (อินทิเกรตรอบสอง):</b> {m('f(x) = ' + int_op() + ' (6x² − 6x) dx = 2x³ − 3x² + C₂')}<br>"
            f"แทน {m('f(1) = 2')}: {m('2(1) − 3(1) + C₂ = 2 ⇒ C₂ = 3')} ⇒ {m('f(x) = 2x³ − 3x² + 3')}</p>"
            f"<p>ดังนั้น {m('f(3) = 2(27) − 3(9) + 3 = 54 − 27 + 3 = 30')}</p>"
        ),
    },
    {
        "num": 5,
        "tag": "ปริพันธ์จำกัดเขต (FTC)",
        "body": f"จงหาค่าของ {m(int_op('1', '3') + ' (3x² − 2x + 4) dx')}",
        "short_ans": "26",
        "sol_html": (
            f"<p>หาปฏิยานุพันธ์ก่อน: {m('F(x) = x³ − x² + 4x')}</p>"
            f"<p>ใช้ทฤษฎีบทหลักมูลแคลคูลัส แทนขอบบนลบขอบล่าง:<br>"
            f"{m('[x³ − x² + 4x]' + eval_bar('1', '3') + ' = (3³ − 3² + 4·3) − (1³ − 1² + 4·1)')}</p>"
            f"<p>{m('= (27 − 9 + 12) − (1 − 1 + 4) = 30 − 4 = 26')}</p>"
        ),
    },
    {
        "num": 6,
        "tag": "จำกัดเขตแบบแทนตัวแปร",
        "body": f"จงหาค่าของ {m(int_op('0', '2') + ' ' + frac('3x²', sqrt('x³ + 1')) + ' dx')}",
        "short_ans": "4",
        "sol_html": (
            f"<p>ตั้ง {m('u = x³ + 1 ⇒ du = 3x² dx')} และ <b>เปลี่ยนขอบเขตตาม u</b> (ไวกว่าและไม่หลง):</p>"
            f"<p>• เมื่อ {m('x = 0')} ได้ {m('u = 0³ + 1 = 1')} &nbsp;|&nbsp; • เมื่อ {m('x = 2')} ได้ {m('u = 2³ + 1 = 9')}</p>"
            f"<p>อินทิกรัลเปลี่ยนเป็น: {m(int_op('1', '9') + ' u⁻¹/² du = [2' + sqrt('u') + ']' + eval_bar('1', '9') + ' = 2' + sqrt('9') + ' − 2' + sqrt('1') + ' = 6 − 2 = 4')}</p>"
        ),
    },
    {
        "num": 7,
        "tag": "อินทิกรัลค่าสัมบูรณ์",
        "body": f"จงหาค่าของ {m(int_op('−1', '4') + ' |x − 2| dx')}",
        "short_ans": m(frac("13", "2")),
        "sol_html": (
            f"<p>จุดเปลี่ยนเครื่องหมายของ {m('|x − 2|')} คือ {m('x = 2')} จึงแบ่งช่วงอินทิเกรตออกเป็น {m('[−1, 2]')} และ {m('[2, 4]')}:</p>"
            f"<p>• บน {m('[−1, 2]')}: {m('|x − 2| = 2 − x')} ⇒ {m(int_op('−1', '2') + '(2 − x)dx = [2x − ' + frac('x²', '2') + ']' + eval_bar('−1', '2') + ' = (4 − 2) − (−2 − ' + frac('1', '2') + ') = ' + frac('9', '2'))}<br>"
            f"• บน {m('[2, 4]')}: {m('|x − 2| = x − 2')} ⇒ {m(int_op('2', '4') + '(x − 2)dx = [' + frac('x²', '2') + ' − 2x]' + eval_bar('2', '4') + ' = (8 − 8) − (2 − 4) = 2')}</p>"
            f"<p>รวมทั้งสองช่วง: {m(frac('9', '2') + ' + 2 = ' + frac('13', '2'))} (เช็กไวด้วยพื้นที่สามเหลี่ยม 2 รูป: {m(frac('1', '2') + '(3)(3) + ' + frac('1', '2') + '(2)(2) = ' + frac('13', '2'))} !)</p>"
        ),
    },
    {
        "num": 8,
        "tag": "พื้นที่เหนือแกน & ใต้แกน x",
        "body": f"จงหาพื้นที่ปิดล้อมด้วยเส้นโค้ง {m('y = x² − 2x − 3')}, แกน {m('x')}, เส้นตรง {m('x = 0')} และเส้นตรง {m('x = 4')}",
        "short_ans": m(frac("34", "3")) + " ตร.หน่วย",
        "sol_html": (
            f"<p><b>ขั้นที่ 1 (หาจุดตัดแกน x):</b> {m('x² − 2x − 3 = (x − 3)(x + 1) = 0 ⇒ x = −1, 3')} → ในช่วง {m('[0, 4]')} มีจุดตัดที่ <b>{m('x = 3')}</b></p>"
            f"<p><b>ขั้นที่ 2 (แยกช่วง):</b> ช่วง {m('[0, 3]')} กราฟอยู่ <b>ใต้แกน x</b> ({m('y ≤ 0')}) และช่วง {m('[3, 4]')} กราฟอยู่ <b>เหนือแกน x</b> ({m('y ≥ 0')})</p>"
            f"<p>ให้ {m('F(x) = ' + frac('x³', '3') + ' − x² − 3x')} จะได้ {m('F(0) = 0')}, {m('F(3) = 9 − 9 − 9 = −9')}, {m('F(4) = ' + frac('64', '3') + ' − 16 − 12 = −' + frac('20', '3'))}:<br>"
            f"• {m('A₁ = −[F(3) − F(0)] = −(−9 − 0) = 9')} &nbsp;|&nbsp; • {m('A₂ = F(4) − F(3) = −' + frac('20', '3') + ' − (−9) = ' + frac('7', '3'))}</p>"
            f"<p>พื้นที่รวม {m('= 9 + ' + frac('7', '3') + ' = ' + frac('34', '3'))} ตารางหน่วย</p>"
        ),
    },
    {
        "num": 9,
        "tag": "พื้นที่ระหว่างเส้นโค้งกับเส้นตรง",
        "body": f"จงหาพื้นที่ปิดล้อมระหว่างพาราโบลา {m('y = 6 − x²')} และเส้นตรง {m('y = x')}",
        "short_ans": m(frac("125", "6")) + " ตร.หน่วย",
        "sol_html": (
            f"<p><b>ขั้นที่ 1 (หาจุดตัด):</b> จับ {m('6 − x² = x ⇒ x² + x − 6 = 0 ⇒ (x + 3)(x − 2) = 0 ⇒ x = −3, 2')}</p>"
            f"<p><b>ขั้นที่ 2 (เช็กเส้นบน–เส้นล่าง):</b> ลองแทน {m('x = 0')} ใน {m('[−3, 2]')}: พาราโบลาได้ {m('6')} &gt; เส้นตรงได้ {m('0')} ⇒ พาราโบลาอยู่บน</p>"
            f"<p><b>ขั้นที่ 3 (อินทิเกรต เส้นบน − เส้นล่าง):</b><br>"
            f"{m('A = ' + int_op('−3', '2') + ' [(6 − x²) − x] dx = [6x − ' + frac('x³', '3') + ' − ' + frac('x²', '2') + ']' + eval_bar('−3', '2'))}</p>"
            f"<p>{m('= (12 − ' + frac('8', '3') + ' − 2) − (−18 + 9 − ' + frac('9', '2') + ') = ' + frac('22', '3') + ' − (−' + frac('27', '2') + ') = ' + frac('44 + 81', '6') + ' = ' + frac('125', '6'))} ตารางหน่วย</p>"
        ),
    },
    {
        "num": 10,
        "tag": "ประยุกต์รวมมิตร · แนว A-Level",
        "body": (
            f"กำหนดให้ {m('f')} เป็นฟังก์ชันต่อเนื่องบน {m('ℝ')} โดยที่ {m(int_op('1', '5') + ' f(x) dx = 14')} และ {m(int_op('3', '5') + ' f(x) dx = 6')} "
            f"และให้ {m('A')} แทนพื้นที่ปิดล้อมระหว่างพาราโบลา {m('y = 2x − x²')} กับ {m('y = x² − 2x')} "
            f"จงหาค่าของ {m(int_op('1', '3') + ' (2f(x) + 3) dx + 3A')}"
        ),
        "short_ans": "30",
        "sol_html": (
            f"<p><b>ส่วนแรก (ใช้สมบัติแบ่งช่วง):</b> จาก {m(int_op('1', '5') + ' f = ' + int_op('1', '3') + ' f + ' + int_op('3', '5') + ' f')} ได้ {m(int_op('1', '3') + ' f(x) dx = 14 − 6 = 8')}<br>"
            f"ดังนั้น {m(int_op('1', '3') + ' (2f(x) + 3) dx = 2(8) + [3x]' + eval_bar('1', '3') + ' = 16 + 3(3 − 1) = 22')}</p>"
            f"<p><b>ส่วนที่สอง (หาพื้นที่ A ระหว่าง 2 พาราโบลา):</b> หาจุดตัด {m('2x − x² = x² − 2x ⇒ 2x² − 4x = 0 ⇒ x = 0, 2')}<br>"
            f"บนช่วง {m('[0, 2]')} เส้น {m('2x − x²')} อยู่เหนือ {m('x² − 2x')} จึงได้:<br>"
            f"{m('A = ' + int_op('0', '2') + ' [(2x − x²) − (x² − 2x)] dx = ' + int_op('0', '2') + ' (4x − 2x²) dx = [2x² − ' + frac('2x³', '3') + ']' + eval_bar('0', '2') + ' = 8 − ' + frac('16', '3') + ' = ' + frac('8', '3'))}</p>"
            f"<p><b>รวมคำตอบ:</b> {m('22 + 3(' + frac('8', '3') + ') = 22 + 8 = 30')}</p>"
        ),
    },
]


# ==============================================================================
# 6. SPEC ASSEMBLY, FORBIDDEN-WORD CHECK & PDF BUILD
# ==============================================================================
SPEC = {
    "chapter_no": "13",
    "kicker": "คณิตศาสตร์ ม.ปลาย · บทที่ 13",
    "title_main": "แคลคูลัสเบื้องต้น",
    "title_accent": "(Calculus)",
    "subtitle": (
        "ปูพื้นฐานลิมิต ความต่อเนื่อง การดิฟและประยุกต์ความชัน–ค่าสูงสุดต่ำสุด "
        "ต่อยอดสู่การอินทิเกรตและพื้นที่ใต้เส้นโค้งแบบเข้าใจแก่น พร้อมโจทย์ฝึก 20 ข้อและเฉลยละเอียดทุกขั้น"
    ),
    "parts": [
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "ลิมิต ความต่อเนื่อง และอนุพันธ์ของฟังก์ชัน",
            "toc_desc": "ลิมิต 0/0, ความต่อเนื่อง, สูตรดิฟ 5 กฎ, เส้นสัมผัส และค่าสูงสุด–ต่ำสุดสัมพัทธ์",
            "theory_pages": [
                {
                    "title": "ลิมิตและความต่อเนื่องของฟังก์ชัน",
                    "toc_title": "1.1 ลิมิตและความต่อเนื่องของฟังก์ชัน",
                    "toc_desc": "วิธีแก้ลิมิต 0/0 (แยกตัวประกอบ–คอนจูเกต) และเงื่อนไขความต่อเนื่อง 3 ข้อ",
                    "html": P1_THEORY_1,
                },
                {
                    "title": "อนุพันธ์ของฟังก์ชัน เส้นสัมผัส และค่าสูงสุด–ต่ำสุด",
                    "toc_title": "1.2 อนุพันธ์ (การดิฟ) · เส้นสัมผัส และค่าสูงสุด–ต่ำสุดสัมพัทธ์",
                    "toc_desc": "สูตรดิฟผลบวก/ผลคูณ/ผลหาร/กฎลูกโซ่ พร้อมกราฟ f′(x) = 0",
                    "html": P1_THEORY_2,
                },
            ],
            "questions": P1_QUESTIONS,
            "ex_per_page": 3,
        },
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "ปริพันธ์ และพื้นที่ปิดล้อมด้วยเส้นโค้ง",
            "toc_desc": "อินทิเกรตไม่จำกัดเขต/จำกัดเขต, ทฤษฎีบทหลักมูลแคลคูลัส และพื้นที่เหนือ–ใต้แกน x",
            "theory_pages": [
                {
                    "title": "ปริพันธ์ไม่จำกัดเขตและการแทนตัวแปร",
                    "toc_title": "2.1 ปริพันธ์ไม่จำกัดเขต · สูตรอินทิเกรต และหาฟังก์ชัน f(x)",
                    "toc_desc": "ย้อนรอยการดิฟ, เทคนิค u-sub และการหาค่าคงที่ C จากจุดผ่าน",
                    "html": P2_THEORY_1,
                },
                {
                    "title": "ปริพันธ์จำกัดเขตและพื้นที่ปิดล้อมด้วยเส้นโค้ง",
                    "toc_title": "2.2 ปริพันธ์จำกัดเขต · FTC และพื้นที่ปิดล้อมด้วยเส้นโค้ง",
                    "toc_desc": "ทฤษฎีบทหลักมูลแคลคูลัส พื้นที่เหนือแกน vs ใต้แกน x และระหว่าง 2 เส้นโค้ง",
                    "html": P2_THEORY_2,
                },
            ],
            "questions": P2_QUESTIONS,
            "ex_per_page": 3,
        },
    ],
}


def verify_no_forbidden_phrases(spec_dict):
    """Ensure forbidden meta-phrases never appear in visible PDF text."""
    forbidden = ["ฉบับปรับปรุงใหม่", "ภาษามนุษย์"]

    def _walk(obj):
        if isinstance(obj, str):
            for bad in forbidden:
                assert bad not in obj, f"Forbidden phrase '{bad}' found in spec!"
        elif isinstance(obj, dict):
            for v in obj.values():
                _walk(v)
        elif isinstance(obj, list):
            for item in obj:
                _walk(item)

    _walk(spec_dict)
    print("COPY CHECK PASSED: Zero forbidden phrases in handout spec!")


if __name__ == "__main__":
    verify_all_answers()
    verify_no_forbidden_phrases(SPEC)
    res = build_handout_pdf(SPEC, OUTPUT_PDF)

    # Also double-check the saved raw HTML for zero forbidden phrases
    raw_html_path = os.path.join(
        os.path.dirname(OUTPUT_PDF), "raw_html", "WannBreeze_บทที่13_แคลคูลัสเบื้องต้น.html"
    )
    with open(raw_html_path, "r", encoding="utf-8") as f:
        raw_html = f.read()
    for bad in ["ฉบับปรับปรุงใหม่", "ภาษามนุษย์"]:
        assert bad not in raw_html, f"Forbidden phrase '{bad}' found in rendered HTML!"
    print(f"HTML CHECK PASSED: {raw_html_path} clean | Result: {res}")
