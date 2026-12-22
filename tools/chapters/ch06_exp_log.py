#!/usr/bin/env python3
"""
WannBreeze Math Handout บทที่ 06 : ฟังก์ชันเอกซ์โพเนนเชียลและลอการิทึม
(Exponential & Logarithmic Functions)
-----------------------------------------------------------------------
- ส่วนที่ 1 : เลขยกกำลังและฟังก์ชันเอกซ์โพเนนเชียล (2 หน้าเนื้อหา + SVG + แบบฝึกหัด 10 ข้อ)
- ส่วนที่ 2 : ฟังก์ชันลอการิทึม สมบัติ log สมการและอสมการลอการิทึม (2 หน้าเนื้อหา + SVG + แบบฝึกหัด 10 ข้อ)
- ตรวจคำตอบครบทั้ง 20 ข้อด้วย Python assert (Fraction, math.log, exact checks) ก่อนสร้าง PDF
"""
import math
import sys
from fractions import Fraction

sys.path.insert(0, "/Users/pongsakron/Documents/WannBreeze/tools")
from wannbreeze_handout_engine import build_handout_pdf, frac, m, sqrt

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/WannBreeze_บทที่06_เอกซ์โพเนนเชียลและลอการิทึม.pdf"


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL 20 PROBLEMS)
# ==============================================================================
def verify_all_answers():
    # ------------------ PART 1: EXPONENTS & EXPONENTIAL FUNCTIONS (10 Qs) ------------------
    # Q1: (27^(2/3) * 16^(3/4)) / (81^(1/2) * 8^(1/3)) + 5^0 * 4^(-1/2) = 9/2
    q1_num = Fraction(3 ** 2 * 2 ** 3)
    q1_den = Fraction(9 * 2)
    q1_ans = q1_num / q1_den + Fraction(1, 1) * Fraction(1, 2)
    assert q1_ans == Fraction(9, 2)
    assert math.isclose(
        ((27 ** (2 / 3) * 16 ** (3 / 4)) / (81 ** 0.5 * 8 ** (1 / 3))) + (5 ** 0 * 4 ** (-0.5)),
        float(q1_ans),
        rel_tol=1e-12,
    )

    # Q2: (5^(n+2) - 3*5^(n+1) + 2*5^n) / (5^(n+1) + 5^n) = 2 for all n
    for n in (-2, 0, 1, 3, 7):
        val = (Fraction(5) ** (n + 2) - 3 * Fraction(5) ** (n + 1) + 2 * Fraction(5) ** n) / (
            Fraction(5) ** (n + 1) + Fraction(5) ** n
        )
        assert val == 2

    # Q3: sqrt(14 + 6*sqrt(5)) - sqrt(9 - 4*sqrt(5)) = (3 + sqrt(5)) - (sqrt(5) - 2) = 5
    q3_val = math.sqrt(14 + 6 * math.sqrt(5)) - math.sqrt(9 - 4 * math.sqrt(5))
    assert math.isclose(q3_val, 5.0, rel_tol=1e-12)
    assert math.sqrt(5) > 2  # verify sign inside |2 - sqrt(5)|

    # Q4: 4^(2x-1) * (1/8)^(x+1) = 32^(x-3)  =>  x = 5/2
    x4 = Fraction(5, 2)
    assert (4 * x4 - 2) + (-3 * x4 - 3) == 5 * x4 - 15
    assert math.isclose(
        (4 ** (2 * float(x4) - 1)) * ((1 / 8) ** (float(x4) + 1)),
        32 ** (float(x4) - 3),
        rel_tol=1e-12,
    )

    # Q5: f(x) = 4 * (1/2)^(x-1) + 3 on [-1, 3]; decreasing => max at -1 (=19), min at 3 (=4), sum = 23
    def f5(x):
        return 4 * (Fraction(1, 2) ** (x - 1)) + 3

    assert f5(-1) == 19 and f5(3) == 4
    assert f5(-1) > f5(0) > f5(1) > f5(2) > f5(3)
    assert f5(-1) + f5(3) == 23

    # Q6: 2^(2x+1) - 7 * 2^x - 4 = 0 => (2u+1)(u-4)=0 => u=4 (reject -1/2) => x = 2
    x6 = 2
    assert 2 ** (2 * x6 + 1) - 7 * (2 ** x6) - 4 == 0
    # Verify uniqueness among real x via quadratic roots u = 2^x > 0
    disc6 = (-7) ** 2 - 4 * 2 * (-4)
    assert disc6 == 81
    u6_pos = Fraction(7 + 9, 4)
    u6_neg = Fraction(7 - 9, 4)
    assert u6_pos == 4 and u6_neg == Fraction(-1, 2) < 0

    # Q7: 2^(x^2 - 3x) <= 16  =>  x^2 - 3x - 4 <= 0  =>  x in [-1, 4]
    for x in (-2, -1, 0, 1, 2, 3, 4, 5):
        lhs = 2 ** (x ** 2 - 3 * x)
        expected = -1 <= x <= 4
        assert (lhs <= 16) == expected

    # Q8: (1/3)^(x^2 - 4x + 3) > (1/9)^(x - 1) => x^2 - 6x + 5 < 0 => 1 < x < 5 => integers {2,3,4}, sum = 9
    int_sols8 = [
        x for x in range(-10, 15)
        if Fraction(1, 3) ** (x ** 2 - 4 * x + 3) > Fraction(1, 9) ** (x - 1)
    ]
    assert int_sols8 == [2, 3, 4] and sum(int_sols8) == 9

    # Q9: 6 * 4^x - 13 * 6^x + 6 * 9^x = 0 => x in {-1, 1}
    for x9 in (-1, 1):
        val9 = 6 * (Fraction(4) ** x9) - 13 * (Fraction(6) ** x9) + 6 * (Fraction(9) ** x9)
        assert val9 == 0
    # Quadratic 6u^2 - 13u + 6 = 0 => u = 2/3 or 3/2
    assert 6 * Fraction(2, 3) ** 2 - 13 * Fraction(2, 3) + 6 == 0
    assert 6 * Fraction(3, 2) ** 2 - 13 * Fraction(3, 2) + 6 == 0

    # Q10: N(t) = 500 * 2^(t/3) = 32000 => 2^(t/3) = 64 = 2^6 => t = 18
    t10 = 18
    assert 500 * (2 ** (t10 // 3)) == 32000 and Fraction(32000, 500) == 64

    # ------------------ PART 2: LOGARITHMS, EQUATIONS & INEQUALITIES (10 Qs) ------------------
    # Q1: log2(32) + log3(1/27) - log5(1) + 4^(log2(3)) = 5 - 3 - 0 + 9 = 11
    q2_1 = math.log(32, 2) + math.log(1 / 27, 3) - math.log(1, 5) + (4 ** math.log(3, 2))
    assert math.isclose(q2_1, 11.0, rel_tol=1e-12)

    # Q2: 2*log6(3) + log6(4) + log6(12) - log6(2) = log6(9*4*12/2) = log6(216) = 3
    assert Fraction(9 * 4 * 12, 2) == 216 == 6 ** 3
    q2_2 = 2 * math.log(3, 6) + math.log(4, 6) + math.log(12, 6) - math.log(2, 6)
    assert math.isclose(q2_2, 3.0, rel_tol=1e-12)

    # Q3: log2(9) * log3(5) * log25(16) = 4
    q2_3 = math.log(9, 2) * math.log(5, 3) * math.log(16, 25)
    assert math.isclose(q2_3, 4.0, rel_tol=1e-12)

    # Q4: log2(3) = a, log2(5) = b => log6(45) = (2a + b) / (1 + a)
    a4, b4 = math.log(3, 2), math.log(5, 2)
    assert math.isclose(math.log(45, 6), (2 * a4 + b4) / (1 + a4), rel_tol=1e-12)

    # Q5: Number of digits of 6^20 given log 2 ≈ 0.3010, log 3 ≈ 0.4771 => 16 digits
    log_approx = 20 * (0.3010 + 0.4771)
    assert math.isclose(log_approx, 15.562, rel_tol=1e-12)
    assert math.floor(log_approx) + 1 == 16
    assert len(str(6 ** 20)) == 16

    # Q6: log2(x - 2) + log2(x - 5) = 2 => x = 6 (x = 1 rejected since x > 5)
    assert math.isclose(math.log(6 - 2, 2) + math.log(6 - 5, 2), 2.0, rel_tol=1e-12)
    assert (1 - 2) < 0 and (1 - 5) < 0  # confirm x = 1 fails domain

    # Q7: log3(x) + 2*log_x(3) = 3 => u = 1, 2 => x = 3, 9 => product = 27
    for x7 in (3, 9):
        assert math.isclose(math.log(x7, 3) + 2 * math.log(3, x7), 3.0, rel_tol=1e-12)
    assert 3 * 9 == 27

    # Q8: log_{1/2}(2x - 3) >= -2 => x > 3/2 and 2x - 3 <= 4 => x in (3/2, 7/2]
    for x8 in (1.51, 2.0, 3.0, 3.5):
        assert 2 * x8 - 3 > 0 and math.log(2 * x8 - 3, 0.5) >= -2 - 1e-12
    for x8_bad in (3.51, 4.0, 10.0):
        assert math.log(2 * x8_bad - 3, 0.5) < -2
    assert 2 * 1.5 - 3 == 0  # boundary excluded

    # Q9: x^(log2(x)) = 8 * x^2 => u = 3, -1 => x = 8, 1/2 => sum = 17/2
    for x9 in (Fraction(1, 2), Fraction(8, 1)):
        xf = float(x9)
        assert math.isclose(xf ** math.log(xf, 2), 8 * (xf ** 2), rel_tol=1e-12)
    assert Fraction(1, 2) + Fraction(8, 1) == Fraction(17, 2)

    # Q10: log_{1/3}(x - 1) + log_{1/3}(x - 3) >= -1 => x in (3, 4]
    for x10 in (3.01, 3.25, 3.5, 4.0):
        val10 = math.log(x10 - 1, 1 / 3) + math.log(x10 - 3, 1 / 3)
        assert val10 >= -1.0 - 1e-12
    for x10_bad in (4.01, 5.0, 7.0):
        val10 = math.log(x10_bad - 1, 1 / 3) + math.log(x10_bad - 3, 1 / 3)
        assert val10 < -1.0

    print("ALL 20 MATH ASSERTIONS PASSED 100%!")


# ==============================================================================
# 2. CRISP INLINE SVG DIAGRAMS (PASTEL PINK & PASTEL SKY-BLUE, EXACT CURVES)
# ==============================================================================
def _build_exp_svg():
    # Left panel: y = 2^x  | origin (158, 152), sx=38, sy=24
    ox1, oy1, sx1, sy1 = 158.0, 152.0, 38.0, 24.0
    pts_inc = []
    for i in range(45):
        xv = -2.8 + i * (4.95 / 44)  # -2.8 .. 2.15
        yv = 2.0 ** xv
        pts_inc.append(f"{ox1 + xv * sx1:.1f},{oy1 - yv * sy1:.1f}")
    path_inc = " ".join(pts_inc)

    # Right panel: y = (1/2)^x | origin (482, 152), sx=38, sy=24
    ox2, oy2, sx2, sy2 = 482.0, 152.0, 38.0, 24.0
    pts_dec = []
    for i in range(45):
        xv = -2.15 + i * (4.95 / 44)  # -2.15 .. 2.8
        yv = 0.5 ** xv
        pts_dec.append(f"{ox2 + xv * sx2:.1f},{oy2 - yv * sy2:.1f}")
    path_dec = " ".join(pts_dec)

    return f"""
<svg viewBox="0 0 640 202" width="100%" height="192" xmlns="http://www.w3.org/2000/svg"
     style="display:block; margin: 2px auto 6px auto;">
  <defs>
    <marker id="arrExp" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#94A3B8"/>
    </marker>
  </defs>

  <!-- ============ LEFT PANEL: a > 1 (INCREASING) ============ -->
  <rect x="4" y="4" width="308" height="194" rx="11" fill="#FAFBFD" stroke="#D9E8F7" stroke-width="1.3"/>
  <rect x="38" y="10" width="240" height="21" rx="10" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="158" y="24" text-anchor="middle" font-size="11" font-weight="700" fill="#256BA8">กรณี a &gt; 1 : ฟังก์ชันเพิ่ม (เช่น y = 2ˣ)</text>

  <!-- Axes -->
  <line x1="26" y1="152" x2="294" y2="152" stroke="#CBD5E1" stroke-width="1.3" marker-end="url(#arrExp)"/>
  <line x1="158" y1="172" x2="158" y2="38" stroke="#CBD5E1" stroke-width="1.3" marker-end="url(#arrExp)"/>
  <text x="297" y="156" font-size="10.5" fill="#64748B" font-style="italic">x</text>
  <text x="163" y="43" font-size="10.5" fill="#64748B" font-style="italic">y</text>

  <!-- Horizontal Asymptote y = 0 -->
  <line x1="30" y1="152" x2="146" y2="152" stroke="#F472B6" stroke-width="1.4" stroke-dasharray="4 3"/>

  <!-- Curve y = 2^x -->
  <polyline points="{path_inc}" fill="none" stroke="#3B9EE3" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round"/>

  <!-- Guide lines for (1, 2) -->
  <line x1="196" y1="152" x2="196" y2="104" stroke="#94A3B8" stroke-width="1" stroke-dasharray="3 2"/>
  <line x1="158" y1="104" x2="196" y2="104" stroke="#94A3B8" stroke-width="1" stroke-dasharray="3 2"/>

  <!-- Key Points -->
  <circle cx="158" cy="128" r="4.2" fill="#E05A9A" stroke="#FFFFFF" stroke-width="1.4"/>
  <circle cx="196" cy="104" r="3.8" fill="#3B9EE3" stroke="#FFFFFF" stroke-width="1.4"/>

  <!-- Labels (Zero overlap) -->
  <text x="148" y="123" text-anchor="end" font-size="10.5" font-weight="700" fill="#BE3B78">(0, 1)</text>
  <text x="204" y="106" font-size="10.5" font-weight="700" fill="#256BA8">(1, a)</text>
  <text x="243" y="54" font-size="11" font-weight="700" fill="#256BA8">y = aˣ</text>
  <text x="32" y="168" font-size="9.5" fill="#C94584">เส้นกำกับ y = 0 (ไม่แตะแกน X)</text>
  <text x="158" y="188" text-anchor="middle" font-size="10" font-weight="600" fill="#254B73">x เพิ่ม ⇒ y เพิ่ม  |  ปลดฐานอสมการ: เครื่องหมายเดิม</text>

  <!-- ============ RIGHT PANEL: 0 < a < 1 (DECREASING) ============ -->
  <rect x="328" y="4" width="308" height="194" rx="11" fill="#FFF9FC" stroke="#F6D2E4" stroke-width="1.3"/>
  <rect x="352" y="10" width="260" height="21" rx="10" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="482" y="24" text-anchor="middle" font-size="11" font-weight="700" fill="#BE3B78">กรณี 0 &lt; a &lt; 1 : ฟังก์ชันลด (เช่น y = (½)ˣ)</text>

  <!-- Axes -->
  <line x1="350" y1="152" x2="618" y2="152" stroke="#CBD5E1" stroke-width="1.3" marker-end="url(#arrExp)"/>
  <line x1="482" y1="172" x2="482" y2="38" stroke="#CBD5E1" stroke-width="1.3" marker-end="url(#arrExp)"/>
  <text x="621" y="156" font-size="10.5" fill="#64748B" font-style="italic">x</text>
  <text x="487" y="43" font-size="10.5" fill="#64748B" font-style="italic">y</text>

  <!-- Horizontal Asymptote y = 0 -->
  <line x1="494" y1="152" x2="606" y2="152" stroke="#38BDF8" stroke-width="1.4" stroke-dasharray="4 3"/>

  <!-- Curve y = (1/2)^x -->
  <polyline points="{path_dec}" fill="none" stroke="#E05A9A" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round"/>

  <!-- Guide lines for (-1, 2) -->
  <line x1="444" y1="152" x2="444" y2="104" stroke="#94A3B8" stroke-width="1" stroke-dasharray="3 2"/>
  <line x1="482" y1="104" x2="444" y2="104" stroke="#94A3B8" stroke-width="1" stroke-dasharray="3 2"/>

  <!-- Key Points -->
  <circle cx="482" cy="128" r="4.2" fill="#3B9EE3" stroke="#FFFFFF" stroke-width="1.4"/>
  <circle cx="444" cy="104" r="3.8" fill="#E05A9A" stroke="#FFFFFF" stroke-width="1.4"/>

  <!-- Labels (Zero overlap) -->
  <text x="492" y="124" font-size="10.5" font-weight="700" fill="#256BA8">(0, 1)</text>
  <text x="436" y="106" text-anchor="end" font-size="10.5" font-weight="700" fill="#BE3B78">(−1, 1/a)</text>
  <text x="352" y="54" font-size="11" font-weight="700" fill="#BE3B78">y = aˣ</text>
  <text x="492" y="168" font-size="9.5" fill="#256BA8">เส้นกำกับ y = 0 (y &gt; 0 เสมอ)</text>
  <text x="482" y="188" text-anchor="middle" font-size="10" font-weight="600" fill="#7D234D">x เพิ่ม ⇒ y ลด  |  ปลดฐานอสมการ: กลับเครื่องหมาย</text>
</svg>
"""


def _build_log_svg():
    # Left panel: Reflection y = 2^x (Blue) vs y = log_2(x) (Pink) across y = x (Lavender)
    # Square scale s = 21 px/unit, origin at (120, 134)
    ox, oy, s = 120.0, 134.0, 21.0
    exp_pts = []
    for i in range(40):
        xv = -2.8 + i * (4.9 / 39)  # -2.8 .. 2.1
        yv = 2.0 ** xv
        exp_pts.append(f"{ox + xv * s:.1f},{oy - yv * s:.1f}")

    log_pts = []
    for i in range(45):
        yv = -1.9 + i * (4.45 / 44)  # y from -1.9 to 2.55 => x from 0.27 to 5.86
        xv = 2.0 ** yv
        log_pts.append(f"{ox + xv * s:.1f},{oy - yv * s:.1f}")

    # Right panel: y = log_2(x) (Blue) vs y = log_{1/2}(x) (Pink)
    # origin at (390, 110), sx = 34, sy = 25
    rx, ry, sxr, syr = 390.0, 110.0, 34.0, 25.0
    log_inc_pts = []
    log_dec_pts = []
    for i in range(45):
        yv = -1.95 + i * (3.90 / 44)  # -1.95 .. 1.95 => x from 0.26 to 3.86 (px up to 521)
        xv = 2.0 ** yv
        px = rx + xv * sxr
        log_inc_pts.append(f"{px:.1f},{ry - yv * syr:.1f}")
        log_dec_pts.append(f"{px:.1f},{ry + yv * syr:.1f}")

    return f"""
<svg viewBox="0 0 640 198" width="100%" height="188" xmlns="http://www.w3.org/2000/svg"
     style="display:block; margin: 2px auto 6px auto;">
  <defs>
    <marker id="arrLog" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#94A3B8"/>
    </marker>
  </defs>

  <!-- ============ LEFT PANEL: REFLECTION ACROSS y = x ============ -->
  <rect x="4" y="4" width="308" height="190" rx="11" fill="#FAFBFD" stroke="#D9E8F7" stroke-width="1.3"/>
  <rect x="28" y="10" width="260" height="20" rx="10" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="158" y="23.5" text-anchor="middle" font-size="10.8" font-weight="700" fill="#256BA8">กราฟ log คือภาพสะท้อนของ Expo ข้ามเส้น y = x</text>

  <!-- Axes -->
  <line x1="46" y1="134" x2="294" y2="134" stroke="#CBD5E1" stroke-width="1.2" marker-end="url(#arrLog)"/>
  <line x1="120" y1="178" x2="120" y2="38" stroke="#CBD5E1" stroke-width="1.2" marker-end="url(#arrLog)"/>
  <text x="296" y="138" font-size="10.5" fill="#64748B" font-style="italic">x</text>
  <text x="125" y="43" font-size="10.5" fill="#64748B" font-style="italic">y</text>

  <!-- Mirror Line y = x (exact 45 deg: (-1.7,-1.7) to (4.2,4.2)) -->
  <line x1="{ox - 1.7*s:.1f}" y1="{oy + 1.7*s:.1f}" x2="{ox + 4.2*s:.1f}" y2="{oy - 4.2*s:.1f}"
        stroke="#A78BFA" stroke-width="1.6" stroke-dasharray="5 3"/>

  <!-- Reflection connector between (0,1) and (1,0) -->
  <line x1="120" y1="113" x2="141" y2="134" stroke="#C084FC" stroke-width="1.3" stroke-dasharray="2 2"/>

  <!-- Curves -->
  <polyline points="{' '.join(exp_pts)}" fill="none" stroke="#3B9EE3" stroke-width="2.5" stroke-linecap="round"/>
  <polyline points="{' '.join(log_pts)}" fill="none" stroke="#E05A9A" stroke-width="2.5" stroke-linecap="round"/>

  <!-- Key Points (0,1) & (1,0) -->
  <circle cx="120" cy="113" r="4" fill="#3B9EE3" stroke="#FFFFFF" stroke-width="1.3"/>
  <circle cx="141" cy="134" r="4" fill="#E05A9A" stroke="#FFFFFF" stroke-width="1.3"/>

  <!-- Labels (Zero overlap) -->
  <text x="112" y="110" text-anchor="end" font-size="10" font-weight="700" fill="#256BA8">(0, 1)</text>
  <text x="148" y="149" font-size="10" font-weight="700" fill="#BE3B78">(1, 0)</text>
  <text x="169" y="54" font-size="10.5" font-weight="700" fill="#256BA8">y = 2ˣ</text>
  <text x="214" y="50" font-size="10" font-weight="700" fill="#7E22CE">y = x</text>
  <text x="228" y="99" font-size="10.5" font-weight="700" fill="#BE3B78">y = log₂ x</text>
  <text x="158" y="187" text-anchor="middle" font-size="9.6" fill="#475569">สลับพิกัด (x, y) ↔ (y, x)  •  โดเมน log คือ x &gt; 0</text>

  <!-- ============ RIGHT PANEL: log a > 1 vs 0 < a < 1 ============ -->
  <rect x="328" y="4" width="308" height="190" rx="11" fill="#FFF9FC" stroke="#F6D2E4" stroke-width="1.3"/>
  <rect x="356" y="10" width="252" height="20" rx="10" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="482" y="23.5" text-anchor="middle" font-size="10.8" font-weight="700" fill="#BE3B78">เทียบกราฟ y = logₐ x : ฐาน &gt; 1 vs 0 &lt; ฐาน &lt; 1</text>

  <!-- Axes -->
  <line x1="364" y1="110" x2="616" y2="110" stroke="#CBD5E1" stroke-width="1.2" marker-end="url(#arrLog)"/>
  <line x1="390" y1="176" x2="390" y2="38" stroke="#CBD5E1" stroke-width="1.2" marker-end="url(#arrLog)"/>
  <text x="619" y="114" font-size="10.5" fill="#64748B" font-style="italic">x</text>
  <text x="395" y="43" font-size="10.5" fill="#64748B" font-style="italic">y</text>

  <!-- Vertical Asymptote x = 0 -->
  <line x1="390" y1="48" x2="390" y2="172" stroke="#A78BFA" stroke-width="1.6" stroke-dasharray="4 3"/>

  <!-- Curves -->
  <polyline points="{' '.join(log_inc_pts)}" fill="none" stroke="#3B9EE3" stroke-width="2.5" stroke-linecap="round"/>
  <polyline points="{' '.join(log_dec_pts)}" fill="none" stroke="#E05A9A" stroke-width="2.5" stroke-linecap="round"/>

  <!-- Common Point (1, 0) -->
  <circle cx="424" cy="110" r="4.3" fill="#8B5CF6" stroke="#FFFFFF" stroke-width="1.4"/>

  <!-- Labels (Zero overlap) -->
  <rect x="433" y="102" width="32" height="15" rx="4" fill="#FFF9FC"/>
  <text x="449" y="113" text-anchor="middle" font-size="10" font-weight="700" fill="#5B21B6">(1, 0)</text>
  <text x="528" y="64" font-size="10.5" font-weight="700" fill="#256BA8">a &gt; 1 (เพิ่ม)</text>
  <text x="528" y="162" font-size="10.5" font-weight="700" fill="#BE3B78">0 &lt; a &lt; 1 (ลด)</text>
  <text x="342" y="102" font-size="9" font-weight="600" fill="#7E22CE">เส้นกำกับ</text>
  <text x="346" y="114" font-size="9" font-weight="600" fill="#7E22CE">x = 0</text>
  <text x="482" y="187" text-anchor="middle" font-size="9.6" fill="#475569">ทุกกราฟผ่าน (1, 0)  •  อยู่ฝั่งขวาแกน Y เท่านั้น (x &gt; 0)</text>
</svg>
"""


SVG_EXP_GRAPHS = _build_exp_svg()
SVG_LOG_GRAPHS = _build_log_svg()


# ==============================================================================
# 3. THEORY PAGES (HUMAN-FRIENDLY THAI, COMFORTABLY SIZED PER A4 PAGE)
# ==============================================================================
P1_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
  <h2 class="ch-title">เลขยกกำลังและรากที่ n : ปูพื้นฐานให้แน่น</h2>
  <p class="ch-lead">เลขยกกำลังก็คือการ "คูณซ้ำๆ" ที่ถูกย่อรูปให้สั้นลง ถ้าคล่องสมบัติกลุ่มนี้ บทเอกซ์โพฯ กับ log จะง่ายขึ้น 10 เท่า</p>
</div>

<h3 class="sub-h3">1. สรุปสมบัติเลขยกกำลังที่ต้องใช้คล่อง (เมื่อฐาน {m('a, b ≠ 0')})</h3>
<table class="clean-table" style="font-size:11.6px; margin-bottom:8px;">
  <thead>
    <tr>
      <th style="width:24%;">สูตรสมบัติ</th>
      <th style="width:42%;">วิธีจำ</th>
      <th style="width:34%;">ตัวอย่างไวๆ</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>{m('a<sup>m</sup> · a<sup>n</sup> = a<sup>m+n</sup>')}</b></td>
      <td style="text-align:left;">ฐานเหมือนกัน<b>คูณกัน</b> ⇒ เอาเลขชี้กำลังมา<b>บวกกัน</b></td>
      <td>{m('2³ · 2⁴ = 2⁷ = 128')}</td>
    </tr>
    <tr>
      <td><b>{m(frac('a<sup>m</sup>', 'a<sup>n</sup>') + ' = a<sup>m−n</sup>')}</b></td>
      <td style="text-align:left;">ฐานเหมือนกัน<b>หารกัน</b> ⇒ เอาเลขชี้กำลังมา<b>ลบกัน</b></td>
      <td>{m(frac('5⁶', '5⁴') + ' = 5² = 25')}</td>
    </tr>
    <tr>
      <td><b>{m('(a<sup>m</sup>)<sup>n</sup> = a<sup>m·n</sup>')}</b></td>
      <td style="text-align:left;">กำลัง<b>ซ้อนวงเล็บ</b> ⇒ จับเลขชี้กำลัง<b>คูณกันเลย</b></td>
      <td>{m('(3²)³ = 3⁶')}</td>
    </tr>
    <tr>
      <td><b>{m('(ab)<sup>n</sup> = a<sup>n</sup>b<sup>n</sup>')}</b><br><b>{m('(' + frac('a', 'b') + ')<sup>n</sup> = ' + frac('a<sup>n</sup>', 'b<sup>n</sup>'))}</b></td>
      <td style="text-align:left;">แจกกำลังเข้าใน<b>คูณหรือหาร</b>ได้ (แต่บวกลบห้ามแจก)</td>
      <td>{m('6³ = (2·3)³ = 2³·3³')}</td>
    </tr>
    <tr>
      <td><b>{m('a<sup>0</sup> = 1')}</b> และ <b>{m('a<sup>−n</sup> = ' + frac('1', 'a<sup>n</sup>'))}</b></td>
      <td style="text-align:left;">กำลัง 0 ได้ 1 (ยกเว้น {m('0⁰')}) • กำลังติดลบ = <b>กลับเศษเป็นส่วน</b></td>
      <td>{m('7⁰ = 1')} , {m('(' + frac('2', '3') + ')<sup>−2</sup> = ' + frac('9', '4'))}</td>
    </tr>
  </tbody>
</table>

<h3 class="sub-h3">2. เลขชี้กำลังเป็นเศษส่วน &amp; ทริคถอดรากซ้อนสุดฮิต</h3>
<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">เลขชี้กำลังตรรกยะ</span>
    <div class="mr-title">แปลงรูท ↔ กำลังเศษส่วน</div>
    <p>{m('a<sup>m/n</sup> = (<sup>n</sup>' + sqrt('a') + ')<sup>m</sup> = <sup>n</sup>' + sqrt('a<sup>m</sup>'))}<br>
    <span style="color:#475569;"><b>ทริคคิดเลขไว:</b> ถอดรากที่ {m('n')} ก่อนค่อยยกกำลัง {m('m')} เลขจะไม่บวม เช่น {m('27<sup>2/3</sup> = (³' + sqrt('27') + ')² = 3² = 9')}</span></p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">รากซ้อน (ออกสอบบ่อย)</span>
    <div class="mr-title">สูตรลัด {m(sqrt('(x + y) ± 2' + sqrt('xy')))}</div>
    <p>{m(sqrt('(x + y) ± 2' + sqrt('xy')) + ' = ' + sqrt('x') + ' ± ' + sqrt('y'))} (ให้ {m('x ≥ y')})<br>
    <span style="color:#475569;"><b>ทริคจำ:</b> จัดให้หน้าในรูทมีเลข <b>2</b> ก่อน แล้วหาสองตัวที่<b>บวกกันได้หน้า คูณกันได้หลัง</b> (ถ้าลบ ต้องเอาตัวมากตั้ง)</span></p>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก</b> ① ห้ามแจกกำลังเข้าผลบวก: {m('(a + b)² ≠ a² + b²')} เด็ดขาด
  ② เวลาถอดรากคู่ของกำลังสอง {m(sqrt('k²') + ' = |k|')} ต้องได้ค่า<b>ไม่ติดลบเสมอ</b> เช่น {m(sqrt('(2 − ' + sqrt('5') + ')²') + ' = ' + sqrt('5') + ' − 2')} (ไม่ใช่ {m('2 − ' + sqrt('5'))} เพราะ {m(sqrt('5') + ' ≈ 2.24 > 2')})!
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 1 · ดึงตัวร่วมเลขยกกำลัง + ถอดรากซ้อน</div>
  <p class="ex-q">จงหาค่าของ (ก) {m(frac('2<sup>n+3</sup> − 2<sup>n+1</sup>', '3 · 2<sup>n</sup>'))} &nbsp;&nbsp;และ&nbsp;&nbsp; (ข) {m(sqrt('8 − 2' + sqrt('15')))}</p>
  <div class="ex-sol">
    <b>(ก) ทริคดึงตัวที่เลขชี้กำลังน้อยสุด ({m('2<sup>n</sup>')}) ออกมาตัด:</b>
    {m(frac('2<sup>n</sup>(2³ − 2¹)', '3 · 2<sup>n</sup>') + ' = ' + frac('8 − 2', '3') + ' = ' + frac('6', '3') + ' = 2')}<br>
    <b>(ข) หาสองตัวที่บวกได้ {m('8')} คูณได้ {m('15')}:</b> คือ {m('5')} กับ {m('3')} (และ {m('5 > 3')})
    ดังนั้น {m(sqrt('8 − 2' + sqrt('15')) + ' = ' + sqrt('5') + ' − ' + sqrt('3'))}<br>
    <span class="ans-highlight">ตอบ: (ก) 2 &nbsp;|&nbsp; (ข) √5 − √3</span>
  </div>
</div>
"""

P1_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 2/2</div>
  <h2 class="ch-title">ฟังก์ชันเอกซ์โพเนนเชียล สมการ และอสมการ</h2>
  <p class="ch-lead">ฟังก์ชันเอกซ์โพเนนเชียล {m('y = a<sup>x</sup>')} (ฐาน {m('a > 0, a ≠ 1')}) คือกราฟที่ "โตพุ่งทะยาน" หรือ "ดิ่งลดลง" ขึ้นอยู่กับว่าฐานมากกว่าหรือน้อยกว่า 1!</p>
</div>

<h3 class="sub-h3">1. กราฟของ {m('y = a<sup>x</sup>')} : แยกให้ออกว่า "ฟังก์ชันเพิ่ม" หรือ "ฟังก์ชันลด"</h3>
{SVG_EXP_GRAPHS}

<div class="formula-box" style="margin-bottom:8px; padding:6px 12px;">
  <div class="fb-row"><b>สมบัติประจำตัวของ {m('y = a<sup>x</sup>')} (ทุกฐาน {m('a > 0, a ≠ 1')}):</b>
    โดเมน {m('D<sub>f</sub> = ℝ')} &nbsp;|&nbsp; เรนจ์ {m('R<sub>f</sub> = (0, ∞)')} (ค่า {m('a<sup>x</sup> > 0')} เสมอ) &nbsp;|&nbsp; เป็นฟังก์ชัน 1-1 และผ่านจุด {m('(0, 1)')} เสมอ</div>
</div>

<h3 class="sub-h3">2. 3 ท่าไม้ตายแก้สมการและอสมการเอกซ์โพเนนเชียล</h3>
<div class="three-col">
  <div class="mini-rule">
    <span class="mr-badge">ท่าที่ 1 · สมการ</span>
    <div class="mr-title">จัดฐานสองข้างให้เท่ากัน</div>
    <p>{m('a<sup>f(x)</sup> = a<sup>g(x)</sup> ⇔ f(x) = g(x)')}<br>
    <span style="color:#475569;">แปลงเลขฐาน (เช่น 4, 8, 16) เป็นฐานจำนวนเฉพาะเดียวกัน (ฐาน 2) แล้วจับเลขชี้กำลังเท่ากัน</span></p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">ท่าที่ 2 · สมการกำลังสอง</span>
    <div class="mr-title">แทนตัวแปร {m('u = a<sup>x</sup>')}</div>
    <p>เจอ {m('a<sup>2x</sup>')} คู่กับ {m('a<sup>x</sup>')} ให้สมมติ {m('u = a<sup>x</sup> > 0')} แล้วแยกตัวประกอบ<br>
    <span style="color:#BE3B78;"><b>ห้ามลืม:</b> ถ้าได้ {m('u ≤ 0')} ตัดทิ้งทันที</span></p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">ท่าที่ 3 · อสมการ</span>
    <div class="mr-title">เช็กฐานก่อนปลดเสมอ</div>
    <p>• ฐาน {m('a > 1')}: <b>เครื่องหมายเดิม</b><br>
       • ฐาน {m('0 < a < 1')}: <b>กลับเครื่องหมาย</b><br>
    <span style="color:#475569;">(หรือแปลงฐานเศษส่วนเป็นฐาน &gt; 1 ด้วยกำลังติดลบก็ได้)</span></p>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก</b> ① เจอ {m('2<sup>x</sup> = −4')} ไม่มีคำตอบเป็นจำนวนจริงนะ เพราะ {m('a<sup>x</sup>')} เป็นบวกเสมอ
  ② เจอสมการ 2 ฐาน เช่น {m('4<sup>x</sup>, 6<sup>x</sup>, 9<sup>x</sup>')} ให้ลอง<b>หารตลอดด้วย {m('9<sup>x</sup>')}</b> จะกลายเป็นสมการกำลังสองของ {m('(' + frac('2', '3') + ')<sup>x</sup>')} ทันที
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 2 · แก้อสมการเอกซ์โพเนนเชียลฐานน้อยกว่า 1</div>
  <p class="ex-q">จงหาเซตคำตอบของอสมการ {m('(' + frac('1', '2') + ')<sup>3x − 1</sup> ≥ ' + frac('1', '8'))}</p>
  <div class="ex-sol">
    เขียนฝั่งขวาให้เป็นฐาน {m(frac('1', '2'))} เหมือนกัน: {m('(' + frac('1', '2') + ')<sup>3x − 1</sup> ≥ (' + frac('1', '2') + ')<sup>3</sup>')}<br>
    เนื่องจากฐาน {m('0 < ' + frac('1', '2') + ' < 1')} เป็นฟังก์ชันลด ⇒ <b>ปลดฐานแล้วต้องกลับเครื่องหมายจาก ≥ เป็น ≤ !</b><br>
    ได้ {m('3x − 1 ≤ 3 ⇒ 3x ≤ 4 ⇒ x ≤ ' + frac('4', '3'))}<br>
    <span class="ans-highlight">ตอบ: เซตคำตอบคือ (−∞, 4/3]</span>
  </div>
</div>
"""

P2_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
  <h2 class="ch-title">ฟังก์ชันลอการิทึม (Logarithm) และ 8 สมบัติจำง่าย</h2>
  <p class="ch-lead">ลอการิทึมไม่ใช่เรื่องลึกลับเลย มันคือการถามกลับจากเลขยกกำลังว่า <b>"ต้องยกกำลังอะไร ถึงจะได้เลขตัวนี้?"</b></p>
</div>

<div class="formula-hero">
  <div class="fh-eq">{m('log<sub>a</sub> x = y &nbsp;⇔&nbsp; a<sup>y</sup> = x')}</div>
  <div class="fh-meta">
    <b>ทริค "ดันฐานข้ามฟาก":</b> อยากปลด log ให้เอา<b>ฐาน {m('a')} ดันไปรับ {m('y')} ไว้บนหัว</b> ส่วน {m('x')} หลุดออกมานอนรอ<br>
    <b>เงื่อนไขต้องจำขึ้นใจ:</b> หลัง log ต้องบวก ({m('x > 0')}) และฐานต้องบวกไม่เป็นหนึ่ง ({m('a > 0, a ≠ 1')})
    <div class="fh-note">★ ตัวอย่าง: log₂ 8 = 3 เพราะ 2³ = 8 &nbsp;|&nbsp; log₃ (1/9) = −2 เพราะ 3⁻² = 1/9</div>
  </div>
</div>

{SVG_LOG_GRAPHS}

<h3 class="sub-h3">8 สมบัติลอการิทึมที่ต้องแม่น (เมื่อ {m('M, N > 0')} และฐาน {m('a, c > 0, ≠ 1')})</h3>
<table class="clean-table" style="font-size:10.9px; margin-bottom:6px;">
  <thead>
    <tr>
      <th style="width:27%;">สมบัติข้อ 1–4</th>
      <th style="width:23%;">วิธีจำ</th>
      <th style="width:27%;">สมบัติข้อ 5–8</th>
      <th style="width:23%;">วิธีจำ</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>1. {m('log<sub>a</sub> 1 = 0')}</b></td>
      <td style="text-align:left;">หลัง log เป็น 1 ได้ <b>0</b> เสมอ</td>
      <td><b>5. {m('log<sub>a</sub> M<sup>k</sup> = k log<sub>a</sub> M')}</b></td>
      <td style="text-align:left;">ตบกำลังหลัง log มาคูณ<b>ข้างหน้า</b></td>
    </tr>
    <tr>
      <td><b>2. {m('log<sub>a</sub> a = 1')}</b></td>
      <td style="text-align:left;">ฐานกับหลังเท่ากัน ได้ <b>1</b> เสมอ</td>
      <td><b>6. {m('log<sub>a<sup>p</sup></sub> M<sup>k</sup> = ' + frac('k', 'p') + ' log<sub>a</sub> M')}</b></td>
      <td style="text-align:left;">กำลังบนเป็น<b>เศษ</b> กำลังฐานเป็น<b>ส่วน</b></td>
    </tr>
    <tr>
      <td><b>3. {m('log<sub>a</sub>(MN) = log<sub>a</sub>M + log<sub>a</sub>N')}</b></td>
      <td style="text-align:left;"><b>log ผลคูณ = log บวกกัน</b></td>
      <td><b>7. {m('log<sub>a</sub> b = ' + frac('log<sub>c</sub> b', 'log<sub>c</sub> a'))}</b><br><b>{m('= ' + frac('1', 'log<sub>b</sub> a'))}</b></td>
      <td style="text-align:left;"><b>เปลี่ยนฐาน / สลับที่กลับเศษส่วน</b></td>
    </tr>
    <tr>
      <td><b>4. {m('log<sub>a</sub>(' + frac('M', 'N') + ') = log<sub>a</sub>M − log<sub>a</sub>N')}</b></td>
      <td style="text-align:left;"><b>log ผลหาร = log ลบกัน</b></td>
      <td><b>8. {m('a<sup>log<sub>a</sub> M</sup> = M')}</b></td>
      <td style="text-align:left;">ฐานล่างชนฐาน log <b>ตัดหายเหลือ M!</b></td>
    </tr>
  </tbody>
</table>

<div class="tip-card" style="padding:6px 11px; font-size:11.7px;">
  <div class="tip-title">★ ทริคแถม (กฎลูกโซ่ log): ตัดทแยงเหมือนเศษส่วนได้เลย</div>
  <p>{m('log<sub>a</sub> b · log<sub>b</sub> c · log<sub>c</sub> d = log<sub>a</sub> d')} (เพราะเมื่อเปลี่ยนฐานจะตัดกันเป็นลูกโซ่ เช่น {m('log₂ 3 · log₃ 5 · log₅ 8 = log₂ 8 = 3')})</p>
</div>
"""

P2_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 2/2</div>
  <h2 class="ch-title">ลอการิทึมสามัญ สมการ และอสมการลอการิทึม</h2>
  <p class="ch-lead">หัวใจของการแก้สมการและอสมการ log มีคำเตือนเดียวที่ช่วยชีวิตคนสอบได้นับไม่ถ้วน: <b>"เช็กเงื่อนไขหลัง log &gt; 0 ทุกครั้ง"</b></p>
</div>

<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">ลอการิทึมสามัญ (ฐาน 10)</span>
    <div class="mr-title">เขียนย่อว่า {m('log x')} (ละเลข 10)</div>
    <p>ถ้า {m('log N = c + m')} โดย {m('c ∈ ℤ')} และ {m('0 ≤ m < 1')}:<br>
    <b>ทริคหาจำนวนหลักของ {m('N')} (เมื่อ {m('c ≥ 0')}):</b> มีทั้งหมด <b>{m('c + 1')} หลัก</b><br>
    <span style="color:#64748B;">(เช่น {m('log(2<sup>10</sup>) ≈ 3.01 ⇒')} มี {m('3 + 1 = 4')} หลัก คือ 1,024)</span></p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">ลอการิทึมธรรมชาติ (ฐาน e)</span>
    <div class="mr-title">เขียนย่อว่า {m('ln x = log<sub>e</sub> x')}</div>
    <p>ฐานคือค่าคงตัว {m('e ≈ 2.718 > 1')} (เป็นฟังก์ชันเพิ่ม)<br>
    ใช้สมบัติ log เหมือนกันทุกข้อ เช่น {m('ln e = 1')}, {m('ln 1 = 0')}, {m('e<sup>ln x</sup> = x')}</p>
  </div>
</div>

<h3 class="sub-h3">กฎเหล็ก 3 ขั้นแก้สมการ &amp; อสมการลอการิทึม (ทำตามนี้ไม่มีพลาด)</h3>
<div class="three-col">
  <div class="mini-rule">
    <span class="mr-badge">ขั้นที่ 1 · ล็อกโดเมน</span>
    <div class="mr-title">จดเงื่อนไขไว้ก่อนเลย</div>
    <p>จับทุกก้อน<b>หลัง log &gt; 0</b> และถ้าฐานมีตัวแปร จับ<b>ฐาน &gt; 0 และ ฐาน ≠ 1</b> ไว้เป็นรั้วกันพลาด</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">ขั้นที่ 2 · รวมแล้วปลด</span>
    <div class="mr-title">ทำฐานเท่ากันแล้วปลด log</div>
    <p>• สมการ: {m('log<sub>a</sub> M = log<sub>a</sub> N ⇔ M = N')}<br>
       • อสมการ: {m('a > 1')} เครื่องหมายเดิม<br>
       &nbsp;&nbsp;แต่ <b>{m('0 < a < 1')} ต้องกลับเครื่องหมาย</b></p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">ขั้นที่ 3 · คัดกรอง</span>
    <div class="mr-title">ตรวจคำตอบ / อินเตอร์เซกชัน</div>
    <p>เอาคำตอบจากขั้น 2 มา <b>∩ (อินเตอร์เซกชัน)</b> กับเงื่อนไขขั้น 1 เสมอ ตัวไหนทำหลัง log ≤ 0 <b>ตัดทิ้งทันที</b></p>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอกอันดับ 1 ของบทนี้</b> ① {m('log<sub>a</sub>(M + N) ≠ log<sub>a</sub> M + log<sub>a</sub> N')} ห้ามแยกบวกใน log!
  ② เจอ {m('log<sub>a</sub> x²')} ห้ามเผลอตบ 2 ลงมาโดยไม่เช็กเครื่องหมาย {m('x')} (ที่ถูกคือ {m('2 log<sub>a</sub>|x|')})
  ③ สมการกำลังสองที่โผล่หลังปลด log มักมี<b>รากหลอก</b>แฝงมาเสมอ ลืมเช็กเงื่อนไขเมื่อไร โดนหักคะแนนทันที
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 3 · สมการ log ที่มีรากหลอก</div>
  <p class="ex-q">จงหาคำตอบของสมการ {m('log₃(x + 2) + log₃(x − 4) = 3')}</p>
  <div class="ex-sol">
    <b>ขั้น 1 (เงื่อนไข):</b> {m('x + 2 > 0')} และ {m('x − 4 > 0 ⇒')} ต้องได้ {m('x > 4')}<br>
    <b>ขั้น 2 (รวม log &amp; ดันฐาน):</b> {m('log₃((x + 2)(x − 4)) = 3 ⇒ (x + 2)(x − 4) = 3³ = 27')}<br>
    กระจาย: {m('x² − 2x − 8 = 27 ⇒ x² − 2x − 35 = 0 ⇒ (x − 7)(x + 5) = 0 ⇒ x = 7, −5')}<br>
    <b>ขั้น 3 (ตรวจเงื่อนไข {m('x > 4')}):</b> {m('x = −5')} ใช้ไม่ได้ (หลัง log ติดลบ) เหลือ {m('x = 7')} เพียงตัวเดียว<br>
    <span class="ans-highlight">ตอบ: เซตคำตอบคือ {{7}}</span>
  </div>
</div>

<div class="example-box" style="margin-bottom:0;">
  <div class="ex-label">ตัวอย่างที่ 4 · อสมการ log ฐานน้อยกว่า 1</div>
  <p class="ex-q">จงหาเซตคำตอบของอสมการ {m('log<sub>1/2</sub>(x − 1) > −2')}</p>
  <div class="ex-sol">
    <b>ขั้น 1:</b> หลัง log &gt; 0 ⇒ {m('x − 1 > 0 ⇒ x > 1')} &nbsp;|&nbsp;
    <b>ขั้น 2:</b> {m('log<sub>1/2</sub>(x − 1) > log<sub>1/2</sub>(1/2)<sup>−2</sup> = log<sub>1/2</sub> 4')}
    ฐาน {m(frac('1', '2') + ' < 1')} ⇒ กลับเครื่องหมายได้ {m('x − 1 < 4 ⇒ x < 5')} &nbsp;|&nbsp;
    <b>ขั้น 3:</b> นำ {m('x > 1')} ∩ {m('x < 5')} ได้ {m('1 < x < 5')}<br>
    <span class="ans-highlight">ตอบ: เซตคำตอบคือ (1, 5)</span>
  </div>
</div>
"""


# ==============================================================================
# 4. EXERCISES & DETAILED SOLUTIONS (20 FRESH VERIFIED PROBLEMS: 10 + 10)
# ==============================================================================
PART1_QUESTIONS = [
    {
        "num": 1,
        "tag": "เลขชี้กำลังตรรกยะ",
        "body": f"""
          จงหาค่าของ &nbsp; {m(frac('27<sup>2/3</sup> · 16<sup>3/4</sup>', '81<sup>1/2</sup> · 8<sup>1/3</sup>') + ' + 5<sup>0</sup> · 4<sup>−1/2</sup>')}
        """,
        "short_ans": m(frac("9", "2")),
        "sol_html": """<p><b>ขั้นที่ 1:</b> ถอดรากก่อนแล้วค่อยยกกำลัง: 27<sup>2/3</sup> = 3² = 9, 16<sup>3/4</sup> = 2³ = 8, 81<sup>1/2</sup> = 9, 8<sup>1/3</sup> = 2, 5⁰ = 1 และ 4<sup>−1/2</sup> = 1/2</p><p><b>ขั้นที่ 2:</b> แทนค่าลงในโจทย์แล้วตัดทอน: (9·8)/(9·2) + 1·(1/2) = 4 + 1/2 = <b>9/2</b></p>""",
    },
    {
        "num": 2,
        "tag": "ดึงตัวร่วมเลขยกกำลัง",
        "body": f"""
          จงหาค่าของ &nbsp; {m(frac('5<sup>n+2</sup> − 3 · 5<sup>n+1</sup> + 2 · 5<sup>n</sup>', '5<sup>n+1</sup> + 5<sup>n</sup>'))} &nbsp; เมื่อ {m('n')} เป็นจำนวนจริงใดๆ
        """,
        "short_ans": m("2"),
        "sol_html": """<p><b>ทริคดึงตัวร่วม:</b> ดึง 5<sup>n</sup> ออกมาทั้งเศษและส่วน ได้เศษ = 5<sup>n</sup>(5² − 3·5 + 2) = 12·5<sup>n</sup> และส่วน = 5<sup>n</sup>(5 + 1) = 6·5<sup>n</sup></p><p>ตัด 5<sup>n</sup> ทิ้งได้ (เพราะ 5<sup>n</sup> &gt; 0 เสมอ): (12·5<sup>n</sup>)/(6·5<sup>n</sup>) = <b>2</b></p>""",
    },
    {
        "num": 3,
        "tag": "ถอดรากซ้อน & กับดักเครื่องหมาย",
        "body": f"""
          จงหาค่าของ &nbsp; {m(sqrt('14 + 6' + sqrt('5')) + ' − ' + sqrt('9 − 4' + sqrt('5')))}
        """,
        "short_ans": m("5"),
        "sol_html": """<p>จัดหน้าในรูทเป็นเลข <b>2</b>: ก้อนแรก √(14 + 2√45) = √((9+5) + 2√(9·5)) = <b>3 + √5</b> • ก้อนหลัง √(9 − 2√20) = √((5+4) − 2√(5·4)) = <b>√5 − 2</b> <i>(เอา √5 ตั้งเพราะ √5 &gt; 2!)</i></p><p>นำมาลบกัน: (3 + √5) − (√5 − 2) = 3 + √5 − √5 + 2 = <b>5</b></p>""",
    },
    {
        "num": 4,
        "tag": "สมการเอกซ์โพฯ (ทำฐานเท่ากัน)",
        "body": f"""
          จงหาค่า {m('x')} ที่สอดคล้องกับสมการ &nbsp; {m('4<sup>2x − 1</sup> · (' + frac('1', '8') + ')<sup>x + 1</sup> = 32<sup>x − 3</sup>')}
        """,
        "short_ans": m("x = " + frac("5", "2")),
        "sol_html": """<p>แปลงทุกตัวเป็นฐาน <b>2</b>: (2²)<sup>2x−1</sup> · (2<sup>−3</sup>)<sup>x+1</sup> = (2⁵)<sup>x−3</sup> ⇒ 2<sup>4x−2</sup> · 2<sup>−3x−3</sup> = 2<sup>5x−15</sup></p><p>รวมกำลังฝั่งซ้ายได้ 2<sup>x−5</sup> = 2<sup>5x−15</sup> ⇒ x − 5 = 5x − 15 ⇒ 4x = 10 ⇒ <b>x = 5/2</b></p>""",
    },
    {
        "num": 5,
        "tag": "ค่าสูงสุด-ต่ำสุดฟังก์ชันลด",
        "body": f"""
          กำหนดฟังก์ชัน {m('f(x) = 4 · (' + frac('1', '2') + ')<sup>x − 1</sup> + 3')} บนช่วงปิด {m('x ∈ [−1, 3]')}
          จงหา<b>ผลบวกของค่าสูงสุดและค่าต่ำสุด</b>ของ {m('f(x)')} บนช่วงนี้
        """,
        "short_ans": m("23"),
        "sol_html": """<p>ฐาน 1/2 ∈ (0, 1) ⇒ f(x) เป็น<b>ฟังก์ชันลด</b>: ค่าสูงสุดเกิดที่ x = −1 ได้ f(−1) = 4(1/2)<sup>−2</sup> + 3 = 19 และค่าต่ำสุดเกิดที่ x = 3 ได้ f(3) = 4(1/2)² + 3 = 4</p><p>ดังนั้น ผลบวกของค่าสูงสุดและค่าต่ำสุด = 19 + 4 = <b>23</b></p>""",
    },
    {
        "num": 6,
        "tag": "สมการกำลังสองเอกซ์โพฯ",
        "body": f"""
          จงหาเซตคำตอบของสมการ &nbsp; {m('2<sup>2x + 1</sup> − 7 · 2<sup>x</sup> − 4 = 0')}
        """,
        "short_ans": m("{2}"),
        "sol_html": """<p>เขียน 2<sup>2x+1</sup> = 2·(2<sup>x</sup>)² แล้วให้ u = 2<sup>x</sup> &gt; 0: ได้ 2u² − 7u − 4 = 0 ⇒ (2u + 1)(u − 4) = 0 ⇒ u = −1/2, 4</p><p>ตัด u = −1/2 ทิ้ง (เพราะ 2<sup>x</sup> &gt; 0 เสมอ) เหลือ 2<sup>x</sup> = 4 = 2² ⇒ x = 2 ⇒ เซตคำตอบคือ <b>{2}</b></p>""",
    },
    {
        "num": 7,
        "tag": "อสมการเอกซ์โพฯ (ฐาน > 1)",
        "body": f"""
          จงหาเซตคำตอบของอสมการ &nbsp; {m('2<sup>x² − 3x</sup> ≤ 16')}
        """,
        "short_ans": m("[−1, 4]"),
        "sol_html": """<p>ทำฐานเท่ากัน: 2<sup>x²−3x</sup> ≤ 2⁴ • เนื่องจากฐาน 2 &gt; 1 (ฟังก์ชันเพิ่ม) ปลดฐานโดย<b>คงเครื่องหมายเดิม</b></p><p>ได้ x² − 3x ≤ 4 ⇒ x² − 3x − 4 ≤ 0 ⇒ (x − 4)(x + 1) ≤ 0 ⇒ เซตคำตอบคือ <b>[−1, 4]</b></p>""",
    },
    {
        "num": 8,
        "tag": "อสมการเอกซ์โพฯ (0 < ฐาน < 1)",
        "body": f"""
          จงหา<b>ผลบวกของจำนวนเต็มทั้งหมด</b>ที่สอดคล้องกับอสมการ &nbsp; {m('(' + frac('1', '3') + ')<sup>x² − 4x + 3</sup> > (' + frac('1', '9') + ')<sup>x − 1</sup>')}
        """,
        "short_ans": m("9"),
        "sol_html": """<p>แปลงฝั่งขวาเป็น (1/3)<sup>2x−2</sup> • เนื่องจากฐาน 1/3 ∈ (0, 1) (ฟังก์ชันลด) <b>ปลดฐานแล้วกลับเครื่องหมาย &gt; เป็น &lt; !</b></p><p>ได้ x² − 4x + 3 &lt; 2x − 2 ⇒ x² − 6x + 5 &lt; 0 ⇒ (x − 1)(x − 5) &lt; 0 ⇒ 1 &lt; x &lt; 5 • จำนวนเต็มคือ 2, 3, 4 ผลบวก = <b>9</b></p>""",
    },
    {
        "num": 9,
        "tag": "แนว A-Level · เอกซ์โพฯ 2 ฐาน",
        "body": f"""
          จงหาเซตคำตอบของสมการ &nbsp; {m('6 · 4<sup>x</sup> − 13 · 6<sup>x</sup> + 6 · 9<sup>x</sup> = 0')}
        """,
        "short_ans": m("{−1, 1}"),
        "sol_html": """<p><b>ทริค A-Level:</b> หารตลอดด้วย 9<sup>x</sup> &gt; 0 ⇒ 6[(2/3)<sup>x</sup>]² − 13(2/3)<sup>x</sup> + 6 = 0 • ให้ u = (2/3)<sup>x</sup> &gt; 0 ได้ (3u − 2)(2u − 3) = 0 ⇒ u = 2/3, 3/2</p><p>• (2/3)<sup>x</sup> = 2/3 ⇒ x = 1 และ (2/3)<sup>x</sup> = 3/2 = (2/3)<sup>−1</sup> ⇒ x = −1 ⇒ เซตคำตอบคือ <b>{−1, 1}</b></p>""",
    },
    {
        "num": 10,
        "tag": "โจทย์ประยุกต์ · การเติบโตเอกซ์โพฯ",
        "body": f"""
          นักชีววิทยาเพาะเลี้ยงแบคทีเรียชนิดหนึ่งเริ่มต้นจำนวน {m('500')} ตัว พบว่าจำนวนแบคทีเรียเพิ่มขึ้นเป็น {m('2')} เท่าทุกๆ {m('3')} ชั่วโมง
          ตามสมการ {m('N(t) = 500 · 2<sup>t/3</sup>')} (เมื่อ {m('t')} คือเวลาเป็นชั่วโมง)
          จงหาว่าต้องใช้เวลากี่ชั่วโมง จำนวนแบคทีเรียจึงจะเพิ่มเป็น {m('32,000')} ตัว
        """,
        "short_ans": "18 ชั่วโมง",
        "sol_html": """<p>แทน N(t) = 32,000: 500 · 2<sup>t/3</sup> = 32,000 ⇒ หาร 500 ทั้งสองข้างได้ 2<sup>t/3</sup> = 64</p><p>เปลี่ยน 64 = 2⁶ ⇒ 2<sup>t/3</sup> = 2⁶ ⇒ t/3 = 6 ⇒ <b>t = 18 ชั่วโมง</b></p>""",
    },
]

PART2_QUESTIONS = [
    {
        "num": 1,
        "tag": "สมบัติพื้นฐานของ log",
        "body": f"""
          จงหาค่าของ &nbsp; {m('log₂ 32 + log₃(' + frac('1', '27') + ') − log₅ 1 + 4<sup>log₂ 3</sup>')}
        """,
        "short_ans": m("11"),
        "sol_html": """<p>คิดทีละก้อน: log₂ 32 = 5, log₃(1/27) = −3, log₅ 1 = 0 และ 4<sup>log₂ 3</sup> = (2²)<sup>log₂ 3</sup> = 2<sup>log₂ 9</sup> = 9</p><p>นำมารวมกัน: 5 + (−3) − 0 + 9 = <b>11</b></p>""",
    },
    {
        "num": 2,
        "tag": "รวมผลบวก-ผลต่างของ log",
        "body": f"""
          จงหาค่าของ &nbsp; {m('2 log₆ 3 + log₆ 4 + log₆ 12 − log₆ 2')}
        """,
        "short_ans": m("3"),
        "sol_html": """<p>ตบเลข 2 ก้อนแรกขึ้นกำลัง: 2 log₆ 3 = log₆ 9 • ทุกก้อนฐาน 6 เหมือนกัน ยุบผลบวกเป็นคูณ ผลลบเป็นหาร:</p><p>log₆((9 · 4 · 12)/2) = log₆(9 · 4 · 6) = log₆ 216 = log₆(6³) = <b>3</b></p>""",
    },
    {
        "num": 3,
        "tag": "เปลี่ยนฐาน & กฎลูกโซ่",
        "body": f"""
          จงหาค่าของ &nbsp; {m('log₂ 9 · log₃ 5 · log₂₅ 16')}
        """,
        "short_ans": m("4"),
        "sol_html": """<p>ตบเลขชี้กำลัง (บนเป็นเศษ ฐานเป็นส่วน): log₂ 9 = 2 log₂ 3 และ log₂₅ 16 = log<sub>5²</sub>(2⁴) = (4/2) log₅ 2 = 2 log₅ 2</p><p>ใช้กฎลูกโซ่ตัดทแยง: (2 log₂ 3)(log₃ 5)(2 log₅ 2) = 4(log₂ 3 · log₃ 5 · log₅ 2) = 4 · log₂ 2 = <b>4</b></p>""",
    },
    {
        "num": 4,
        "tag": "จัดรูปในตัวแปร a, b",
        "body": f"""
          กำหนดให้ {m('log₂ 3 = a')} และ {m('log₂ 5 = b')} จงเขียน {m('log₆ 45')} ในรูปของ {m('a')} และ {m('b')}
        """,
        "short_ans": m(frac("2a + b", "1 + a")),
        "sol_html": """<p>โจทย์ให้ข้อมูลฐาน 2 ⇒ เปลี่ยนฐาน log₆ 45 เป็นฐาน 2 แล้วแยกตัวประกอบ 45 = 3²·5 และ 6 = 2·3:</p><p>log₆ 45 = log₂(3²·5) / log₂(2·3) = (2 log₂ 3 + log₂ 5) / (log₂ 2 + log₂ 3) = <b>(2a + b) / (1 + a)</b></p>""",
    },
    {
        "num": 5,
        "tag": "ลอการิทึมสามัญ (หาจำนวนหลัก)",
        "body": f"""
          กำหนดให้ {m('log 2 ≈ 0.3010')} และ {m('log 3 ≈ 0.4771')} จงหาว่า {m('6<sup>20</sup>')} เป็นจำนวนเต็มที่มีทั้งหมดกี่หลัก
        """,
        "short_ans": "16 หลัก",
        "sol_html": """<p>ใส่ log ฐาน 10: log(6<sup>20</sup>) = 20 log 6 = 20(log 2 + log 3) = 20(0.3010 + 0.4771) = 20(0.7781) = 15.562</p><p>เนื่องจาก 6<sup>20</sup> = 10<sup>0.562</sup> × 10<sup>15</sup> ดังนั้นจำนวนหลักทั้งหมด = 15 + 1 = <b>16 หลัก</b></p>""",
    },
    {
        "num": 6,
        "tag": "สมการ log (ระวังรากหลอก)",
        "body": f"""
          จงหาเซตคำตอบของสมการ &nbsp; {m('log₂(x − 2) + log₂(x − 5) = 2')}
        """,
        "short_ans": m("{6}"),
        "sol_html": """<p><b>ขั้น 1–2:</b> เงื่อนไข x &gt; 5 • รวม log และดันฐาน: log₂((x − 2)(x − 5)) = 2 ⇒ (x − 2)(x − 5) = 4 ⇒ x² − 7x + 6 = 0 ⇒ x = 6, 1</p><p><b>ขั้น 3 (ตรวจเงื่อนไข x &gt; 5):</b> x = 1 ทำให้หลัง log ติดลบ (ตัดทิ้ง) เหลือ x = 6 ⇒ เซตคำตอบคือ <b>{6}</b></p>""",
    },
    {
        "num": 7,
        "tag": "สมการ log สลับฐาน",
        "body": f"""
          จงหา<b>ผลคูณของคำตอบทั้งหมด</b>ของสมการ &nbsp; {m('log₃ x + 2 log<sub>x</sub> 3 = 3')}
        """,
        "short_ans": m("27"),
        "sol_html": """<p><b>เงื่อนไข:</b> x &gt; 0, x ≠ 1 • ใช้ log<sub>x</sub> 3 = 1/log₃ x แล้วให้ u = log₃ x: u + 2/u = 3 ⇒ u² − 3u + 2 = 0 ⇒ u = 1, 2</p><p>• log₃ x = 1 ⇒ x = 3 และ log₃ x = 2 ⇒ x = 9 (ใช้ได้ทั้งคู่) ⇒ ผลคูณคำตอบ = 3 × 9 = <b>27</b></p>""",
    },
    {
        "num": 8,
        "tag": "อสมการ log (0 < ฐาน < 1)",
        "body": f"""
          จงหาเซตคำตอบของอสมการ &nbsp; {m('log<sub>' + frac('1', '2') + '</sub>(2x − 3) ≥ −2')}
        """,
        "short_ans": m("(" + frac("3", "2") + ", " + frac("7", "2") + "]"),
        "sol_html": """<p><b>ขั้น 1–2:</b> หลัง log &gt; 0 ⇒ x &gt; 3/2 • เขียน −2 = log<sub>1/2</sub> 4 ได้ log<sub>1/2</sub>(2x − 3) ≥ log<sub>1/2</sub> 4 ⇒ ฐาน &lt; 1 กลับเครื่องหมายได้ 2x − 3 ≤ 4 ⇒ x ≤ 7/2</p><p><b>ขั้น 3 (อินเตอร์เซกชัน):</b> นำ x &gt; 3/2 ∩ x ≤ 7/2 ได้เซตคำตอบคือ <b>(3/2, 7/2]</b></p>""",
    },
    {
        "num": 9,
        "tag": "แนว A-Level · ใส่ log สองข้าง",
        "body": f"""
          จงหา<b>ผลบวกของคำตอบทั้งหมด</b>ของสมการ &nbsp; {m('x<sup>log₂ x</sup> = 8x²')}
        """,
        "short_ans": m(frac("17", "2")),
        "sol_html": """<p><b>เงื่อนไข x &gt; 0:</b> ใส่ log₂ สองข้าง: (log₂ x)² = log₂ 8 + 2 log₂ x = 3 + 2 log₂ x • ให้ u = log₂ x: u² − 2u − 3 = 0 ⇒ u = 3, −1</p><p>• x = 2³ = 8 และ x = 2<sup>−1</sup> = 1/2 (ใช้ได้ทั้งคู่) ⇒ ผลบวกคำตอบ = 8 + 1/2 = <b>17/2</b></p>""",
    },
    {
        "num": 10,
        "tag": "แนว A-Level · อสมการ log สองก้อน",
        "body": f"""
          จงหาเซตคำตอบของอสมการ &nbsp; {m('log<sub>' + frac('1', '3') + '</sub>(x − 1) + log<sub>' + frac('1', '3') + '</sub>(x − 3) ≥ −1')}
        """,
        "short_ans": m("(3, 4]"),
        "sol_html": """<p><b>ขั้น 1–2:</b> เงื่อนไข x &gt; 3 • รวม log: log<sub>1/3</sub>((x − 1)(x − 3)) ≥ log<sub>1/3</sub> 3 ⇒ ฐาน &lt; 1 กลับเครื่องหมายได้ (x − 1)(x − 3) ≤ 3 ⇒ x(x − 4) ≤ 0 ⇒ 0 ≤ x ≤ 4</p><p><b>ขั้น 3 (อินเตอร์เซกชัน):</b> นำ [0, 4] ∩ (3, ∞) ได้เซตคำตอบคือ <b>(3, 4]</b></p>""",
    },
]


# ==============================================================================
# 5. HANDOUT SPECIFICATION & BUILD
# ==============================================================================
SPEC = {
    "chapter_no": "06",
    "kicker": "คณิตศาสตร์ ม.ปลาย · บทที่ 6",
    "title_main": "เอกซ์โพเนนเชียล",
    "title_accent": "และลอการิทึม",
    "subtitle": "เข้าใจสมบัติเลขยกกำลัง กราฟฟังก์ชันเพิ่ม-ลด และ 8 สมบัติ log พร้อมเทคนิคแก้สมการ-อสมการไม่ให้ติดกับดักรากหลอก",
    "parts": [
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "เลขยกกำลังและฟังก์ชันเอกซ์โพเนนเชียล",
            "toc_desc": "สมบัติเลขยกกำลัง รากซ้อน กราฟฟังก์ชันเพิ่ม/ลด สมการและอสมการเอกซ์โพฯ",
            "theory_pages": [
                {
                    "title": "เลขยกกำลังและรากที่ n",
                    "toc_title": "เลขยกกำลัง สมบัติพื้นฐาน และทริคถอดรากซ้อน",
                    "toc_desc": "สรุปสูตรเลขยกกำลัง กำลังเศษส่วน และจุดระวังโดนหลอก",
                    "html": P1_THEORY_1,
                },
                {
                    "title": "ฟังก์ชันเอกซ์โพเนนเชียล สมการ และอสมการ",
                    "toc_title": "กราฟฟังก์ชันเอกซ์โพฯ (เพิ่ม vs ลด) สมการและอสมการ",
                    "toc_desc": "ภาพกราฟ y = aˣ  + 3 ท่าไม้ตายแก้โจทย์",
                    "html": P1_THEORY_2,
                },
            ],
            "questions": PART1_QUESTIONS,
            "ex_per_page": 3,
        },
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "ฟังก์ชันลอการิทึม สมบัติ log สมการและอสมการ",
            "toc_desc": "แปลง Expo ↔ log กราฟสะท้อน y = x 8 สมบัติ log สมการและอสมการ",
            "theory_pages": [
                {
                    "title": "นิยาม กราฟ และ 8 สมบัติลอการิทึม",
                    "toc_title": "นิยาม log กราฟสะท้อน y = x และ 8 สมบัติจำง่าย",
                    "toc_desc": "ทริคดันฐานข้ามฟาก + ภาพกราฟ log เทียบ Expo + ตาราง 8 สมบัติ",
                    "html": P2_THEORY_1,
                },
                {
                    "title": "ลอการิทึมสามัญ สมการ และอสมการลอการิทึม",
                    "toc_title": "ลอการิทึมสามัญ ฐาน e และกฎเหล็ก 3 ขั้นแก้สมการ-อสมการ log",
                    "toc_desc": "เช็กเงื่อนไขหลัง log > 0 ฐาน > 0, ≠ 1 + ตัวอย่างรากหลอกและอสมการ",
                    "html": P2_THEORY_2,
                },
            ],
            "questions": PART2_QUESTIONS,
            "ex_per_page": 3,
        },
    ],
}


def build(output_pdf_path=OUTPUT_PDF, **kwargs):
    verify_all_answers()
    return build_handout_pdf(SPEC, output_pdf_path, **kwargs)


if __name__ == "__main__":
    build()
