#!/usr/bin/env python3
"""
WannBreeze Math Handout บทที่ 11 : หลักการนับเบื้องต้นและความน่าจะเป็น (Counting & Probability)
------------------------------------------------------------------------------------------------
- ส่วนที่ 1 : หลักการนับเบื้องต้น (กฎการบวก-คูณ, แฟกทอเรียล, เรียงสับเปลี่ยน P(n,r) แถวตรง/ซ้ำ/วงกลม,
              จัดหมู่ C(n,r) และทฤษฎีบททวินาม) 2 หน้าเนื้อหา + SVG แผนภาพต้นไม้ & เทียบ P vs C + 10 ข้อ
- ส่วนที่ 2 : ความน่าจะเป็น (แซมเปิลสเปซ, เหตุการณ์, ความน่าจะเป็นกับเซต, เหตุการณ์อิสระ และโจทย์ประยุกต์)
              — 2 หน้าเนื้อหา + SVG แผนภาพเวนน์ความน่าจะเป็น + 10 ข้อ
- ตรวจสอบคำตอบทุกข้อ (20 ข้อ + ตัวอย่าง 4 ข้อ) ด้วย Python assert (math.comb, math.perm, Fraction, brute-force)
  ก่อนสร้างไฟล์ PDF
"""
import itertools
import math
import sys
from fractions import Fraction

sys.path.insert(0, "/Users/pongsakron/Documents/WannBreeze/tools")
from wannbreeze_handout_engine import build_handout_pdf, comb_sym, frac, m

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/WannBreeze_บทที่11_หลักการนับเบื้องต้นและความน่าจะเป็น.pdf"


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL 20 PROBLEMS + 4 WORKED EXAMPLES)
# ==============================================================================
def verify_all_answers():
    # ------------------ WORKED EXAMPLES CHECK ------------------
    # Example 1: 3-digit even numbers from {0,1,2,3,4} without repetition
    ex1_bf = [
        p for p in itertools.permutations([0, 1, 2, 3, 4], 3)
        if p[0] != 0 and p[2] % 2 == 0
    ]
    assert len(ex1_bf) == 30
    assert 4 * 3 * 1 + 3 * 3 * 2 == 30

    # Example 2: coefficient of x^3 in (2x - 1)^5
    ex2_coeff = math.comb(5, 2) * (2 ** 3) * ((-1) ** 2)
    assert ex2_coeff == 80

    # Example 3: P(M) = 0.65, P(E) = 0.55, P(M n E) = 0.30
    p_m, p_e, p_me = Fraction(65, 100), Fraction(55, 100), Fraction(30, 100)
    assert p_m + p_e - p_me == Fraction(9, 10)
    assert 1 - (p_m + p_e - p_me) == Fraction(1, 10)

    # Example 4: Ping (3/4), Por (2/5) independent => P(at least one passes) = 17/20
    p_ping, p_por = Fraction(3, 4), Fraction(2, 5)
    ex4 = 1 - (1 - p_ping) * (1 - p_por)
    assert ex4 == Fraction(17, 20)
    assert p_ping + p_por - p_ping * p_por == Fraction(17, 20)

    # ------------------ PART 1: COUNTING PRINCIPLES (10 Qs) ------------------
    # Q1: 4 drinks, (5 cakes or 3 cookies) => 4 * (5 + 3) = 32
    q1 = 4 * (5 + 3)
    assert q1 == 32

    # Q2: 3-digit odd numbers from {0,1,2,3,4,5}, no repetition
    q2_bf = [
        p for p in itertools.permutations([0, 1, 2, 3, 4, 5], 3)
        if p[0] != 0 and p[2] % 2 == 1
    ]
    q2_formula = 3 * 4 * 4
    assert len(q2_bf) == q2_formula == 48

    # Q3: P(n, 4) = 10 * P(n - 1, 2), n >= 4 => n = 5
    q3_sols = [n for n in range(4, 50) if math.perm(n, 4) == 10 * math.perm(n - 1, 2)]
    assert q3_sols == [5]

    # Q4: 4 distinct Math books, 3 distinct Physics books; no two Physics adjacent
    q4_formula = math.factorial(4) * math.perm(5, 3)
    # Brute-force check on labels M0..M3 and P0..P2
    books = [("M", i) for i in range(4)] + [("P", i) for i in range(3)]
    q4_bf = sum(
        1 for perm in itertools.permutations(books)
        if all(not (perm[i][0] == "P" and perm[i + 1][0] == "P") for i in range(6))
    )
    assert q4_formula == q4_bf == 1440

    # Q5: Permutations of SUCCESS where all 3 S's are adjacent
    q5_formula = math.factorial(5) // math.factorial(2)
    q5_bf = {
        "".join(p) for p in itertools.permutations("SUCCESS")
        if "SSS" in "".join(p)
    }
    assert q5_formula == len(q5_bf) == 60

    # Q6: 4 boys & 4 girls around a circular table, alternating
    q6_formula = math.factorial(4 - 1) * math.factorial(4)
    # Fix Boy 0 at seat 0; seats 2,4,6 for remaining 3 boys, seats 1,3,5,7 for 4 girls
    q6_bf = len(list(itertools.permutations([1, 2, 3]))) * len(list(itertools.permutations([0, 1, 2, 3])))
    assert q6_formula == q6_bf == 144

    # Q7: 5 M.4 students, 4 M.5 students; choose 4 with at least 2 from M.5
    q7_direct = (
        math.comb(4, 2) * math.comb(5, 2)
        + math.comb(4, 3) * math.comb(5, 1)
        + math.comb(4, 4) * math.comb(5, 0)
    )
    q7_comp = math.comb(9, 4) - math.comb(5, 4) - math.comb(5, 3) * math.comb(4, 1)
    assert q7_direct == q7_comp == 81

    # Q8: Triangles from 5 points on line L1 and 4 points on parallel line L2
    q8_direct = math.comb(5, 2) * math.comb(4, 1) + math.comb(5, 1) * math.comb(4, 2)
    q8_comp = math.comb(9, 3) - math.comb(5, 3) - math.comb(4, 3)
    assert q8_direct == q8_comp == 70

    # Q9: Constant term of (x^2 - 2/x)^6
    # Exponent of x is 2*(6-r) - r = 12 - 3r = 0 => r = 4
    r9 = 4
    assert 2 * (6 - r9) - r9 == 0
    q9 = math.comb(6, r9) * ((-2) ** r9)
    assert q9 == 240

    # Q10: Coefficient of x^3 in (1 + 2x)(x - 1)^5
    # Verify via full polynomial multiplication
    # (x - 1)^5 = sum_{k=0}^5 C(5,k) (-1)^{5-k} x^k
    poly_a = {0: 1, 1: 2}
    poly_b = {k: math.comb(5, k) * ((-1) ** (5 - k)) for k in range(6)}
    prod_poly = {}
    for da, ca in poly_a.items():
        for db, cb in poly_b.items():
            prod_poly[da + db] = prod_poly.get(da + db, 0) + ca * cb
    q10_formula = math.comb(5, 2) * ((-1) ** 2) + 2 * math.comb(5, 3) * ((-1) ** 3)
    assert prod_poly[3] == q10_formula == -10

    # ------------------ PART 2: PROBABILITY (10 Qs) ------------------
    # Q1: Toss fair coin 4 times; P(more heads than tails)
    coin_space = list(itertools.product(["H", "T"], repeat=4))
    q2_1_bf = Fraction(sum(1 for seq in coin_space if seq.count("H") > seq.count("T")), len(coin_space))
    q2_1_formula = Fraction(math.comb(4, 3) + math.comb(4, 4), 2 ** 4)
    assert q2_1_bf == q2_1_formula == Fraction(5, 16)

    # Q2: Roll 2 fair dice; P(|a - b| = 2)
    dice_space = list(itertools.product(range(1, 7), repeat=2))
    q2_2_bf = Fraction(sum(1 for a, b in dice_space if abs(a - b) == 2), len(dice_space))
    assert q2_2_bf == Fraction(8, 36) == Fraction(2, 9)

    # Q3: Random integer 1..60; P(divisible by 4 or 6)
    q2_3_bf = Fraction(sum(1 for x in range(1, 61) if x % 4 == 0 or x % 6 == 0), 60)
    q2_3_formula = Fraction(60 // 4 + 60 // 6 - 60 // math.lcm(4, 6), 60)
    assert q2_3_bf == q2_3_formula == Fraction(1, 3)

    # Q4: 6 blue pens, 4 red pens; draw 3 simultaneously; P(at least 1 red)
    q2_4_comp = 1 - Fraction(math.comb(6, 3), math.comb(10, 3))
    q2_4_direct = Fraction(
        math.comb(4, 1) * math.comb(6, 2)
        + math.comb(4, 2) * math.comb(6, 1)
        + math.comb(4, 3) * math.comb(6, 0),
        math.comb(10, 3),
    )
    assert q2_4_comp == q2_4_direct == Fraction(5, 6)

    # Q5: Random 5-digit number from {1,2,3,4,5} (no repeat); P(> 30000 and even)
    perms5 = list(itertools.permutations([1, 2, 3, 4, 5]))
    q2_5_bf = Fraction(
        sum(1 for p in perms5 if p[0] >= 3 and p[-1] % 2 == 0),
        len(perms5),
    )
    q2_5_formula = Fraction(2 * 2 * math.factorial(3) + 1 * 1 * math.factorial(3), math.factorial(5))
    assert q2_5_bf == q2_5_formula == Fraction(1, 4)

    # Q6: P(A) = 0.55, P(B) = 0.40, P(A' n B') = 0.25 => P(A - B) = 0.35 = 7/20
    pa6, pb6, pnone6 = Fraction(55, 100), Fraction(40, 100), Fraction(25, 100)
    p_union6 = 1 - pnone6
    p_inter6 = pa6 + pb6 - p_union6
    p_diff6 = pa6 - p_inter6
    assert p_union6 == Fraction(3, 4)
    assert p_inter6 == Fraction(1, 5)
    assert p_diff6 == Fraction(7, 20)
    assert float(p_diff6) == 0.35

    # Q7: Independent archers Nut (4/5) and Boss (2/3); P(exactly one hits)
    p_nut, p_boss = Fraction(4, 5), Fraction(2, 3)
    q2_7 = p_nut * (1 - p_boss) + (1 - p_nut) * p_boss
    assert q2_7 == Fraction(2, 5)

    # Q8: Independent A, B with P(A) = 3/5, P(A u B) = 4/5 => P(B) = 1/2
    pa8, punion8 = Fraction(3, 5), Fraction(4, 5)
    pb8 = (punion8 - pa8) / (1 - pa8)
    assert pb8 == Fraction(1, 2)
    assert pa8 + pb8 - pa8 * pb8 == punion8

    # Q9: Random arrangement of MATHS; P(M,A adjacent AND T not first)
    maths_perms = list(itertools.permutations("MATHS"))
    q2_9_bf = Fraction(
        sum(
            1 for p in maths_perms
            if ("MA" in "".join(p) or "AM" in "".join(p)) and p[0] != "T"
        ),
        len(maths_perms),
    )
    q2_9_formula = Fraction(math.factorial(4) * 2 - math.factorial(3) * 2, math.factorial(5))
    assert q2_9_bf == q2_9_formula == Fraction(3, 10)

    # Q10: Circuit A in series with (B || C); P(A)=4/5, P(B)=3/4, P(C)=2/3 independent
    pa10, pb10, pc10 = Fraction(4, 5), Fraction(3, 4), Fraction(2, 3)
    q2_10_formula = pa10 * (1 - (1 - pb10) * (1 - pc10))
    # Brute-force sum over all 8 independent on/off states
    q2_10_bf = Fraction(0)
    for a_on, b_on, c_on in itertools.product([True, False], repeat=3):
        prob = (pa10 if a_on else 1 - pa10) * (pb10 if b_on else 1 - pb10) * (pc10 if c_on else 1 - pc10)
        if a_on and (b_on or c_on):
            q2_10_bf += prob
    assert q2_10_formula == q2_10_bf == Fraction(11, 15)


# ==============================================================================
# 2. CRISP INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE THEME)
# ==============================================================================
SVG_TREE_COUNTING = """
<svg viewBox="0 0 640 152" width="100%" height="146" xmlns="http://www.w3.org/2000/svg"
     style="display:block; margin: 2px auto 8px auto;">
  <!-- ============ LEFT PANEL: TREE DIAGRAM ============ -->
  <rect x="4" y="4" width="374" height="144" rx="11" fill="#FAFBFD" stroke="#D9E8F7" stroke-width="1.3"/>
  <rect x="64" y="10" width="254" height="20" rx="10" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="191" y="24" text-anchor="middle" font-size="10.8" font-weight="700" fill="#BE3B78">
    แผนภาพต้นไม้ : เสื้อ 2 สี × กางเกง 3 แบบ = 6 ชุด
  </text>

  <!-- Branches: Start -> Shirt -->
  <line x1="58" y1="86" x2="112" y2="56" stroke="#EC74A8" stroke-width="2"/>
  <line x1="58" y1="86" x2="112" y2="116" stroke="#3B9EE3" stroke-width="2"/>

  <!-- Branches: Shirt 1 -> Pants -->
  <line x1="176" y1="56" x2="232" y2="41" stroke="#EC74A8" stroke-width="1.6"/>
  <line x1="176" y1="56" x2="232" y2="56" stroke="#EC74A8" stroke-width="1.6"/>
  <line x1="176" y1="56" x2="232" y2="71" stroke="#EC74A8" stroke-width="1.6"/>

  <!-- Branches: Shirt 2 -> Pants -->
  <line x1="176" y1="116" x2="232" y2="101" stroke="#3B9EE3" stroke-width="1.6"/>
  <line x1="176" y1="116" x2="232" y2="116" stroke="#3B9EE3" stroke-width="1.6"/>
  <line x1="176" y1="116" x2="232" y2="131" stroke="#3B9EE3" stroke-width="1.6"/>

  <!-- Start Node -->
  <circle cx="38" cy="86" r="20" fill="#EEF8FF" stroke="#5BB6F0" stroke-width="2"/>
  <text x="38" y="90" text-anchor="middle" font-size="10.5" font-weight="700" fill="#256BA8">เริ่ม</text>

  <!-- Shirt Nodes -->
  <rect x="112" y="44" width="64" height="24" rx="7" fill="#FFF0F6" stroke="#EC74A8" stroke-width="1.8"/>
  <text x="144" y="60" text-anchor="middle" font-size="10.5" font-weight="700" fill="#BE3B78">เสื้อชมพู</text>

  <rect x="112" y="104" width="64" height="24" rx="7" fill="#EEF8FF" stroke="#3B9EE3" stroke-width="1.8"/>
  <text x="144" y="120" text-anchor="middle" font-size="10.5" font-weight="700" fill="#256BA8">เสื้อฟ้า</text>

  <!-- Pants + Outcome Pills -->
  <g font-size="9.5" font-weight="600">
    <rect x="232" y="34" width="44" height="14" rx="4" fill="#FFFFFF" stroke="#F7C2DA"/>
    <text x="254" y="44" text-anchor="middle" fill="#BE3B78">ขาว</text>
    <text x="285" y="44" fill="#475569">→ (ชมพู, ขาว)</text>

    <rect x="232" y="49" width="44" height="14" rx="4" fill="#FFFFFF" stroke="#F7C2DA"/>
    <text x="254" y="59" text-anchor="middle" fill="#BE3B78">ครีม</text>
    <text x="285" y="59" fill="#475569">→ (ชมพู, ครีม)</text>

    <rect x="232" y="64" width="44" height="14" rx="4" fill="#FFFFFF" stroke="#F7C2DA"/>
    <text x="254" y="74" text-anchor="middle" fill="#BE3B78">ดำ</text>
    <text x="285" y="74" fill="#475569">→ (ชมพู, ดำ)</text>

    <rect x="232" y="94" width="44" height="14" rx="4" fill="#FFFFFF" stroke="#BAE0FA"/>
    <text x="254" y="104" text-anchor="middle" fill="#256BA8">ขาว</text>
    <text x="285" y="104" fill="#475569">→ (ฟ้า, ขาว)</text>

    <rect x="232" y="109" width="44" height="14" rx="4" fill="#FFFFFF" stroke="#BAE0FA"/>
    <text x="254" y="119" text-anchor="middle" fill="#256BA8">ครีม</text>
    <text x="285" y="119" fill="#475569">→ (ฟ้า, ครีม)</text>

    <rect x="232" y="124" width="44" height="14" rx="4" fill="#FFFFFF" stroke="#BAE0FA"/>
    <text x="254" y="134" text-anchor="middle" fill="#256BA8">ดำ</text>
    <text x="285" y="134" fill="#475569">→ (ฟ้า, ดำ)</text>
  </g>

  <!-- ============ RIGHT PANEL: FACTORIAL QUICK TABLE ============ -->
  <rect x="388" y="4" width="248" height="144" rx="11" fill="#FFF9FC" stroke="#F6D2E4" stroke-width="1.3"/>
  <rect x="424" y="10" width="176" height="20" rx="10" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="512" y="24" text-anchor="middle" font-size="10.8" font-weight="700" fill="#256BA8">
    แฟกทอเรียล (n!) ที่ควรจำให้คล่อง
  </text>

  <text x="512" y="47" text-anchor="middle" font-size="11.2" font-weight="700" fill="#254B73">
    n! = n × (n−1) × (n−2) × … × 1
  </text>

  <!-- 2-column pills -->
  <g font-size="10.6" font-weight="700">
    <rect x="402" y="56" width="104" height="21" rx="6" fill="#FFF0F6" stroke="#F7C2DA"/>
    <text x="454" y="70" text-anchor="middle" fill="#BE3B78">0! = 1  (ห้ามลืม)</text>

    <rect x="518" y="56" width="104" height="21" rx="6" fill="#EEF8FF" stroke="#BAE0FA"/>
    <text x="570" y="70" text-anchor="middle" fill="#256BA8">1! = 1 · 2! = 2</text>

    <rect x="402" y="83" width="104" height="21" rx="6" fill="#EEF8FF" stroke="#BAE0FA"/>
    <text x="454" y="97" text-anchor="middle" fill="#256BA8">3! = 6 · 4! = 24</text>

    <rect x="518" y="83" width="104" height="21" rx="6" fill="#FFF0F6" stroke="#F7C2DA"/>
    <text x="570" y="97" text-anchor="middle" fill="#BE3B78">5! = 120</text>

    <rect x="402" y="110" width="220" height="24" rx="7" fill="#FFFFFF" stroke="#D9E8F7"/>
    <text x="512" y="126" text-anchor="middle" font-size="10.3" fill="#254B73">
      6! = 720  |  ทริคตัดทอน: n! = n · (n−1)!
    </text>
  </g>
</svg>
"""

SVG_P_VS_C = """
<svg viewBox="0 0 640 144" width="100%" height="138" xmlns="http://www.w3.org/2000/svg"
     style="display:block; margin: 2px auto 8px auto;">
  <defs>
    <linearGradient id="vsGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#EC74A8"/>
      <stop offset="100%" stop-color="#5BB6F0"/>
    </linearGradient>
  </defs>

  <!-- ============ LEFT: PERMUTATION P(n,r) ============ -->
  <rect x="4" y="4" width="276" height="136" rx="11" fill="#FFF5FA" stroke="#EC74A8" stroke-width="1.7"/>
  <rect x="18" y="12" width="150" height="21" rx="10" fill="#EC74A8"/>
  <text x="93" y="26" text-anchor="middle" font-size="10.8" font-weight="700" fill="#FFFFFF">
    เรียงสับเปลี่ยน : P(n, r)
  </text>
  <text x="178" y="26" font-size="10.8" font-weight="800" fill="#BE3B78">ลำดับสำคัญ</text>

  <text x="18" y="50" font-size="10.5" fill="#334155">
    ตัวอย่าง: เลือก <tspan font-weight="700" fill="#BE3B78">หัวหน้า + รองฯ</tspan> จาก {A, B, C}
  </text>
  <text x="18" y="65" font-size="10" fill="#64748B">
    สลับตำแหน่งถือเป็นคนละแบบ → (A, B) ≠ (B, A)
  </text>

  <!-- 6 Mini Cards -->
  <g font-size="10.2" font-weight="700" fill="#BE3B78">
    <rect x="18" y="75" width="38" height="22" rx="5" fill="#FFFFFF" stroke="#F7C2DA"/>
    <text x="37" y="90" text-anchor="middle">A, B</text>
    <rect x="61" y="75" width="38" height="22" rx="5" fill="#FFFFFF" stroke="#F7C2DA"/>
    <text x="80" y="90" text-anchor="middle">B, A</text>
    <rect x="104" y="75" width="38" height="22" rx="5" fill="#FFFFFF" stroke="#F7C2DA"/>
    <text x="123" y="90" text-anchor="middle">A, C</text>
    <rect x="147" y="75" width="38" height="22" rx="5" fill="#FFFFFF" stroke="#F7C2DA"/>
    <text x="166" y="90" text-anchor="middle">C, A</text>
    <rect x="190" y="75" width="38" height="22" rx="5" fill="#FFFFFF" stroke="#F7C2DA"/>
    <text x="209" y="90" text-anchor="middle">B, C</text>
    <rect x="233" y="75" width="38" height="22" rx="5" fill="#FFFFFF" stroke="#F7C2DA"/>
    <text x="252" y="90" text-anchor="middle">C, B</text>
  </g>

  <rect x="14" y="106" width="256" height="24" rx="7" fill="#FFFFFF" stroke="#F7C2DA"/>
  <text x="142" y="122" text-anchor="middle" font-size="9.7" font-weight="700" fill="#BE3B78">
    P(3, 2) = 3!/(3−2)! = 6 วิธี (คีย์เวิร์ด: เรียง, ตำแหน่ง)
  </text>

  <!-- ============ CENTER BRIDGE ============ -->
  <circle cx="320" cy="54" r="21" fill="url(#vsGrad)"/>
  <text x="320" y="59" text-anchor="middle" font-size="13" font-weight="800" fill="#FFFFFF">VS</text>
  <rect x="285" y="84" width="70" height="44" rx="8" fill="#FFFFFF" stroke="#D5C8E3" stroke-width="1.3"/>
  <text x="320" y="102" text-anchor="middle" font-size="9.5" font-weight="700" fill="#64748B">ความสัมพันธ์</text>
  <text x="320" y="119" text-anchor="middle" font-size="11" font-weight="800" fill="#254B73">P = C × r!</text>

  <!-- ============ RIGHT: COMBINATION C(n,r) ============ -->
  <rect x="360" y="4" width="276" height="136" rx="11" fill="#F0F9FF" stroke="#3B9EE3" stroke-width="1.7"/>
  <rect x="374" y="12" width="128" height="21" rx="10" fill="#3B9EE3"/>
  <text x="438" y="26" text-anchor="middle" font-size="10.8" font-weight="700" fill="#FFFFFF">
    จัดหมู่ : C(n, r)
  </text>
  <text x="512" y="26" font-size="10.8" font-weight="800" fill="#256BA8">ลำดับไม่สำคัญ</text>

  <text x="374" y="50" font-size="10.5" fill="#334155">
    ตัวอย่าง: เลือก <tspan font-weight="700" fill="#256BA8">ตัวแทนทีม 2 คน</tspan> จาก {A, B, C}
  </text>
  <text x="374" y="65" font-size="10" fill="#64748B">
    ใครมาก่อนไม่ต่างกัน → {A, B} = {B, A} (หารซ้ำด้วย r!)
  </text>

  <!-- 3 Mini Cards -->
  <g font-size="10.6" font-weight="700" fill="#256BA8">
    <rect x="374" y="75" width="76" height="22" rx="5" fill="#FFFFFF" stroke="#BAE0FA"/>
    <text x="412" y="90" text-anchor="middle">{ A, B }</text>
    <rect x="460" y="75" width="76" height="22" rx="5" fill="#FFFFFF" stroke="#BAE0FA"/>
    <text x="498" y="90" text-anchor="middle">{ A, C }</text>
    <rect x="546" y="75" width="76" height="22" rx="5" fill="#FFFFFF" stroke="#BAE0FA"/>
    <text x="584" y="90" text-anchor="middle">{ B, C }</text>
  </g>

  <rect x="370" y="106" width="256" height="24" rx="7" fill="#FFFFFF" stroke="#BAE0FA"/>
  <text x="498" y="122" text-anchor="middle" font-size="9.7" font-weight="700" fill="#256BA8">
    C(3, 2) = 3!/(2!1!) = 3 วิธี (คีย์เวิร์ด: เลือก, หยิบพร้อมกัน)
  </text>
</svg>
"""

SVG_PROB_VENN = """
<svg viewBox="0 0 640 164" width="100%" height="158" xmlns="http://www.w3.org/2000/svg"
     style="display:block; margin: 2px auto 8px auto;">
  <!-- ============ LEFT PANEL: VENN DIAGRAM OF PROBABILITY ============ -->
  <rect x="4" y="4" width="306" height="156" rx="11" fill="#FAFBFD" stroke="#D9E8F7" stroke-width="1.4"/>
  <rect x="14" y="12" width="128" height="19" rx="9" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="78" y="25" text-anchor="middle" font-size="10" font-weight="700" fill="#256BA8">
    แซมเปิลสเปซ S : P(S) = 1
  </text>

  <!-- Circles A (Pastel Pink) & B (Pastel Sky-Blue) -->
  <circle cx="118" cy="88" r="48" fill="rgba(244, 114, 182, 0.26)" stroke="#E05A9A" stroke-width="2.1"/>
  <circle cx="190" cy="88" r="48" fill="rgba(56, 189, 248, 0.26)" stroke="#3B9EE3" stroke-width="2.1"/>

  <!-- Overlap Lavender Highlight Badge -->
  <rect x="133" y="76" width="42" height="20" rx="6" fill="rgba(167, 139, 250, 0.22)" stroke="#A78BFA" stroke-width="1"/>
  <text x="154" y="90" text-anchor="middle" font-size="10.2" font-weight="800" fill="#5B21B6">A ∩ B</text>

  <!-- Circle Labels -->
  <text x="95" y="84" text-anchor="middle" font-size="11.5" font-weight="800" fill="#BE3B78">A − B</text>
  <text x="95" y="99" text-anchor="middle" font-size="9.2" font-weight="600" fill="#9D174D">เฉพาะ A</text>

  <text x="214" y="84" text-anchor="middle" font-size="11.5" font-weight="800" fill="#256BA8">B − A</text>
  <text x="214" y="99" text-anchor="middle" font-size="9.2" font-weight="600" fill="#1E40AF">เฉพาะ B</text>

  <!-- Circle Headings -->
  <text x="68" y="48" text-anchor="middle" font-size="12" font-weight="800" fill="#E05A9A">A</text>
  <text x="240" y="48" text-anchor="middle" font-size="12" font-weight="800" fill="#3B9EE3">B</text>

  <!-- Outside Region Label -->
  <rect x="186" y="137" width="114" height="17" rx="6" fill="#FFFFFF" stroke="#CBD5E1"/>
  <text x="243" y="149" text-anchor="middle" font-size="9.2" font-weight="700" fill="#475569">
    ด้านนอก: (A ∪ B)' = A' ∩ B'
  </text>

  <!-- ============ RIGHT PANEL: 4 GOLDEN SET-PROBABILITY RULES ============ -->
  <rect x="320" y="4" width="316" height="156" rx="11" fill="#FFF9FC" stroke="#F6D2E4" stroke-width="1.3"/>
  <rect x="380" y="11" width="196" height="20" rx="10" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="478" y="25" text-anchor="middle" font-size="10.6" font-weight="700" fill="#BE3B78">
    4 สูตรทองความน่าจะเป็นกับเซต
  </text>

  <!-- Formula Row 1 -->
  <rect x="332" y="38" width="292" height="26" rx="7" fill="#FFFFFF" stroke="#F7C2DA"/>
  <text x="342" y="55" font-size="11" font-weight="800" fill="#BE3B78">1. P(A ∪ B) = P(A) + P(B) − P(A ∩ B)</text>

  <!-- Formula Row 2 -->
  <rect x="332" y="69" width="292" height="26" rx="7" fill="#FFFFFF" stroke="#BAE0FA"/>
  <text x="342" y="86" font-size="11" font-weight="800" fill="#256BA8">2. P(A') = 1 − P(A)</text>
  <text x="466" y="86" font-size="9.8" font-weight="600" fill="#64748B">(ตรงข้าม · อย่างน้อย 1)</text>

  <!-- Formula Row 3 -->
  <rect x="332" y="100" width="292" height="26" rx="7" fill="#FFFFFF" stroke="#F7C2DA"/>
  <text x="342" y="117" font-size="11" font-weight="800" fill="#BE3B78">3. P(A − B) = P(A ∩ B') = P(A) − P(A ∩ B)</text>

  <!-- Formula Row 4 -->
  <rect x="332" y="130" width="292" height="24" rx="7" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="342" y="146" font-size="10.6" font-weight="800" fill="#254B73">4. เดอมอร์แกน: P(A' ∩ B') = 1 − P(A ∪ B)</text>
</svg>
"""


# ==============================================================================
# 3. THEORY PAGES (CLEANLY SIZED FOR A4, ZERO OVERFLOW)
# ==============================================================================
P1_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
  <h2 class="ch-title">กฎการบวก–กฎการคูณ, แฟกทอเรียล และการเรียงสับเปลี่ยน {m('P(n, r)')}</h2>
  <p class="ch-lead">หัวใจของเรื่องการนับมีคำถามง่ายๆ แค่ 2 ข้อ: <b>“งานเสร็จหรือยัง?”</b> (เลือกบวกหรือคูณ) และ <b>“ลำดับสำคัญไหม?”</b> (เลือกเรียงหรือเลือกจัดหมู่)</p>
</div>

<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">กฎการคูณ (งานต่อเนื่อง · “และ”)</span>
    <div class="mr-title">ยังไม่จบงาน → จับคูณกัน</div>
    <p>ถ้างานต้องทำต่อเนื่อง 2 ขั้น ขั้นที่ 1 ได้ {m('n₁')} วิธี <b>แล้วทำต่อ</b> ขั้นที่ 2 ได้ {m('n₂')} วิธี<br>
    จำนวนวิธีทั้งหมด = <b>{m('n₁ × n₂')}</b> วิธี</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">กฎการบวก (แยกกรณี · “หรือ”)</span>
    <div class="mr-title">จบงานแยกเคส → จับบวกกัน</div>
    <p>ถ้างานเสร็จได้จากวิธีที่ 1 ({m('n₁')} วิธี) <b>หรือ</b> วิธีที่ 2 ({m('n₂')} วิธี) โดยไม่ซ้ำซ้อนกัน<br>
    จำนวนวิธีทั้งหมด = <b>{m('n₁ + n₂')}</b> วิธี</p>
  </div>
</div>

{SVG_TREE_COUNTING}

<h3 class="sub-h3">การเรียงสับเปลี่ยน 3 แบบหลัก (ลำดับมีความสำคัญ)</h3>
<div class="three-col">
  <div class="mini-rule">
    <span class="mr-badge">1. แถวตรง (ต่างกันหมด)</span>
    <div class="mr-title">{m('P(n, r) = ' + frac('n!', '(n − r)!'))}</div>
    <p>เลือก {m('r')} ชิ้นจาก {m('n')} ชิ้นมาเรียงแถวตรง · ถ้าเรียงครบทั้ง {m('n')} ชิ้น ได้ <b>{m('n!')}</b> วิธี<br>
    <span style="color:#64748B;">ทริค: ติดกัน = มัดเป็น 1 ก้อน แล้วคูณสลับในก้อน</span></p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">2. แถวตรง (มีของซ้ำ)</span>
    <div class="mr-title">{m(frac('n!', 'n₁! n₂! … nₖ!'))}</div>
    <p>มีของ {m('n')} ชิ้น โดยซ้ำกันกลุ่มละ {m('n₁, n₂, …')} ชิ้น ให้หารตัวซ้ำออก<br>
    <span style="color:#64748B;">เช่น คำว่า BEE (E ซ้ำ 2) → {m(frac('3!', '2!') + ' = 3')} คำ</span></p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">3. เรียงเป็นวงกลม</span>
    <div class="mr-title">{m('(n − 1)!')} วิธี</div>
    <p>ปักหมุด 1 คนไว้เป็นหลักกันหมุนซ้ำ ที่เหลือเรียงได้ {m('(n − 1)!')} วิธี<br>
    <span style="color:#64748B;">ถ้าพลิกกลับด้านได้ (สร้อย/พวงกุญแจ) หาร 2</span></p>
  </div>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 1 · สร้างจำนวนคู่ 3 หลัก (ระวังเลข 0!)</div>
  <p class="ex-q">จากเลขโดด {m('0, 1, 2, 3, 4')} ต้องการสร้างจำนวนเต็มบวก 3 หลักที่เป็น <b>จำนวนคู่</b> โดยไม่ใช้เลขซ้ำ จะสร้างได้กี่จำนวน</p>
  <div class="ex-sol">
    <b>แนวคิด:</b> เงื่อนไขตีกันที่เลข <b>0</b> (ห้ามขึ้นหลักร้อย แต่ลงหลักหน่วยได้) → ต้อง <b>แยก 2 กรณี</b> แล้วใช้กฎการบวก<br>
    • <b>กรณี 1 (ลงท้ายด้วย 0):</b> หลักหน่วยได้ 1 วิธี ({m('0')}), หลักร้อยเลือกได้ 4 วิธี, หลักสิบเหลือ 3 วิธี → {m('4 × 3 × 1 = 12')} จำนวน<br>
    • <b>กรณี 2 (ลงท้ายด้วย 2 หรือ 4):</b> หลักหน่วยได้ 2 วิธี, หลักร้อยห้าม 0 และห้ามซ้ำหลักหน่วย เหลือ 3 วิธี, หลักสิบใช้ 0 ได้ เหลือ 3 วิธี → {m('3 × 3 × 2 = 18')} จำนวน<br>
    <span class="ans-highlight">ตอบ: 12 + 18 = 30 จำนวน</span>
  </div>
</div>
"""

P1_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 2/2</div>
  <h2 class="ch-title">การจัดหมู่ {m('C(n, r)')}, ตารางเทียบ {m('P')} vs {m('C')} และทฤษฎีบททวินาม</h2>
  <p class="ch-lead">เมื่อโจทย์แค่ให้ “เลือกทีม” หรือ “หยิบพร้อมกัน” โดยไม่สนว่าใครมาก่อนมาหลัง ให้หยิบสูตร {m('C(n, r)')} มาใช้ แล้วต่อยอดสู่การกระจายพหุนามกำลังสูง</p>
</div>

{SVG_P_VS_C}

<div class="formula-box">
  <div class="fb-row"><b>สูตรจัดหมู่:</b> &nbsp;{m('C(n, r) = ' + comb_sym('n', 'r') + ' = ' + frac('n!', 'r!(n − r)!'))} &nbsp;&nbsp;|&nbsp;&nbsp; <b>ค่าพื้นฐาน:</b> {m(comb_sym('n', '0') + ' = ' + comb_sym('n', 'n') + ' = 1')} และ {m(comb_sym('n', '1') + ' = n')}</div>
  <div class="fb-row"><b>สมบัติสมมาตร (คิดเลขไวขึ้น):</b> &nbsp;{m(comb_sym('n', 'r') + ' = ' + comb_sym('n', 'n − r'))} &nbsp;เช่น&nbsp; {m(comb_sym('10', '8') + ' = ' + comb_sym('10', '2') + ' = ' + frac('10 × 9', '2 × 1') + ' = 45')}</div>
  <div class="fb-row"><b>ผลรวมสับเซตทั้งหมด:</b> &nbsp;{m(comb_sym('n', '0') + ' + ' + comb_sym('n', '1') + ' + ' + comb_sym('n', '2') + ' + … + ' + comb_sym('n', 'n') + ' = 2ⁿ')}</div>
</div>

<h3 class="sub-h3">ทฤษฎีบททวินาม (Binomial Theorem) หาพจน์ที่ต้องการโดยไม่ต้องกระจายทั้งหมด</h3>
<div class="formula-hero">
  <div class="fh-eq">{m('Tᵣ₊₁ = ' + comb_sym('n', 'r') + ' aⁿ⁻ʳ bʳ')}</div>
  <div class="fh-meta">
    <b>การกระจาย:</b> {m('(a + b)ⁿ = ' + comb_sym('n', '0') + 'aⁿ + ' + comb_sym('n', '1') + 'aⁿ⁻¹b + … + ' + comb_sym('n', 'n') + 'bⁿ')} (มีทั้งหมด <b>{m('n + 1')} พจน์</b>)<br>
    <div class="fh-note">★ ทริคจำง่าย: อยากหา “พจน์ที่ k” ให้แทน r = k − 1 เสมอ · ผลรวมสัมประสิทธิ์ทั้งหมดแทนตัวแปรทุกตัวเป็น 1</div>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก (จุดพลาดยอดฮิตในห้องสอบ)</b><br>
  1) ในสูตร {m('Tᵣ₊₁')} ถ้าในวงเล็บมี <b>เครื่องหมายลบ</b> ต้องพ่วงติดไปกับพจน์หลังด้วย เช่น {m('(2x − 1)⁵')} ให้มองเป็น {m('a = 2x')} และ {m('b = −1')}<br>
  2) โจทย์คำว่า <b>“ไม่ติดกัน”</b> (ตั้งแต่ 3 ชิ้นขึ้นไป) ห้ามเอาทั้งหมดลบด้วยมัดติดกันหมด ให้ใช้วิธี <b>วางพวกอื่นก่อน แล้วค่อยแทรกช่องว่าง</b> เสมอ
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 2 · ทฤษฎีบททวินาม</div>
  <p class="ex-q">จงหาสัมประสิทธิ์ของ {m('x³')} จากการกระจาย {m('(2x − 1)⁵')}</p>
  <div class="ex-sol">
    เขียนพจน์ทั่วไป (มอง {m('a = 2x, b = −1, n = 5')}): &nbsp;{m('Tᵣ₊₁ = ' + comb_sym('5', 'r') + '(2x)⁵⁻ʳ(−1)ʳ = ' + comb_sym('5', 'r') + '·2⁵⁻ʳ·(−1)ʳ·x⁵⁻ʳ')}<br>
    ต้องการกำลังของ {m('x')} เป็น 3 → ตั้งสมการ {m('5 − r = 3 ⇒ r = 2')}<br>
    แทน {m('r = 2')} จะได้สัมประสิทธิ์คือ {m(comb_sym('5', '2') + ' · 2³ · (−1)² = 10 × 8 × 1 = 80')}<br>
    <span class="ans-highlight">ตอบ: 80</span>
  </div>
</div>
"""

P2_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
  <h2 class="ch-title">แซมเปิลสเปซ {m('(S)')}, เหตุการณ์ {m('(E)')} และความน่าจะเป็นกับเซต</h2>
  <p class="ch-lead">ความน่าจะเป็นไม่ใช่การเดาสุ่ม แต่คือการเปรียบเทียบ <b>“จำนวนวิธีที่เราอยากให้เกิด”</b> หารด้วย <b>“จำนวนวิธีที่เป็นไปได้ทั้งหมด”</b></p>
</div>

<div class="formula-hero">
  <div class="fh-eq">{m('P(E) = ' + frac('n(E)', 'n(S)'))}<br><span style="font-size:13.5px; color:#C94584;">{m('0 ≤ P(E) ≤ 1')}</span></div>
  <div class="fh-meta">
    • <b>แซมเปิลสเปซ ({m('S')}):</b> เซตของผลลัพธ์ที่เป็นไปได้ทั้งหมด (ทุกผลลัพธ์ต้องมีโอกาสเกิดเท่ากัน)<br>
    • <b>เหตุการณ์ ({m('E')}):</b> สับเซตของ {m('S')} ที่สนใจ · {m('P(∅) = 0')} (เป็นไปไม่ได้) และ {m('P(S) = 1')} (เกิดแน่นอน 100%)
    <div class="fh-note">★ ทริคจำง่าย: ถ้าหาคำตอบได้ติดลบ หรือเกิน 1 เมื่อไหร่ ให้รีบเช็กทันทีเพราะคิดเลขผิดแน่นอน</div>
  </div>
</div>

<h3 class="sub-h3">ความน่าจะเป็นกับเซตและแผนภาพเวนน์ (วาดรูป 2 วง จบไวทุกข้อ)</h3>
{SVG_PROB_VENN}

<div class="warn-strip">
  <b>ระวังโดนหลอก (2 กับดักที่ต้องเช็กทุกครั้ง)</b><br>
  1) เจอคำว่า <b>“อย่างน้อย 1”</b> อย่าเสียเวลานั่งแยกหลายเคส ใช้เหตุการณ์ตรงข้าม {m('P(อย่างน้อย 1) = 1 − P(ไม่ได้เลย)')} จบใน 2 บรรทัด<br>
  2) โยนเหรียญ 2 เหรียญ หรือลูกเต๋า 2 ลูก ต้องแยก <b>ลูกที่ 1 กับ ลูกที่ 2</b> เสมอ เช่น ลูกเต๋า 2 ลูกมี {m('n(S) = 6 × 6 = 36')} คู่ โดย {m('(2, 5)')} กับ {m('(5, 2)')} นับเป็น <b>คนละแบบ</b>
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 3 · ความน่าจะเป็นกับเซต</div>
  <p class="ex-q">จากการสำรวจนักเรียนกลุ่มหนึ่ง พบว่าความน่าจะเป็นที่นักเรียนจะชอบคณิตศาสตร์เท่ากับ {m('0.65')} ชอบภาษาอังกฤษเท่ากับ {m('0.55')} และชอบทั้งสองวิชาเท่ากับ {m('0.30')} จงหาความน่าจะเป็นที่สุ่มมา 1 คนแล้ว (1) ชอบอย่างน้อยหนึ่งวิชา และ (2) ไม่ชอบทั้งสองวิชา</p>
  <div class="ex-sol">
    ให้ {m('M')} แทนชอบคณิต และ {m('E')} แทนชอบอังกฤษ จะได้ {m('P(M) = 0.65, P(E) = 0.55, P(M ∩ E) = 0.30')}<br>
    • (1) ชอบอย่างน้อยหนึ่งวิชา = {m('P(M ∪ E) = P(M) + P(E) − P(M ∩ E) = 0.65 + 0.55 − 0.30 = 0.90')}<br>
    • (2) ไม่ชอบทั้งสองวิชา = {m("P(M' ∩ E') = 1 − P(M ∪ E) = 1 − 0.90 = 0.10")}<br>
    <span class="ans-highlight">ตอบ: (1) 0.90 &nbsp;และ&nbsp; (2) 0.10</span>
  </div>
</div>
"""

P2_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 2/2</div>
  <h2 class="ch-title">เหตุการณ์ไม่เกิดร่วมกัน, เหตุการณ์อิสระ และกลยุทธ์ทำโจทย์ประยุกต์</h2>
  <p class="ch-lead">แยก 2 คำศัพท์ออกสอบบ่อยให้ขาด แล้วจับคู่เครื่องมือการนับจากส่วนที่ 1 มาแก้โจทย์ประยุกต์ระดับ A-Level ได้แบบสบายมือ</p>
</div>

<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">ไม่เกิดร่วมกัน (Mutually Exclusive)</span>
    <div class="mr-title">เกิดพร้อมกันไม่ได้เลย : {m('A ∩ B = ∅')}</div>
    <p>• <b>{m('P(A ∩ B) = 0')}</b> (วงกลมเวนน์แยกขาดไม่แตะกัน)<br>
    • สูตรยูเนียนลดรูปเป็น <b>{m('P(A ∪ B) = P(A) + P(B)')}</b><br>
    <span style="color:#64748B;">ตัวอย่าง: โยนลูกเต๋า 1 ลูก ออกแต้มคู่ กับ ออกแต้มคี่</span></p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">เหตุการณ์อิสระ (Independent)</span>
    <div class="mr-title">ใครเกิดไม่กระทบอีกฝ่าย</div>
    <p>• เงื่อนไขหลัก: <b>{m('P(A ∩ B) = P(A) × P(B)')}</b><br>
    • ถ้า {m('A, B')} อิสระ → {m("A', B'")} ก็อิสระด้วย: {m("P(A' ∩ B') = P(A')P(B')")}<br>
    <span style="color:#64748B;">ตัวอย่าง: นัทยิงธนูเข้าเป้า กับ บอสยิงธนูเข้าเป้า</span></p>
  </div>
</div>

<h3 class="sub-h3">3 กลยุทธ์ปราบโจทย์ประยุกต์ (อ่านโจทย์ปุ๊บ เลือกวิธีปั๊บ)</h3>
<div class="cheat-grid">
  <div class="cheat-card">
    <div class="cc-formula">หยิบพร้อมกัน<br>{m('ใช้ ' + comb_sym('n', 'r') + ' ทั้งเศษ-ส่วน')}</div>
    <div class="cc-explain"><b>ไม่สนลำดับ</b> เช่น หยิบปากกา 3 ด้ามจาก 10 ด้ามพร้อมกัน ให้หา {m('n(S) = ' + comb_sym('10', '3'))} แล้วใช้ {m('C')} นับเหตุการณ์ที่ต้องการ (ถ้ามีคำว่า “อย่างน้อย 1” ให้ใช้ {m('1 − P(ไม่ได้เลย)')})</div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula">หยิบทีละชิ้น<br>ใส่คืน vs ไม่ใส่คืน</div>
    <div class="cc-explain"><b>ใส่คืน</b> = เหตุการณ์อิสระ ตัวส่วนเท่าเดิมทุกครั้ง · <b>ไม่ใส่คืน</b> = ของลดลงทีละ 1 ตัวส่วนจะค่อยๆ ลดลง (เช่น {m(frac('6', '10') + ' × ' + frac('5', '9'))})</div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula">เรียงแถว / สร้างเลข<br>{m('P(E) = ' + frac('เรียงตามเงื่อนไข', 'เรียงทั้งหมด'))}</div>
    <div class="cc-explain">นำเทคนิคส่วนที่ 1 (มัดติดกัน, แทรกช่องว่าง, แยกกรณีเลขคู่/คี่) มาหา {m('n(E)')} แล้วหารด้วย {m('n(S)')} โดยต้องใช้ <b>มาตรฐานการนับเดียวกัน</b> (สนลำดับทั้งคู่ หรือไม่สนลำดับทั้งคู่)</div>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก</b> เหตุการณ์ที่ <b>ไม่เกิดร่วมกัน</b> (โดยที่ {m('P(A) > 0')} และ {m('P(B) > 0')}) <b>ไม่มีทางเป็นอิสระต่อกัน</b>
  เพราะถ้า {m('A')} เกิด {m('B')} จะหมดสิทธิ์เกิดทันที ({m('P(A ∩ B) = 0 ≠ P(A)P(B)')}) อย่าจำสลับ 2 คำนี้เด็ดขาด
</div>

<div class="example-box">
  <div class="ex-label">ตัวอย่างที่ 4 · เหตุการณ์อิสระ + อย่างน้อย 1 คน</div>
  <p class="ex-q">ปิงและปอสอบคัดเลือกเข้าค่ายโอลิมปิกโดยผลสอบของทั้งคู่เป็นอิสระต่อกัน ความน่าจะเป็นที่ปิงจะสอบผ่านเท่ากับ {m(frac('3', '4'))} และความน่าจะเป็นที่ปอจะสอบผ่านเท่ากับ {m(frac('2', '5'))} จงหาความน่าจะเป็นที่จะมี <b>อย่างน้อยหนึ่งคน</b> สอบผ่าน</p>
  <div class="ex-sol">
    <b>แนวคิดตรงข้าม (ไวมาก):</b> “อย่างน้อยหนึ่งคนสอบผ่าน” ตรงข้ามกับ <b>“สอบไม่ผ่านทั้งคู่”</b><br>
    • ปิงไม่ผ่าน = {m('1 − ' + frac('3', '4') + ' = ' + frac('1', '4'))} &nbsp;|&nbsp; ปอไม่ผ่าน = {m('1 − ' + frac('2', '5') + ' = ' + frac('3', '5'))}<br>
    • เพราะเป็นอิสระต่อกัน → {m('P(ไม่ผ่านทั้งคู่) = ' + frac('1', '4') + ' × ' + frac('3', '5') + ' = ' + frac('3', '20'))}<br>
    • ดังนั้น {m('P(อย่างน้อย 1 คนผ่าน) = 1 − ' + frac('3', '20') + ' = ' + frac('17', '20'))} &nbsp;
    <span class="ans-highlight">ตอบ: {m(frac('17', '20'))}</span>
  </div>
</div>
"""


# ==============================================================================
# 4. EXERCISES & DETAILED SOLUTIONS (20 FRESH VERIFIED PROBLEMS: 10 + 10)
# ==============================================================================
PART1_QUESTIONS = [
    {
        "num": 1,
        "tag": "กฎการคูณ + กฎการบวก",
        "body": (
            "ร้านคาเฟ่แห่งหนึ่งมีเมนูเครื่องดื่ม 4 ชนิด ขนมเค้ก 5 ชนิด และคุกกี้ 3 ชนิด "
            "ถ้าต้องการสั่งชุดอาหารว่าง 1 ชุด โดยมีเงื่อนไขว่า <b>ต้องสั่งเครื่องดื่ม 1 แก้ว คู่กับขนมอย่างใดอย่างหนึ่ง (เค้กหรือคุกกี้) 1 ชิ้น</b> "
            "จะสามารถเลือกสั่งได้ทั้งหมดกี่วิธี"
        ),
        "short_ans": "32 วิธี",
        "sol_html": (
            "<p><b>แนวคิด:</b> แยกเป็น 2 ขั้นต่อเนื่อง (กฎการคูณ) โดยขั้นเลือกขนมมีตัวเลือกเค้ก <b>หรือ</b> คุกกี้ จึงใช้กฎการบวกก่อน<br>"
            "• ขั้นที่ 1 เลือกเครื่องดื่มได้ 4 วิธี &nbsp;|&nbsp; ขั้นที่ 2 เลือกขนมได้ " + m("5 + 3 = 8") + " วิธี<br>"
            "ดังนั้นเลือกสั่งได้ทั้งหมด " + m("4 × 8 = 32") + " วิธี</p>"
        ),
    },
    {
        "num": 2,
        "tag": "สร้างเลข 3 หลัก (จำนวนคี่)",
        "body": (
            "ต้องการสร้างจำนวนเต็มบวก 3 หลักที่เป็น <b>จำนวนคี่</b> จากเลขโดด "
            + m("0, 1, 2, 3, 4, 5") + " โดย <b>ไม่ใช้เลขโดดซ้ำกัน</b> จะสร้างได้ทั้งหมดกี่จำนวน"
        ),
        "short_ans": "48 จำนวน",
        "sol_html": (
            "<p><b>แนวคิด:</b> เติมหลักที่มีเงื่อนไขมากที่สุดก่อน (หลักหน่วย → หลักร้อย → หลักสิบ) เลข 0 ไม่ใช่เลขคี่จึงไม่ต้องแยกเคส<br>"
            "• <b>หลักหน่วย</b> (เลขคี่ {1, 3, 5}): 3 วิธี &nbsp;|&nbsp; <b>หลักร้อย</b> (ห้าม 0 และห้ามซ้ำหลักหน่วย): 4 วิธี &nbsp;|&nbsp; <b>หลักสิบ</b> (ใช้ 0 ได้): 4 วิธี<br>"
            "จำนวนที่สร้างได้ทั้งหมด = " + m("3 × 4 × 4 = 48") + " จำนวน</p>"
        ),
    },
    {
        "num": 3,
        "tag": "สมการเรียงสับเปลี่ยน P(n, r)",
        "body": (
            "กำหนดให้ " + m("P(n, 4) = 10 · P(n − 1, 2)") + " โดยที่ " + m("n")
            + " เป็นจำนวนเต็มบวกที่ " + m("n ≥ 4") + " จงหาค่าของ " + m("n")
        ),
        "short_ans": m("5"),
        "sol_html": (
            "<p><b>แนวคิด:</b> กระจายสูตร " + m("P(n, r)") + " ทั้งสองข้าง: " + m("n(n − 1)(n − 2)(n − 3) = 10(n − 1)(n − 2)") + "<br>"
            "เพราะ " + m("n ≥ 4") + " หารตลอดด้วย " + m("(n − 1)(n − 2)") + " ได้ " + m("n(n − 3) = 10 ⇒ n² − 3n − 10 = 0 ⇒ (n − 5)(n + 2) = 0") + "<br>"
            "เลือกค่าที่สอดคล้องเงื่อนไข " + m("n ≥ 4") + " จะได้ <b>" + m("n = 5") + "</b></p>"
        ),
    },
    {
        "num": 4,
        "tag": "เรียงแถวตรง (แทรกไม่ติดกัน)",
        "body": (
            "มีหนังสือคณิตศาสตร์ 4 เล่มที่แตกต่างกัน และหนังสือฟิสิกส์ 3 เล่มที่แตกต่างกัน "
            "ต้องการจัดเรียงบนชั้นวางเป็นแถวตรง โดย <b>ไม่ให้หนังสือฟิสิกส์เล่มใดอยู่ติดกันเลย</b> จะจัดเรียงได้ทั้งหมดกี่วิธี"
        ),
        "short_ans": "1,440 วิธี",
        "sol_html": (
            "<p><b>แนวคิด (วิธีแทรกช่องว่าง):</b> วางหนังสือคณิตศาสตร์ 4 เล่มเป็นกำแพงกั้นก่อน ได้ " + m("4! = 24") + " วิธี<br>"
            "• เกิดช่องว่างหัว–กลาง–ท้าย 5 ช่อง (" + m("_ ค _ ค _ ค _ ค _") + ") แทรกฟิสิกส์ 3 เล่มต่างกันได้ " + m("P(5, 3) = 5 × 4 × 3 = 60") + " วิธี<br>"
            "รวมทั้งหมด = " + m("24 × 60 = 1,440") + " วิธี</p>"
        ),
    },
    {
        "num": 5,
        "tag": "เรียงของซ้ำ + มัดติดกัน",
        "body": (
            "นำตัวอักษรทั้งหมดจากคำว่า <b>SUCCESS</b> มาจัดเรียงเป็นคำใหม่ (ไม่จำเป็นต้องมีความหมาย) "
            "โดยมีเงื่อนไขว่าตัวอักษร <b>S ทั้ง 3 ตัวต้องอยู่ติดกันเสมอ</b> จะจัดเรียงได้ทั้งหมดกี่คำ"
        ),
        "short_ans": "60 คำ",
        "sol_html": (
            "<p><b>แนวคิด:</b> คำว่า SUCCESS มี 7 ตัวอักษร คือ S (3 ตัว), C (2 ตัว), U, E<br>"
            "• มัด S ทั้ง 3 ตัวเป็น 1 ก้อน [SSS] (สลับในก้อนได้ 1 วิธีเพราะซ้ำกัน) เหลือ 5 ชิ้นคือ [SSS], C, C, U, E (มี C ซ้ำ 2 ตัว)<br>"
            "จัดเรียงได้ " + m(frac("5!", "2!") + " = " + frac("120", "2") + " = 60") + " คำ</p>"
        ),
    },
    {
        "num": 6,
        "tag": "เรียงวงกลม (นั่งสลับกัน)",
        "body": (
            "จัดนักเรียนชาย 4 คน และนักเรียนหญิง 4 คน นั่งล้อมรอบโต๊ะอาหารทรงกลม "
            "โดยให้ <b>นักเรียนชายและนักเรียนหญิงนั่งสลับกันทีละคน</b> จะจัดที่นั่งได้ทั้งหมดกี่วิธี"
        ),
        "short_ans": "144 วิธี",
        "sol_html": (
            "<p><b>แนวคิด:</b> กลุ่มแรกนั่งวงกลมใช้ " + m("(n − 1)!") + " พอมีคนปักหมุดแล้ว กลุ่มที่สองลงแทรกช่องว่างใช้ " + m("n!") + "<br>"
            "• จัดชาย 4 คนนั่งรอบโต๊ะกลมได้ " + m("(4 − 1)! = 3! = 6") + " วิธี แล้วจัดหญิง 4 คนลงแทรก 4 ช่องได้ " + m("4! = 24") + " วิธี<br>"
            "รวมทั้งหมด = " + m("6 × 24 = 144") + " วิธี</p>"
        ),
    },
    {
        "num": 7,
        "tag": "จัดหมู่ (เงื่อนไขอย่างน้อย)",
        "body": (
            "ชมรมหุ่นยนต์มีสมาชิกชั้น ม.4 จำนวน 5 คน และชั้น ม.5 จำนวน 4 คน "
            "ต้องการคัดเลือกตัวแทนไปแข่งขัน 4 คน โดยมีเงื่อนไขว่า <b>ต้องมีนักเรียน ม.5 อย่างน้อย 2 คน</b> "
            "จะคัดเลือกได้ทั้งหมดกี่วิธี"
        ),
        "short_ans": "81 วิธี",
        "sol_html": (
            "<p><b>แนวคิด:</b> ลำดับไม่สำคัญใช้ " + m("C(n, r)") + " คำว่า “ม.5 อย่างน้อย 2 คน” แยกได้ 3 กรณี:<br>"
            "• ม.5 2 คน, ม.4 2 คน: " + m(comb_sym("4", "2") + "×" + comb_sym("5", "2") + " = 60") + " &nbsp;|&nbsp; ม.5 3 คน, ม.4 1 คน: " + m(comb_sym("4", "3") + "×" + comb_sym("5", "1") + " = 20") + " &nbsp;|&nbsp; ม.5 4 คน: " + m(comb_sym("4", "4") + " = 1") + "<br>"
            "รวมทั้งหมด = " + m("60 + 20 + 1 = 81") + " วิธี <i>(หรือคิดตรงข้าม: 126 − 5 − 40 = 81)</i></p>"
        ),
    },
    {
        "num": 8,
        "tag": "จัดหมู่เชิงเรขาคณิต",
        "body": (
            "กำหนดเส้นตรงขนานสองเส้น โดยเส้นตรงเส้นบนมีจุดที่แตกต่างกัน 5 จุด และเส้นตรงเส้นล่างมีจุดที่แตกต่างกัน 4 จุด "
            "ถ้าต้องการสร้าง <b>รูปสามเหลี่ยม</b> โดยใช้จุดเหล่านี้เป็นจุดยอด จะสร้างได้ทั้งหมดกี่รูป"
        ),
        "short_ans": "70 รูป",
        "sol_html": (
            "<p><b>แนวคิด:</b> รูปสามเหลี่ยมใช้ 3 จุดที่ไม่อยู่บนเส้นตรงเดียวกัน คิดแบบ “ทั้งหมด − จุดบนเส้นเดียวกัน” ไวมาก:<br>"
            "• เลือก 3 จุดจาก 9 จุดได้ " + m(comb_sym("9", "3") + " = 84") + " วิธี แล้วหัก 3 จุดบนเส้นบน (" + m(comb_sym("5", "3") + " = 10") + ") และเส้นล่าง (" + m(comb_sym("4", "3") + " = 4") + ")<br>"
            "ดังนั้นสร้างได้ " + m("84 − 10 − 4 = 70") + " รูป <i>(หรือ บน 2 ล่าง 1 + บน 1 ล่าง 2 = 40 + 30 = 70 รูป)</i></p>"
        ),
    },
    {
        "num": 9,
        "tag": "ทวินาม (พจน์ค่าคงตัว)",
        "body": (
            "จงหา <b>พจน์ที่ไม่มีตัวแปร " + m("x") + "</b> (พจน์ค่าคงตัว) จากการกระจาย "
            + m("(x² − " + frac("2", "x") + ")⁶")
        ),
        "short_ans": "240",
        "sol_html": (
            "<p><b>แนวคิด:</b> ไม่มีตัวแปร " + m("x") + " แปลว่ากำลังของ " + m("x") + " เป็น 0 แทน " + m("a = x², b = −2x⁻¹, n = 6") + ":<br>"
            "• พจน์ทั่วไป: " + m("Tᵣ₊₁ = " + comb_sym("6", "r") + "(x²)⁶⁻ʳ(−2x⁻¹)ʳ = " + comb_sym("6", "r") + "(−2)ʳ·x¹²⁻³ʳ") + " ⇒ " + m("12 − 3r = 0 ⇒ r = 4") + "<br>"
            "แทน " + m("r = 4") + " ได้พจน์ค่าคงตัว = " + m(comb_sym("6", "4") + "(−2)⁴ = 15 × 16 = 240") + "</p>"
        ),
    },
    {
        "num": 10,
        "tag": "ทวินามประยุกต์ (2 วงเล็บ)",
        "body": (
            "จงหาสัมประสิทธิ์ของ " + m("x³") + " จากการกระจาย " + m("(1 + 2x)(x − 1)⁵")
        ),
        "short_ans": m("−10"),
        "sol_html": (
            "<p><b>แนวคิด:</b> จับคู่พจน์จาก " + m("(1 + 2x)") + " คูณกับพจน์ใน " + m("(x − 1)⁵") + " ที่มีพจน์ทั่วไป " + m(comb_sym("5", "r") + "x⁵⁻ʳ(−1)ʳ") + ":<br>"
            "• " + m("1") + " คูณพจน์ " + m("x³ (r = 2)") + " → " + m("10") + " &nbsp;|&nbsp; " + m("2x") + " คูณพจน์ " + m("x² (r = 3)") + " → " + m("2 × 10 × (−1) = −20") + "<br>"
            "รวมสัมประสิทธิ์ของ " + m("x³") + " = " + m("10 + (−20) = −10") + "</p>"
        ),
    },
]

PART2_QUESTIONS = [
    {
        "num": 1,
        "tag": "โยนเหรียญ 4 ครั้ง",
        "body": (
            "ในการโยนเหรียญเที่ยงตรง 1 เหรียญจำนวน 4 ครั้งติดต่อกัน "
            "จงหาความน่าจะเป็นที่จะออกหน้า <b>หัวมากกว่าหน้าก้อย</b>"
        ),
        "short_ans": frac("5", "16"),
        "sol_html": (
            "<p><b>แนวคิด:</b> โยนเหรียญ 4 ครั้งได้ทั้งหมด " + m("n(S) = 2⁴ = 16") + " แบบ · หัวมากกว่าก้อยคือออกหัว 3 ครั้งหรือ 4 ครั้ง:<br>"
            "• หัว 3 ครั้งได้ " + m(comb_sym("4", "3") + " = 4") + " แบบ และหัว 4 ครั้งได้ " + m(comb_sym("4", "4") + " = 1") + " แบบ → " + m("n(E) = 4 + 1 = 5") + "<br>"
            "ดังนั้น " + m("P(E) = " + frac("5", "16")) + "</p>"
        ),
    },
    {
        "num": 2,
        "tag": "ลูกเต๋า 2 ลูก (ผลต่างแต้ม)",
        "body": (
            "ในการทอดลูกเต๋าเที่ยงตรง 2 ลูกพร้อมกัน 1 ครั้ง "
            "จงหาความน่าจะเป็นที่ <b>ผลต่างของแต้มบนลูกเต๋าทั้งสองจะเท่ากับ 2</b>"
        ),
        "short_ans": frac("2", "9"),
        "sol_html": (
            "<p><b>แนวคิด:</b> ลูกเต๋า 2 ลูกมี " + m("n(S) = 6 × 6 = 36") + " คู่ (อย่าลืมแยกคู่สลับลูก 1 กับลูก 2!)<br>"
            "• คู่ที่ " + m("|a − b| = 2") + ": (1,3), (2,4), (3,5), (4,6) และ (3,1), (4,2), (5,3), (6,4) → รวม " + m("n(E) = 8") + " คู่<br>"
            "ดังนั้น " + m("P(E) = " + frac("8", "36") + " = " + frac("2", "9")) + "</p>"
        ),
    },
    {
        "num": 3,
        "tag": "หารลงตัว + สูตรยูเนียน",
        "body": (
            "สุ่มเลือกจำนวนเต็มบวก 1 จำนวนจาก " + m("1") + " ถึง " + m("60")
            + " จงหาความน่าจะเป็นที่จะได้จำนวนที่ <b>หารด้วย 4 หรือ 6 ลงตัว</b>"
        ),
        "short_ans": frac("1", "3"),
        "sol_html": (
            "<p><b>แนวคิด:</b> เจอ “หรือ” ต้องหักตัวซ้ำคือพหุคูณของ <b>ค.ร.น.(4, 6) = 12</b> (ไม่ใช่ 24!) จาก " + m("n(S) = 60") + ":<br>"
            "• หาร 4 ลงตัว = 15 ตัว, หาร 6 ลงตัว = 10 ตัว, หาร 12 ลงตัว = 5 ตัว → " + m("n(E) = 15 + 10 − 5 = 20") + " ตัว<br>"
            "ดังนั้น " + m("P(E) = " + frac("20", "60") + " = " + frac("1", "3")) + "</p>"
        ),
    },
    {
        "num": 4,
        "tag": "หยิบพร้อมกัน (อย่างน้อย 1)",
        "body": (
            "ในกล่องดินสอมีปากกาสีน้ำเงิน 6 ด้าม และปากกาสีแดง 4 ด้ามที่แตกต่างกัน "
            "ถ้าสุ่มหยิบปากกาออกมาพร้อมกัน 3 ด้าม จงหาความน่าจะเป็นที่จะได้ <b>ปากกาสีแดงอย่างน้อย 1 ด้าม</b>"
        ),
        "short_ans": frac("5", "6"),
        "sol_html": (
            "<p><b>แนวคิด (ทริคตรงข้าม):</b> “สีแดงอย่างน้อย 1 ด้าม” ตรงข้ามกับ “ได้สีน้ำเงินครบทั้ง 3 ด้าม”<br>"
            "• ทั้งหมด " + m("n(S) = " + comb_sym("10", "3") + " = 120") + " วิธี &nbsp;|&nbsp; ได้สีน้ำเงินล้วน " + m("n(E') = " + comb_sym("6", "3") + " = 20") + " วิธี<br>"
            "ดังนั้น " + m("P(E) = 1 − " + frac("20", "120") + " = 1 − " + frac("1", "6") + " = " + frac("5", "6")) + "</p>"
        ),
    },
    {
        "num": 5,
        "tag": "สร้างเลข 5 หลัก + ความน่าจะเป็น",
        "body": (
            "นำบัตรตัวเลข " + m("1, 2, 3, 4, 5") + " มาสุ่มเรียงเป็นจำนวนเต็มบวก 5 หลักโดยไม่ซ้ำกัน "
            "จงหาความน่าจะเป็นที่จำนวนนั้น <b>มีค่ามากกว่า 30,000 และเป็นจำนวนคู่</b>"
        ),
        "short_ans": frac("1", "4"),
        "sol_html": (
            "<p><b>แนวคิด:</b> ทั้งหมด " + m("n(S) = 5! = 120") + " · หลักหมื่นต้องเป็น {3, 4, 5} และหลักหน่วยเป็น {2, 4} (เลข 4 ชนกัน จึงแยก 2 เคส):<br>"
            "• หลักหมื่นเป็น 3 หรือ 5: " + m("2 × 2 × 3! = 24") + " จำนวน &nbsp;|&nbsp; หลักหมื่นเป็น 4 (หลักหน่วยเหลือ 2): " + m("1 × 1 × 3! = 6") + " จำนวน<br>"
            "รวม " + m("n(E) = 24 + 6 = 30") + " จำนวน → " + m("P(E) = " + frac("30", "120") + " = " + frac("1", "4")) + "</p>"
        ),
    },
    {
        "num": 6,
        "tag": "ความน่าจะเป็นกับเซต + เดอมอร์แกน",
        "body": (
            "กำหนดให้ " + m("A") + " และ " + m("B") + " เป็นเหตุการณ์ในแซมเปิลสเปซเดียวกัน "
            "โดยที่ " + m("P(A) = 0.55") + ", " + m("P(B) = 0.40") + " และ " + m("P(A' ∩ B') = 0.25")
            + " จงหาค่าของ " + m("P(A − B)")
        ),
        "short_ans": "0.35",
        "sol_html": (
            "<p><b>แนวคิด:</b> ไล่ 3 สเต็ปจากเดอมอร์แกน → สูตรยูเนียนหาส่วนซ้ำ → ลบออกเพื่อหาเฉพาะ " + m("A") + ":<br>"
            "1) " + m("P(A ∪ B) = 1 − P(A' ∩ B') = 1 − 0.25 = 0.75") + " &nbsp;⇒&nbsp; 2) " + m("P(A ∩ B) = 0.55 + 0.40 − 0.75 = 0.20") + "<br>"
            "3) " + m("P(A − B) = P(A) − P(A ∩ B) = 0.55 − 0.20 = 0.35") + " <i>(หรือ " + m(frac("7", "20")) + ")</i></p>"
        ),
    },
    {
        "num": 7,
        "tag": "เหตุการณ์อิสระ (ยิงธนู)",
        "body": (
            "นักกีฬายิงธนูสองคนคือ นัทและบอส ยิงเป้าคนละ 1 นัดอย่างเป็นอิสระต่อกัน "
            "ความน่าจะเป็นที่นัทจะยิงเข้าเป้าเท่ากับ " + m(frac("4", "5"))
            + " และความน่าจะเป็นที่บอสจะยิงเข้าเป้าเท่ากับ " + m(frac("2", "3"))
            + " จงหาความน่าจะเป็นที่จะมี <b>เพียงคนเดียวเท่านั้น</b> ที่ยิงเข้าเป้า"
        ),
        "short_ans": frac("2", "5"),
        "sol_html": (
            "<p><b>แนวคิด:</b> โอกาสพลาด: นัทพลาด = 1/5, บอสพลาด = 1/3 · “เข้าเพียงคนเดียว” แยกเป็น 2 เคสอิสระ:<br>"
            "• นัทเข้า บอสพลาด: " + m(frac("4", "5") + "×" + frac("1", "3") + " = " + frac("4", "15")) + " &nbsp;|&nbsp; นัทพลาด บอสเข้า: " + m(frac("1", "5") + "×" + frac("2", "3") + " = " + frac("2", "15")) + "<br>"
            "จับบวกกันได้ " + m(frac("4", "15") + " + " + frac("2", "15") + " = " + frac("6", "15") + " = " + frac("2", "5")) + "</p>"
        ),
    },
    {
        "num": 8,
        "tag": "เหตุการณ์อิสระ + แก้สมการ",
        "body": (
            "กำหนดให้ " + m("A") + " และ " + m("B") + " เป็นเหตุการณ์ที่ <b>เป็นอิสระต่อกัน</b> "
            "โดยที่ " + m("P(A) = " + frac("3", "5")) + " และ " + m("P(A ∪ B) = " + frac("4", "5"))
            + " จงหาค่าของ " + m("P(B)")
        ),
        "short_ans": frac("1", "2"),
        "sol_html": (
            "<p><b>แนวคิด:</b> เพราะ " + m("A, B") + " อิสระต่อกัน แทน " + m("P(A ∩ B) = P(A)P(B)") + " และให้ " + m("P(B) = x") + ":<br>"
            + m("P(A ∪ B) = P(A) + P(B) − P(A)P(B) ⇒ " + frac("4", "5") + " = " + frac("3", "5") + " + x − " + frac("3", "5") + "x") + "<br>"
            + m(frac("1", "5") + " = " + frac("2", "5") + "x ⇒ x = " + frac("1", "2")) + " ดังนั้น " + m("P(B) = " + frac("1", "2")) + "</p>"
        ),
    },
    {
        "num": 9,
        "tag": "เรียงตัวอักษร + หักเงื่อนไข",
        "body": (
            "สุ่มจัดเรียงตัวอักษรทั้งหมดจากคำว่า <b>MATHS</b> เป็นแถวตรง "
            "จงหาความน่าจะเป็นที่ตัวอักษร <b>M และ A จะอยู่ติดกัน</b> แต่ตัวอักษร <b>T ไม่ได้อยู่ตำแหน่งแรก</b>"
        ),
        "short_ans": frac("3", "10"),
        "sol_html": (
            "<p><b>แนวคิด:</b> MATHS มี 5 ตัวต่างกันทั้งหมด " + m("n(S) = 5! = 120") + " วิธี · หา M, A ติดกันแล้วหักกรณี T อยู่หัวแถวออก:<br>"
            "• M, A ติดกันทั้งหมด = " + m("4! × 2! = 48") + " วิธี &nbsp;|&nbsp; M, A ติดกันและ T อยู่หัวแถว = " + m("3! × 2! = 12") + " วิธี<br>"
            "เหลือ " + m("n(E) = 48 − 12 = 36") + " วิธี → " + m("P(E) = " + frac("36", "120") + " = " + frac("3", "10")) + "</p>"
        ),
    },
    {
        "num": 10,
        "tag": "ประยุกต์ A-Level (วงจรสวิตช์อิสระ)",
        "body": (
            "ระบบสำรองไฟของห้องเซิร์ฟเวอร์ประกอบด้วยสวิตช์ 3 ตัวคือ " + m("A, B, C")
            + " ที่ทำงานเป็นอิสระต่อกัน โดยกระแสไฟจะไหลผ่านระบบได้ก็ต่อเมื่อ <b>สวิตช์ A ทำงาน และ อย่างน้อยหนึ่งตัวระหว่าง B หรือ C ทำงาน</b> "
            "กำหนดให้ความน่าจะเป็นที่สวิตช์ " + m("A, B, C") + " จะทำงานได้ปกติเท่ากับ "
            + m(frac("4", "5")) + ", " + m(frac("3", "4")) + " และ " + m(frac("2", "3"))
            + " ตามลำดับ จงหาความน่าจะเป็นที่ระบบสำรองไฟนี้จะทำงานได้ปกติ"
        ),
        "short_ans": frac("11", "15"),
        "sol_html": (
            "<p><b>แนวคิด:</b> เพราะทุกสวิตช์อิสระต่อกัน จึงแยกคูณเป็น " + m("P(A ∩ (B ∪ C)) = P(A) × P(B ∪ C)") + ":<br>"
            "• ชุดขนาน (B หรือ C ทำงาน): " + m("P(B ∪ C) = 1 − P(B' ∩ C') = 1 − (" + frac("1", "4") + "×" + frac("1", "3") + ") = " + frac("11", "12")) + "<br>"
            "• ระบบทำงาน: " + m("P(A) × P(B ∪ C) = " + frac("4", "5") + " × " + frac("11", "12") + " = " + frac("11", "15")) + "</p>"
        ),
    },
]


# ==============================================================================
# 5. BUILD HANDOUT SPEC & GENERATE PDF
# ==============================================================================
SPEC = {
    "chapter_no": "11",
    "kicker": "คณิตศาสตร์ ม.ปลาย · บทที่ 11",
    "title_main": "หลักการนับเบื้องต้น",
    "title_accent": "และความน่าจะเป็น",
    "subtitle": (
        "สรุปครบจบทั้งกฎการบวก–คูณ เรียงสับเปลี่ยน จัดหมู่ ทวินาม ไปจนถึงแผนภาพเวนน์และเหตุการณ์อิสระ "
        "อธิบายทีละขั้นอย่างเป็นธรรมชาติ พร้อมแบบฝึกหัดใหม่ครบ 20 ข้อและเฉลยละเอียดทุกข้อ"
    ),
    "parts": [
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "หลักการนับเบื้องต้น",
            "toc_desc": "กฎการบวก-คูณ, แฟกทอเรียล, เรียงสับเปลี่ยน P(n,r), จัดหมู่ C(n,r) และทฤษฎีบททวินาม",
            "theory_pages": [
                {
                    "title": "กฎการบวก–คูณ, แฟกทอเรียล และการเรียงสับเปลี่ยน P(n, r)",
                    "toc_title": "1.1 กฎการบวก–คูณ, แฟกทอเรียล และการเรียงสับเปลี่ยน",
                    "toc_desc": "แผนภาพต้นไม้ + แถวตรง / ของซ้ำ / วงกลม พร้อมตัวอย่าง",
                    "html": P1_THEORY_1,
                },
                {
                    "title": "การจัดหมู่ C(n, r), เปรียบเทียบ P vs C และทฤษฎีบททวินาม",
                    "toc_title": "1.2 การจัดหมู่ C(n, r), เทียบ P vs C และทฤษฎีบททวินาม",
                    "toc_desc": "แยกให้ออกระหว่าง P กับ C + สูตรพจน์ทั่วไปทวินาม",
                    "html": P1_THEORY_2,
                },
            ],
            "questions": PART1_QUESTIONS,
            "ex_per_page": 3,
        },
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "ความน่าจะเป็น",
            "toc_desc": "แซมเปิลสเปซ, เหตุการณ์, ความน่าจะเป็นกับเซต, เหตุการณ์อิสระ และโจทย์ประยุกต์",
            "theory_pages": [
                {
                    "title": "แซมเปิลสเปซ (S), เหตุการณ์ (E) และความน่าจะเป็นกับเซต",
                    "toc_title": "2.1 แซมเปิลสเปซ, เหตุการณ์ และแผนภาพเวนน์ความน่าจะเป็น",
                    "toc_desc": "นิยาม P(E) + 4 สูตรทองเซตและทริค “อย่างน้อย 1”",
                    "html": P2_THEORY_1,
                },
                {
                    "title": "เหตุการณ์ไม่เกิดร่วมกัน, เหตุการณ์อิสระ และกลยุทธ์โจทย์ประยุกต์",
                    "toc_title": "2.2 เหตุการณ์ไม่เกิดร่วมกัน vs อิสระ และโจทย์ประยุกต์",
                    "toc_desc": "แยกสองคำศัพท์ออกสอบบ่อย + 3 กลยุทธ์แก้โจทย์ A-Level",
                    "html": P2_THEORY_2,
                },
            ],
            "questions": PART2_QUESTIONS,
            "ex_per_page": 3,
        },
    ],
}


def check_no_forbidden_phrases(spec_obj):
    forbidden = ["ฉบับปรับปรุงใหม่", "ภาษามนุษย์"]
    blob = repr(spec_obj)
    for word in forbidden:
        assert word not in blob, f"Forbidden phrase found in SPEC: {word}"


if __name__ == "__main__":
    verify_all_answers()
    check_no_forbidden_phrases(SPEC)
    print("ALL 20 PROBLEMS + 4 EXAMPLES VERIFIED BY PYTHON ASSERT!")
    info = build_handout_pdf(SPEC, OUTPUT_PDF)
    print(f"BUILT: {info}")
