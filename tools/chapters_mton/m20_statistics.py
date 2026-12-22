#!/usr/bin/env python3
"""
WannBreeze Math Handout ม.ต้น บทที่ 20 : สถิติ (Statistics)
---------------------------------------------------------------------------------------------------
- ระดับชั้น: คณิตศาสตร์ ม.ต้น (ม.1–ม.3 สสวท.)
- 2 ส่วน (4 หน้าเนื้อหา + แบบฝึกหัด 20 ข้อ + เฉลยคำตอบย่อ + เฉลยแบบละเอียด)
- ตรวจคำตอบทุกข้อและตัวอย่างด้วย Python assert (Fraction, exact sorting & quartile checks) 100%
- โทนสี Pastel Pink & Sky-Blue ผ่าน wannbreeze_handout_engine.py
"""
import os
import sys
from collections import Counter
from fractions import Fraction

TOOLS_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from wannbreeze_handout_engine import build_handout_pdf, frac, m

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/ม.ต้น/WannBreeze_มต้น_บทที่20_สถิติ.pdf"


# ==============================================================================
# HELPER FUNCTIONS FOR EXACT STATISTICS VERIFICATION
# ==============================================================================
def exact_mean(data):
    return Fraction(sum(data), len(data))


def exact_median(data):
    s = sorted(data)
    n = len(s)
    if n % 2 == 1:
        return Fraction(s[n // 2])
    return Fraction(s[n // 2 - 1] + s[n // 2], 2)


def exact_mode(data):
    counts = Counter(data)
    max_f = max(counts.values())
    modes = sorted([k for k, v in counts.items() if v == max_f])
    return modes


def exact_quartile(data, k):
    """Thai ม.3 สสวท. quartile formula: position = k*(N+1)/4 with linear interpolation."""
    s = sorted(data)
    n = len(s)
    pos = Fraction(k * (n + 1), 4)
    idx_low = int(pos)  # 1-based floor
    rem = pos - idx_low
    if rem == 0:
        return Fraction(s[idx_low - 1])
    return Fraction(s[idx_low - 1]) + rem * Fraction(s[idx_low] - s[idx_low - 1])


def half_split_quartiles(data):
    """Verify lower-half / upper-half median method matches exact_quartile for our datasets."""
    s = sorted(data)
    n = len(s)
    q2 = exact_median(s)
    if n % 2 == 1:
        lower = s[: n // 2]
        upper = s[n // 2 + 1 :]
    else:
        lower = s[: n // 2]
        upper = s[n // 2 :]
    return exact_median(lower), q2, exact_median(upper)


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL WORKED EXAMPLES + ALL 20 QUESTIONS)
# ==============================================================================
def verify_all_math():
    # --- Worked Examples ---
    # Ex 1 (Page 1.1): Pie chart of 120 students, Math = 30 students -> 90 degrees, 25%
    assert Fraction(30, 120) * 360 == 90
    assert Fraction(30, 120) * 100 == 25

    # Ex 2 (Page 1.2): Data [6, 8, 8, 10, 12, 16] -> mean = 10, median = 9, mode = 8
    ex2 = [6, 8, 8, 10, 12, 16]
    assert exact_mean(ex2) == 10
    assert exact_median(ex2) == 9
    assert exact_mode(ex2) == [8]

    # Ex 3 (Page 1.2): Combined mean: Class A (25 students, mean 70) + Class B (15 students, mean 78) -> 73
    ex3 = Fraction(25 * 70 + 15 * 78, 25 + 15)
    assert ex3 == 73

    # Ex 4 (Page 2.1): N = 11 -> [14, 17, 20, 22, 25, 28, 30, 33, 36, 40, 44]
    ex4 = [14, 17, 20, 22, 25, 28, 30, 33, 36, 40, 44]
    assert len(ex4) == 11
    ex4_qs = (exact_quartile(ex4, 1), exact_quartile(ex4, 2), exact_quartile(ex4, 3))
    assert ex4_qs == (20, 28, 36)
    assert half_split_quartiles(ex4) == ex4_qs
    assert ex4_qs[2] - ex4_qs[0] == 16

    # Ex 5 (Page 2.1): N = 9 -> [10, 12, 16, 18, 21, 24, 28, 32, 35]
    ex5 = [10, 12, 16, 18, 21, 24, 28, 32, 35]
    assert len(ex5) == 9
    ex5_qs = (exact_quartile(ex5, 1), exact_quartile(ex5, 2), exact_quartile(ex5, 3))
    assert ex5_qs == (14, 21, 30)
    assert half_split_quartiles(ex5) == ex5_qs

    # Ex 6 (Page 2.2): Box plot of 40 students, Min=20, Q1=35, Q2=50, Q3=70, Max=85
    assert Fraction(3, 4) * 40 == 30  # >= Q1 (75%)
    assert Fraction(1, 2) * 40 == 20  # between Q1 and Q3 (50%)
    assert 70 - 35 == 35  # IQR
    assert 85 - 20 == 65  # Range

    # --- Part 1: Q1 - Q10 ---
    # Q1: Dot plot scores of 10 students: 4, 5, 6, 6, 7, 7, 7, 8, 8, 9
    q1_data = [4, 5, 6, 6, 7, 7, 7, 8, 8, 9]
    assert len(q1_data) == 10
    assert exact_mode(q1_data) == [7]
    assert sum(1 for x in q1_data if x >= 7) == 6

    # Q2: Stem-and-leaf (11 items): 14, 17, 19, 21, 23, 23, 26, 28, 30, 32, 35
    q2_data = [14, 17, 19, 21, 23, 23, 26, 28, 30, 32, 35]
    assert len(q2_data) == 11
    assert max(q2_data) - min(q2_data) == 21
    assert exact_median(q2_data) == 23

    # Q3: Pie chart of 180 students: Football 40%, Basketball 25%, Badminton 20%, Swimming 15%
    assert 40 + 25 + 20 + 15 == 100
    assert Fraction(25, 100) * 360 == 90
    assert Fraction(15, 100) * 180 == 27

    # Q4: Histogram frequencies 4, 9, 12, 10, 5 -> total 40, top 2 intervals = 15 -> 37.5%
    q4_freqs = [4, 9, 12, 10, 5]
    q4_total = sum(q4_freqs)
    q4_top2_pct = Fraction(10 + 5, q4_total) * 100
    assert q4_total == 40
    assert q4_top2_pct == Fraction(75, 2)  # 37.5%

    # Q5: Data [12, 15, 18, 15, 20, 14, 15, 19] -> mean = 16, median = 15, mode = 15
    q5_data = [12, 15, 18, 15, 20, 14, 15, 19]
    assert exact_mean(q5_data) == 16
    assert exact_median(q5_data) == 15
    assert exact_mode(q5_data) == [15]

    # Q6: 4 scores [76, 82, 79, 85], want 5-test mean = 82 -> 5th score = 88
    q6_first4 = [76, 82, 79, 85]
    q6_fifth = 5 * 82 - sum(q6_first4)
    assert q6_fifth == 88
    assert exact_mean(q6_first4 + [q6_fifth]) == 82

    # Q7: Frequency table (siblings of 20 students): 0(3), 1(8), 2(6), 3(3) -> mean = 1.45, median = 1
    q7_data = [0] * 3 + [1] * 8 + [2] * 6 + [3] * 3
    assert len(q7_data) == 20
    assert exact_mean(q7_data) == Fraction(29, 20)  # 1.45
    assert exact_median(q7_data) == 1

    # Q8: Combined mean: 30 students mean 72 + 20 students mean 82 -> 76
    q8_comb = Fraction(30 * 72 + 20 * 82, 30 + 20)
    assert q8_comb == 76

    # Q9: 10 students mean 68, misrecorded 84 as 64 -> true mean = 70
    q9_wrong_sum = 10 * 68
    q9_true_sum = q9_wrong_sum - 64 + 84
    assert Fraction(q9_true_sum, 10) == 70

    # Q10: Sorted 5 numbers [10, 14, x, 22, 26], mean == median -> x = 18
    q10_x = Fraction(10 + 14 + 22 + 26, 4)
    assert q10_x == 18
    q10_data = [10, 14, int(q10_x), 22, 26]
    assert q10_data == sorted(q10_data)
    assert exact_mean(q10_data) == exact_median(q10_data) == 18

    # --- Part 2: Q11 - Q20 ---
    # Q11: Sorted 7 numbers [12, 15, 18, 21, 25, 29, 34] -> Q1=15, Q2=21, Q3=29, IQR=14
    q11_data = [12, 15, 18, 21, 25, 29, 34]
    q11_qs = (exact_quartile(q11_data, 1), exact_quartile(q11_data, 2), exact_quartile(q11_data, 3))
    assert q11_qs == (15, 21, 29)
    assert half_split_quartiles(q11_data) == q11_qs
    assert q11_qs[2] - q11_qs[0] == 14

    # Q12: Unsorted 11 scores -> sorted [35, 39, 41, 45, 48, 50, 54, 58, 62, 66, 70]
    q12_data = [48, 35, 62, 54, 41, 70, 58, 45, 66, 50, 39]
    assert len(q12_data) == 11
    q12_qs = (exact_quartile(q12_data, 1), exact_quartile(q12_data, 2), exact_quartile(q12_data, 3))
    assert min(q12_data) == 35 and max(q12_data) == 70
    assert q12_qs == (41, 50, 62)
    assert half_split_quartiles(q12_data) == q12_qs

    # Q13: Sorted 9 prices [18, 20, 24, 26, 30, 32, 36, 40, 45] -> Q1=22, Q2=30, Q3=38
    q13_data = [18, 20, 24, 26, 30, 32, 36, 40, 45]
    assert len(q13_data) == 9
    q13_qs = (exact_quartile(q13_data, 1), exact_quartile(q13_data, 2), exact_quartile(q13_data, 3))
    assert q13_qs == (22, 30, 38)
    assert half_split_quartiles(q13_data) == q13_qs

    # Q14: Unsorted 13 weights -> sorted [120, 125, 130, 135, 140, 145, 150, 155, 160, 165, 170, 175, 180]
    q14_data = [150, 120, 165, 135, 140, 180, 125, 155, 145, 170, 130, 160, 175]
    assert len(q14_data) == 13
    q14_qs = (exact_quartile(q14_data, 1), exact_quartile(q14_data, 2), exact_quartile(q14_data, 3))
    assert q14_qs == (Fraction(265, 2), 150, Fraction(335, 2))  # 132.5, 150, 167.5
    assert half_split_quartiles(q14_data) == q14_qs
    assert max(q14_data) - min(q14_data) == 60

    # Q15: Stem-and-leaf 15 scores -> Q1=58, Q2=67, Q3=76, IQR=18
    q15_data = [52, 54, 56, 58, 60, 63, 65, 67, 69, 71, 74, 76, 78, 80, 85]
    assert len(q15_data) == 15
    q15_qs = (exact_quartile(q15_data, 1), exact_quartile(q15_data, 2), exact_quartile(q15_data, 3))
    assert q15_qs == (58, 67, 76)
    assert half_split_quartiles(q15_data) == q15_qs
    assert q15_qs[2] - q15_qs[0] == 18

    # Q16: Box plot 80 students, Min=32, Q1=48, Q2=60, Q3=74, Max=92 -> >=48 is 60, 48..74 is 40
    assert Fraction(3, 4) * 80 == 60
    assert Fraction(1, 2) * 80 == 40

    # Q17: Box plot Min=15, Q1=28, Q2=34, Q3=52, Max=60 -> widths 13, 6, 18, 8
    q17_widths = [28 - 15, 34 - 28, 52 - 34, 60 - 52]
    assert q17_widths == [13, 6, 18, 8]
    assert min(q17_widths) == 6   # Q1 to Q2 (28 to 34) most concentrated
    assert max(q17_widths) == 18  # Q2 to Q3 (34 to 52) most spread

    # Q18: Compare Class A (Q1=55, Q2=68, Q3=75) vs Class B (Q1=50, Q2=64, Q3=82)
    assert 68 - 64 == 4
    assert (75 - 55) == 20 and (82 - 50) == 32
    assert 20 < 32  # Class A is more consistent

    # Q19: Sorted 7 numbers [10, a, 18, 22, 26, b, 38], Q1=15, IQR=16 -> a=15, b=31, a+b=46
    q19_a = 15
    q19_b = 15 + 16
    q19_data = [10, q19_a, 18, 22, 26, q19_b, 38]
    assert q19_data == sorted(q19_data)
    assert exact_quartile(q19_data, 1) == 15
    assert exact_quartile(q19_data, 3) - exact_quartile(q19_data, 1) == 16
    assert q19_a + q19_b == 46

    # Q20: Sorted 7 numbers [12, 16, 20, m, 28, 32, k], Q2=24, mean=24 -> m=24, k=36, Range=24, IQR=16
    q20_m = 24
    q20_k = 7 * 24 - (12 + 16 + 20 + q20_m + 28 + 32)
    q20_data = [12, 16, 20, q20_m, 28, 32, q20_k]
    assert q20_k == 36
    assert q20_data == sorted(q20_data)
    assert exact_quartile(q20_data, 2) == 24
    assert exact_mean(q20_data) == 24
    assert max(q20_data) - min(q20_data) == 24
    assert exact_quartile(q20_data, 3) - exact_quartile(q20_data, 1) == 16


# ==============================================================================
# 2. INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE, ZERO OVERLAPPING LABELS)
# ==============================================================================
SVG_DOT_HISTOGRAM = """
<svg viewBox="0 0 640 205" width="100%" height="192" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="201" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- Center Divider -->
  <line x1="316" y1="14" x2="316" y2="190" stroke="#E2E8F0" stroke-width="1.4" stroke-dasharray="4,4"/>

  <!-- ================= LEFT PANEL: DOT PLOT ================= -->
  <text x="158" y="24" text-anchor="middle" font-size="12.5" font-weight="800" fill="#BE3B78">แผนภาพจุด (Dot Plot)</text>
  <text x="158" y="39" text-anchor="middle" font-size="9.5" fill="#64748B">คะแนนสอบย่อยของนักเรียน 12 คน (เต็ม 10 คะแนน)</text>

  <!-- Number line -->
  <line x1="28" y1="154" x2="290" y2="154" stroke="#334155" stroke-width="1.8"/>
  <polygon points="290,154 283,150 283,158" fill="#334155"/>

  <!-- Ticks and numbers: 5, 6, 7, 8, 9, 10 at x = 52, 92, 132, 172, 212, 252 -->
  <g font-size="10.5" font-weight="700" fill="#334155" text-anchor="middle">
    <line x1="52" y1="150" x2="52" y2="158" stroke="#334155" stroke-width="1.4"/>
    <text x="52" y="170">5</text>
    <line x1="92" y1="150" x2="92" y2="158" stroke="#334155" stroke-width="1.4"/>
    <text x="92" y="170">6</text>
    <line x1="132" y1="150" x2="132" y2="158" stroke="#334155" stroke-width="1.4"/>
    <text x="132" y="170">7</text>
    <line x1="172" y1="150" x2="172" y2="158" stroke="#334155" stroke-width="1.4"/>
    <text x="172" y="170">8</text>
    <line x1="212" y1="150" x2="212" y2="158" stroke="#334155" stroke-width="1.4"/>
    <text x="212" y="170">9</text>
    <line x1="252" y1="150" x2="252" y2="158" stroke="#334155" stroke-width="1.4"/>
    <text x="252" y="170">10</text>
  </g>
  <text x="158" y="188" text-anchor="middle" font-size="9.5" font-weight="700" fill="#475569">คะแนน (1 จุด = นักเรียน 1 คน)</text>

  <!-- Dots (stacked upward y = 138, 122, 106, 90) -->
  <!-- 5: 1 dot -->
  <circle cx="52" cy="138" r="5.5" fill="#F472B6" stroke="#BE3B78" stroke-width="1.2"/>
  <!-- 6: 2 dots -->
  <circle cx="92" cy="138" r="5.5" fill="#F472B6" stroke="#BE3B78" stroke-width="1.2"/>
  <circle cx="92" cy="122" r="5.5" fill="#F472B6" stroke="#BE3B78" stroke-width="1.2"/>
  <!-- 7: 3 dots -->
  <circle cx="132" cy="138" r="5.5" fill="#F472B6" stroke="#BE3B78" stroke-width="1.2"/>
  <circle cx="132" cy="122" r="5.5" fill="#F472B6" stroke="#BE3B78" stroke-width="1.2"/>
  <circle cx="132" cy="106" r="5.5" fill="#F472B6" stroke="#BE3B78" stroke-width="1.2"/>
  <!-- 8: 4 dots (Mode highlighted) -->
  <circle cx="172" cy="138" r="5.5" fill="#E05A9A" stroke="#9D174D" stroke-width="1.3"/>
  <circle cx="172" cy="122" r="5.5" fill="#E05A9A" stroke="#9D174D" stroke-width="1.3"/>
  <circle cx="172" cy="106" r="5.5" fill="#E05A9A" stroke="#9D174D" stroke-width="1.3"/>
  <circle cx="172" cy="90" r="5.5" fill="#E05A9A" stroke="#9D174D" stroke-width="1.3"/>
  <!-- 9: 1 dot -->
  <circle cx="212" cy="138" r="5.5" fill="#F472B6" stroke="#BE3B78" stroke-width="1.2"/>
  <!-- 10: 1 dot -->
  <circle cx="252" cy="138" r="5.5" fill="#F472B6" stroke="#BE3B78" stroke-width="1.2"/>

  <!-- Callout badge for Mode -->
  <rect x="122" y="54" width="102" height="22" rx="6" fill="#FFF0F6" stroke="#F7C2DA" stroke-width="1"/>
  <text x="173" y="68.5" text-anchor="middle" font-size="9.5" font-weight="800" fill="#BE3B78">ฐานนิยม = 8 (มากสุด)</text>
  <line x1="172" y1="76" x2="172" y2="83" stroke="#BE3B78" stroke-width="1.2"/>

  <!-- ================= RIGHT PANEL: HISTOGRAM ================= -->
  <text x="480" y="24" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1D6FA5">ฮิสโทแกรม (Histogram)</text>
  <text x="480" y="39" text-anchor="middle" font-size="9.5" fill="#64748B">แท่งติดกัน ไม่มีช่องว่าง แสดงความถี่ของข้อมูลเป็นช่วง</text>

  <!-- Gridlines (y = 154 is 0, scale 10px per 1 person -> 2=134, 4=114, 6=94, 8=74, 10=54) -->
  <g stroke="#E2E8F0" stroke-width="1" stroke-dasharray="3,3">
    <line x1="362" y1="134" x2="612" y2="134"/>
    <line x1="362" y1="114" x2="612" y2="114"/>
    <line x1="362" y1="94" x2="612" y2="94"/>
    <line x1="362" y1="74" x2="612" y2="74"/>
    <line x1="362" y1="54" x2="612" y2="54"/>
  </g>

  <!-- Y-axis & X-axis -->
  <line x1="362" y1="48" x2="362" y2="154" stroke="#334155" stroke-width="1.6"/>
  <line x1="362" y1="154" x2="616" y2="154" stroke="#334155" stroke-width="1.6"/>

  <!-- Y-axis labels -->
  <g font-size="9.5" font-weight="700" fill="#475569" text-anchor="end">
    <text x="356" y="157">0</text>
    <text x="356" y="137">2</text>
    <text x="356" y="117">4</text>
    <text x="356" y="97">6</text>
    <text x="356" y="77">8</text>
    <text x="356" y="57">10</text>
  </g>
  <text x="334" y="104" text-anchor="middle" font-size="9.5" font-weight="700" fill="#475569" transform="rotate(-90 334 104)">ความถี่ (คน)</text>

  <!-- 5 touching bars: width 44px each starting at x = 374 -->
  <!-- Bar 1 (40-49): freq 3 -> h=30, y=124 -->
  <rect x="374" y="124" width="44" height="30" fill="#BAE6FD" stroke="#1D6FA5" stroke-width="1.3"/>
  <text x="396" y="119" text-anchor="middle" font-size="9.5" font-weight="800" fill="#1D6FA5">3</text>

  <!-- Bar 2 (50-59): freq 6 -> h=60, y=94 -->
  <rect x="418" y="94" width="44" height="60" fill="#7DD3FC" stroke="#1D6FA5" stroke-width="1.3"/>
  <text x="440" y="89" text-anchor="middle" font-size="9.5" font-weight="800" fill="#1D6FA5">6</text>

  <!-- Bar 3 (60-69): freq 9 -> h=90, y=64 (Peak bar in Pastel Pink) -->
  <rect x="462" y="64" width="44" height="90" fill="#F9A8D4" stroke="#BE3B78" stroke-width="1.4"/>
  <text x="484" y="59" text-anchor="middle" font-size="9.5" font-weight="800" fill="#BE3B78">9</text>

  <!-- Bar 4 (70-79): freq 7 -> h=70, y=84 -->
  <rect x="506" y="84" width="44" height="70" fill="#7DD3FC" stroke="#1D6FA5" stroke-width="1.3"/>
  <text x="528" y="79" text-anchor="middle" font-size="9.5" font-weight="800" fill="#1D6FA5">7</text>

  <!-- Bar 5 (80-89): freq 4 -> h=40, y=114 -->
  <rect x="550" y="114" width="44" height="40" fill="#BAE6FD" stroke="#1D6FA5" stroke-width="1.3"/>
  <text x="572" y="109" text-anchor="middle" font-size="9.5" font-weight="800" fill="#1D6FA5">4</text>

  <!-- X-axis interval labels -->
  <g font-size="9.2" font-weight="700" fill="#334155" text-anchor="middle">
    <text x="396" y="169">40–49</text>
    <text x="440" y="169">50–59</text>
    <text x="484" y="169">60–69</text>
    <text x="528" y="169">70–79</text>
    <text x="572" y="169">80–89</text>
  </g>
  <text x="484" y="188" text-anchor="middle" font-size="9.5" font-weight="700" fill="#475569">ช่วงคะแนนสอบ (คะแนน)</text>
</svg>
"""


SVG_BOX_PLOT = """
<svg viewBox="0 0 640 215" width="100%" height="202" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="211" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- Title -->
  <text x="320" y="22" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1D6FA5">โครงสร้างของแผนภาพกล่อง (Box Plot) แบ่งข้อมูลเป็น 4 ช่วง ช่วงละ 25%</text>

  <!-- Scale mapping: score 10 -> x=50, score 90 -> x=590 (width = 540px for 80 units => 6.75 px/unit)
       Min=20 -> x=117.5
       Q1=35  -> x=218.75
       Q2=50  -> x=320.0
       Q3=70  -> x=455.0
       Max=85 -> x=556.25
  -->

  <!-- Top 25% Segment Pills & Brackets -->
  <!-- Segment 1: 117.5 to 218.75 (mid 168.1) -->
  <path d="M 119,60 L 119,52 L 217,52 L 217,60" fill="none" stroke="#3B9EE3" stroke-width="1.3"/>
  <rect x="148" y="34" width="40" height="16" rx="5" fill="#EFF8FF" stroke="#BAE0FA" stroke-width="1"/>
  <text x="168" y="45.5" text-anchor="middle" font-size="9.8" font-weight="800" fill="#1D6FA5">25%</text>

  <!-- Segment 2: 218.75 to 320 (mid 269.4) -->
  <path d="M 221,60 L 221,52 L 318,52 L 318,60" fill="none" stroke="#3B9EE3" stroke-width="1.3"/>
  <rect x="249" y="34" width="40" height="16" rx="5" fill="#EFF8FF" stroke="#BAE0FA" stroke-width="1"/>
  <text x="269" y="45.5" text-anchor="middle" font-size="9.8" font-weight="800" fill="#1D6FA5">25%</text>

  <!-- Segment 3: 320 to 455 (mid 387.5) -->
  <path d="M 322,60 L 322,52 L 453,52 L 453,60" fill="none" stroke="#E05A9A" stroke-width="1.3"/>
  <rect x="367" y="34" width="40" height="16" rx="5" fill="#FFF0F6" stroke="#F7C2DA" stroke-width="1"/>
  <text x="387" y="45.5" text-anchor="middle" font-size="9.8" font-weight="800" fill="#BE3B78">25%</text>

  <!-- Segment 4: 455 to 556.25 (mid 505.6) -->
  <path d="M 457,60 L 457,52 L 554,52 L 554,60" fill="none" stroke="#E05A9A" stroke-width="1.3"/>
  <rect x="486" y="34" width="40" height="16" rx="5" fill="#FFF0F6" stroke="#F7C2DA" stroke-width="1"/>
  <text x="506" y="45.5" text-anchor="middle" font-size="9.8" font-weight="800" fill="#BE3B78">25%</text>

  <!-- Vertical dashed guide lines to number line -->
  <g stroke="#CBD5E1" stroke-width="1.1" stroke-dasharray="3,3">
    <line x1="117.5" y1="104" x2="117.5" y2="148"/>
    <line x1="218.75" y1="114" x2="218.75" y2="148"/>
    <line x1="320" y1="114" x2="320" y2="148"/>
    <line x1="455" y1="114" x2="455" y2="148"/>
    <line x1="556.25" y1="104" x2="556.25" y2="148"/>
  </g>

  <!-- Whiskers -->
  <line x1="117.5" y1="90" x2="218.75" y2="90" stroke="#1D6FA5" stroke-width="2.4"/>
  <line x1="455" y1="90" x2="556.25" y2="90" stroke="#BE3B78" stroke-width="2.4"/>
  <!-- Whisker end caps -->
  <line x1="117.5" y1="77" x2="117.5" y2="103" stroke="#1D6FA5" stroke-width="2.4"/>
  <line x1="556.25" y1="77" x2="556.25" y2="103" stroke="#BE3B78" stroke-width="2.4"/>
  <circle cx="117.5" cy="90" r="3.8" fill="#1D6FA5"/>
  <circle cx="556.25" cy="90" r="3.8" fill="#BE3B78"/>

  <!-- Box: Left Half (Q1 to Q2) Pastel Sky-Blue, Right Half (Q2 to Q3) Pastel Pink -->
  <rect x="218.75" y="68" width="101.25" height="44" fill="#DCEEFF" stroke="#1D6FA5" stroke-width="2"/>
  <rect x="320" y="68" width="135" height="44" fill="#FFE4F0" stroke="#E05A9A" stroke-width="2"/>

  <!-- Median (Q2) bold vertical line -->
  <line x1="320" y1="65" x2="320" y2="115" stroke="#9D174D" stroke-width="3.2"/>

  <!-- Labels for the 5-number summary just above the number line -->
  <g font-size="9.8" font-weight="800" text-anchor="middle">
    <rect x="85" y="121" width="65" height="17" rx="4" fill="#EFF8FF"/>
    <text x="117.5" y="133" fill="#1D6FA5">ต่ำสุด (20)</text>

    <rect x="193" y="121" width="52" height="17" rx="4" fill="#EFF8FF"/>
    <text x="219" y="133" fill="#1D6FA5">Q₁ (35)</text>

    <rect x="284" y="121" width="72" height="17" rx="4" fill="#FFF0F6"/>
    <text x="320" y="133" fill="#9D174D">Q₂=Med (50)</text>

    <rect x="429" y="121" width="52" height="17" rx="4" fill="#FFF0F6"/>
    <text x="455" y="133" fill="#BE3B78">Q₃ (70)</text>

    <rect x="524" y="121" width="65" height="17" rx="4" fill="#FFF0F6"/>
    <text x="556.5" y="133" fill="#BE3B78">สูงสุด (85)</text>
  </g>

  <!-- Number line -->
  <line x1="36" y1="150" x2="606" y2="150" stroke="#334155" stroke-width="1.8"/>
  <polygon points="606,150 599,146 599,154" fill="#334155"/>

  <!-- Ticks every 10 from 10 to 90 -->
  <g font-size="9.5" font-weight="700" fill="#475569" text-anchor="middle">
    <line x1="50" y1="146" x2="50" y2="154" stroke="#334155" stroke-width="1.3"/><text x="50" y="166">10</text>
    <line x1="117.5" y1="146" x2="117.5" y2="154" stroke="#334155" stroke-width="1.3"/><text x="117.5" y="166">20</text>
    <line x1="185" y1="146" x2="185" y2="154" stroke="#334155" stroke-width="1.3"/><text x="185" y="166">30</text>
    <line x1="252.5" y1="146" x2="252.5" y2="154" stroke="#334155" stroke-width="1.3"/><text x="252.5" y="166">40</text>
    <line x1="320" y1="146" x2="320" y2="154" stroke="#334155" stroke-width="1.3"/><text x="320" y="166">50</text>
    <line x1="387.5" y1="146" x2="387.5" y2="154" stroke="#334155" stroke-width="1.3"/><text x="387.5" y="166">60</text>
    <line x1="455" y1="146" x2="455" y2="154" stroke="#334155" stroke-width="1.3"/><text x="455" y="166">70</text>
    <line x1="522.5" y1="146" x2="522.5" y2="154" stroke="#334155" stroke-width="1.3"/><text x="522.5" y="166">80</text>
    <line x1="590" y1="146" x2="590" y2="154" stroke="#334155" stroke-width="1.3"/><text x="590" y="166">90</text>
  </g>

  <!-- Bottom summary pills for IQR & Range -->
  <rect x="64" y="178" width="248" height="24" rx="7" fill="#EFF8FF" stroke="#BAE0FA" stroke-width="1"/>
  <text x="188" y="193.5" text-anchor="middle" font-size="10" font-weight="800" fill="#1D6FA5">พิสัยระหว่างควอร์ไทล์ (IQR) = Q₃ − Q₁ = 35 (ช่วงกลาง 50%)</text>

  <rect x="328" y="178" width="248" height="24" rx="7" fill="#FFF0F6" stroke="#F7C2DA" stroke-width="1"/>
  <text x="452" y="193.5" text-anchor="middle" font-size="10" font-weight="800" fill="#BE3B78">พิสัย (Range) = สูงสุด − ต่ำสุด = 85 − 20 = 65</text>
</svg>
"""


# ==============================================================================
# 3. CHAPTER SPECIFICATION
# ==============================================================================
SPEC = {
    "chapter_no": "20",
    "kicker": "คณิตศาสตร์ ม.ต้น · บทที่ 20",
    "title_main": "สถิติ",
    "title_accent": "(Statistics)",
    "subtitle": "การนำเสนอข้อมูลด้วยแผนภาพจุด แผนภาพต้น–ใบ ฮิสโทแกรม และแผนภูมิวงกลม การหาค่ากลางของข้อมูล ได้แก่ ค่าเฉลี่ยเลขคณิต มัธยฐาน ฐานนิยม และค่าเฉลี่ยรวม รวมถึงการหาควอร์ไทล์ (Q₁, Q₂, Q₃) การสร้างและแปลความหมายแผนภาพกล่อง (Box Plot) พร้อมแบบฝึกหัด 20 ข้อและเฉลยละเอียด",
    "parts": [
        # ======================================================================
        # PART 1
        # ======================================================================
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "การนำเสนอข้อมูลและค่ากลางของข้อมูล",
            "toc_desc": "แผนภาพจุด แผนภาพต้น–ใบ ฮิสโทแกรม แผนภูมิวงกลม ค่าเฉลี่ยเลขคณิต มัธยฐาน ฐานนิยม และค่าเฉลี่ยรวม",
            "theory_pages": [
                {
                    "title": "การนำเสนอข้อมูลทางสถิติ",
                    "toc_title": "1.1 การนำเสนอข้อมูล (แผนภาพจุด, ต้น–ใบ, ฮิสโทแกรม, วงกลม)",
                    "toc_desc": "เปรียบเทียบวิธีนำเสนอข้อมูลทั้ง 4 แบบ พร้อมแผนภาพประกอบและการคำนวณมุมแผนภูมิวงกลม",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
                      <h2 class="ch-title">การนำเสนอข้อมูลทางสถิติ</h2>
                      <p class="ch-lead">การนำเสนอข้อมูลด้วยแผนภาพช่วยให้เห็นภาพรวม การกระจุกตัว ค่าสูงสุด–ต่ำสุด และสัดส่วนของข้อมูลได้ทันทีโดยไม่ต้องไล่อ่านตัวเลขทีละตัว</p>
                    </div>

                    {SVG_DOT_HISTOGRAM}

                    <div class="sub-h3">สรุปรูปแบบการนำเสนอข้อมูลที่ออกสอบ ม.ต้น บ่อย</div>
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th style="width:23%;">รูปแบบแผนภาพ</th>
                          <th style="width:41%;">ลักษณะสำคัญและวิธีอ่าน</th>
                          <th style="width:36%;">ข้อควรสังเกต / สูตรที่ใช้</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>1. แผนภาพจุด</b><br>(Dot Plot)</td>
                          <td>วางจุดเหนือเส้นจำนวนตามค่าข้อมูลจริง 1 จุดแทนข้อมูล 1 ตัว เห็นความถี่และการกระจุกตัวชัดเจน</td>
                          <td>เหมาะกับข้อมูลที่มีจำนวนไม่มากและช่วงค่าไม่กว้าง ฐานนิยมคือคอลัมน์ที่มีจุดสูงที่สุด</td>
                        </tr>
                        <tr>
                          <td><b>2. แผนภาพต้น–ใบ</b><br>(Stem-and-Leaf)</td>
                          <td>แยกตัวเลขเป็นส่วน <b>ต้น</b> (หลักสิบ/ร้อย) และส่วน <b>ใบ</b> (หลักหน่วย) เรียงใบจากน้อยไปมาก</td>
                          <td><b>ข้อดี:</b> เก็บค่าข้อมูลจริงครบทุกตัว ทำให้หาพิสัยและมัธยฐานได้ทันที (ต้องดูสัญลักษณ์กำกับเสมอ)</td>
                        </tr>
                        <tr>
                          <td><b>3. ฮิสโทแกรม</b><br>(Histogram)</td>
                          <td>แผนภูมิแท่งที่<b>แท่งติดกันไม่มีช่องว่าง</b> แกนนอนเป็นช่วงข้อมูลต่อเนื่อง แกนตั้งเป็นความถี่</td>
                          <td>จำนวนข้อมูลทั้งหมด = ผลรวมความสูง (ความถี่) ของทุกแท่งรวมกัน</td>
                        </tr>
                        <tr>
                          <td><b>4. แผนภูมิวงกลม</b><br>(Pie Chart)</td>
                          <td>แบ่งวงกลม 360° เป็นส่วนย่อยตามสัดส่วนหรือร้อยละของข้อมูลแต่ละประเภท</td>
                          <td>มุมที่จุดศูนย์กลาง = {m(frac("ความถี่", "ทั้งหมด") + " × 360°")}<br>และ ร้อยละ = {m(frac("ความถี่", "ทั้งหมด") + " × 100%")}</td>
                        </tr>
                      </tbody>
                    </table>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 1 · การคำนวณแผนภูมิวงกลม</div>
                      <p>สำรวจวิชาที่นักเรียน ม.ต้น จำนวน <b>120 คน</b> ชื่นชอบมากที่สุด พบว่ามีนักเรียนชอบวิชาคณิตศาสตร์ <b>30 คน</b> หากนำเสนอด้วยแผนภูมิวงกลม ส่วนที่แทนวิชาคณิตศาสตร์จะมีขนาดมุมที่จุดศูนย์กลางกี่องศา และคิดเป็นร้อยละเท่าใด</p>
                      <p><b>วิธีคิด:</b> มุมที่จุดศูนย์กลาง = {m(frac("30", "120") + " × 360° = " + frac("1", "4") + " × 360° = 90°")} &nbsp;|&nbsp; คิดเป็นร้อยละ = {m(frac("30", "120") + " × 100% = 25%")}</p>
                    </div>
                    """,
                },
                {
                    "title": "ค่ากลางของข้อมูลและค่าเฉลี่ยรวม",
                    "toc_title": "1.2 ค่ากลางของข้อมูล (ค่าเฉลี่ย มัธยฐาน ฐานนิยม และค่าเฉลี่ยรวม)",
                    "toc_desc": "สูตรและวิธีหาค่าเฉลี่ยเลขคณิต มัธยฐาน (จำนวนคู่/คี่) ฐานนิยม ค่าเฉลี่ยรวม และการเลือกใช้ค่ากลาง",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 1 · หน้า 2/2</div>
                      <h2 class="ch-title">ค่ากลางของข้อมูล (Measures of Central Tendency)</h2>
                      <p class="ch-lead">ค่ากลางคือตัวแทนของข้อมูลทั้งชุด ในระดับ ม.ต้น เราใช้ค่ากลาง 3 ชนิดหลัก ได้แก่ ค่าเฉลี่ยเลขคณิต มัธยฐาน และฐานนิยม</p>
                    </div>

                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">1. ค่าเฉลี่ยเลขคณิต (x̄)</span>
                        <div class="mr-title">นำข้อมูลทุกตัวมาบวกกันแล้วหารด้วยจำนวนทั้งหมด</div>
                        <p>• ข้อมูลไม่แจกแจงความถี่: {m("x̄ = " + frac("ผลรวมของข้อมูลทุกตัว", "จำนวนข้อมูลทั้งหมด (N)"))}<br>
                        • ตารางแจกแจงความถี่: {m("x̄ = " + frac("Σ(f × x)", "Σf"))}<br>
                        • <b>ค่าเฉลี่ยรวม:</b> {m("x̄<sub>รวม</sub> = " + frac("n₁x̄₁ + n₂x̄₂ + ...", "n₁ + n₂ + ..."))}</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">2. มัธยฐาน (Median) & 3. ฐานนิยม (Mode)</span>
                        <div class="mr-title">ต้องเรียงข้อมูลจากน้อยไปมากก่อนหามัธยฐานเสมอ</div>
                        <p>• <b>ตำแหน่งมัธยฐาน</b> = {m(frac("N + 1", "2"))}<br>
                        &nbsp;&nbsp;– ถ้า N เป็นจำนวนคี่ → คือข้อมูลตัวตรงกลางพอดี<br>
                        &nbsp;&nbsp;– ถ้า N เป็นจำนวนคู่ → นำข้อมูล 2 ตัวกลางมาบวกกันหาร 2<br>
                        • <b>ฐานนิยม</b> = ข้อมูลที่มีความถี่สูงสุด (ซ้ำบ่อยที่สุด)</p>
                      </div>
                    </div>

                    <div class="tip-card">
                      <div class="tip-title">เลือกใช้ค่ากลางแบบไหนให้เหมาะสม</div>
                      <p>• ใช้ <b>ค่าเฉลี่ยเลขคณิต</b> เมื่อข้อมูลกระจายสม่ำเสมอ ไม่มีค่าที่สูงหรือต่ำผิดปกติ<br>
                      • ใช้ <b>มัธยฐาน</b> เมื่อข้อมูลมีค่านอกเกณฑ์ (ค่าที่สูงหรือต่ำกว่ากลุ่มมากๆ) เพราะค่าเฉลี่ยจะถูกดึงให้คลาดเคลื่อน<br>
                      • ใช้ <b>ฐานนิยม</b> เมื่อเป็นข้อมูลเชิงคุณภาพ เช่น ไซส์เสื้อ สีที่ชอบ หรือต้องการทราบค่าที่พบบ่อยที่สุด</p>
                    </div>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 2 · หาค่ากลางทั้ง 3 ชนิด</div>
                      <p>กำหนดคะแนนสอบของนักเรียน 6 คน ได้แก่ <b>12, 8, 16, 6, 8, 10</b> จงหาค่าเฉลี่ยเลขคณิต มัธยฐาน และฐานนิยม</p>
                      <p><b>วิธีทำ:</b> เรียงข้อมูลจากน้อยไปมากได้ <b>6, 8, 8, 10, 12, 16</b> (N = 6)<br>
                      • ค่าเฉลี่ยเลขคณิต = {m(frac("6 + 8 + 8 + 10 + 12 + 16", "6") + " = " + frac("60", "6") + " = 10")}<br>
                      • มัธยฐานอยู่ที่ตำแหน่ง {m(frac("6 + 1", "2") + " = 3.5")} → นำตัวที่ 3 และ 4 เฉลี่ยกัน = {m(frac("8 + 10", "2") + " = 9")}<br>
                      • ฐานนิยม = <b>8</b> (มีความถี่สูงสุดคือ 2 ครั้ง)</p>
                    </div>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 3 · ค่าเฉลี่ยเลขคณิตรวม</div>
                      <p>ห้อง ม.3/1 มีนักเรียน <b>25 คน</b> ได้คะแนนเฉลี่ย <b>70 คะแนน</b> และห้อง ม.3/2 มีนักเรียน <b>15 คน</b> ได้คะแนนเฉลี่ย <b>78 คะแนน</b> จงหาคะแนนเฉลี่ยรวมของนักเรียนทั้งสองห้อง</p>
                      <p><b>วิธีทำ:</b> {m("x̄<sub>รวม</sub> = " + frac("(25 × 70) + (15 × 78)", "25 + 15") + " = " + frac("1,750 + 1,170", "40") + " = " + frac("2,920", "40") + " = 73")} คะแนน</p>
                    </div>

                    <div class="tip-card" style="background:#FFF5FA; border-left-color:#E05A9A;">
                      <div class="tip-title" style="color:#BE3B78;">ข้อควรระวังในการหาค่าเฉลี่ยรวม</div>
                      <p>ห้ามนำค่าเฉลี่ยของทั้งสองห้องมาบวกกันแล้วหาร 2 โดยตรง (เช่น {m(frac("70 + 78", "2") + " = 74")} ผิด) เว้นแต่ทั้งสองกลุ่มจะมีจำนวนสมาชิกเท่ากันเท่านั้น</p>
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 1,
                    "tag": "พื้นฐาน · แผนภาพจุด",
                    "body": "จากแผนภาพจุดแสดงคะแนนสอบย่อยของนักเรียน 10 คน (เต็ม 10 คะแนน) อ่านค่าข้อมูลเรียงจากน้อยไปมากได้ดังนี้: 4, 5, 6, 6, 7, 7, 7, 8, 8, 9 จงหาฐานนิยมของคะแนนสอบชุดนี้ และจำนวนนักเรียนที่ได้คะแนนตั้งแต่ 7 คะแนนขึ้นไป",
                    "short_ans": "ฐานนิยม 7 คะแนน, 6 คน",
                    "sol_html": (
                        "<p>• คะแนนที่ปรากฏซ้ำมากที่สุดคือ <b>7 คะแนน</b> (มีจุดซ้อนกัน 3 จุด) ดังนั้น ฐานนิยม = <b>7 คะแนน</b><br>"
                        "• คะแนนตั้งแต่ 7 คะแนนขึ้นไป ได้แก่ 7, 7, 7, 8, 8, 9 นับได้ทั้งหมด <b>6 คน</b></p>"
                    ),
                },
                {
                    "num": 2,
                    "tag": "พื้นฐาน · แผนภาพต้น–ใบ",
                    "body": "แผนภาพต้น–ใบแสดงคะแนนสอบของนักเรียน 11 คน (สัญลักษณ์ 1 | 4 แทน 14 คะแนน) เป็นดังนี้:<br>ต้น 1 | ใบ 4, 7, 9<br>ต้น 2 | ใบ 1, 3, 3, 6, 8<br>ต้น 3 | ใบ 0, 2, 5<br>จงหาพิสัย (ค่าสูงสุด − ค่าต่ำสุด) และมัธยฐานของคะแนนสอบชุดนี้",
                    "short_ans": "พิสัย 21 คะแนน, มัธยฐาน 23 คะแนน",
                    "sol_html": (
                        "<p>• ข้อมูลเรียงจากน้อยไปมากคือ 14, 17, 19, 21, 23, 23, 26, 28, 30, 32, 35 (N = 11)<br>"
                        "• พิสัย = ค่าสูงสุด − ค่าต่ำสุด = 35 − 14 = <b>21 คะแนน</b><br>"
                        f"• ตำแหน่งมัธยฐาน = {frac('11 + 1', '2')} = ตัวที่ 6 ซึ่งตรงกับ <b>23 คะแนน</b></p>"
                    ),
                },
                {
                    "num": 3,
                    "tag": "พื้นฐาน · แผนภูมิวงกลม",
                    "body": "จากการสำรวจกีฬาที่นักเรียน 180 คนชื่นชอบ นำเสนอด้วยแผนภูมิวงกลมได้สัดส่วนดังนี้: ฟุตบอล 40%, บาสเกตบอล 25%, แบดมินตัน 20% และว่ายน้ำ 15% จงหาขนาดมุมที่จุดศูนย์กลางของส่วนที่แทนกีฬาบาสเกตบอล และจำนวนนักเรียนที่ชอบกีฬาว่ายน้ำ",
                    "short_ans": "90°, 27 คน",
                    "sol_html": (
                        f"<p>• มุมที่จุดศูนย์กลางของบาสเกตบอล = {frac('25', '100')} × 360° = {frac('1', '4')} × 360° = <b>90°</b><br>"
                        f"• จำนวนนักเรียนที่ชอบว่ายน้ำ = {frac('15', '100')} × 180 = {frac('2,700', '100')} = <b>27 คน</b></p>"
                    ),
                },
                {
                    "num": 4,
                    "tag": "พื้นฐาน · ฮิสโทแกรม",
                    "body": "ฮิสโทแกรมแสดงจำนวนชั่วโมงการอ่านหนังสือใน 1 เดือนของนักเรียนกลุ่มหนึ่ง แบ่งเป็น 5 ช่วงต่อเนื่องกัน โดยแท่งทั้ง 5 มีความถี่เรียงจากช่วงต่ำสุดไปสูงสุดคือ 4, 9, 12, 10 และ 5 คน จงหาจำนวนนักเรียนทั้งหมด และร้อยละของนักเรียนที่อยู่ใน 2 ช่วงบนสุด",
                    "short_ans": "40 คน, ร้อยละ 37.5",
                    "sol_html": (
                        "<p>• จำนวนนักเรียนทั้งหมด = 4 + 9 + 12 + 10 + 5 = <b>40 คน</b><br>"
                        "• นักเรียนที่อยู่ใน 2 ช่วงบนสุด = 10 + 5 = 15 คน<br>"
                        f"• คิดเป็นร้อยละ = {frac('15', '40')} × 100% = {frac('3', '8')} × 100% = <b>37.5%</b></p>"
                    ),
                },
                {
                    "num": 5,
                    "tag": "มาตรฐาน · ค่าเฉลี่ย มัธยฐาน ฐานนิยม",
                    "body": "กำหนดข้อมูลชุดหนึ่งมี 8 จำนวน ได้แก่ 12, 15, 18, 15, 20, 14, 15, 19 จงหาค่าเฉลี่ยเลขคณิต มัธยฐาน และฐานนิยมของข้อมูลชุดนี้",
                    "short_ans": "ค่าเฉลี่ย 16, มัธยฐาน 15, ฐานนิยม 15",
                    "sol_html": (
                        "<p>เรียงข้อมูลจากน้อยไปมากได้: 12, 14, 15, 15, 15, 18, 19, 20 (N = 8)<br>"
                        f"• ค่าเฉลี่ยเลขคณิต = {frac('12 + 14 + 15 + 15 + 15 + 18 + 19 + 20', '8')} = {frac('128', '8')} = <b>16</b><br>"
                        f"• ตำแหน่งมัธยฐาน = {frac('8 + 1', '2')} = 4.5 → เฉลี่ยตัวที่ 4 และ 5 = {frac('15 + 15', '2')} = <b>15</b><br>"
                        "• ฐานนิยม = <b>15</b> (ซ้ำมากที่สุด 3 ครั้ง)</p>"
                    ),
                },
                {
                    "num": 6,
                    "tag": "มาตรฐาน · หาค่าข้อมูลที่หายไปจากค่าเฉลี่ย",
                    "body": "ต้นกล้าสอบวิชาคณิตศาสตร์ 4 ครั้งแรกได้คะแนน 76, 82, 79 และ 85 คะแนน ถ้าต้นกล้าต้องการให้คะแนนเฉลี่ยทั้ง 5 ครั้งเท่ากับ 82 คะแนน ในการสอบครั้งที่ 5 ต้นกล้าต้องทำคะแนนให้ได้กี่คะแนน",
                    "short_ans": "88 คะแนน",
                    "sol_html": (
                        "<p>• ผลรวมคะแนนทั้ง 5 ครั้งที่ต้องการ = 5 × 82 = 410 คะแนน<br>"
                        "• ผลรวมคะแนน 4 ครั้งแรก = 76 + 82 + 79 + 85 = 322 คะแนน<br>"
                        "• คะแนนสอบครั้งที่ 5 ที่ต้องทำได้ = 410 − 322 = <b>88 คะแนน</b></p>"
                    ),
                },
                {
                    "num": 7,
                    "tag": "มาตรฐาน · ค่ากลางจากตารางแจกแจงความถี่",
                    "body": "ตารางแจกแจงความถี่แสดงจำนวนพี่น้องของนักเรียน 20 คน เป็นดังนี้: ไม่มีพี่น้อง (0 คน) จำนวน 3 คน, มี 1 คน จำนวน 8 คน, มี 2 คน จำนวน 6 คน และมี 3 คน จำนวน 3 คน จงหาค่าเฉลี่ยเลขคณิตและมัธยฐานของจำนวนพี่น้อง",
                    "short_ans": "ค่าเฉลี่ย 1.45 คน, มัธยฐาน 1 คน",
                    "sol_html": (
                        "<p>• หาผลรวม Σ(f × x) = (3 × 0) + (8 × 1) + (6 × 2) + (3 × 3) = 0 + 8 + 12 + 9 = 29<br>"
                        f"• ค่าเฉลี่ยเลขคณิต = {frac('29', '20')} = <b>1.45 คน</b><br>"
                        f"• ตำแหน่งมัธยฐาน = {frac('20 + 1', '2')} = 10.5 (เฉลี่ยตัวที่ 10 กับตัวที่ 11)<br>"
                        "• ความถี่สะสม: ค่า 0 (ตัวที่ 1–3), ค่า 1 (ตัวที่ 4–11) → ทั้งตัวที่ 10 และ 11 มีค่าเป็น 1 ดังนั้น มัธยฐาน = <b>1 คน</b></p>"
                    ),
                },
                {
                    "num": 8,
                    "tag": "มาตรฐาน · ค่าเฉลี่ยเลขคณิตรวม",
                    "body": "นักเรียนห้อง ม.3/1 จำนวน 30 คน มีคะแนนเฉลี่ยวิชาวิทยาศาสตร์เท่ากับ 72 คะแนน และนักเรียนห้อง ม.3/2 จำนวน 20 คน มีคะแนนเฉลี่ยวิชาเดียวกันเท่ากับ 82 คะแนน จงหาคะแนนเฉลี่ยรวมของนักเรียนทั้งสองห้อง",
                    "short_ans": "76 คะแนน",
                    "sol_html": (
                        "<p>• คะแนนรวมห้อง ม.3/1 = 30 × 72 = 2,160 คะแนน<br>"
                        "• คะแนนรวมห้อง ม.3/2 = 20 × 82 = 1,640 คะแนน<br>"
                        f"• คะแนนเฉลี่ยรวม = {frac('2,160 + 1,640', '30 + 20')} = {frac('3,800', '50')} = <b>76 คะแนน</b></p>"
                    ),
                },
                {
                    "num": 9,
                    "tag": "ประยุกต์ · แก้ไขข้อมูลที่บันทึกผิดพลาด",
                    "body": "คะแนนสอบของนักเรียน 10 คน มีค่าเฉลี่ยเลขคณิตเท่ากับ 68 คะแนน ต่อมาครูตรวจพบว่าบันทึกคะแนนของนักเรียนคนหนึ่งผิดพลาด โดยบันทึกเป็น 64 คะแนน ทั้งที่คะแนนจริงคือ 84 คะแนน จงหาค่าเฉลี่ยเลขคณิตที่ถูกต้องของนักเรียนกลุ่มนี้",
                    "short_ans": "70 คะแนน",
                    "sol_html": (
                        "<p>• ผลรวมคะแนนเดิม (ที่บันทึกผิด) = 10 × 68 = 680 คะแนน<br>"
                        "• ผลรวมคะแนนที่ถูกต้อง = 680 − 64 + 84 = 700 คะแนน<br>"
                        f"• ค่าเฉลี่ยเลขคณิตที่ถูกต้อง = {frac('700', '10')} = <b>70 คะแนน</b></p>"
                    ),
                },
                {
                    "num": 10,
                    "tag": "ท้าทาย · เชื่อมโยงค่าเฉลี่ยกับมัธยฐาน",
                    "body": f"ข้อมูล 5 จำนวนเรียงจากน้อยไปมากคือ 10, 14, {m('x')}, 22, 26 ถ้าข้อมูลชุดนี้มีค่าเฉลี่ยเลขคณิตเท่ากับมัธยฐาน จงหาค่าของ {m('x')} และค่าเฉลี่ยเลขคณิตของข้อมูลชุดนี้",
                    "short_ans": "x = 18, ค่าเฉลี่ย 18",
                    "sol_html": (
                        f"<p>• เนื่องจากข้อมูลเรียงแล้ว 5 ตัว มัธยฐานคือตัวที่ 3 ซึ่งเท่ากับ x<br>"
                        f"• ค่าเฉลี่ยเลขคณิต = {frac('10 + 14 + x + 22 + 26', '5')} = {frac('72 + x', '5')}<br>"
                        f"• ตั้งสมการ ค่าเฉลี่ย = มัธยฐาน: {frac('72 + x', '5')} = x → 72 + x = 5x → 4x = 72 → <b>x = 18</b><br>"
                        "• ตรวจสอบการเรียง: 10, 14, 18, 22, 26 (ถูกต้อง) และค่าเฉลี่ยเลขคณิต = <b>18</b></p>"
                    ),
                },
            ],
        },
        # ======================================================================
        # PART 2
        # ======================================================================
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "ควอร์ไทล์ (Q₁, Q₂, Q₃) และแผนภาพกล่อง (Box Plot)",
            "toc_desc": "การหาตำแหน่งและค่าควอร์ไทล์ พิสัยระหว่างควอร์ไทล์ การสร้างและแปลความหมายแผนภาพกล่อง",
            "theory_pages": [
                {
                    "title": "ควอร์ไทล์ (Quartiles : Q₁, Q₂, Q₃)",
                    "toc_title": "2.1 ควอร์ไทล์และการหาตำแหน่งควอร์ไทล์",
                    "toc_desc": "ความหมายของ Q₁, Q₂, Q₃ สูตรหาตำแหน่งควอร์ไทล์ พิสัยระหว่างควอร์ไทล์ พร้อมตัวอย่าง",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
                      <h2 class="ch-title">ควอร์ไทล์ (Quartiles : Q₁, Q₂, Q₃)</h2>
                      <p class="ch-lead">ควอร์ไทล์คือค่าที่แบ่งข้อมูลซึ่งเรียงจากน้อยไปมากแล้วออกเป็น <b>4 ส่วนเท่าๆ กัน</b> (ส่วนละ 25%) โดยมีจุดแบ่งทั้งหมด 3 จุด คือ Q₁, Q₂ และ Q₃</p>
                    </div>

                    <div class="formula-box">
                      <div class="tip-title">ขั้นตอนการหาควอร์ไทล์ (ระดับ ม.ต้น สสวท.)</div>
                      <p><b>ขั้นที่ 1:</b> เรียงข้อมูลทั้งหมด {m("N")} ตัว จากน้อยไปมากเสมอ<br>
                      <b>ขั้นที่ 2:</b> หาตำแหน่งของควอร์ไทล์ที่ {m("k")} จากสูตร &nbsp; {m("ตำแหน่งของ Q<sub>k</sub> = " + frac("k(N + 1)", "4"))} &nbsp; เมื่อ {m("k = 1, 2, 3")}<br>
                      <b>ขั้นที่ 3:</b> อ่านค่าข้อมูลตามตำแหน่งที่ได้ (ถ้าตำแหน่งเป็นจำนวนเต็มให้หยิบตัวนั้นได้เลย ถ้าลงท้ายด้วย .5 ให้นำข้อมูลสองตัวที่ขนาบข้างมาบวกกันหาร 2)</p>
                    </div>

                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">ความหมายของแต่ละจุด</span>
                        <div class="mr-title">Q₁, Q₂ และ Q₃ บอกอะไรเรา</div>
                        <p>• <b>Q₁ (ควอร์ไทล์ที่ 1):</b> มีข้อมูลน้อยกว่าหรือเท่ากับค่านี้อยู่ 25%<br>
                        • <b>Q₂ (ควอร์ไทล์ที่ 2):</b> คือ <b>มัธยฐาน</b> แบ่งครึ่งข้อมูล 50% / 50%<br>
                        • <b>Q₃ (ควอร์ไทล์ที่ 3):</b> มีข้อมูลน้อยกว่าหรือเท่ากับค่านี้อยู่ 75%</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">ค่าวัดการกระจายเบื้องต้น</span>
                        <div class="mr-title">พิสัย และ พิสัยระหว่างควอร์ไทล์</div>
                        <p>• <b>พิสัย (Range)</b> = ค่าสูงสุด − ค่าต่ำสุด<br>
                        • <b>พิสัยระหว่างควอร์ไทล์ (IQR)</b> = {m("Q₃ − Q₁")}<br>
                        (แสดงความกว้างของข้อมูลช่วงกลาง 50% หรือความยาวของกล่อง)</p>
                      </div>
                    </div>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 4 · กรณีตำแหน่งควอร์ไทล์เป็นจำนวนเต็ม (N = 11)</div>
                      <p>กำหนดข้อมูลเรียงแล้ว 11 จำนวน: <b>14, 17, 20, 22, 25, 28, 30, 33, 36, 40, 44</b> จงหา Q₁, Q₂, Q₃ และ IQR</p>
                      <p><b>วิธีทำ:</b> เนื่องจาก N + 1 = 12 จึงหารด้วย 4 ลงตัวพอดี<br>
                      • ตำแหน่ง Q₁ = {m(frac("1(12)", "4") + " = 3")} → ตัวที่ 3 คือ <b>20</b> &nbsp;|&nbsp;
                      ตำแหน่ง Q₂ = {m(frac("2(12)", "4") + " = 6")} → ตัวที่ 6 คือ <b>28</b> &nbsp;|&nbsp;
                      ตำแหน่ง Q₃ = {m(frac("3(12)", "4") + " = 9")} → ตัวที่ 9 คือ <b>36</b><br>
                      • พิสัยระหว่างควอร์ไทล์ (IQR) = Q₃ − Q₁ = 36 − 20 = <b>16</b></p>
                    </div>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 5 · กรณีตำแหน่งควอร์ไทล์ลงท้ายด้วย .5 (N = 9)</div>
                      <p>กำหนดข้อมูลเรียงแล้ว 9 จำนวน: <b>10, 12, 16, 18, 21, 24, 28, 32, 35</b> จงหา Q₁, Q₂ และ Q₃</p>
                      <p><b>วิธีทำ:</b> N + 1 = 10<br>
                      • ตำแหน่ง Q₁ = {m(frac("1(10)", "4") + " = 2.5")} → เฉลี่ยตัวที่ 2 และ 3 = {m(frac("12 + 16", "2") + " = 14")}<br>
                      • ตำแหน่ง Q₂ = {m(frac("2(10)", "4") + " = 5")} → ตัวที่ 5 คือ <b>21</b><br>
                      • ตำแหน่ง Q₃ = {m(frac("3(10)", "4") + " = 7.5")} → เฉลี่ยตัวที่ 7 และ 8 = {m(frac("28 + 32", "2") + " = 30")}</p>
                    </div>
                    """,
                },
                {
                    "title": "แผนภาพกล่อง (Box Plot) และการแปลความหมาย",
                    "toc_title": "2.2 แผนภาพกล่อง (Box Plot) และการแปลความหมายการกระจาย",
                    "toc_desc": "องค์ประกอบ 5 ค่าของแผนภาพกล่อง การแบ่งช่วงละ 25% และการเปรียบเทียบการกระจายข้อมูล",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 2 · หน้า 2/2</div>
                      <h2 class="ch-title">แผนภาพกล่อง (Box Plot) และการแปลความหมาย</h2>
                      <p class="ch-lead">แผนภาพกล่องสร้างจากค่าสำคัญ 5 ค่า ได้แก่ <b>ค่าต่ำสุด, Q₁, Q₂, Q₃ และค่าสูงสุด</b> เพื่อแสดงการกระจายและการกระจุกตัวของข้อมูลในแต่ละช่วง 25%</p>
                    </div>

                    {SVG_BOX_PLOT}

                    <div class="sub-h3">หลักการอ่านและแปลความหมายแผนภาพกล่อง (ออกสอบบ่อยมาก)</div>
                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">1. สัดส่วนจำนวนข้อมูล</span>
                        <div class="mr-title">ทุกช่วงมีจำนวนข้อมูลเท่ากันคือ 25%</div>
                        <p>• ช่วงต่ำสุดถึง Q₁ = 25% &nbsp;|&nbsp; Q₁ ถึง Q₂ = 25%<br>
                        • ช่วง Q₂ ถึง Q₃ = 25% &nbsp;|&nbsp; Q₃ ถึงสูงสุด = 25%<br>
                        • <b>ในตัวกล่อง (Q₁ ถึง Q₃)</b> มีข้อมูลอยู่ <b>50%</b> ของทั้งหมด</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">2. ความกว้างช่วงกับการกระจาย</span>
                        <div class="mr-title">ช่วงสั้น = กระจุกตัว · ช่วงยาว = กระจายห่าง</div>
                        <p>• ช่วงที่<b>สั้นกว่า</b> แสดงว่าข้อมูล 25% ในช่วงนั้นเกาะกลุ่มแน่น<br>
                        • ช่วงที่<b>ยาวกว่า</b> แสดงว่าข้อมูล 25% ในช่วงนั้นกระจายตัวกว้าง<br>
                        • กล่องสั้นกว่า (IQR น้อยกว่า) = ข้อมูลช่วงกลางสม่ำเสมอกว่า</p>
                      </div>
                    </div>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 6 · การแปลความหมายจากแผนภาพกล่องข้างบน</div>
                      <p>จากแผนภาพกล่องด้านบนแสดงคะแนนสอบของนักเรียน <b>40 คน</b> (ต่ำสุด 20, Q₁ = 35, Q₂ = 50, Q₃ = 70, สูงสุด 85)<br>
                      1) นักเรียนที่ได้คะแนนตั้งแต่ 35 คะแนนขึ้นไป (ตั้งแต่ Q₁ ถึงสูงสุด) คิดเป็น <b>75%</b> ≈ {m(frac("3", "4") + " × 40 = 30")} คน<br>
                      2) นักเรียนที่ได้คะแนนอยู่ในช่วง 35 ถึง 70 คะแนน (ในตัวกล่อง Q₁ ถึง Q₃) คิดเป็น <b>50%</b> ≈ {m(frac("1", "2") + " × 40 = 20")} คน<br>
                      3) ช่วง Q₂ ถึง Q₃ ยาว 70 − 50 = 20 คะแนน (ยาวที่สุด) แสดงว่าข้อมูลในช่วง 50–70 คะแนนมีการกระจายตัวมากที่สุด</p>
                    </div>

                    <div class="tip-card" style="background:#FFF5FA; border-left-color:#E05A9A;">
                      <div class="tip-title" style="color:#BE3B78;">จุดที่นักเรียนมักเข้าใจผิดเกี่ยวกับแผนภาพกล่อง</div>
                      <p>1) ช่วงที่ยาวกว่า <b>ไม่ได้แปลว่ามีจำนวนคนมากกว่า</b> — ทุกช่วงมีจำนวนข้อมูล 25% เท่ากัน ต่างกันแค่ความกว้างของการกระจายตัว<br>
                      2) แผนภาพกล่องบอกค่า <b>มัธยฐาน (Q₂)</b> ได้ทันที แต่ <b>ไม่สามารถอ่านค่าเฉลี่ยเลขคณิต (x̄) หรือฐานนิยม</b> จากแผนภาพกล่องได้โดยตรง</p>
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 11,
                    "tag": "พื้นฐาน · หา Q₁, Q₂, Q₃ และ IQR",
                    "body": "กำหนดข้อมูลที่เรียงจากน้อยไปมากแล้ว 7 จำนวน ได้แก่ 12, 15, 18, 21, 25, 29, 34 จงหา Q₁, Q₂, Q₃ และพิสัยระหว่างควอร์ไทล์ (IQR)",
                    "short_ans": "Q₁ = 15, Q₂ = 21, Q₃ = 29, IQR = 14",
                    "sol_html": (
                        f"<p>จำนวนข้อมูล N = 7 (ดังนั้น N + 1 = 8)<br>"
                        f"• ตำแหน่ง Q₁ = {frac('1(8)', '4')} = 2 → ตัวที่ 2 คือ <b>15</b><br>"
                        f"• ตำแหน่ง Q₂ = {frac('2(8)', '4')} = 4 → ตัวที่ 4 คือ <b>21</b><br>"
                        f"• ตำแหน่ง Q₃ = {frac('3(8)', '4')} = 6 → ตัวที่ 6 คือ <b>29</b><br>"
                        "• พิสัยระหว่างควอร์ไทล์ (IQR) = Q₃ − Q₁ = 29 − 15 = <b>14</b></p>"
                    ),
                },
                {
                    "num": 12,
                    "tag": "พื้นฐาน · ค่าหลัก 5 ค่าสำหรับสร้างแผนภาพกล่อง",
                    "body": "คะแนนสอบวิชาภาษาอังกฤษของนักเรียน 11 คน ได้แก่ 48, 35, 62, 54, 41, 70, 58, 45, 66, 50, 39 จงหาค่าต่ำสุด, Q₁, Q₂, Q₃ และค่าสูงสุด เพื่อนำไปสร้างแผนภาพกล่อง",
                    "short_ans": "ต่ำสุด 35, Q₁ = 41, Q₂ = 50, Q₃ = 62, สูงสุด 70",
                    "sol_html": (
                        "<p>เรียงข้อมูลจากน้อยไปมากได้: 35, 39, 41, 45, 48, 50, 54, 58, 62, 66, 70 (N = 11, N + 1 = 12)<br>"
                        "• ค่าต่ำสุด = <b>35</b> และ ค่าสูงสุด = <b>70</b><br>"
                        f"• ตำแหน่ง Q₁ = {frac('1(12)', '4')} = 3 → ตัวที่ 3 คือ <b>41</b><br>"
                        f"• ตำแหน่ง Q₂ = {frac('2(12)', '4')} = 6 → ตัวที่ 6 คือ <b>50</b><br>"
                        f"• ตำแหน่ง Q₃ = {frac('3(12)', '4')} = 9 → ตัวที่ 9 คือ <b>62</b></p>"
                    ),
                },
                {
                    "num": 13,
                    "tag": "พื้นฐาน · ควอร์ไทล์กรณีตำแหน่งเป็น .5",
                    "body": "ราคาสมุดบันทึก 9 เล่ม (หน่วย: บาท) เรียงจากน้อยไปมากคือ 18, 20, 24, 26, 30, 32, 36, 40, 45 จงหา Q₁, Q₂ และ Q₃ ของราคาสมุดชุดนี้",
                    "short_ans": "Q₁ = 22, Q₂ = 30, Q₃ = 38 บาท",
                    "sol_html": (
                        f"<p>จำนวนข้อมูล N = 9 (N + 1 = 10)<br>"
                        f"• ตำแหน่ง Q₁ = {frac('1(10)', '4')} = 2.5 → เฉลี่ยตัวที่ 2 และ 3 = {frac('20 + 24', '2')} = <b>22 บาท</b><br>"
                        f"• ตำแหน่ง Q₂ = {frac('2(10)', '4')} = 5 → ตัวที่ 5 คือ <b>30 บาท</b><br>"
                        f"• ตำแหน่ง Q₃ = {frac('3(10)', '4')} = 7.5 → เฉลี่ยตัวที่ 7 และ 8 = {frac('36 + 40', '2')} = <b>38 บาท</b></p>"
                    ),
                },
                {
                    "num": 14,
                    "tag": "มาตรฐาน · เรียงข้อมูล 13 ตัวแล้วหาควอร์ไทล์",
                    "body": "น้ำหนักของผลส้ม 13 ลูก (หน่วย: กรัม) ได้แก่ 150, 120, 165, 135, 140, 180, 125, 155, 145, 170, 130, 160, 175 จงหา Q₁, Q₂, Q₃ และพิสัยของน้ำหนักส้มชุดนี้",
                    "short_ans": "Q₁ = 132.5, Q₂ = 150, Q₃ = 167.5, พิสัย 60 กรัม",
                    "sol_html": (
                        "<p>เรียงข้อมูลจากน้อยไปมากได้: 120, 125, 130, 135, 140, 145, 150, 155, 160, 165, 170, 175, 180 (N = 13, N + 1 = 14)<br>"
                        f"• ตำแหน่ง Q₁ = {frac('1(14)', '4')} = 3.5 → {frac('130 + 135', '2')} = <b>132.5 กรัม</b><br>"
                        f"• ตำแหน่ง Q₂ = {frac('2(14)', '4')} = 7 → ตัวที่ 7 คือ <b>150 กรัม</b><br>"
                        f"• ตำแหน่ง Q₃ = {frac('3(14)', '4')} = 10.5 → {frac('165 + 170', '2')} = <b>167.5 กรัม</b><br>"
                        "• พิสัย = 180 − 120 = <b>60 กรัม</b></p>"
                    ),
                },
                {
                    "num": 15,
                    "tag": "มาตรฐาน · หาควอร์ไทล์จากแผนภาพต้น–ใบ",
                    "body": "แผนภาพต้น–ใบแสดงคะแนนสอบของนักเรียน 15 คน (สัญลักษณ์ 5 | 2 แทน 52 คะแนน) เป็นดังนี้:<br>ต้น 5 | ใบ 2, 4, 6, 8<br>ต้น 6 | ใบ 0, 3, 5, 7, 9<br>ต้น 7 | ใบ 1, 4, 6, 8<br>ต้น 8 | ใบ 0, 5<br>จงหา Q₁, Q₂, Q₃ และพิสัยระหว่างควอร์ไทล์ (Q₃ − Q₁)",
                    "short_ans": "Q₁ = 58, Q₂ = 67, Q₃ = 76, IQR = 18",
                    "sol_html": (
                        f"<p>จำนวนข้อมูล N = 15 เรียงลำดับไว้แล้วในแผนภาพต้น–ใบ (N + 1 = 16)<br>"
                        f"• ตำแหน่ง Q₁ = {frac('1(16)', '4')} = 4 → ตัวที่ 4 คือ <b>58</b><br>"
                        f"• ตำแหน่ง Q₂ = {frac('2(16)', '4')} = 8 → ตัวที่ 8 คือ <b>67</b><br>"
                        f"• ตำแหน่ง Q₃ = {frac('3(16)', '4')} = 12 → ตัวที่ 12 คือ <b>76</b><br>"
                        "• พิสัยระหว่างควอร์ไทล์ = 76 − 58 = <b>18 คะแนน</b></p>"
                    ),
                },
                {
                    "num": 16,
                    "tag": "มาตรฐาน · คำนวณจำนวนคนจากแผนภาพกล่อง",
                    "body": "แผนภาพกล่องแสดงคะแนนสอบของนักเรียน 80 คน มีค่าต่ำสุด 32 คะแนน, Q₁ = 48 คะแนน, Q₂ = 60 คะแนน, Q₃ = 74 คะแนน และค่าสูงสุด 92 คะแนน จงประมาณจำนวนนักเรียนที่ได้คะแนนอย่างน้อย 48 คะแนน และจำนวนนักเรียนที่ได้คะแนนอยู่ในช่วง 48 ถึง 74 คะแนน",
                    "short_ans": "60 คน, 40 คน",
                    "sol_html": (
                        f"<p>• คะแนนอย่างน้อย 48 คะแนน คือตั้งแต่ Q₁ ถึงค่าสูงสุด คิดเป็น 3 ช่วง = 75% → {frac('75', '100')} × 80 = <b>60 คน</b><br>"
                        f"• คะแนนในช่วง 48 ถึง 74 คะแนน คือช่วงภายในตัวกล่อง (Q₁ ถึง Q₃) คิดเป็น 2 ช่วง = 50% → {frac('50', '100')} × 80 = <b>40 คน</b></p>"
                    ),
                },
                {
                    "num": 17,
                    "tag": "มาตรฐาน · วิเคราะห์การกระจุกตัวและการกระจาย",
                    "body": "แผนภาพกล่องของข้อมูลชุดหนึ่งมีค่าสำคัญ 5 ค่าคือ ต่ำสุด = 15, Q₁ = 28, Q₂ = 34, Q₃ = 52 และ สูงสุด = 60 จงหาว่าข้อมูลในช่วงใดมีการกระจุกตัวมากที่สุด และช่วงใดมีการกระจายตัวมากที่สุด พร้อมระบุความกว้างของทั้งสองช่วง",
                    "short_ans": "กระจุกตัวสุดช่วง Q₁–Q₂ (กว้าง 6), กระจายสุดช่วง Q₂–Q₃ (กว้าง 18)",
                    "sol_html": (
                        "<p>หาความกว้างของทั้ง 4 ช่วง (แต่ละช่วงมีข้อมูล 25% เท่ากัน):<br>"
                        "• ช่วงต่ำสุด–Q₁: 28 − 15 = 13 &nbsp;|&nbsp; ช่วง Q₁–Q₂: 34 − 28 = 6<br>"
                        "• ช่วง Q₂–Q₃: 52 − 34 = 18 &nbsp;|&nbsp; ช่วง Q₃–สูงสุด: 60 − 52 = 8<br>"
                        "• ช่วงที่แคบที่สุดคือ <b>ช่วง Q₁ ถึง Q₂ (28–34) กว้าง 6</b> → ข้อมูลกระจุกตัวมากที่สุด<br>"
                        "• ช่วงที่กว้างที่สุดคือ <b>ช่วง Q₂ ถึง Q₃ (34–52) กว้าง 18</b> → ข้อมูลกระจายตัวมากที่สุด</p>"
                    ),
                },
                {
                    "num": 18,
                    "tag": "ประยุกต์ · เปรียบเทียบแผนภาพกล่อง 2 ห้อง",
                    "body": "เปรียบเทียบคะแนนสอบคณิตศาสตร์จากแผนภาพกล่องของ 2 ห้องเรียน:<br>• ห้อง A: ต่ำสุด 40, Q₁ = 55, Q₂ = 68, Q₃ = 75, สูงสุด 88<br>• ห้อง B: ต่ำสุด 30, Q₁ = 50, Q₂ = 64, Q₃ = 82, สูงสุด 95<br>ห้องใดมีมัธยฐานสูงกว่ากันกี่คะแนน และห้องใดมีคะแนนช่วงกลาง 50% สม่ำเสมอมากกว่า (พิจารณาจาก IQR)",
                    "short_ans": "ห้อง A มัธยฐานสูงกว่า 4 คะแนน และสม่ำเสมอกว่า",
                    "sol_html": (
                        "<p>• เปรียบเทียบมัธยฐาน (Q₂): ห้อง A ได้ 68 คะแนน, ห้อง B ได้ 64 คะแนน → <b>ห้อง A สูงกว่า 68 − 64 = 4 คะแนน</b><br>"
                        "• เปรียบเทียบความยาวกล่อง (IQR = Q₃ − Q₁):<br>"
                        "&nbsp;&nbsp;– ห้อง A: IQR = 75 − 55 = 20 คะแนน<br>"
                        "&nbsp;&nbsp;– ห้อง B: IQR = 82 − 50 = 32 คะแนน<br>"
                        "• เนื่องจาก IQR ของห้อง A น้อยกว่า แสดงว่า <b>ห้อง A มีคะแนนช่วงกลาง 50% สม่ำเสมอมากกว่า</b></p>"
                    ),
                },
                {
                    "num": 19,
                    "tag": "ประยุกต์ · หาตัวแปรไม่ทราบค่าจากควอร์ไทล์",
                    "body": f"ข้อมูล 7 จำนวนเรียงจากน้อยไปมากคือ 10, {m('a')}, 18, 22, 26, {m('b')}, 38 ถ้ากำหนดให้ Q₁ = 15 และพิสัยระหว่างควอร์ไทล์ (Q₃ − Q₁) เท่ากับ 16 จงหาค่าของ {m('a + b')}",
                    "short_ans": "46",
                    "sol_html": (
                        f"<p>จำนวนข้อมูล N = 7 (N + 1 = 8)<br>"
                        f"• ตำแหน่ง Q₁ = {frac('1(8)', '4')} = ตัวที่ 2 ซึ่งคือ a → ดังนั้น <b>a = 15</b><br>"
                        f"• ตำแหน่ง Q₃ = {frac('3(8)', '4')} = ตัวที่ 6 ซึ่งคือ b<br>"
                        "• จาก Q₃ − Q₁ = 16 จะได้ b − 15 = 16 → <b>b = 31</b> (ตรวจสอบการเรียง: 10, 15, 18, 22, 26, 31, 38 ถูกต้อง)<br>"
                        "• ดังนั้น a + b = 15 + 31 = <b>46</b></p>"
                    ),
                },
                {
                    "num": 20,
                    "tag": "ท้าทาย · ผสมผสานค่าเฉลี่ย ควอร์ไทล์ และพิสัย",
                    "body": f"ข้อมูล 7 จำนวนเรียงจากน้อยไปมากคือ 12, 16, 20, {m('m')}, 28, 32, {m('k')} ถ้าข้อมูลชุดนี้มี Q₂ = 24 และมีค่าเฉลี่ยเลขคณิตเท่ากับ 24 จงหาค่าของ {m('k')}, พิสัย และพิสัยระหว่างควอร์ไทล์ (IQR)",
                    "short_ans": "k = 36, พิสัย 24, IQR = 16",
                    "sol_html": (
                        f"<p>• ตำแหน่ง Q₂ = {frac('2(8)', '4')} = ตัวที่ 4 ซึ่งคือ m → ดังนั้น m = 24<br>"
                        "• ผลรวมข้อมูลทั้ง 7 ตัว = 7 × 24 = 168<br>"
                        "• ผลรวม 6 ตัวแรก = 12 + 16 + 20 + 24 + 28 + 32 = 132 → ดังนั้น k = 168 − 132 = <b>36</b><br>"
                        "• พิสัย = สูงสุด − ต่ำสุด = 36 − 12 = <b>24</b><br>"
                        "• Q₁ คือตัวที่ 2 (= 16) และ Q₃ คือตัวที่ 6 (= 32) → IQR = 32 − 16 = <b>16</b></p>"
                    ),
                },
            ],
        },
    ],
}


def verify_tone_clean(spec_obj):
    """Ensure zero forbidden AI-sounding phrases appear anywhere in the spec."""
    forbidden = ["ภาษามนุษย์", "ฉบับปรับปรุงใหม่", "ร้องอ๋อ", "ปอกกล้วย", "ทริคเทพ", "สมบัติเทพ", "เป๊ะ", "✨"]
    text = repr(spec_obj)
    for bad in forbidden:
        assert bad not in text, f"Forbidden phrase found in spec: {bad}"


if __name__ == "__main__":
    verify_all_math()
    verify_tone_clean(SPEC)
    build_handout_pdf(SPEC, OUTPUT_PDF)
