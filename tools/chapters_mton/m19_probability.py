#!/usr/bin/env python3
"""
WannBreeze Math Handout ม.ต้น บทที่ 19 : ความน่าจะเป็น (Probability)
--------------------------------------------------------------------
- ระดับชั้น: คณิตศาสตร์ ม.ต้น (ม.3 สสวท. เท่านั้น — ไม่ใช้สูตรจัดหมู่ C(n,r) ของ ม.ปลาย)
- 2 ส่วน (4 หน้าเนื้อหา + แบบฝึกหัด 20 ข้อ + เฉลยคำตอบย่อ + เฉลยแบบละเอียด)
- ตรวจคำตอบทุกข้อและตัวอย่างด้วย Python assert (Fraction + brute-force) 100%
- โทนสี Pastel Pink & Sky-Blue ผ่าน wannbreeze_handout_engine.py
"""
import itertools
import os
import sys
from fractions import Fraction

TOOLS_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from wannbreeze_handout_engine import build_handout_pdf, frac, m

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/ม.ต้น/WannBreeze_มต้น_บทที่19_ความน่าจะเป็น.pdf"


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL WORKED EXAMPLES + ALL 20 QUESTIONS)
# ==============================================================================
def verify_all_math():
    # --- Worked Examples ---
    # Ex 1: Toss 1 fair coin 3 times -> P(at least 2 heads) = 4/8 = 1/2
    coins3 = list(itertools.product(["H", "T"], repeat=3))
    assert len(coins3) == 8
    ex1 = Fraction(sum(1 for c in coins3 if c.count("H") >= 2), len(coins3))
    assert ex1 == Fraction(1, 2)

    # Ex 2: Roll 2 fair dice -> (a) sum == 7 -> 1/6, (b) different faces -> 5/6
    dice2 = list(itertools.product(range(1, 7), repeat=2))
    assert len(dice2) == 36
    ex2a = Fraction(sum(1 for a, b in dice2 if a + b == 7), len(dice2))
    ex2b = Fraction(sum(1 for a, b in dice2 if a != b), len(dice2))
    assert ex2a == Fraction(1, 6) and ex2b == Fraction(5, 6)
    assert ex2b == 1 - Fraction(sum(1 for a, b in dice2 if a == b), len(dice2))

    # Ex 3: 52-card deck -> (a) heart = 1/4, (b) black face card (J,Q,K) = 6/52 = 3/26
    suits = ["S", "C", "H", "D"]  # S,C black; H,D red
    ranks = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
    deck = [(s, r) for s in suits for r in ranks]
    assert len(deck) == 52
    ex3a = Fraction(sum(1 for s, r in deck if s == "H"), len(deck))
    ex3b = Fraction(sum(1 for s, r in deck if s in ("S", "C") and r in ("J", "Q", "K")), len(deck))
    assert ex3a == Fraction(1, 4) and ex3b == Fraction(3, 26)

    # Ex 4: Box has 2 pink (P1, P2) and 1 blue (B1), draw 2 balls one by one
    balls_ex4 = [("P", 1), ("P", 2), ("B", 1)]
    ex4_with = list(itertools.product(balls_ex4, repeat=2))
    ex4_without = [(x, y) for x in balls_ex4 for y in balls_ex4 if x != y]
    p_ex4_with = Fraction(sum(1 for x, y in ex4_with if x[0] == y[0]), len(ex4_with))
    p_ex4_without = Fraction(sum(1 for x, y in ex4_without if x[0] == y[0]), len(ex4_without))
    assert len(ex4_with) == 9 and p_ex4_with == Fraction(5, 9)
    assert len(ex4_without) == 6 and p_ex4_without == Fraction(1, 3)

    # --- Part 1: Q1 - Q10 ---
    # Q1: Roll 1 die -> prime number {2, 3, 5} -> 3/6 = 1/2
    die1 = list(range(1, 7))
    q1 = Fraction(sum(1 for x in die1 if x in {2, 3, 5}), len(die1))
    assert q1 == Fraction(1, 2)

    # Q2: Toss 2 coins -> different faces {HT, TH} -> 2/4 = 1/2
    coins2 = list(itertools.product(["H", "T"], repeat=2))
    q2 = Fraction(sum(1 for a, b in coins2 if a != b), len(coins2))
    assert q2 == Fraction(1, 2)

    # Q3: Toss 1 coin 3 times -> at least 1 tail = 1 - P(HHH) = 7/8
    q3 = Fraction(sum(1 for c in coins3 if "T" in c), len(coins3))
    assert q3 == Fraction(7, 8) and q3 == 1 - Fraction(1, 8)

    # Q4: Toss 1 coin and roll 1 die -> Head and die > 4 -> {(H,5),(H,6)} = 2/12 = 1/6
    coin_die = list(itertools.product(["H", "T"], range(1, 7)))
    assert len(coin_die) == 12
    q4 = Fraction(sum(1 for c, d in coin_die if c == "H" and d > 4), len(coin_die))
    assert q4 == Fraction(1, 6)

    # Q5: Roll 2 dice -> sum == 9 -> {(3,6),(4,5),(5,4),(6,3)} = 4/36 = 1/9
    q5 = Fraction(sum(1 for a, b in dice2 if a + b == 9), len(dice2))
    assert q5 == Fraction(1, 9)

    # Q6: Roll 2 dice -> sum >= 10 -> 6/36 = 1/6
    q6 = Fraction(sum(1 for a, b in dice2 if a + b >= 10), len(dice2))
    assert q6 == Fraction(1, 6)

    # Q7: Roll 2 dice -> |a - b| == 2 -> 8/36 = 2/9
    q7 = Fraction(sum(1 for a, b in dice2 if abs(a - b) == 2), len(dice2))
    assert q7 == Fraction(2, 9)

    # Q8: Roll 2 dice -> a * b is odd -> 9/36 = 1/4
    q8 = Fraction(sum(1 for a, b in dice2 if (a * b) % 2 == 1), len(dice2))
    assert q8 == Fraction(1, 4)

    # Q9: Family plans 3 children -> 2 boys and 1 girl -> 3/8
    kids3 = list(itertools.product(["B", "G"], repeat=3))
    q9 = Fraction(sum(1 for k in kids3 if k.count("B") == 2 and k.count("G") == 1), len(kids3))
    assert q9 == Fraction(3, 8)

    # Q10: Roll 2 dice -> sum != 8 -> 1 - 5/36 = 31/36
    q10 = Fraction(sum(1 for a, b in dice2 if a + b != 8), len(dice2))
    assert q10 == Fraction(31, 36)

    # --- Part 2: Q11 - Q20 ---
    # Q11: Box with 5 red, 4 blue, 3 yellow -> P(not red) = 7/12
    q11_balls = ["R"] * 5 + ["B"] * 4 + ["Y"] * 3
    q11 = Fraction(sum(1 for b in q11_balls if b != "R"), len(q11_balls))
    assert q11 == Fraction(7, 12)

    # Q12: Tickets 1..20 -> divisible by 3 or 5 -> {3,5,6,9,10,12,15,18,20} = 9/20
    tickets = list(range(1, 21))
    q12 = Fraction(sum(1 for t in tickets if t % 3 == 0 or t % 5 == 0), len(tickets))
    assert q12 == Fraction(9, 20)

    # Q13: 52-card deck -> red number card (2..10) -> 18/52 = 9/26
    num_ranks = {str(i) for i in range(2, 11)}
    q13 = Fraction(sum(1 for s, r in deck if s in ("H", "D") and r in num_ranks), len(deck))
    assert q13 == Fraction(9, 26)

    # Q14: 52-card deck -> diamond or rank 7 -> (13 + 4 - 1)/52 = 16/52 = 4/13
    q14 = Fraction(sum(1 for s, r in deck if s == "D" or r == "7"), len(deck))
    assert q14 == Fraction(4, 13)

    # Q15: Cards {1,2,3,4}, draw 2 with replacement -> sum is even -> 8/16 = 1/2
    cards4 = [1, 2, 3, 4]
    draw_with = list(itertools.product(cards4, repeat=2))
    assert len(draw_with) == 16
    q15 = Fraction(sum(1 for a, b in draw_with if (a + b) % 2 == 0), len(draw_with))
    assert q15 == Fraction(1, 2)

    # Q16: Cards {1,2,3,4}, draw 2 without replacement -> sum > 5 -> {(2,4),(4,2),(3,4),(4,3)} = 4/12 = 1/3
    draw_without = list(itertools.permutations(cards4, 2))
    assert len(draw_without) == 12
    q16 = Fraction(sum(1 for a, b in draw_without if a + b > 5), len(draw_without))
    assert q16 == Fraction(1, 3)

    # Q17: Bag with 3 pink, 2 blue -> draw 2 without replacement -> different colors = 12/20 = 3/5
    bag17 = [("P", 1), ("P", 2), ("P", 3), ("B", 1), ("B", 2)]
    pairs17 = [(x, y) for x in bag17 for y in bag17 if x != y]
    assert len(pairs17) == 20
    q17 = Fraction(sum(1 for x, y in pairs17 if x[0] != y[0]), len(pairs17))
    assert q17 == Fraction(3, 5)

    # Q18: Spinner angles: pink 90, blue 120, yellow 60, green = remainder (90) -> P(blue or green) = 210/360 = 7/12
    green_deg = 360 - (90 + 120 + 60)
    assert green_deg == 90
    q18 = Fraction(120 + green_deg, 360)
    assert q18 == Fraction(7, 12)

    # Q19: 8 equal sectors: 1 free, 2 half-off, 5 ten-off; 160 customers -> expected free or half-off = 160 * 3/8 = 60
    q19_p = Fraction(1 + 2, 8)
    q19_exp = 160 * q19_p
    assert q19_p == Fraction(3, 8) and q19_exp == 60

    # Q20: Box A (3 gold, 5 silver) -> 3/8; Box B (4 gold, 8 silver) -> 4/12 = 1/3; choose A since 3/8 > 1/3
    p_a = Fraction(3, 3 + 5)
    p_b = Fraction(4, 4 + 8)
    assert p_a == Fraction(3, 8) and p_b == Fraction(1, 3) and p_a > p_b


# ==============================================================================
# 2. INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE, ZERO OVERLAPPING LABELS)
# ==============================================================================
def _build_svg_coin_tree():
    """Crisp Tree Diagram for tossing 1 fair coin 3 times (8 outcomes)."""
    # Column x positions
    x0, x1, x2, x3, x_out = 54, 178, 314, 450, 560
    # 8 leaf y positions evenly spaced
    ys3 = [50, 74, 98, 122, 146, 170, 194, 218]
    ys2 = [(ys3[0] + ys3[1]) / 2, (ys3[2] + ys3[3]) / 2, (ys3[4] + ys3[5]) / 2, (ys3[6] + ys3[7]) / 2]
    ys1 = [(ys2[0] + ys2[1]) / 2, (ys2[2] + ys2[3]) / 2]
    y0 = (ys1[0] + ys1[1]) / 2

    lines = []
    # Branches col 0 -> col 1
    for i, y1 in enumerate(ys1):
        color = "#E05A9A" if i == 0 else "#3B9EE3"
        lines.append(f'<line x1="{x0+22}" y1="{y0}" x2="{x1-16}" y2="{y1}" stroke="{color}" stroke-width="1.8"/>')
    # Branches col 1 -> col 2
    for i, y2 in enumerate(ys2):
        y1 = ys1[i // 2]
        color = "#E05A9A" if i % 2 == 0 else "#3B9EE3"
        lines.append(f'<line x1="{x1+16}" y1="{y1}" x2="{x2-16}" y2="{y2}" stroke="{color}" stroke-width="1.6"/>')
    # Branches col 2 -> col 3
    for i, y3 in enumerate(ys3):
        y2 = ys2[i // 2]
        color = "#E05A9A" if i % 2 == 0 else "#3B9EE3"
        lines.append(f'<line x1="{x2+16}" y1="{y2}" x2="{x3-16}" y2="{y3}" stroke="{color}" stroke-width="1.4"/>')
        lines.append(f'<line x1="{x3+16}" y1="{y3}" x2="{x_out-52}" y2="{y3}" stroke="#CBD5E1" stroke-width="1.2" stroke-dasharray="3,2"/>')

    # Nodes helper
    nodes = []
    # Start pill
    nodes.append(
        f'<rect x="{x0-36}" y="{y0-13}" width="58" height="26" rx="13" fill="#F1F5F9" stroke="#94A3B8" stroke-width="1.3"/>'
        f'<text x="{x0-7}" y="{y0+4}" text-anchor="middle" font-size="10.5" font-weight="800" fill="#334155">เริ่มโยน</text>'
    )

    def node_pill(cx, cy, label):
        is_h = label == "H"
        fill = "#FFE4F0" if is_h else "#E6F4FE"
        stroke = "#E05A9A" if is_h else "#3B9EE3"
        tcol = "#BE3B78" if is_h else "#1D6FA5"
        return (
            f'<circle cx="{cx}" cy="{cy}" r="11" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>'
            f'<text x="{cx}" y="{cy+4}" text-anchor="middle" font-size="10.5" font-weight="800" fill="{tcol}">{label}</text>'
        )

    for i, y1 in enumerate(ys1):
        nodes.append(node_pill(x1, y1, "H" if i == 0 else "T"))
    for i, y2 in enumerate(ys2):
        nodes.append(node_pill(x2, y2, "H" if i % 2 == 0 else "T"))
    for i, y3 in enumerate(ys3):
        nodes.append(node_pill(x3, y3, "H" if i % 2 == 0 else "T"))

    outcomes = ["HHH", "HHT", "HTH", "HTT", "THH", "THT", "TTH", "TTT"]
    for out, y3 in zip(outcomes, ys3):
        h_cnt = out.count("H")
        bg = "#FFF0F6" if h_cnt >= 2 else "#F8FAFC"
        bd = "#F472B6" if h_cnt >= 2 else "#CBD5E1"
        tc = "#BE3B78" if h_cnt >= 2 else "#475569"
        nodes.append(
            f'<rect x="{x_out-48}" y="{y3-9.5}" width="98" height="19" rx="6" fill="{bg}" stroke="{bd}" stroke-width="1.2"/>'
            f'<text x="{x_out+1}" y="{y3+3.5}" text-anchor="middle" font-size="10.2" font-weight="800" fill="{tc}">{out} (หัว {h_cnt})</text>'
        )

    return f"""
<svg viewBox="0 0 640 246" width="100%" height="224" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="242" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>
  <text x="{x1}" y="24" text-anchor="middle" font-size="10.8" font-weight="800" fill="#1D6FA5">ครั้งที่ 1</text>
  <text x="{x2}" y="24" text-anchor="middle" font-size="10.8" font-weight="800" fill="#1D6FA5">ครั้งที่ 2</text>
  <text x="{x3}" y="24" text-anchor="middle" font-size="10.8" font-weight="800" fill="#1D6FA5">ครั้งที่ 3</text>
  <text x="{x_out+1}" y="24" text-anchor="middle" font-size="10.8" font-weight="800" fill="#BE3B78">ผลลัพธ์ทั้งหมด (8 แบบ)</text>
  {''.join(lines)}
  {''.join(nodes)}
  <text x="320" y="237" text-anchor="middle" font-size="9.8" font-weight="700" fill="#64748B">หมายเหตุ: H = หัว (สีชมพู), T = ก้อย (สีฟ้า) · กรอบสีชมพูด้านขวาแสดงกรณีที่ได้หัวอย่างน้อย 2 ครั้ง (4 แบบ)</text>
</svg>
"""


def _build_svg_dice_table():
    """Crisp 6x6 Sample Space Table for rolling 2 fair dice (36 outcomes)."""
    x0, y0 = 112, 42
    cw, ch = 56, 22
    cells = []
    # Header labels
    cells.append(f'<text x="{x0 + 3*cw}" y="19" text-anchor="middle" font-size="11" font-weight="800" fill="#1D6FA5">แต้มลูกเต๋าลูกที่ 2 (แกนนอน)</text>')
    cells.append(f'<text x="48" y="{y0 + 3*ch + 4}" text-anchor="middle" font-size="10.5" font-weight="800" fill="#BE3B78">ลูกที่ 1</text>')
    cells.append(f'<text x="48" y="{y0 + 3*ch + 18}" text-anchor="middle" font-size="9.5" font-weight="700" fill="#64748B">(แกนตั้ง)</text>')

    # Column headers 1..6
    for c in range(1, 7):
        cx = x0 + (c - 1) * cw
        cells.append(
            f'<rect x="{cx}" y="{y0-18}" width="{cw}" height="18" fill="#E6F4FE" stroke="#BAE0FA" stroke-width="1"/>'
            f'<text x="{cx + cw/2}" y="{y0-5}" text-anchor="middle" font-size="10.5" font-weight="800" fill="#1D6FA5">{c}</text>'
        )
    # Row headers 1..6
    for r in range(1, 7):
        ry = y0 + (r - 1) * ch
        cells.append(
            f'<rect x="{x0-28}" y="{ry}" width="28" height="{ch}" fill="#FFE4F0" stroke="#F7C2DA" stroke-width="1"/>'
            f'<text x="{x0-14}" y="{ry + 14.5}" text-anchor="middle" font-size="10.5" font-weight="800" fill="#BE3B78">{r}</text>'
        )
    # Corner cell
    cells.append(f'<rect x="{x0-28}" y="{y0-18}" width="28" height="18" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1"/>')

    # 36 grid cells
    for r in range(1, 7):
        for c in range(1, 7):
            cx = x0 + (c - 1) * cw
            ry = y0 + (r - 1) * ch
            if r == c:
                fill, stroke, tcol = "#FFE4F0", "#F472B6", "#BE3B78"
            elif r + c == 7:
                fill, stroke, tcol = "#E0F2FE", "#38BDF8", "#0369A1"
            else:
                fill, stroke, tcol = "#FFFFFF", "#DCE7F5", "#334155"
            cells.append(
                f'<rect x="{cx}" y="{ry}" width="{cw}" height="{ch}" fill="{fill}" stroke="{stroke}" stroke-width="1"/>'
                f'<text x="{cx + cw/2}" y="{ry + 14.5}" text-anchor="middle" font-size="10.2" font-weight="700" fill="{tcol}">({r}, {c})</text>'
            )

    # Legend panel on the right
    lx = 468
    legend = f"""
    <rect x="{lx}" y="30" width="156" height="142" rx="10" fill="#FFFFFF" stroke="#DCE7F5" stroke-width="1.2"/>
    <text x="{lx+78}" y="50" text-anchor="middle" font-size="11" font-weight="800" fill="#254B73">สรุปตาราง 6 × 6</text>
    <text x="{lx+78}" y="68" text-anchor="middle" font-size="10.4" font-weight="800" fill="#1E293B">ผลลัพธ์ทั้งหมด n(S) = 36</text>

    <rect x="{lx+12}" y="80" width="14" height="14" rx="3" fill="#FFE4F0" stroke="#F472B6" stroke-width="1.2"/>
    <text x="{lx+32}" y="91" text-anchor="start" font-size="9.8" font-weight="700" fill="#BE3B78">แต้มเท่ากัน (6 แบบ)</text>

    <rect x="{lx+12}" y="102" width="14" height="14" rx="3" fill="#E0F2FE" stroke="#38BDF8" stroke-width="1.2"/>
    <text x="{lx+32}" y="113" text-anchor="start" font-size="9.8" font-weight="700" fill="#0369A1">ผลบวกแต้ม = 7 (6 แบบ)</text>

    <line x1="{lx+12}" y1="126" x2="{lx+144}" y2="126" stroke="#E2E8F0" stroke-width="1"/>
    <text x="{lx+78}" y="142" text-anchor="middle" font-size="9.4" font-weight="700" fill="#475569">สังเกต: (1, 2) กับ (2, 1)</text>
    <text x="{lx+78}" y="157" text-anchor="middle" font-size="9.4" font-weight="700" fill="#475569">ถือเป็นคนละผลลัพธ์เสมอ</text>
    """

    return f"""
<svg viewBox="0 0 640 184" width="100%" height="176" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="180" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>
  {''.join(cells)}
  {legend}
</svg>
"""


SVG_SPINNER_REPLACEMENT = """
<svg viewBox="0 0 640 192" width="100%" height="182" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="188" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>
  <line x1="312" y1="14" x2="312" y2="178" stroke="#E2E8F0" stroke-width="1.4" stroke-dasharray="4,4"/>

  <!-- LEFT PANEL: 8-SECTOR SPINNER WHEEL -->
  <text x="156" y="24" text-anchor="middle" font-size="11.8" font-weight="800" fill="#BE3B78">วงล้อสุ่มแบ่ง 8 ช่องเท่ากัน</text>

  <!-- 8 sectors centered at (112, 106), r=58 -->
  <g transform="translate(112,106)">
    <!-- 0 to 45 deg (pink) -->
    <path d="M 0,0 L 58,0 A 58,58 0 0,1 41.01,41.01 Z" fill="#FFE4F0" stroke="#E05A9A" stroke-width="1.2"/>
    <!-- 45 to 90 deg (blue) -->
    <path d="M 0,0 L 41.01,41.01 A 58,58 0 0,1 0,58 Z" fill="#E6F4FE" stroke="#3B9EE3" stroke-width="1.2"/>
    <!-- 90 to 135 deg (pink) -->
    <path d="M 0,0 L 0,58 A 58,58 0 0,1 -41.01,41.01 Z" fill="#FFE4F0" stroke="#E05A9A" stroke-width="1.2"/>
    <!-- 135 to 180 deg (blue) -->
    <path d="M 0,0 L -41.01,41.01 A 58,58 0 0,1 -58,0 Z" fill="#E6F4FE" stroke="#3B9EE3" stroke-width="1.2"/>
    <!-- 180 to 225 deg (pink) -->
    <path d="M 0,0 L -58,0 A 58,58 0 0,1 -41.01,-41.01 Z" fill="#FFE4F0" stroke="#E05A9A" stroke-width="1.2"/>
    <!-- 225 to 270 deg (deep pink star) -->
    <path d="M 0,0 L -41.01,-41.01 A 58,58 0 0,1 0,-58 Z" fill="#FBCFE8" stroke="#BE3B78" stroke-width="1.4"/>
    <!-- 270 to 315 deg (blue) -->
    <path d="M 0,0 L 0,-58 A 58,58 0 0,1 41.01,-41.01 Z" fill="#E6F4FE" stroke="#3B9EE3" stroke-width="1.2"/>
    <!-- 315 to 360 deg (blue) -->
    <path d="M 0,0 L 41.01,-41.01 A 58,58 0 0,1 58,0 Z" fill="#BAE6FD" stroke="#1D6FA5" stroke-width="1.2"/>

    <!-- Sector labels at radius 38 -->
    <text x="35" y="16" text-anchor="middle" font-size="10.2" font-weight="800" fill="#BE3B78">3</text>
    <text x="15" y="38" text-anchor="middle" font-size="10.2" font-weight="800" fill="#1D6FA5">4</text>
    <text x="-15" y="38" text-anchor="middle" font-size="10.2" font-weight="800" fill="#BE3B78">5</text>
    <text x="-35" y="16" text-anchor="middle" font-size="10.2" font-weight="800" fill="#1D6FA5">6</text>
    <text x="-35" y="-10" text-anchor="middle" font-size="10.2" font-weight="800" fill="#BE3B78">7</text>
    <text x="-15" y="-32" text-anchor="middle" font-size="10.2" font-weight="800" fill="#9D174D">8</text>
    <text x="15" y="-32" text-anchor="middle" font-size="10.2" font-weight="800" fill="#1D6FA5">1</text>
    <text x="35" y="-10" text-anchor="middle" font-size="10.2" font-weight="800" fill="#0369A1">2</text>

    <!-- Outer ring & center pin -->
    <circle cx="0" cy="0" r="58" fill="none" stroke="#334155" stroke-width="1.6"/>
    <circle cx="0" cy="0" r="6" fill="#334155"/>
    <!-- Top pointer -->
    <polygon points="0,-54 -6,-67 6,-67" fill="#E05A9A" stroke="#9D174D" stroke-width="1"/>
  </g>

  <!-- Right side note of left panel -->
  <rect x="184" y="48" width="116" height="116" rx="8" fill="#FFFFFF" stroke="#F7C2DA" stroke-width="1.2"/>
  <text x="242" y="68" text-anchor="middle" font-size="10.2" font-weight="800" fill="#BE3B78">หลักการคำนวณ</text>
  <text x="242" y="88" text-anchor="middle" font-size="9.6" font-weight="700" fill="#334155">• ช่องเท่ากัน:</text>
  <text x="242" y="103" text-anchor="middle" font-size="9.6" font-weight="800" fill="#1D6FA5">ช่องที่สนใจ ÷ ทั้งหมด</text>
  <text x="242" y="126" text-anchor="middle" font-size="9.6" font-weight="700" fill="#334155">• ช่องไม่เท่ากัน:</text>
  <text x="242" y="141" text-anchor="middle" font-size="9.6" font-weight="800" fill="#BE3B78">ขนาดมุม ÷ 360°</text>

  <!-- RIGHT PANEL: WITH vs WITHOUT REPLACEMENT (2 Pink, 1 Blue) -->
  <text x="476" y="24" text-anchor="middle" font-size="11.8" font-weight="800" fill="#1D6FA5">เทียบการหยิบ 2 ครั้ง: ใส่คืน vs ไม่ใส่คืน</text>
  <text x="476" y="40" text-anchor="middle" font-size="9.8" font-weight="700" fill="#64748B">ตัวอย่าง: ถุงมีลูกบอล ช1, ช2 (สีชมพู) และ ฟ1 (สีฟ้า)</text>

  <!-- Box 1: With replacement -->
  <rect x="328" y="50" width="142" height="124" rx="8" fill="#FFF0F6" stroke="#F472B6" stroke-width="1.3"/>
  <text x="399" y="68" text-anchor="middle" font-size="10.4" font-weight="800" fill="#BE3B78">แบบใส่คืน (3 × 3 = 9)</text>
  <text x="399" y="87" text-anchor="middle" font-size="9.4" font-weight="700" fill="#334155">(ช1,ช1) (ช1,ช2) (ช1,ฟ1)</text>
  <text x="399" y="104" text-anchor="middle" font-size="9.4" font-weight="700" fill="#334155">(ช2,ช1) (ช2,ช2) (ช2,ฟ1)</text>
  <text x="399" y="121" text-anchor="middle" font-size="9.4" font-weight="700" fill="#334155">(ฟ1,ช1) (ฟ1,ช2) (ฟ1,ฟ1)</text>
  <rect x="338" y="136" width="122" height="28" rx="6" fill="#FFFFFF" stroke="#F7C2DA" stroke-width="1"/>
  <text x="399" y="148" text-anchor="middle" font-size="9.2" font-weight="700" fill="#BE3B78">หยิบซ้ำลูกเดิมได้</text>
  <text x="399" y="160" text-anchor="middle" font-size="9.4" font-weight="800" fill="#1E293B">P(สีเดียวกัน) = 5/9</text>

  <!-- Box 2: Without replacement -->
  <rect x="482" y="50" width="144" height="124" rx="8" fill="#EFF8FF" stroke="#3B9EE3" stroke-width="1.3"/>
  <text x="554" y="68" text-anchor="middle" font-size="10.4" font-weight="800" fill="#1D6FA5">แบบไม่ใส่คืน (3 × 2 = 6)</text>
  <text x="554" y="87" text-anchor="middle" font-size="9.4" font-weight="700" fill="#334155">(ช1,ช2) (ช1,ฟ1)</text>
  <text x="554" y="104" text-anchor="middle" font-size="9.4" font-weight="700" fill="#334155">(ช2,ช1) (ช2,ฟ1)</text>
  <text x="554" y="121" text-anchor="middle" font-size="9.4" font-weight="700" fill="#334155">(ฟ1,ช1) (ฟ1,ช2)</text>
  <rect x="492" y="136" width="124" height="28" rx="6" fill="#FFFFFF" stroke="#BAE0FA" stroke-width="1"/>
  <text x="554" y="148" text-anchor="middle" font-size="9.2" font-weight="700" fill="#1D6FA5">ตัดคู่ที่ซ้ำลูกเดิมทิ้ง</text>
  <text x="554" y="160" text-anchor="middle" font-size="9.4" font-weight="800" fill="#1E293B">P(สีเดียวกัน) = 2/6 = 1/3</text>
</svg>
"""


SVG_COIN_TREE = _build_svg_coin_tree()
SVG_DICE_TABLE = _build_svg_dice_table()


# ==============================================================================
# 3. CHAPTER SPECIFICATION
# ==============================================================================
SPEC = {
    "chapter_no": "19",
    "kicker": "คณิตศาสตร์ ม.ต้น · บทที่ 19",
    "title_main": "ความน่าจะเป็น",
    "title_accent": "(Probability)",
    "subtitle": "เข้าใจการทดลองสุ่ม แซมเปิลสเปซ เหตุการณ์ การแจกแจงผลลัพธ์ด้วยแผนภาพต้นไม้และตาราง สูตรความน่าจะเป็น P(E) = n(E)/n(S) สมบัติพื้นฐาน และโจทย์ประยุกต์ลูกบอล ฉลาก ไพ่ 52 ใบ วงล้อสุ่ม และการตัดสินใจระดับ ม.3 พร้อมแบบฝึกหัด 20 ข้อและเฉลยละเอียด",
    "parts": [
        # ======================================================================
        # PART 1
        # ======================================================================
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "การทดลองสุ่ม แซมเปิลสเปซ เหตุการณ์ และสูตรความน่าจะเป็น",
            "toc_desc": "ความหมายพื้นฐาน แผนภาพต้นไม้ ตารางลูกเต๋า 6×6 สูตร P(E) = n(E)/n(S) และสมบัติความน่าจะเป็น",
            "theory_pages": [
                {
                    "title": "การทดลองสุ่ม แซมเปิลสเปซ และแผนภาพต้นไม้",
                    "toc_title": "1.1 การทดลองสุ่ม แซมเปิลสเปซ และแผนภาพต้นไม้",
                    "toc_desc": "นิยามการทดลองสุ่ม แซมเปิลสเปซ เหตุการณ์ และแผนภาพต้นไม้การโยนเหรียญ 3 ครั้ง",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
                      <h2 class="ch-title">การทดลองสุ่ม แซมเปิลสเปซ และแผนภาพต้นไม้</h2>
                      <p class="ch-lead">หัวใจของความน่าจะเป็นระดับ ม.3 คือการแจกแจงผลลัพธ์ที่เป็นไปได้ทั้งหมดอย่างเป็นระบบ ไม่นับตกหล่น และไม่นับซ้ำ</p>
                    </div>

                    <div class="sub-h3">1. คำศัพท์สำคัญ 3 คำที่ต้องรู้จัก</div>
                    <div class="formula-box">
                      <div class="fb-row">• <b>การทดลองสุ่ม (Random Experiment):</b> การกระทำที่รู้ล่วงหน้าว่าผลลัพธ์ทั้งหมดมีอะไรบ้าง แต่ไม่สามารถบอกได้แน่นอนว่าครั้งนั้นจะเกิดผลลัพธ์ใด เช่น การโยนเหรียญ การทอยลูกเต๋า การสุ่มหยิบฉลาก</div>
                      <div class="fb-row">• <b>แซมเปิลสเปซ / ปริภูมิตัวอย่าง ({m("S")}):</b> เซตหรือกลุ่มของ<b>ผลลัพธ์ทั้งหมดที่เป็นไปได้</b>จากการทดลองสุ่ม โดยจำนวนผลลัพธ์ทั้งหมดเขียนแทนด้วย {m("n(S)")}</div>
                      <div class="fb-row">• <b>เหตุการณ์ ({m("E")}):</b> ผลลัพธ์ส่วนหนึ่งที่เราสนใจจากแซมเปิลสเปซ โดยจำนวนผลลัพธ์ของเหตุการณ์นั้นเขียนแทนด้วย {m("n(E)")}</div>
                    </div>

                    <div class="sub-h3">2. การใช้แผนภาพต้นไม้ (Tree Diagram) แจกแจงผลลัพธ์</div>
                    <p style="margin:2px 0 4px 0;">เมื่อมีการทดลองหลายขั้นตอนต่อเนื่องกัน เช่น โยนเหรียญ 1 เหรียญ 3 ครั้ง แผนภาพต้นไม้จะช่วยแตกกิ่งทีละขั้นเพื่อให้เห็นผลลัพธ์ครบทุกแบบโดยไม่หลงลืม</p>
                    {SVG_COIN_TREE}

                    <div class="example-box">
                      <span class="ex-label">ตัวอย่างที่ 1 · การโยนเหรียญ 1 เหรียญ 3 ครั้ง</span>
                      <p class="ex-q">โยนเหรียญเที่ยงตรง 1 เหรียญจำนวน 3 ครั้ง (หรือโยนพร้อมกัน 3 เหรียญ) จงหาความน่าจะเป็นที่จะออกหัวอย่างน้อย 2 ครั้ง</p>
                      <div class="ex-sol">
                        • จากแผนภาพต้นไม้ข้างต้น ผลลัพธ์ทั้งหมดมี {m("n(S) = 8")} แบบ (โอกาสเกิดเท่ากันทุกแบบ)<br>
                        • เหตุการณ์ {m("E")} (ออกหัวอย่างน้อย 2 ครั้ง คือหัว 2 หรือ 3 ครั้ง) ได้แก่ HHH, HHT, HTH, THH รวม {m("n(E) = 4")} แบบ<br>
                        • ความน่าจะเป็น {m("P(E) = " + frac("n(E)", "n(S)") + " = " + frac("4", "8") + " = " + frac("1", "2"))}
                        <span class="ans-highlight">ตอบ {frac("1", "2")}</span>
                      </div>
                    </div>
                    """,
                },
                {
                    "title": "สูตรความน่าจะเป็น สมบัติพื้นฐาน และตารางลูกเต๋า 2 ลูก",
                    "toc_title": "1.2 สูตรความน่าจะเป็น สมบัติพื้นฐาน และตารางลูกเต๋า 2 ลูก",
                    "toc_desc": "สูตร P(E) = n(E)/n(S) สมบัติ 0 ≤ P(E) ≤ 1 เหตุการณ์ตรงข้าม และตาราง 6×6 การทอยลูกเต๋า 2 ลูก",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 1 · หน้า 2/2</div>
                      <h2 class="ch-title">สูตรความน่าจะเป็น สมบัติพื้นฐาน และตารางลูกเต๋า 2 ลูก</h2>
                      <p class="ch-lead">เมื่อผลลัพธ์ทุกแบบในแซมเปิลสเปซมีโอกาสเกิดขึ้นเท่าๆ กัน เราสามารถคำนวณความน่าจะเป็นได้จากอัตราส่วนของจำนวนผลลัพธ์</p>
                    </div>

                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">สูตรหลัก</span>
                        <div class="mr-title">ความน่าจะเป็นของเหตุการณ์ E</div>
                        <p style="font-size:13.8px; margin:4px 0;">{m("P(E) = " + frac("n(E)", "n(S)") + " = " + frac("จำนวนผลลัพธ์ที่สนใจ", "จำนวนผลลัพธ์ทั้งหมด"))}</p>
                        <p style="margin:2px 0 0 0; font-size:12px; color:#475569;">ตอบเป็นเศษส่วนอย่างต่ำ ทศนิยม หรือร้อยละก็ได้</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">สมบัติพื้นฐาน</span>
                        <div class="mr-title">ขอบเขตและเหตุการณ์ตรงข้าม</div>
                        <p style="margin:2px 0;">• {m("0 ≤ P(E) ≤ 1")} เสมอ<br>• {m("P(E) = 0")} เป็นไปไม่ได้ &nbsp;|&nbsp; {m("P(E) = 1")} เกิดขึ้นแน่นอน<br>• <b>{m("P(ไม่เกิด E) = 1 - P(เกิด E)")}</b></p>
                      </div>
                    </div>

                    <div class="sub-h3">ตาราง 6 × 6 แสดงแซมเปิลสเปซการทอยลูกเต๋าเที่ยงตรง 2 ลูก</div>
                    {SVG_DICE_TABLE}

                    <div class="example-box">
                      <span class="ex-label">ตัวอย่างที่ 2 · การทอยลูกเต๋าเที่ยงตรง 2 ลูกพร้อมกัน</span>
                      <p class="ex-q">ทอยลูกเต๋าเที่ยงตรง 2 ลูกพร้อมกัน 1 ครั้ง จงหาความน่าจะเป็นที่ (ก) ผลรวมของแต้มเท่ากับ 7 &nbsp; (ข) แต้มบนลูกเต๋าทั้งสองลูกต่างกัน</p>
                      <div class="ex-sol">
                        • จากตาราง 6 × 6 จะได้ผลลัพธ์ทั้งหมด {m("n(S) = 36")} แบบ<br>
                        • <b>(ก) ผลรวมเท่ากับ 7:</b> ได้แก่ (1,6), (2,5), (3,4), (4,3), (5,2), (6,1) มี 6 แบบ → {m("P = " + frac("6", "36") + " = " + frac("1", "6"))}<br>
                        • <b>(ข) แต้มต่างกัน:</b> ใช้เหตุการณ์ตรงข้าม แต้มเท่ากันมี 6 แบบ → {m("P(ต่างกัน) = 1 - " + frac("6", "36") + " = " + frac("30", "36") + " = " + frac("5", "6"))}
                        <span class="ans-highlight">ตอบ (ก) {frac("1", "6")}, (ข) {frac("5", "6")}</span>
                      </div>
                    </div>

                    <div class="warn-strip">
                      <b>จุดที่มักพลาดในห้องสอบ:</b> (1) การทอยลูกเต๋า 2 ลูกต้องนับ (2, 5) และ (5, 2) เป็นคนละผลลัพธ์ (รวม 36 แบบ ไม่ใช่ 21 แบบ) &nbsp;|&nbsp;
                      (2) คำว่า "อย่างน้อย 1 ครั้ง" มักคิดง่ายกว่าด้วยสูตร <b>1 − P(ไม่เกิดเลย)</b>
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 1,
                    "tag": "พื้นฐาน · ทอยลูกเต๋า 1 ลูก",
                    "body": "ทอยลูกเต๋าเที่ยงตรง 1 ลูก 1 ครั้ง จงหาความน่าจะเป็นที่จะได้แต้มเป็นจำนวนเฉพาะ",
                    "short_ans": frac("1", "2"),
                    "sol_html": (
                        f"<p>• แซมเปิลสเปซ S = {{1, 2, 3, 4, 5, 6}} → n(S) = 6<br>"
                        f"• แต้มที่เป็นจำนวนเฉพาะ ได้แก่ 2, 3, 5 → n(E) = 3 (หมายเหตุ: 1 ไม่ใช่จำนวนเฉพาะ)<br>"
                        f"• ความน่าจะเป็น P(E) = {frac('3', '6')} = <b>{frac('1', '2')}</b></p>"
                    ),
                },
                {
                    "num": 2,
                    "tag": "พื้นฐาน · โยนเหรียญ 2 เหรียญ",
                    "body": "โยนเหรียญเที่ยงตรง 2 เหรียญพร้อมกัน 1 ครั้ง จงหาความน่าจะเป็นที่เหรียญทั้งสองจะออกหน้าต่างกัน",
                    "short_ans": frac("1", "2"),
                    "sol_html": (
                        f"<p>• แจกแจงผลลัพธ์ทั้งหมด S = {{HH, HT, TH, TT}} → n(S) = 4<br>"
                        f"• เหตุการณ์ที่ออกหน้าต่างกัน E = {{HT, TH}} → n(E) = 2<br>"
                        f"• ความน่าจะเป็น P(E) = {frac('2', '4')} = <b>{frac('1', '2')}</b></p>"
                    ),
                },
                {
                    "num": 3,
                    "tag": "พื้นฐาน · โยนเหรียญ 3 ครั้ง (เหตุการณ์ตรงข้าม)",
                    "body": "โยนเหรียญเที่ยงตรง 1 เหรียญจำนวน 3 ครั้ง จงหาความน่าจะเป็นที่จะออกก้อยอย่างน้อย 1 ครั้ง",
                    "short_ans": frac("7", "8"),
                    "sol_html": (
                        f"<p>• ผลลัพธ์ทั้งหมดจากการโยนเหรียญ 3 ครั้งมี n(S) = 8 แบบ<br>"
                        f"• กรณีตรงข้าม (ไม่ออกก้อยเลย = ออกหัวทั้ง 3 ครั้ง) มีเพียง 1 แบบ คือ HHH → P(ไม่ออกก้อยเลย) = {frac('1', '8')}<br>"
                        f"• ดังนั้น P(ออกก้อยอย่างน้อย 1 ครั้ง) = 1 − {frac('1', '8')} = <b>{frac('7', '8')}</b></p>"
                    ),
                },
                {
                    "num": 4,
                    "tag": "มาตรฐาน · โยนเหรียญและทอยลูกเต๋า",
                    "body": "โยนเหรียญเที่ยงตรง 1 เหรียญ และทอยลูกเต๋าเที่ยงตรง 1 ลูกพร้อมกัน 1 ครั้ง จงหาความน่าจะเป็นที่เหรียญจะออกหัวและลูกเต๋าได้แต้มมากกว่า 4",
                    "short_ans": frac("1", "6"),
                    "sol_html": (
                        f"<p>• เหรียญมี 2 แบบ (H, T) และลูกเต๋ามี 6 แบบ (1–6) รวมทั้งหมด n(S) = 2 × 6 = 12 แบบ<br>"
                        f"• เหตุการณ์ที่เหรียญออกหัวและแต้มมากกว่า 4 ได้แก่ (H, 5) และ (H, 6) → n(E) = 2<br>"
                        f"• ความน่าจะเป็น P(E) = {frac('2', '12')} = <b>{frac('1', '6')}</b></p>"
                    ),
                },
                {
                    "num": 5,
                    "tag": "มาตรฐาน · ลูกเต๋า 2 ลูก (ผลบวกแต้ม)",
                    "body": "ทอยลูกเต๋าเที่ยงตรง 2 ลูกพร้อมกัน 1 ครั้ง จงหาความน่าจะเป็นที่ผลบวกของแต้มบนลูกเต๋าทั้งสองเท่ากับ 9",
                    "short_ans": frac("1", "9"),
                    "sol_html": (
                        f"<p>• จากตารางลูกเต๋า 2 ลูก มีผลลัพธ์ทั้งหมด n(S) = 36 แบบ<br>"
                        f"• คู่ลำดับที่ผลบวกเท่ากับ 9 ได้แก่ (3, 6), (4, 5), (5, 4), (6, 3) รวม n(E) = 4 แบบ<br>"
                        f"• ความน่าจะเป็น P(E) = {frac('4', '36')} = <b>{frac('1', '9')}</b></p>"
                    ),
                },
                {
                    "num": 6,
                    "tag": "มาตรฐาน · ลูกเต๋า 2 ลูก (ผลบวกไม่น้อยกว่า)",
                    "body": "ทอยลูกเต๋าเที่ยงตรง 2 ลูกพร้อมกัน 1 ครั้ง จงหาความน่าจะเป็นที่ผลบวกของแต้มไม่น้อยกว่า 10",
                    "short_ans": frac("1", "6"),
                    "sol_html": (
                        f"<p>• ผลลัพธ์ทั้งหมด n(S) = 36 แบบ<br>"
                        f"• ผลบวกไม่น้อยกว่า 10 คือ 10, 11 หรือ 12:<br>"
                        f"&nbsp;&nbsp;- ผลบวก 10: (4, 6), (5, 5), (6, 4) → 3 แบบ<br>"
                        f"&nbsp;&nbsp;- ผลบวก 11: (5, 6), (6, 5) → 2 แบบ &nbsp;|&nbsp; ผลบวก 12: (6, 6) → 1 แบบ<br>"
                        f"• รวม n(E) = 3 + 2 + 1 = 6 แบบ → P(E) = {frac('6', '36')} = <b>{frac('1', '6')}</b></p>"
                    ),
                },
                {
                    "num": 7,
                    "tag": "มาตรฐาน · ลูกเต๋า 2 ลูก (ผลต่างของแต้ม)",
                    "body": "ทอยลูกเต๋าเที่ยงตรง 2 ลูกพร้อมกัน 1 ครั้ง จงหาความน่าจะเป็นที่ผลต่างของแต้มบนลูกเต๋าทั้งสองเท่ากับ 2",
                    "short_ans": frac("2", "9"),
                    "sol_html": (
                        f"<p>• ผลลัพธ์ทั้งหมด n(S) = 36 แบบ<br>"
                        f"• คู่ลำดับที่แต้มต่างกัน 2 ได้แก่ (1, 3), (3, 1), (2, 4), (4, 2), (3, 5), (5, 3), (4, 6), (6, 4) รวม n(E) = 8 แบบ<br>"
                        f"• ความน่าจะเป็น P(E) = {frac('8', '36')} = <b>{frac('2', '9')}</b></p>"
                    ),
                },
                {
                    "num": 8,
                    "tag": "มาตรฐาน · ลูกเต๋า 2 ลูก (ผลคูณของแต้ม)",
                    "body": "ทอยลูกเต๋าเที่ยงตรง 2 ลูกพร้อมกัน 1 ครั้ง จงหาความน่าจะเป็นที่ผลคูณของแต้มทั้งสองลูกเป็นจำนวนคี่",
                    "short_ans": frac("1", "4"),
                    "sol_html": (
                        f"<p>• ผลคูณของสองจำนวนจะเป็นจำนวนคี่ก็ต่อเมื่อ <b>ทั้งสองจำนวนเป็นจำนวนคี่</b><br>"
                        f"• ลูกเต๋าแต่ละลูกมีแต้มคี่ 3 หน้า คือ {{1, 3, 5}} จึงจับคู่ได้ n(E) = 3 × 3 = 9 แบบ<br>"
                        f"• ความน่าจะเป็น P(E) = {frac('9', '36')} = <b>{frac('1', '4')}</b></p>"
                    ),
                },
                {
                    "num": 9,
                    "tag": "ประยุกต์ · แผนภาพต้นไม้ (ครอบครัวมีบุตร 3 คน)",
                    "body": "ครอบครัวหนึ่งวางแผนจะมีบุตร 3 คน โดยโอกาสที่จะได้บุตรชายหรือบุตรหญิงในแต่ละครั้งเท่ากัน จงหาความน่าจะเป็นที่ครอบครัวนี้จะได้บุตรชาย 2 คน และบุตรหญิง 1 คน",
                    "short_ans": frac("3", "8"),
                    "sol_html": (
                        f"<p>• ใช้แผนภาพต้นไม้เหมือนการโยนเหรียญ 3 ครั้ง (ช = ชาย, ญ = หญิง) ได้ผลลัพธ์ทั้งหมด n(S) = 8 แบบ:<br>"
                        f"&nbsp;&nbsp;ชชช, ชชญ, ชญช, ชญญ, ญชช, ญชญ, ญญช, ญญญ<br>"
                        f"• กรณีที่ได้ชาย 2 คน หญิง 1 คน ได้แก่ ชชญ, ชญช, ญชช รวม n(E) = 3 แบบ<br>"
                        f"• ความน่าจะเป็น P(E) = <b>{frac('3', '8')}</b></p>"
                    ),
                },
                {
                    "num": 10,
                    "tag": "ประยุกต์ · ลูกเต๋า 2 ลูก (เหตุการณ์ตรงข้าม)",
                    "body": "ทอยลูกเต๋าเที่ยงตรง 2 ลูกพร้อมกัน 1 ครั้ง จงหาความน่าจะเป็นที่ผลบวกของแต้มบนลูกเต๋าทั้งสอง<b>ไม่เท่ากับ 8</b>",
                    "short_ans": frac("31", "36"),
                    "sol_html": (
                        f"<p>• คิดจากเหตุการณ์ตรงข้าม: หาคู่ที่ผลบวกเท่ากับ 8 ได้แก่ (2, 6), (3, 5), (4, 4), (5, 3), (6, 2) รวม 5 แบบ<br>"
                        f"• ดังนั้น P(ผลบวก = 8) = {frac('5', '36')}<br>"
                        f"• ความน่าจะเป็นที่ผลบวกไม่เท่ากับ 8 = 1 − {frac('5', '36')} = <b>{frac('31', '36')}</b></p>"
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
            "title": "โจทย์ประยุกต์ความน่าจะเป็นระดับ ม.ต้น",
            "toc_desc": "การหยิบใส่คืน-ไม่ใส่คืนแบบแจกแจงคู่ลำดับ ไพ่ 52 ใบ วงล้อสุ่ม และการตัดสินใจอย่างง่าย",
            "theory_pages": [
                {
                    "title": "การหยิบใส่คืน vs ไม่ใส่คืน และโครงสร้างไพ่ 52 ใบ",
                    "toc_title": "2.1 การหยิบใส่คืน vs ไม่ใส่คืน และโครงสร้างไพ่ 52 ใบ",
                    "toc_desc": "วิธีแจกแจงคู่ลำดับสำหรับการหยิบ 2 ครั้ง และตารางสรุปโครงสร้างไพ่มาตรฐาน 52 ใบ",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
                      <h2 class="ch-title">การหยิบใส่คืน vs ไม่ใส่คืน และโครงสร้างไพ่ 52 ใบ</h2>
                      <p class="ch-lead">โจทย์ยอดนิยมในห้องสอบ ม.3 คือการสุ่มหยิบสิ่งของ 2 ครั้ง และการสุ่มหยิบไพ่ 1 ใบ ซึ่งต้องอ่านเงื่อนไขและรู้จักโครงสร้างให้แม่นยำ</p>
                    </div>

                    <div class="sub-h3">1. แยกความต่าง: หยิบทีละชิ้นแบบ "ใส่คืน" กับ "ไม่ใส่คืน" (ตัวอย่างบัตรเลข 1, 2, 3, 4)</div>
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th style="width:24%;">รูปแบบการหยิบ 2 ชิ้น</th>
                          <th style="width:22%;">จำนวนผลลัพธ์ n(S)</th>
                          <th style="width:54%;">ลักษณะการแจกแจงคู่ลำดับ (ครั้งที่ 1, ครั้งที่ 2)</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>หยิบทีละใบ แบบใส่คืน</b></td>
                          <td>{m("4 × 4 = 16")} แบบ</td>
                          <td>หยิบซ้ำใบเดิมได้ เช่น (1,1), (2,2), (3,3), (4,4) และแยก (1,2) กับ (2,1)</td>
                        </tr>
                        <tr>
                          <td><b>หยิบทีละใบ แบบไม่ใส่คืน</b></td>
                          <td>{m("4 × 3 = 12")} แบบ</td>
                          <td><b>ห้ามซ้ำใบเดิม</b> ตัดคู่ (1,1), (2,2), (3,3), (4,4) ออก เหลือ 12 คู่ลำดับ</td>
                        </tr>
                        <tr>
                          <td><b>หยิบพร้อมกัน 2 ใบ</b></td>
                          <td>แจกแจงได้ 6 คู่</td>
                          <td>ไม่สนใจลำดับ: {{1,2}}, {{1,3}}, {{1,4}}, {{2,3}}, {{2,4}}, {{3,4}} (ค่าความน่าจะเป็นเท่ากับแบบไม่ใส่คืน)</td>
                        </tr>
                      </tbody>
                    </table>

                    <div class="sub-h3">2. ตารางสรุปโครงสร้างไพ่มาตรฐาน 1 สำรับ (52 ใบ)</div>
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th style="width:24%;">ดอกไพ่ (4 ดอก)</th>
                          <th style="width:16%;">สีของไพ่</th>
                          <th style="width:16%;">จำนวนใบ</th>
                          <th style="width:44%;">หน้าไพ่ในแต่ละดอก (13 ใบ)</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>โพดำ (♠)</b></td>
                          <td>สีดำ</td>
                          <td>13 ใบ</td>
                          <td rowspan="2" style="vertical-align:middle;"><b>สีดำรวม 26 ใบ</b><br>แต่ละดอกมี A, 2–10 (ตัวเลข 9 ใบ), และ J, Q, K (ไพ่ขอบ 3 ใบ)</td>
                        </tr>
                        <tr>
                          <td><b>ดอกจิก (♣)</b></td>
                          <td>สีดำ</td>
                          <td>13 ใบ</td>
                        </tr>
                        <tr>
                          <td><b>โพแดง (♥)</b></td>
                          <td>สีแดง</td>
                          <td>13 ใบ</td>
                          <td rowspan="2" style="vertical-align:middle;"><b>สีแดงรวม 26 ใบ</b><br>รวมทั้งสำรับ: ไพ่ A มี 4 ใบ, ตัวเลข 2–10 มี 36 ใบ, J/Q/K มี 12 ใบ</td>
                        </tr>
                        <tr>
                          <td><b>ข้าวหลามตัด (♦)</b></td>
                          <td>สีแดง</td>
                          <td>13 ใบ</td>
                        </tr>
                      </tbody>
                    </table>

                    <div class="example-box">
                      <span class="ex-label">ตัวอย่างที่ 3 · การสุ่มหยิบไพ่ 1 ใบจากสำรับ 52 ใบ</span>
                      <p class="ex-q">สุ่มหยิบไพ่ 1 ใบจากสำรับมาตรฐาน 52 ใบ จงหาความน่าจะเป็นที่จะได้ (ก) ไพ่ดอกโพแดง &nbsp; (ข) ไพ่ J, Q หรือ K สีดำ</p>
                      <div class="ex-sol">
                        • <b>(ก) ไพ่ดอกโพแดง:</b> มี 13 ใบจาก 52 ใบ → {m("P = " + frac("13", "52") + " = " + frac("1", "4"))}<br>
                        • <b>(ข) ไพ่ J, Q, K สีดำ:</b> สีดำมี 2 ดอก (โพดำ, ดอกจิก) ดอกละ 3 ใบ รวม 6 ใบ → {m("P = " + frac("6", "52") + " = " + frac("3", "26"))}
                        <span class="ans-highlight">ตอบ (ก) {frac("1", "4")}, (ข) {frac("3", "26")}</span>
                      </div>
                    </div>
                    """,
                },
                {
                    "title": "วงล้อสุ่ม ลูกบอล การคาดการณ์ และเกมตัดสินใจอย่างง่าย",
                    "toc_title": "2.2 วงล้อสุ่ม ลูกบอล การคาดการณ์ และเกมตัดสินใจอย่างง่าย",
                    "toc_desc": "แผนภาพวงล้อสุ่มและเทียบใส่คืน-ไม่ใส่คืน การคาดการณ์จำนวนครั้ง และการเปรียบเทียบโอกาสชนะ",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 2 · หน้า 2/2</div>
                      <h2 class="ch-title">วงล้อสุ่ม ลูกบอล การคาดการณ์ และเกมตัดสินใจอย่างง่าย</h2>
                      <p class="ch-lead">นำความรู้เรื่องความน่าจะเป็นไปประยุกต์กับวงล้อสุ่ม การหยิบลูกบอล การคาดการณ์ผลเมื่อทดลองซ้ำ และการเลือกทางเลือกที่คุ้มค่ากว่า</p>
                    </div>

                    {SVG_SPINNER_REPLACEMENT}

                    <div class="sub-h3">หลักการประยุกต์ที่ออกสอบบ่อยในระดับ ม.3</div>
                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">การคาดการณ์</span>
                        <div class="mr-title">จำนวนครั้งที่คาดว่าจะเกิดเหตุการณ์</div>
                        <p style="margin:3px 0;">เมื่อทดลองสุ่มซ้ำ {m("N")} ครั้ง จำนวนครั้งที่คาดว่าจะเกิดเหตุการณ์ {m("E")} คือ:<br><b>{m("จำนวนครั้งที่คาดการณ์ = N × P(E)")}</b></p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">การตัดสินใจ</span>
                        <div class="mr-title">การเปรียบเทียบโอกาสชนะในเกม</div>
                        <p style="margin:3px 0;">คำนวณ {m("P(ชนะ)")} ของแต่ละทางเลือกแล้วนำมาเทียบกัน (ทำส่วนให้เท่ากันหรือแปลงเป็นทศนิยม) ทางเลือกที่ค่ามากกว่าย่อมมีโอกาสชนะสูงกว่า</p>
                      </div>
                    </div>

                    <div class="example-box">
                      <span class="ex-label">ตัวอย่างที่ 4 · หยิบลูกบอล 2 ครั้งแบบใส่คืน vs ไม่ใส่คืน</span>
                      <p class="ex-q">ถุงใบหนึ่งมีลูกบอลสีชมพู 2 ลูก (ช1, ช2) และสีฟ้า 1 ลูก (ฟ1) สุ่มหยิบทีละ 1 ลูก 2 ครั้ง จงหาความน่าจะเป็นที่ได้ลูกบอลสีเดียวกันทั้งสองครั้งเมื่อ (ก) หยิบแบบใส่คืน &nbsp; (ข) หยิบแบบไม่ใส่คืน</p>
                      <div class="ex-sol">
                        • <b>(ก) แบบใส่คืน:</b> จากแผนภาพด้านบนมี {m("n(S) = 9")} แบบ กรณีสีเดียวกันมี 5 แบบ คือ (ช1,ช1), (ช1,ช2), (ช2,ช1), (ช2,ช2), (ฟ1,ฟ1) → {m("P = " + frac("5", "9"))}<br>
                        • <b>(ข) แบบไม่ใส่คืน:</b> มี {m("n(S) = 6")} แบบ กรณีสีเดียวกันมี 2 แบบ คือ (ช1,ช2), (ช2,ช1) → {m("P = " + frac("2", "6") + " = " + frac("1", "3"))}
                        <span class="ans-highlight">ตอบ (ก) {frac("5", "9")}, (ข) {frac("1", "3")}</span>
                      </div>
                    </div>

                    <div class="warn-strip">
                      <b>ข้อควรระวังเมื่อมีสิ่งของสีเดียวกันหลายชิ้น:</b> ให้ตั้งชื่อแยกแต่ละชิ้นเสมอ เช่น ช1, ช2, ช3 เพื่อให้แต่ละชิ้นมีโอกาสถูกหยิบเท่ากันจริง ๆ ไม่เช่นนั้นจะนับ {m("n(S)")} และ {m("n(E)")} ผิดพลาด
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 11,
                    "tag": "พื้นฐาน · สุ่มหยิบลูกบอล 1 ลูก",
                    "body": "กล่องใบหนึ่งมีลูกบอลขนาดเท่ากัน 12 ลูก เป็นสีแดง 5 ลูก สีฟ้า 4 ลูก และสีเหลือง 3 ลูก สุ่มหยิบลูกบอลขึ้นมา 1 ลูก จงหาความน่าจะเป็นที่จะได้ลูกบอล<b>ไม่ใช่สีแดง</b>",
                    "short_ans": frac("7", "12"),
                    "sol_html": (
                        f"<p>• ลูกบอลทั้งหมด n(S) = 5 + 4 + 3 = 12 ลูก<br>"
                        f"• ลูกบอลที่ไม่ใช่สีแดง (สีฟ้าหรือสีเหลือง) = 4 + 3 = 7 ลูก<br>"
                        f"• ความน่าจะเป็น P(ไม่ใช่สีแดง) = <b>{frac('7', '12')}</b></p>"
                    ),
                },
                {
                    "num": 12,
                    "tag": "พื้นฐาน · ฉลากหมายเลข 1 ถึง 20",
                    "body": "กล่องใบหนึ่งบรรจุฉลากหมายเลข 1 ถึง 20 อย่างละ 1 ใบ สุ่มหยิบฉลากขึ้นมา 1 ใบ จงหาความน่าจะเป็นที่จะได้หมายเลขที่หารด้วย 3 หรือ 5 ลงตัว",
                    "short_ans": frac("9", "20"),
                    "sol_html": (
                        f"<p>• ฉลากทั้งหมด n(S) = 20 ใบ<br>"
                        f"• หมายเลขที่หารด้วย 3 ลงตัว: 3, 6, 9, 12, 15, 18 (6 ใบ)<br>"
                        f"• หมายเลขที่หารด้วย 5 ลงตัว: 5, 10, 15, 20 (4 ใบ) — สังเกตว่า 15 ซ้ำกัน 1 ใบ<br>"
                        f"• รวม n(E) = 6 + 4 − 1 = 9 ใบ → ความน่าจะเป็น P(E) = <b>{frac('9', '20')}</b></p>"
                    ),
                },
                {
                    "num": 13,
                    "tag": "พื้นฐาน · ไพ่มาตรฐาน 52 ใบ",
                    "body": "สุ่มหยิบไพ่ 1 ใบจากสำรับมาตรฐาน 52 ใบ จงหาความน่าจะเป็นที่จะได้ไพ่สีแดงที่เป็นตัวเลขตั้งแต่ 2 ถึง 10",
                    "short_ans": frac("9", "26"),
                    "sol_html": (
                        f"<p>• ไพ่ทั้งหมด n(S) = 52 ใบ<br>"
                        f"• ไพ่สีแดงมี 2 ดอก (โพแดงและข้าวหลามตัด) แต่ละดอกมีไพ่ตัวเลข 2 ถึง 10 จำนวน 9 ใบ<br>"
                        f"• ดังนั้น n(E) = 2 × 9 = 18 ใบ → P(E) = {frac('18', '52')} = <b>{frac('9', '26')}</b></p>"
                    ),
                },
                {
                    "num": 14,
                    "tag": "มาตรฐาน · ไพ่ 52 ใบ (เงื่อนไข \"หรือ\")",
                    "body": "สุ่มหยิบไพ่ 1 ใบจากสำรับมาตรฐาน 52 ใบ จงหาความน่าจะเป็นที่จะได้ไพ่ดอกข้าวหลามตัดหรือไพ่หมายเลข 7",
                    "short_ans": frac("4", "13"),
                    "sol_html": (
                        f"<p>• ไพ่ดอกข้าวหลามตัดมี 13 ใบ และไพ่หมายเลข 7 มี 4 ใบ<br>"
                        f"• มีไพ่ที่ซ้ำกันทั้งสองเงื่อนไขอยู่ 1 ใบ คือ <b>7 ข้าวหลามตัด</b><br>"
                        f"• รวม n(E) = 13 + 4 − 1 = 16 ใบ → P(E) = {frac('16', '52')} = <b>{frac('4', '13')}</b></p>"
                    ),
                },
                {
                    "num": 15,
                    "tag": "มาตรฐาน · หยิบใส่คืน (บัตรตัวเลข)",
                    "body": "มีบัตรตัวเลข 1, 2, 3, 4 อย่างละ 1 ใบ สุ่มหยิบทีละ 1 ใบจำนวน 2 ครั้ง โดย<b>ใส่คืน</b>ก่อนหยิบครั้งที่สอง จงหาความน่าจะเป็นที่ผลบวกของตัวเลขทั้งสองใบเป็นจำนวนคู่",
                    "short_ans": frac("1", "2"),
                    "sol_html": (
                        f"<p>• หยิบแบบใส่คืนได้คู่ลำดับทั้งหมด n(S) = 4 × 4 = 16 แบบ<br>"
                        f"• ผลบวกจะเป็นจำนวนคู่เมื่อได้ (คี่, คี่) หรือ (คู่, คู่):<br>"
                        f"&nbsp;&nbsp;- (คี่, คี่): (1,1), (1,3), (3,1), (3,3) → 4 แบบ<br>"
                        f"&nbsp;&nbsp;- (คู่, คู่): (2,2), (2,4), (4,2), (4,4) → 4 แบบ<br>"
                        f"• รวม n(E) = 8 แบบ → P(E) = {frac('8', '16')} = <b>{frac('1', '2')}</b></p>"
                    ),
                },
                {
                    "num": 16,
                    "tag": "มาตรฐาน · หยิบไม่ใส่คืน (บัตรตัวเลข)",
                    "body": "มีบัตรตัวเลข 1, 2, 3, 4 อย่างละ 1 ใบ สุ่มหยิบทีละ 1 ใบจำนวน 2 ครั้ง โดย<b>ไม่ใส่คืน</b> จงหาความน่าจะเป็นที่ผลบวกของตัวเลขทั้งสองใบมากกว่า 5",
                    "short_ans": frac("1", "3"),
                    "sol_html": (
                        f"<p>• หยิบแบบไม่ใส่คืน (ห้ามซ้ำใบเดิม) ได้คู่ลำดับทั้งหมด n(S) = 4 × 3 = 12 แบบ<br>"
                        f"• คู่ลำดับที่ผลบวกมากกว่า 5 ได้แก่ (2, 4), (4, 2), (3, 4), (4, 3) รวม n(E) = 4 แบบ<br>"
                        f"• ความน่าจะเป็น P(E) = {frac('4', '12')} = <b>{frac('1', '3')}</b></p>"
                    ),
                },
                {
                    "num": 17,
                    "tag": "มาตรฐาน · หยิบลูกบอลไม่ใส่คืน (แจกแจงคู่ลำดับ)",
                    "body": "ถุงใบหนึ่งมีลูกบอลสีชมพู 3 ลูก และสีฟ้า 2 ลูก สุ่มหยิบลูกบอลทีละ 1 ลูกจำนวน 2 ครั้ง โดย<b>ไม่ใส่คืน</b> จงหาความน่าจะเป็นที่จะได้ลูกบอลต่างสีกัน",
                    "short_ans": frac("3", "5"),
                    "sol_html": (
                        f"<p>• แยกชื่อลูกบอลเป็น ช1, ช2, ช3 และ ฟ1, ฟ2 รวม 5 ลูก หยิบ 2 ครั้งไม่ใส่คืนได้ n(S) = 5 × 4 = 20 แบบ<br>"
                        f"• กรณีต่างสีกันแบ่งเป็น 2 ลำดับ:<br>"
                        f"&nbsp;&nbsp;- ครั้งแรกชมพู ครั้งที่สองฟ้า: 3 × 2 = 6 แบบ<br>"
                        f"&nbsp;&nbsp;- ครั้งแรกฟ้า ครั้งที่สองชมพู: 2 × 3 = 6 แบบ<br>"
                        f"• รวม n(E) = 6 + 6 = 12 แบบ → P(E) = {frac('12', '20')} = <b>{frac('3', '5')}</b></p>"
                    ),
                },
                {
                    "num": 18,
                    "tag": "มาตรฐาน · วงล้อสุ่ม (ขนาดมุมองศา)",
                    "body": "วงล้อสุ่มวงหนึ่งแบ่งพื้นที่ออกเป็น 4 โซนสี ได้แก่ สีชมพูทำมุมที่จุดศูนย์กลาง 90° สีฟ้าทำมุม 120° สีเหลืองทำมุม 60° และส่วนที่เหลือเป็นสีเขียว เมื่อหมุนวงล้อ 1 ครั้ง จงหาความน่าจะเป็นที่เข็มจะชี้ช่องสีฟ้าหรือสีเขียว",
                    "short_ans": frac("7", "12"),
                    "sol_html": (
                        f"<p>• มุมรอบจุดศูนย์กลางเท่ากับ 360° ดังนั้นมุมของช่องสีเขียว = 360° − (90° + 120° + 60°) = 90°<br>"
                        f"• ผลรวมมุมของสีฟ้าหรือสีเขียว = 120° + 90° = 210°<br>"
                        f"• ความน่าจะเป็น P(ฟ้าหรือเขียว) = {frac('210°', '360°')} = <b>{frac('7', '12')}</b></p>"
                    ),
                },
                {
                    "num": 19,
                    "tag": "ประยุกต์ · วงล้อสุ่มและการคาดการณ์",
                    "body": "ร้านกาแฟจัดกิจกรรมหมุนวงล้อที่แบ่งออกเป็น 8 ช่องเท่ากัน ประกอบด้วยช่อง \"ฟรี 1 แก้ว\" 1 ช่อง ช่อง \"ลด 50%\" 2 ช่อง และช่อง \"ลด 10%\" 5 ช่อง หากในหนึ่งวันมีลูกค้าหมุนวงล้อ 160 คน คาดว่าจะมีลูกค้าได้รับรางวัล \"ฟรี 1 แก้ว\" หรือ \"ลด 50%\" รวมกันประมาณกี่คน",
                    "short_ans": "60 คน",
                    "sol_html": (
                        f"<p>• จำนวนช่องรางวัล \"ฟรี 1 แก้ว\" หรือ \"ลด 50%\" = 1 + 2 = 3 ช่อง จากทั้งหมด 8 ช่อง<br>"
                        f"• ความน่าจะเป็น P(E) = {frac('3', '8')}<br>"
                        f"• จากลูกค้า 160 คน คาดว่าจะได้รับรางวัลดังกล่าวประมาณ 160 × {frac('3', '8')} = 20 × 3 = <b>60 คน</b></p>"
                    ),
                },
                {
                    "num": 20,
                    "tag": "ท้าทาย · เกมและการตัดสินใจอย่างง่าย",
                    "body": "ในเกมสุ่มรางวัลมีกล่องให้เลือก 2 ใบ กล่อง A มีลูกบอลสีทอง 3 ลูก และสีเงิน 5 ลูก ส่วนกล่อง B มีลูกบอลสีทอง 4 ลูก และสีเงิน 8 ลูก หากผู้เล่นต้องสุ่มหยิบลูกบอล 1 ลูกให้ได้สีทองจึงจะชนะ ควรเลือกกล่องใดเพราะเหตุใด และความน่าจะเป็นที่จะชนะของกล่องที่เลือกมีค่าเท่าใด",
                    "short_ans": f"เลือกกล่อง A (ความน่าจะเป็น {frac('3', '8')})",
                    "sol_html": (
                        f"<p>• กล่อง A มีลูกบอลทั้งหมด 3 + 5 = 8 ลูก → P(ชนะจาก A) = {frac('3', '8')} = {frac('9', '24')} (หรือ 0.375)<br>"
                        f"• กล่อง B มีลูกบอลทั้งหมด 4 + 8 = 12 ลูก → P(ชนะจาก B) = {frac('4', '12')} = {frac('1', '3')} = {frac('8', '24')} (หรือ ≈ 0.333)<br>"
                        f"• เนื่องจาก {frac('9', '24')} &gt; {frac('8', '24')} จึง<b>ควรเลือกกล่อง A</b> เพราะมีโอกาสหยิบได้ลูกบอลสีทองสูงกว่า โดยมีความน่าจะเป็น <b>{frac('3', '8')}</b></p>"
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
