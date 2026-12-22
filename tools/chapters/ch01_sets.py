#!/usr/bin/env python3
"""
WannBreeze Math Handout บทที่ 01 : เซต (Sets)
------------------------------------------------
- 2 Parts (4 Theory Pages + 8 Exercise Pages + 1 Quick Key + Detailed Solutions)
- 20 freshly adapted problems (10 + 10) with strict Python assert verification
- Pastel Pink & Sky-Blue default WannBreeze theme via wannbreeze_handout_engine.py
"""
import os
import sys
from itertools import combinations

TOOLS_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from wannbreeze_handout_engine import build_handout_pdf, comb_sym, frac, m, sqrt

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/WannBreeze_บทที่01_เซต.pdf"


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL 20 QUESTIONS)
# ==============================================================================
def verify_all_math():
    # --- Part 1: Q1 - Q10 ---
    # Q1: A = {x in Z | x^2 - 5x - 14 <= 0 and x is prime}
    def is_prime(n):
        if n < 2:
            return False
        return all(n % d != 0 for d in range(2, int(n**0.5) + 1))

    q1_A = [x for x in range(-20, 21) if (x**2 - 5 * x - 14 <= 0) and is_prime(x)]
    assert q1_A == [2, 3, 5, 7], f"Q1 failed: {q1_A}"
    assert len(q1_A) == 4 and sum(q1_A) == 17

    # Q2: A = {3, 7, x + 2}, B = {7, 10, y - 4}, A = B => find 2x + y
    q2_sols = []
    for x in range(-20, 30):
        for y in range(-20, 30):
            if {3, 7, x + 2} == {7, 10, y - 4}:
                q2_sols.append((x, y))
    assert q2_sols == [(8, 7)], f"Q2 failed: {q2_sols}"
    assert 2 * 8 + 7 == 23

    # Q3: A = {∅, 1, {2}, {1, 2}}
    # Represent elements using frozenset for sets and int for numbers
    EMPTY = frozenset()
    q3_A = frozenset({EMPTY, 1, frozenset({2}), frozenset({1, 2})})
    q3_checks = {
        "ก": EMPTY in q3_A,                            # ∅ ∈ A -> True
        "ข": EMPTY.issubset(q3_A),                     # ∅ ⊂ A -> True
        "ค": 2 in q3_A,                                # 2 ∈ A -> False
        "ง": frozenset({1, 2}).issubset(q3_A),         # {1, 2} ⊂ A -> False (2 not in A)
        "จ": frozenset({1, frozenset({2})}).issubset(q3_A),  # {1, {2}} ⊂ A -> True
    }
    assert q3_checks == {"ก": True, "ข": True, "ค": False, "ง": False, "จ": True}
    assert sum(q3_checks.values()) == 3

    # Q4: Proper subsets of A = 63, n(B) = n(A) + 2, find non-empty subsets of B
    nA4 = [k for k in range(20) if (2**k - 1) == 63]
    assert nA4 == [6]
    nB4 = nA4[0] + 2
    assert nB4 == 8 and (2**nB4 - 1) == 255

    # Q5: A = {1..7}, subsets containing 2 and 5, not containing 7
    q5_A = [1, 2, 3, 4, 5, 6, 7]
    q5_valid = []
    for r in range(len(q5_A) + 1):
        for sub in combinations(q5_A, r):
            s = set(sub)
            if 2 in s and 5 in s and 7 not in s:
                q5_valid.append(s)
    assert len(q5_valid) == 16

    # Q6: A = {positive divisors of 12}, B = {∅, {∅}, {∅, {∅}}}, find n(P(A)) + n(P(B))
    q6_A = {d for d in range(1, 13) if 12 % d == 0}
    q6_B = {EMPTY, frozenset({EMPTY}), frozenset({EMPTY, frozenset({EMPTY})})}
    assert len(q6_A) == 6 and len(q6_B) == 3
    assert (2 ** len(q6_A)) + (2 ** len(q6_B)) == 72

    # Q7: A = {1,2,3,4,5}, B = {4,5,6,7}, find n(P(A) ∪ P(B))
    def power_set(s):
        lst = list(s)
        out = set()
        for r in range(len(lst) + 1):
            for c in combinations(lst, r):
                out.add(frozenset(c))
        return out

    pA7 = power_set({1, 2, 3, 4, 5})
    pB7 = power_set({4, 5, 6, 7})
    assert len(pA7 | pB7) == 44
    assert len(pA7) + len(pB7) - len(pA7 & pB7) == 44

    # Q8: A = {∅, 1, {1}}, check 5 statements about P(A)
    q8_A = frozenset({EMPTY, 1, frozenset({1})})
    pA8 = power_set(q8_A)
    q8_checks = {
        "ก": EMPTY in pA8,                             # ∅ ∈ P(A) -> True
        "ข": frozenset({EMPTY}).issubset(pA8),         # {∅} ⊂ P(A) -> True
        "ค": frozenset({1}) in pA8,                    # {1} ∈ P(A) -> True
        "ง": 1 in pA8,                                 # 1 ∈ P(A) -> False
        "จ": frozenset({1, frozenset({1})}) in pA8,    # {1, {1}} ∈ P(A) -> True
    }
    assert q8_checks == {"ก": True, "ข": True, "ค": True, "ง": False, "จ": True}
    assert sum(q8_checks.values()) == 4

    # Q9: A = {2, 4}, B = {1,2,3,4,5,6,7}, count X with A ⊂ X ⊂ B, X != A, X != B
    q9_A = {2, 4}
    q9_B = {1, 2, 3, 4, 5, 6, 7}
    q9_Xs = [
        X for X in power_set(q9_B)
        if q9_A.issubset(X) and X.issubset(q9_B) and set(X) != q9_A and set(X) != q9_B
    ]
    assert len(q9_Xs) == 30

    # Q10: n(P(A)) - n(P(B)) = 112 and n(P(P(C))) = 256 -> find n(A) + n(B) + n(C)
    q10_ab = [(a, b) for a in range(15) for b in range(15) if (2**a - 2**b) == 112]
    q10_c = [c for c in range(10) if (2 ** (2**c)) == 256]
    assert q10_ab == [(7, 4)] and q10_c == [3]
    assert 7 + 4 + 3 == 14

    # --- Part 2: Q11 - Q20 ---
    # Q11: U = {1..10}, A={1,2,4,6,8}, B={2,3,5,6,9}, C={3,4,6,7,10}
    U11 = set(range(1, 11))
    A11, B11, C11 = {1, 2, 4, 6, 8}, {2, 3, 5, 6, 9}, {3, 4, 6, 7, 10}
    res11 = (U11 - (A11 | B11)) | (C11 - B11)
    assert res11 == {4, 7, 10} and sum(res11) == 21

    # Q12: n(U)=50, n(A)=26, n(B)=22, n(A'∩B')=11 -> n(A∩B)=9, n(B-A)=13
    nU12, nA12, nB12, nOut12 = 50, 26, 22, 11
    nUnion12 = nU12 - nOut12
    nInter12 = nA12 + nB12 - nUnion12
    nBminusA12 = nB12 - nInter12
    assert nUnion12 == 39 and nInter12 == 9 and nBminusA12 == 13

    # Q13: 60 students, A=38, B=29, neither=8 -> A only = 23
    nUnion13 = 60 - 8
    nInter13 = 38 + 29 - nUnion13
    assert nInter13 == 15 and (38 - nInter13) == 23

    # Q14: 65% series, 55% game, 12% neither, 96 both -> total = 300
    pct_union = 100 - 12
    pct_both = 65 + 55 - pct_union
    assert pct_both == 32
    total14 = 96 * 100 // pct_both
    assert total14 == 300 and (total14 * pct_both == 96 * 100)

    # Q15: 3 circles, n(U)=100, A=45, B=42, C=38, AB=16, AC=14, BC=12, ABC=5 -> neither = 12
    union15 = 45 + 42 + 38 - 16 - 14 - 12 + 5
    neither15 = 100 - union15
    assert union15 == 88 and neither15 == 12
    # Check all 7 inner regions >= 0
    r15 = [5, 16 - 5, 14 - 5, 12 - 5, 45 - 25, 42 - 23, 38 - 21]
    assert all(v > 0 for v in r15) and sum(r15) == 88

    # Q16: 3 circles, n(U)=120, A=62, B=54, C=48, AB=24, AC=20, BC=18, neither=8 -> ABC = 10
    union16 = 120 - 8
    x16 = union16 - (62 + 54 + 48 - 24 - 20 - 18)
    assert x16 == 10
    r16 = [10, 14, 10, 8, 62 - 34, 54 - 32, 48 - 28]
    assert all(v > 0 for v in r16) and sum(r16) == 112

    # Q17: 90 customers, all >=1, A=48, B=44, C=36, ABC=8 -> exactly 2 kinds = 22
    s3 = 8
    sum_single_double = 90 - s3         # S1 + S2 = 82
    sum_weighted = (48 + 44 + 36) - 3 * s3  # S1 + 2*S2 = 104
    s2 = sum_weighted - sum_single_double
    s1 = sum_single_double - s2
    assert s2 == 22 and s1 == 60

    # Q18: Integers 1..300 divisible by 3 or 5, NOT by 7
    q18_list = [x for x in range(1, 301) if (x % 3 == 0 or x % 5 == 0) and (x % 7 != 0)]
    assert len(q18_list) == 120

    # Q19: n(U)=100, n(A)=74, n(B)=62 -> M=max n(A∩B)=62, m=min n(A∩B)=36 -> M+m = 98
    M19 = min(74, 62)
    m19 = max(0, 74 + 62 - 100)
    assert M19 == 62 and m19 == 36 and (M19 + m19) == 98

    # Q20: n(P(A-B))=16, n(P(B-A))=32, n(A∪B)=14 -> find n(P(A∩B)) + n(A) + n(B)
    ab_only = 4  # 2^4 = 16
    ba_only = 5  # 2^5 = 32
    inter20 = 14 - ab_only - ba_only
    assert 2**ab_only == 16 and 2**ba_only == 32 and inter20 == 5
    nA20 = ab_only + inter20
    nB20 = ba_only + inter20
    ans20 = (2**inter20) + nA20 + nB20
    assert ans20 == 51

    print("MATH CHECK PASSED: All 20 problems verified 100%!")


# ==============================================================================
# 2. CLEAN INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE)
# ==============================================================================

SVG_ELEM_VS_SUBSET = """
<div style="margin:6px 0 8px 0; text-align:center;">
<svg viewBox="0 0 640 132" width="100%" height="128" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:0 auto;">
  <defs>
    <marker id="arr-pink" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#E05A9A"/>
    </marker>
    <marker id="arr-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#3B9EE3"/>
    </marker>
  </defs>

  <!-- Left Card: ∈ สมาชิก -->
  <rect x="4" y="4" width="306" height="124" rx="12" fill="#FFF4F9" stroke="#F4B6D3" stroke-width="1.6"/>
  <rect x="16" y="13" width="142" height="22" rx="11" fill="#E05A9A"/>
  <text x="87" y="28" text-anchor="middle" font-size="11.5" font-weight="700" fill="#FFFFFF">∈ สมาชิก (เปิดกล่องดูของ)</text>

  <!-- Set A box -->
  <rect x="18" y="46" width="132" height="68" rx="10" fill="#FFFFFF" stroke="#E05A9A" stroke-width="1.5" stroke-dasharray="4 3"/>
  <text x="84" y="62" text-anchor="middle" font-size="11" font-weight="700" fill="#BE3B78">กล่อง A = { 1, 2, {3} }</text>
  <rect x="28" y="72" width="28" height="28" rx="7" fill="#FFE4F0" stroke="#F472B6" stroke-width="1.2"/>
  <text x="42" y="90" text-anchor="middle" font-size="12.5" font-weight="700" fill="#254B73">1</text>
  <rect x="64" y="72" width="28" height="28" rx="7" fill="#FFE4F0" stroke="#F472B6" stroke-width="1.2"/>
  <text x="78" y="90" text-anchor="middle" font-size="12.5" font-weight="700" fill="#254B73">2</text>
  <rect x="100" y="72" width="40" height="28" rx="7" fill="#FFE4F0" stroke="#F472B6" stroke-width="1.2"/>
  <text x="120" y="90" text-anchor="middle" font-size="12" font-weight="700" fill="#254B73">{3}</text>

  <!-- Arrow & Examples -->
  <line x1="154" y1="80" x2="176" y2="80" stroke="#E05A9A" stroke-width="2" marker-end="url(#arr-pink)"/>
  <text x="186" y="64" font-size="11.5" font-weight="700" fill="#1E293B">✓  1 ∈ A</text>
  <text x="186" y="83" font-size="11.5" font-weight="700" fill="#1E293B">✓  {3} ∈ A</text>
  <text x="186" y="102" font-size="11.5" font-weight="700" fill="#C94584">✗  3 ∉ A (ไม่มี 3 เดี่ยว)</text>

  <!-- Right Card: ⊂ สับเซต -->
  <rect x="326" y="4" width="310" height="124" rx="12" fill="#F0F9FF" stroke="#B6DCF8" stroke-width="1.6"/>
  <rect x="338" y="13" width="154" height="22" rx="11" fill="#3B9EE3"/>
  <text x="415" y="28" text-anchor="middle" font-size="11.5" font-weight="700" fill="#FFFFFF">⊂ สับเซต (หยิบใส่ถุงใหม่)</text>

  <!-- Subset bags -->
  <rect x="340" y="46" width="128" height="68" rx="10" fill="#FFFFFF" stroke="#3B9EE3" stroke-width="1.5"/>
  <text x="404" y="62" text-anchor="middle" font-size="11" font-weight="700" fill="#256BA8">หยิบของใน A ใส่ปีกกา { }</text>
  <rect x="350" y="72" width="50" height="28" rx="7" fill="#E0F2FE" stroke="#38BDF8" stroke-width="1.2"/>
  <text x="375" y="90" text-anchor="middle" font-size="12" font-weight="700" fill="#254B73">{1, 2}</text>
  <rect x="408" y="72" width="50" height="28" rx="7" fill="#E0F2FE" stroke="#38BDF8" stroke-width="1.2"/>
  <text x="433" y="90" text-anchor="middle" font-size="12" font-weight="700" fill="#254B73">{{3}}</text>

  <line x1="472" y1="80" x2="494" y2="80" stroke="#3B9EE3" stroke-width="2" marker-end="url(#arr-blue)"/>
  <text x="504" y="64" font-size="11.5" font-weight="700" fill="#1E293B">✓  {1, 2} ⊂ A</text>
  <text x="504" y="83" font-size="11.5" font-weight="700" fill="#1E293B">✓  {{3}} ⊂ A</text>
  <text x="504" y="102" font-size="11.5" font-weight="700" fill="#C94584">✗  {3} ⊄ A (3 ∉ A)</text>
</svg>
</div>
"""

SVG_POWER_SET = """
<div style="margin:6px 0 8px 0; text-align:center;">
<svg viewBox="0 0 640 124" width="100%" height="120" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:0 auto;">
  <defs>
    <marker id="arr-ps1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#E05A9A"/>
    </marker>
    <marker id="arr-ps2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#3B9EE3"/>
    </marker>
  </defs>

  <!-- Step 1: Set A -->
  <rect x="6" y="20" width="126" height="84" rx="12" fill="#FFF2F8" stroke="#E05A9A" stroke-width="1.8"/>
  <text x="69" y="42" text-anchor="middle" font-size="11" font-weight="700" fill="#BE3B78">เซตตั้งต้น</text>
  <text x="69" y="68" text-anchor="middle" font-size="15.5" font-weight="800" fill="#254B73">A = {a, b}</text>
  <text x="69" y="90" text-anchor="middle" font-size="11" font-weight="600" fill="#64748B">n(A) = 2 ตัว</text>

  <line x1="136" y1="62" x2="168" y2="62" stroke="#E05A9A" stroke-width="2.2" marker-end="url(#arr-ps1)"/>

  <!-- Step 2: All 4 subsets -->
  <rect x="174" y="6" width="196" height="112" rx="12" fill="#FAFBFD" stroke="#C8B6E8" stroke-width="1.6" stroke-dasharray="4 3"/>
  <text x="272" y="24" text-anchor="middle" font-size="11" font-weight="700" fill="#6D4C9E">แตกสับเซตทั้งหมด (2² = 4 ถุง)</text>
  <rect x="190" y="34" width="76" height="30" rx="8" fill="#FFE4F0" stroke="#F472B6" stroke-width="1.2"/>
  <text x="228" y="54" text-anchor="middle" font-size="13" font-weight="700" fill="#254B73">∅</text>
  <rect x="278" y="34" width="76" height="30" rx="8" fill="#E0F2FE" stroke="#38BDF8" stroke-width="1.2"/>
  <text x="316" y="54" text-anchor="middle" font-size="13" font-weight="700" fill="#254B73">{a}</text>
  <rect x="190" y="74" width="76" height="30" rx="8" fill="#E0F2FE" stroke="#38BDF8" stroke-width="1.2"/>
  <text x="228" y="94" text-anchor="middle" font-size="13" font-weight="700" fill="#254B73">{b}</text>
  <rect x="278" y="74" width="76" height="30" rx="8" fill="#EDE9FE" stroke="#A78BFA" stroke-width="1.2"/>
  <text x="316" y="94" text-anchor="middle" font-size="13" font-weight="700" fill="#254B73">{a, b}</text>

  <line x1="374" y1="62" x2="406" y2="62" stroke="#3B9EE3" stroke-width="2.2" marker-end="url(#arr-ps2)"/>

  <!-- Step 3: Power Set P(A) -->
  <rect x="412" y="14" width="222" height="96" rx="12" fill="#EEF8FF" stroke="#3B9EE3" stroke-width="1.8"/>
  <text x="523" y="36" text-anchor="middle" font-size="11.5" font-weight="700" fill="#256BA8">รวบทุกถุงใส่กล่องแม่ P(A)</text>
  <text x="523" y="64" text-anchor="middle" font-size="13.5" font-weight="800" fill="#254B73">P(A) = { ∅, {a}, {b}, {a, b} }</text>
  <rect x="434" y="78" width="178" height="22" rx="11" fill="#FFFFFF" stroke="#BAE0FA" stroke-width="1.2"/>
  <text x="523" y="93" text-anchor="middle" font-size="11" font-weight="700" fill="#C94584">หัวใจสำคัญ:  X ⊂ A  ⇔  X ∈ P(A)</text>
</svg>
</div>
"""

SVG_FOUR_OPS = """
<div style="margin:6px 0 8px 0; text-align:center;">
<svg viewBox="0 0 640 126" width="100%" height="122" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:0 auto;">
  <defs>
    <clipPath id="clip-inter-a">
      <circle cx="222" cy="54" r="30"/>
    </clipPath>
    <mask id="mask-aminusb">
      <rect x="328" y="6" width="146" height="94" fill="white"/>
      <circle cx="420" cy="54" r="30" fill="black"/>
    </mask>
    <mask id="mask-acomplement">
      <rect x="490" y="6" width="144" height="94" fill="white"/>
      <circle cx="544" cy="54" r="30" fill="black"/>
    </mask>
  </defs>

  <!-- 1: A ∪ B -->
  <rect x="4" y="6" width="146" height="94" rx="10" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.5"/>
  <text x="140" y="21" text-anchor="end" font-size="10.5" font-weight="700" fill="#64748B">U</text>
  <circle cx="58" cy="54" r="30" fill="#F472B6" fill-opacity="0.48" stroke="#E05A9A" stroke-width="1.6"/>
  <circle cx="96" cy="54" r="30" fill="#38BDF8" fill-opacity="0.48" stroke="#3B9EE3" stroke-width="1.6"/>
  <text x="46" y="58" text-anchor="middle" font-size="12" font-weight="800" fill="#254B73">A</text>
  <text x="108" y="58" text-anchor="middle" font-size="12" font-weight="800" fill="#254B73">B</text>
  <text x="77" y="118" text-anchor="middle" font-size="12" font-weight="700" fill="#254B73">A ∪ B (รวมหมด)</text>

  <!-- 2: A ∩ B -->
  <rect x="166" y="6" width="146" height="94" rx="10" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.5"/>
  <text x="302" y="21" text-anchor="end" font-size="10.5" font-weight="700" fill="#64748B">U</text>
  <circle cx="222" cy="54" r="30" fill="#FFFFFF" stroke="#E05A9A" stroke-width="1.6"/>
  <circle cx="258" cy="54" r="30" fill="#FFFFFF" stroke="#3B9EE3" stroke-width="1.6"/>
  <circle cx="258" cy="54" r="30" fill="#A78BFA" fill-opacity="0.72" clip-path="url(#clip-inter-a)"/>
  <circle cx="222" cy="54" r="30" fill="none" stroke="#E05A9A" stroke-width="1.6"/>
  <circle cx="258" cy="54" r="30" fill="none" stroke="#3B9EE3" stroke-width="1.6"/>
  <text x="206" y="58" text-anchor="middle" font-size="12" font-weight="800" fill="#254B73">A</text>
  <text x="274" y="58" text-anchor="middle" font-size="12" font-weight="800" fill="#254B73">B</text>
  <text x="239" y="118" text-anchor="middle" font-size="12" font-weight="700" fill="#254B73">A ∩ B (เฉพาะที่ซ้ำ)</text>

  <!-- 3: A - B -->
  <rect x="328" y="6" width="146" height="94" rx="10" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.5"/>
  <text x="464" y="21" text-anchor="end" font-size="10.5" font-weight="700" fill="#64748B">U</text>
  <circle cx="384" cy="54" r="30" fill="#F472B6" fill-opacity="0.58" mask="url(#mask-aminusb)"/>
  <circle cx="384" cy="54" r="30" fill="none" stroke="#E05A9A" stroke-width="1.6"/>
  <circle cx="420" cy="54" r="30" fill="none" stroke="#3B9EE3" stroke-width="1.6"/>
  <text x="369" y="58" text-anchor="middle" font-size="12" font-weight="800" fill="#254B73">A</text>
  <text x="434" y="58" text-anchor="middle" font-size="12" font-weight="800" fill="#254B73">B</text>
  <text x="401" y="118" text-anchor="middle" font-size="12" font-weight="700" fill="#254B73">A − B (เอา A ล้วน)</text>

  <!-- 4: A' -->
  <rect x="490" y="6" width="144" height="94" rx="10" fill="#38BDF8" fill-opacity="0.34" mask="url(#mask-acomplement)"/>
  <rect x="490" y="6" width="144" height="94" rx="10" fill="none" stroke="#3B9EE3" stroke-width="1.5"/>
  <text x="624" y="21" text-anchor="end" font-size="10.5" font-weight="700" fill="#256BA8">U</text>
  <circle cx="544" cy="54" r="30" fill="#FFFFFF" stroke="#E05A9A" stroke-width="1.6"/>
  <circle cx="580" cy="54" r="30" fill="none" stroke="#3B9EE3" stroke-width="1.6" stroke-dasharray="3 2"/>
  <text x="538" y="58" text-anchor="middle" font-size="12" font-weight="800" fill="#254B73">A</text>
  <text x="592" y="58" text-anchor="middle" font-size="11.5" font-weight="700" fill="#256BA8">B</text>
  <text x="562" y="118" text-anchor="middle" font-size="12" font-weight="700" fill="#254B73">A' (นอกวง A ทั้งหมด)</text>
</svg>
</div>
"""

SVG_VENN_2_AND_3 = """
<div style="margin:5px 0 7px 0; text-align:center;">
<svg viewBox="0 0 640 182" width="100%" height="176" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:0 auto;">
  <!-- Left Panel: 2-Circle Venn -->
  <rect x="4" y="4" width="298" height="174" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.6"/>
  <text x="18" y="22" font-size="11.5" font-weight="700" fill="#254B73">แผนภาพเวนน์ 2 วง</text>
  <text x="290" y="22" text-anchor="end" font-size="11.5" font-weight="700" fill="#64748B">U</text>

  <circle cx="116" cy="96" r="54" fill="#F472B6" fill-opacity="0.28" stroke="#E05A9A" stroke-width="2"/>
  <circle cx="186" cy="96" r="54" fill="#38BDF8" fill-opacity="0.28" stroke="#3B9EE3" stroke-width="2"/>
  <text x="72" y="42" font-size="13" font-weight="800" fill="#BE3B78">A</text>
  <text x="224" y="42" font-size="13" font-weight="800" fill="#256BA8">B</text>

  <text x="94" y="99" text-anchor="middle" font-size="11.5" font-weight="700" fill="#7D234D">A − B</text>
  <text x="151" y="99" text-anchor="middle" font-size="11.5" font-weight="800" fill="#4C1D95">A ∩ B</text>
  <text x="208" y="99" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1E5B8E">B − A</text>
  <text x="246" y="166" text-anchor="middle" font-size="10.8" font-weight="700" fill="#64748B">(A ∪ B)' (นอกวง)</text>

  <!-- Right Panel: 3-Circle Venn -->
  <rect x="318" y="4" width="318" height="174" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.6"/>
  <text x="332" y="22" font-size="11.5" font-weight="700" fill="#254B73">แผนภาพเวนน์ 3 วง (เติมจากในออกนอก)</text>
  <text x="624" y="22" text-anchor="end" font-size="11.5" font-weight="700" fill="#64748B">U</text>

  <!-- 3 Circles -->
  <circle cx="442" cy="76" r="44" fill="#F472B6" fill-opacity="0.24" stroke="#E05A9A" stroke-width="1.8"/>
  <circle cx="498" cy="76" r="44" fill="#38BDF8" fill-opacity="0.24" stroke="#3B9EE3" stroke-width="1.8"/>
  <circle cx="470" cy="120" r="44" fill="#A78BFA" fill-opacity="0.24" stroke="#8B5CF6" stroke-width="1.8"/>

  <!-- Circle Labels -->
  <text x="394" y="44" font-size="12.5" font-weight="800" fill="#BE3B78">A</text>
  <text x="538" y="44" font-size="12.5" font-weight="800" fill="#256BA8">B</text>
  <text x="520" y="156" font-size="12.5" font-weight="800" fill="#6D28D9">C</text>

  <!-- Step numbers inside regions -->
  <circle cx="470" cy="91" r="10.5" fill="#E05A9A"/>
  <text x="470" y="95" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">1</text>

  <circle cx="470" cy="61" r="9.5" fill="#3B9EE3"/>
  <text x="470" y="65" text-anchor="middle" font-size="10.5" font-weight="800" fill="#FFFFFF">2</text>
  <circle cx="443" cy="105" r="9.5" fill="#3B9EE3"/>
  <text x="443" y="109" text-anchor="middle" font-size="10.5" font-weight="800" fill="#FFFFFF">2</text>
  <circle cx="497" cy="105" r="9.5" fill="#3B9EE3"/>
  <text x="497" y="109" text-anchor="middle" font-size="10.5" font-weight="800" fill="#FFFFFF">2</text>

  <text x="424" y="72" text-anchor="middle" font-size="10.5" font-weight="700" fill="#7D234D">③</text>
  <text x="516" y="72" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1E5B8E">③</text>
  <text x="470" y="143" text-anchor="middle" font-size="10.5" font-weight="700" fill="#5B21B6">③</text>

  <!-- Legend on right inside card -->
  <text x="556" y="64" font-size="10" font-weight="700" fill="#BE3B78">① ครบ 3 วง</text>
  <text x="556" y="83" font-size="10" font-weight="700" fill="#256BA8">② ซ้ำ 2 วง</text>
  <text x="556" y="102" font-size="10" font-weight="700" fill="#5B21B6">③ เดี่ยวล้วน</text>
  <text x="556" y="121" font-size="10" font-weight="700" fill="#64748B">④ นอกทั้ง 3</text>
</svg>
</div>
"""


# ==============================================================================
# 3. CHAPTER SPECIFICATION (THEORY + 20 EXERCISES + SOLUTIONS)
# ==============================================================================
SPEC = {
    "chapter_no": "01",
    "kicker": "คณิตศาสตร์ ม.ปลาย · บทที่ 01",
    "title_main": "เซต",
    "title_accent": "(Sets)",
    "subtitle": (
        "ปูพื้นฐานบทแรกของคณิต ม.ปลาย ตั้งแต่การแยก ∈ กับ ⊂ "
        "เข้าใจเพาเวอร์เซต P(A) จนถึงวาดแผนภาพเวนน์ 2–3 วง และตะลุยโจทย์แนว A-Level / PAT 1 ครบ 20 ข้อ"
    ),
    "parts": [
        # ======================================================================
        # PART 1: พื้นฐานเซต สับเซต และเพาเวอร์เซต
        # ======================================================================
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "พื้นฐานเซต สับเซต และเพาเวอร์เซต",
            "toc_desc": "ความหมายเซต, แจกแจง/บอกเงื่อนไข, ∈ vs ⊂, สับเซตแท้ และเพาเวอร์เซต P(A)",
            "ex_per_page": 3,
            "theory_pages": [
                # --- Part 1, Theory Page 1 ---
                {
                    "title": "รู้จักเซต ชนิดของเซต และ ∈ vs ⊂",
                    "toc_title": "พื้นฐานเซตและการเขียนเซต",
                    "toc_desc": "ความหมาย ชนิดของเซต และแผนภาพแยก ∈ กับ ⊂",
                    "html": f"""
                    <div class="chapter-hero">
                      <span class="ch-tag">ส่วนที่ 1 · หน้า 1/2</span>
                      <h2 class="ch-title">รู้จักเซต วิธีเขียนเซต และแยก ∈ กับ ⊂ ให้ขาด</h2>
                      <p class="ch-lead"><b>เซต (Set)</b> พูดง่าย ๆ ก็คือ <b>"กล่องเก็บของที่บอกได้ชัดเจน 100%"</b> ว่าสิ่งไหนอยู่ในกล่องหรือไม่อยู่ ห้ามคลุมเครือ เช่น "กลุ่มคนสวย" หรือ "วิชาที่ยาก" แบบนี้ <b>ไม่เป็นเซต</b> เพราะแต่ละคนคิดไม่เหมือนกัน</p>
                    </div>

                    <h3 class="sub-h3">1. วิธีเขียนเซต 2 แบบ และชนิดของเซตที่เจอบ่อย</h3>
                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">วิธีที่ 1</span>
                        <div class="mr-title">แบบแจกแจงสมาชิก</div>
                        <p>เขียนของทุกชิ้นลงในปีกกาคั่นด้วยลูกน้ำ เช่น {m("A = {2, 3, 5, 7}")}<br>
                        • สลับลำดับได้ และ <b>ตัวซ้ำนับแค่ 1 ตัว</b> เช่น {m("{1, 1, 2} = {1, 2}")}</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">วิธีที่ 2</span>
                        <div class="mr-title">แบบบอกเงื่อนไขของสมาชิก</div>
                        <p>ใช้ตัวแปร + เครื่องหมาย {m("|")} อ่านว่า "โดยที่" เช่น<br>
                        {m("B = {x ∈ Z⁺ | x < 5}")} ซึ่งก็คือ {m("{1, 2, 3, 4}")} นั่นเอง</p>
                      </div>
                    </div>

                    <div class="three-col">
                      <div class="mini-rule">
                        <span class="mr-badge">เซตว่าง</span>
                        <div class="mr-title">∅ หรือ {{ }}</div>
                        <p>กล่องเปล่าไม่มีของเลย ({m("n(∅) = 0")}) เช่น จำนวนนับที่น้อยกว่า 1</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">จำกัด vs อนันต์</span>
                        <div class="mr-title">นับจบ vs นับไม่จบ</div>
                        <p>จำกัด: บอกจำนวนได้ชัด (รวมเซตว่างด้วย)<br>อนันต์: นับไม่สิ้นสุด เช่น {m("{1, 2, 3, …}")}</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">เท่ากัน vs เอกภพ</span>
                        <div class="mr-title">A = B และ U</div>
                        <p>{m("A = B")} เมื่อมีสมาชิก <b>หน้าตาเหมือนกันทุกตัว</b> ส่วน {m("U")} คือขอบเขตใหญ่สุดที่กำลังคุยกัน</p>
                      </div>
                    </div>

                    <h3 class="sub-h3">2. คู่ปรับตลอดกาล: สมาชิก (∈) กับ สับเซต (⊂) ต่างกันยังไง?</h3>
                    {SVG_ELEM_VS_SUBSET}

                    <div class="warn-strip">
                      <b>ระวังโดนหลอก จุดตายที่ข้อสอบออกทุกปี:</b><br>
                      1) <b>{m("∅")} ไม่เท่ากับ {m("{∅}")}</b> เพราะ {m("∅")} คือกล่องเปล่า ({m("n = 0")}) แต่ {m("{∅}")} คือกล่องที่มีกล่องเปล่าซ้อนอยู่ข้างใน 1 ชิ้น ({m("n = 1")})<br>
                      2) <b>เช็ก {m("∈")}:</b> ดูของข้างในเซต <b>ตรงๆ ตามหน้าตาที่เห็นเลย</b> ไม่ต้องเติม/ถอดปีกกา<br>
                      3) <b>เช็ก {m("⊂")}:</b> ให้ <b>"ถอดปีกกาชั้นนอกสุดของตัวซ้ายออก 1 ชั้น"</b> แล้วเช็กว่าของทุกชิ้นที่โผล่ออกมา <b>อยู่ในตัวขวาครบไหม?</b> (จำเพิ่ม: {m("∅ ⊂ A")} และ {m("A ⊂ A")} <b>จริงเสมอ</b> สำหรับทุกเซต A!)
                    </div>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 1 · ลองใช้กฎถอดปีกกาเช็กให้ชัวร์</div>
                      <p class="ex-q">กำหนด {m("A = {∅, 5, {5, 6}}")} จงตรวจว่าข้อความต่อไปนี้ <b>จริง</b> หรือ <b>เท็จ</b>: (1) {m("5 ∈ A")} &nbsp;(2) {m("{5} ⊂ A")} &nbsp;(3) {m("{5, 6} ⊂ A")} &nbsp;(4) {m("{{5, 6}} ⊂ A")}</p>
                      <div class="ex-sol">
                        • ข้างในกล่อง {m("A")} มีของ 3 ชิ้น คือ {m("∅")}, {m("5")}, และ {m("{5, 6}")} (สังเกตว่า <b>ไม่มีเลข 6 เดี่ยวๆ</b>)<br>
                        • (1) {m("5 ∈ A")} → <b>จริง</b> (เห็นเลข 5 ชัดๆ) &nbsp;|&nbsp; (2) {m("{5} ⊂ A")} → ถอดปีกกาได้ {m("5")} ซึ่งอยู่ใน A → <b>จริง</b><br>
                        • (3) {m("{5, 6} ⊂ A")} → ถอดปีกกาได้ {m("5, 6")} แต่ {m("6 ∉ A")} → <b>เท็จ</b> (ต้องเป็น {m("{5, 6} ∈ A")} ถึงจะถูก)<br>
                        • (4) {m("{{5, 6}} ⊂ A")} → ถอดปีกกาชั้นนอก 1 ชั้นได้ {m("{5, 6}")} ซึ่งอยู่ใน A → <b>จริง</b>
                      </div>
                    </div>
                    """,
                },
                # --- Part 1, Theory Page 2 ---
                {
                    "title": "สับเซต สับเซตแท้ และเพาเวอร์เซต P(A)",
                    "toc_title": "สับเซต สับเซตแท้ และเพาเวอร์เซต P(A)",
                    "toc_desc": "สูตร 2ⁿ, แผนภาพเพาเวอร์เซต P(A) และทริคเช็กข้อสอบถูก-ผิด",
                    "html": f"""
                    <div class="chapter-hero">
                      <span class="ch-tag">ส่วนที่ 1 · หน้า 2/2</span>
                      <h2 class="ch-title">สับเซต สับเซตแท้ และเพาเวอร์เซต P(A)</h2>
                      <p class="ch-lead">ทำไมจำนวนสับเซตถึงเป็น {m("2<sup>n</sup>")}? คิดง่ายๆ เหมือนเดินตักบุฟเฟต์: ของแต่ละชิ้นในเซตเรามีสิทธิ์เลือก <b>2 ทาง</b> คือ <b>"หยิบ"</b> หรือ <b>"ไม่หยิบ"</b> ถ้ามีของ {m("n")} ชิ้น ก็เลือกได้ {m("2 × 2 × … × 2 = 2<sup>n</sup>")} แบบนั่นเอง</p>
                    </div>

                    <div class="formula-box">
                      <div class="fb-row"><b>1. จำนวนสับเซตทั้งหมดของ A</b> (เมื่อ {m("n(A) = n")}) &nbsp;=&nbsp; {m("2<sup>n</sup>")} สับเซต</div>
                      <div class="fb-row"><b>2. จำนวนสับเซตแท้ (Proper Subset)</b> (ไม่นับตัวมันเอง {m("A")}) &nbsp;=&nbsp; {m("2<sup>n</sup> − 1")} สับเซต</div>
                      <div class="fb-row"><b>3. จำนวนสับเซตที่ไม่ใช่เซตว่าง</b> (ไม่นับ {m("∅")}) &nbsp;=&nbsp; {m("2<sup>n</sup> − 1")} สับเซต</div>
                      <div class="fb-row"><b>4. จำนวนสมาชิกของเพาเวอร์เซต</b>: {m("n(P(A)) = 2<sup>n(A)</sup>")} &nbsp;และ&nbsp; {m("n(P(P(A))) = 2<sup>2<sup>n(A)</sup></sup>")}</div>
                    </div>

                    <h3 class="sub-h3">เพาเวอร์เซต P(A) คือ "กล่องแม่ที่เก็บถุงสับเซตทั้งหมดของ A"</h3>
                    {SVG_POWER_SET}

                    <div class="cheat-grid">
                      <div class="cheat-card">
                        <div class="cc-formula">{m("X ∈ P(A)  ⇔  X ⊂ A")}</div>
                        <div class="cc-explain"><b>ทริคเช็ก ∈ P(A) (ถอดปีกกา 1 ชั้น):</b> อยากรู้ว่า {m("X ∈ P(A)")} จริงไหม ให้เช็กว่า {m("X ⊂ A")} จริงหรือเปล่า เช่น {m("∅ ∈ P(A)")} และ {m("A ∈ P(A)")} <b>จริงเสมอ</b></div>
                      </div>
                      <div class="cheat-card">
                        <div class="cc-formula">{m("Y ⊂ P(A)")}<br><span style="font-size:11px; color:#C94584;">(ถอดปีกกา 2 ชั้น)</span></div>
                        <div class="cc-explain"><b>ทริคเช็ก ⊂ P(A):</b> ของใน {m("Y")} ทุกชิ้นต้องเป็นสับเซตของ {m("A")} เช่น {m("{{a}} ⊂ P(A)")} ถอดปีกกาชั้นนอกได้ {m("{a}")} ถอดอีกชั้นได้ {m("a ∈ A")} → จริง</div>
                      </div>
                    </div>

                    <div class="warn-strip">
                      <b>สมบัติเพาเวอร์เซตที่ออก PAT 1 / A-Level บ่อยมาก:</b><br>
                      • <b>{m("P(A ∩ B) = P(A) ∩ P(B)")}</b> (อินเตอร์เซกดึงเข้า-ออก P ได้ <b>เท่ากัน</b>)<br>
                      • <b>{m("P(A) ∪ P(B) ⊂ P(A ∪ B)")}</b> (ยูเนียน <b>ไม่เท่ากันนะ</b> เพราะ {m("P(A ∪ B)")} มีถุงลูกผสมที่มีของจากทั้ง A และ B ปนกันอยู่ด้วย)
                    </div>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 2 · สับเซตติดเงื่อนไข + เพาเวอร์เซตซ้อน</div>
                      <p class="ex-q">กำหนด {m("A = {1, 2, 3, 4, 5}")} (ก) หาจำนวนสับเซตของ A ที่ต้องมีเลข 1 แต่ห้ามมีเลข 5 &nbsp;(ข) ถ้า {m("n(B) = 2")} หา {m("n(P(P(B)))")}</p>
                      <div class="ex-sol">
                        • <b>(ก)</b> เลข 1 บังคับหยิบ (1 วิธี), เลข 5 บังคับไม่หยิบ (1 วิธี) เหลืออีก 3 ตัวคือ {m("{2, 3, 4}")} เลือกหยิบหรือไม่หยิบได้ตัวละ 2 วิธี ⇒ ได้ {m("2<sup>3</sup> = 8")} สับเซต<br>
                        • <b>(ข)</b> ไล่จากในออกนอกทีละชั้น: {m("n(B) = 2")} ⇒ {m("n(P(B)) = 2<sup>2</sup> = 4")} ⇒ {m("n(P(P(B))) = 2<sup>4</sup> = 16")}
                        <div><span class="ans-highlight">ตอบ (ก) 8 สับเซต &nbsp;|&nbsp; (ข) 16</span></div>
                      </div>
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 1,
                    "tag": "แจกแจงสมาชิก",
                    "body": (
                        f"กำหนดเซต {m('A = { x ∈ Z | x² − 5x − 14 ≤ 0 และ x เป็นจำนวนเฉพาะ }')}<br>"
                        f"จงหาค่าของ {m('n(A)')} และผลบวกของสมาชิกทั้งหมดในเซต {m('A')}"
                    ),
                    "short_ans": "n(A) = 4, ผลบวก = 17",
                    "sol_html": (
                        "<b>ขั้นที่ 1:</b> แก้อสมการ x² − 5x − 14 ≤ 0 แยกตัวประกอบได้ (x − 7)(x + 2) ≤ 0 จะได้ช่วง −2 ≤ x ≤ 7<br>"
                        "<b>ขั้นที่ 2:</b> เลือกเฉพาะ <b>จำนวนเฉพาะ</b> ในช่วง [−2, 7] ได้แก่ 2, 3, 5, 7 (ระวัง: 1 และเลขติดลบไม่ใช่จำนวนเฉพาะ)<br>"
                        "ดังนั้น A = {2, 3, 5, 7} ⇒ <b>n(A) = 4</b> และผลบวก = 2 + 3 + 5 + 7 = <b>17</b>"
                    ),
                },
                {
                    "num": 2,
                    "tag": "เซตที่เท่ากัน",
                    "body": (
                        f"กำหนด {m('A = {3, 7, x + 2}')} และ {m('B = {7, 10, y − 4}')} โดยที่ {m('x, y ∈ R')}<br>"
                        f"ถ้า {m('A = B')} จงหาค่าของ {m('2x + y')}"
                    ),
                    "short_ans": "23",
                    "sol_html": (
                        "เซต A = B แปลว่าสมาชิกทุกตัวต้องเหมือนกันทุกตัว:<br>"
                        "• เห็น 10 ∈ B แต่ 10 ∉ {3, 7} จึงบังคับให้ x + 2 = 10 ⇒ <b>x = 8</b><br>"
                        "• เห็น 3 ∈ A แต่ 3 ∉ {7, 10} จึงบังคับให้ y − 4 = 3 ⇒ <b>y = 7</b><br>"
                        "ตรวจซ้ำได้ A = B = {3, 7, 10} ถูกต้อง ดังนั้น 2x + y = 2(8) + 7 = <b>23</b>"
                    ),
                },
                {
                    "num": 3,
                    "tag": "เช็กถูก-ผิด ∈ vs ⊂",
                    "body": (
                        f"กำหนด {m('A = {∅, 1, {2}, {1, 2}}')} พิจารณาข้อความต่อไปนี้ว่ามีข้อความที่ <b>ถูกต้อง</b> ทั้งหมดกี่ข้อ"
                        f'<div class="sub-list">'
                        f"<span>(ก) {m('∅ ∈ A')}</span>"
                        f"<span>(ข) {m('∅ ⊂ A')}</span>"
                        f"<span>(ค) {m('2 ∈ A')}</span>"
                        f"<span>(ง) {m('{1, 2} ⊂ A')}</span>"
                        f"<span>(จ) {m('{1, {2}} ⊂ A')}</span>"
                        f"</div>"
                    ),
                    "short_ans": "3 ข้อ (ก, ข, จ)",
                    "sol_html": (
                        "ของในกล่อง A มี 4 ชิ้นคือ ∅, 1, {2}, {1, 2} (ระวัง: <b>ไม่มีเลข 2 เดี่ยวๆ</b>)<br>"
                        "• (ก) ∅ ∈ A → <b>ถูก</b> (เห็น ∅ ตรงๆ) &nbsp;|&nbsp; (ข) ∅ ⊂ A → <b>ถูก</b> (เซตว่างเป็นสับเซตทุกเซต)<br>"
                        "• (ค) 2 ∈ A → <b>ผิด</b> &nbsp;|&nbsp; (ง) {1, 2} ⊂ A → <b>ผิด</b> (ถอดปีกกาได้ 1, 2 แต่ 2 ∉ A)<br>"
                        "• (จ) {1, {2}} ⊂ A → <b>ถูก</b> (ถอดปีกกาได้ 1 และ {2} ซึ่งอยู่ใน A ทั้งคู่) รวมถูกต้อง <b>3 ข้อ</b>"
                    ),
                },
                {
                    "num": 4,
                    "tag": "สับเซตและสับเซตแท้",
                    "body": (
                        f"กำหนดเซต {m('A')} มีจำนวนสับเซตแท้เท่ากับ {m('63')} สับเซต และเซต {m('B')} มีจำนวนสมาชิกมากกว่าเซต {m('A')} อยู่ {m('2')} ตัว<br>"
                        f"จงหาจำนวนสับเซตทั้งหมดของเซต {m('B')} ที่ <b>ไม่ใช่เซตว่าง</b>"
                    ),
                    "short_ans": "255 สับเซต",
                    "sol_html": (
                        "<b>ขั้นที่ 1:</b> จากสูตรสับเซตแท้ 2<sup>n(A)</sup> − 1 = 63 ⇒ 2<sup>n(A)</sup> = 64 = 2<sup>6</sup> ⇒ <b>n(A) = 6</b><br>"
                        "<b>ขั้นที่ 2:</b> เซต B มีสมาชิกมากกว่า A อยู่ 2 ตัว ⇒ <b>n(B) = 6 + 2 = 8</b><br>"
                        "<b>ขั้นที่ 3:</b> สับเซตของ B ที่ไม่ใช่เซตว่าง = 2<sup>8</sup> − 1 = 256 − 1 = <b>255 สับเซต</b>"
                    ),
                },
                {
                    "num": 5,
                    "tag": "สับเซตติดเงื่อนไข",
                    "body": (
                        f"กำหนด {m('A = {1, 2, 3, 4, 5, 6, 7}')}<br>"
                        f"จงหาจำนวนสับเซตของเซต {m('A')} ที่มี {m('2')} และ {m('5')} เป็นสมาชิก แต่ <b>ไม่มี</b> {m('7')} เป็นสมาชิก"
                    ),
                    "short_ans": "16 สับเซต",
                    "sol_html": (
                        "คิดทีละตัวเหมือนเลือกของใส่ถุง:<br>"
                        "• เลข 2, 5 บังคับหยิบ (ตัวละ 1 วิธี) และเลข 7 บังคับห้ามหยิบ (1 วิธี)<br>"
                        "• เหลืออิสระ 4 ตัวคือ {1, 3, 4, 6} เลือกหยิบหรือไม่หยิบได้ตัวละ 2 วิธี ⇒ 2<sup>4</sup> = <b>16 สับเซต</b>"
                    ),
                },
                {
                    "num": 6,
                    "tag": "เพาเวอร์เซต P(A)",
                    "body": (
                        f"กำหนด {m('A = { x ∈ Z⁺ | x เป็นตัวประกอบของ 12 }')} และ {m('B = {∅, {∅}, {∅, {∅}}}')}<br>"
                        f"จงหาค่าของ {m('n(P(A)) + n(P(B))')}"
                    ),
                    "short_ans": "72",
                    "sol_html": (
                        "• ตัวประกอบบวกของ 12 คือ A = {1, 2, 3, 4, 6, 12} ⇒ n(A) = 6 ⇒ n(P(A)) = 2<sup>6</sup> = 64<br>"
                        "• นับของใน B: มี ∅, {∅}, และ {∅, {∅}} (ต่างกันทั้ง 3 ชิ้น) ⇒ n(B) = 3 ⇒ n(P(B)) = 2<sup>3</sup> = 8<br>"
                        "ดังนั้น n(P(A)) + n(P(B)) = 64 + 8 = <b>72</b>"
                    ),
                },
                {
                    "num": 7,
                    "tag": "สมบัติเพาเวอร์เซต",
                    "body": (
                        f"กำหนด {m('A = {1, 2, 3, 4, 5}')} และ {m('B = {4, 5, 6, 7}')}<br>"
                        f"จงหาจำนวนสมาชิกของเซต {m('P(A) ∪ P(B)')}"
                    ),
                    "short_ans": "44",
                    "sol_html": (
                        "<b>ระวังโดนหลอก</b> P(A) ∪ P(B) ≠ P(A ∪ B) ห้ามตอบ 2<sup>7</sup> = 128 ต้องใช้สูตร 2 วง:<br>"
                        "n(P(A) ∪ P(B)) = n(P(A)) + n(P(B)) − n(P(A) ∩ P(B))<br>"
                        "จากสมบัติ P(A) ∩ P(B) = P(A ∩ B) โดย A ∩ B = {4, 5} (2 ตัว) ⇒ n(P(A ∩ B)) = 2<sup>2</sup> = 4<br>"
                        "แทนค่า: 2<sup>5</sup> + 2<sup>4</sup> − 2<sup>2</sup> = 32 + 16 − 4 = <b>44</b>"
                    ),
                },
                {
                    "num": 8,
                    "tag": "แนว PAT 1 · P(A)",
                    "body": (
                        f"กำหนด {m('A = {∅, 1, {1}}')} พิจารณาข้อความต่อไปนี้ว่ามีข้อความที่ <b>ถูกต้อง</b> กี่ข้อ"
                        f'<div class="sub-list">'
                        f"<span>(ก) {m('∅ ∈ P(A)')} &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(ข) {m('{∅} ⊂ P(A)')} &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(ค) {m('{1} ∈ P(A)')}</span>"
                        f"<span>(ง) {m('1 ∈ P(A)')} &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;(จ) {m('{1, {1}} ∈ P(A)')}</span>"
                        f"</div>"
                    ),
                    "short_ans": "4 ข้อ (ก, ข, ค, จ)",
                    "sol_html": (
                        "ใช้หลัก X ∈ P(A) ⇔ X ⊂ A:<br>"
                        "• (ก) ∅ ∈ P(A) → <b>ถูก</b> (∅ ⊂ A เสมอ) &nbsp;|&nbsp; (ข) {∅} ⊂ P(A) → <b>ถูก</b> (ถอดปีกกาได้ ∅ ∈ P(A))<br>"
                        "• (ค) {1} ∈ P(A) → <b>ถูก</b> (เพราะ 1 ∈ A) &nbsp;|&nbsp; (ง) 1 ∈ P(A) → <b>ผิด</b> (ของใน P(A) ต้องเป็นเซต)<br>"
                        "• (จ) {1, {1}} ∈ P(A) → <b>ถูก</b> (ทั้ง 1 และ {1} อยู่ใน A) รวมถูกต้อง <b>4 ข้อ</b>"
                    ),
                },
                {
                    "num": 9,
                    "tag": "สร้างสับเซต A ⊂ X ⊂ B",
                    "body": (
                        f"กำหนด {m('A = {2, 4}')} และ {m('B = {1, 2, 3, 4, 5, 6, 7}')}<br>"
                        f"จงหาจำนวนเซต {m('X')} ทั้งหมดที่สอดคล้องเงื่อนไข {m('A ⊂ X ⊂ B')} โดยที่ {m('X ≠ A')} และ {m('X ≠ B')}"
                    ),
                    "short_ans": "30 เซต",
                    "sol_html": (
                        "เงื่อนไข A ⊂ X ⊂ B แปลว่า X เป็นสับเซตของ B ที่ <b>บังคับต้องมี 2 กับ 4</b> อยู่ข้างในเสมอ<br>"
                        "สมาชิกอิสระที่เหลือ B − A = {1, 3, 5, 6, 7} มี 5 ตัว เลือกใส่หรือไม่ใส่ก็ได้ 2<sup>5</sup> = 32 เซต<br>"
                        "หักกรณี X = A (1 แบบ) และ X = B (1 แบบ) ออก ⇒ เหลือ 32 − 2 = <b>30 เซต</b>"
                    ),
                },
                {
                    "num": 10,
                    "tag": "แนว A-Level · สมการ P(A)",
                    "body": (
                        f"กำหนด {m('A, B, C')} เป็นเซตจำกัด ซึ่ง {m('n(P(A)) − n(P(B)) = 112')} และ {m('n(P(P(C))) = 256')}<br>"
                        f"จงหาค่าของ {m('n(A) + n(B) + n(C)')}"
                    ),
                    "short_ans": "14",
                    "sol_html": (
                        "<b>หา n(A), n(B):</b> ให้ n(A) = a, n(B) = b จะได้ 2<sup>a</sup> − 2<sup>b</sup> = 112<br>"
                        "ดึงตัวร่วม: 2<sup>b</sup>(2<sup>a−b</sup> − 1) = 16 × 7 = 2<sup>4</sup>(2<sup>3</sup> − 1) ⇒ b = 4 และ a − b = 3 ⇒ <b>a = 7</b><br>"
                        "<b>หา n(C):</b> 2<sup>2<sup>n(C)</sup></sup> = 256 = 2<sup>8</sup> ⇒ 2<sup>n(C)</sup> = 8 = 2<sup>3</sup> ⇒ <b>n(C) = 3</b><br>"
                        "ดังนั้น n(A) + n(B) + n(C) = 7 + 4 + 3 = <b>14</b>"
                    ),
                },
            ],
        },
        # ======================================================================
        # PART 2: การดำเนินการของเซต แผนภาพเวนน์ และโจทย์ปัญหา
        # ======================================================================
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "การดำเนินการของเซต แผนภาพเวนน์ และโจทย์ปัญหา",
            "toc_desc": "∪, ∩, −, คอมพลีเมนต์, กฎเดอมอร์แกน, แผนภาพเวนน์ 2–3 วง และโจทย์สอบเข้า",
            "ex_per_page": 3,
            "theory_pages": [
                # --- Part 2, Theory Page 1 ---
                {
                    "title": "การดำเนินการของเซต และกฎเดอมอร์แกน",
                    "toc_title": "การดำเนินการของเซต และกฎเดอมอร์แกน",
                    "toc_desc": "ความหมายภาพของ ∪, ∩, −, A' และกฎเดอมอร์แกน",
                    "html": f"""
                    <div class="chapter-hero">
                      <span class="ch-tag">ส่วนที่ 2 · หน้า 1/2</span>
                      <h2 class="ch-title">การดำเนินการของเซต และกฎเดอมอร์แกน</h2>
                      <p class="ch-lead">ถ้าเปรียบเซตเป็นการจับกลุ่มเพื่อน การดำเนินการ 4 ตัวนี้คือวิธี <b>"รวมกลุ่ม / หาคนซ้ำ / คัดคนออก / มองคนนอกกลุ่ม"</b> ดูภาพแล้วจำทีเดียวไม่มีวันลืม</p>
                    </div>

                    <h3 class="sub-h3">1. แผนภาพ 4 การดำเนินการพื้นฐานของเซต</h3>
                    {SVG_FOUR_OPS}

                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">ยูเนียน & อินเตอร์เซก</span>
                        <div class="mr-title">{m("A ∪ B")} และ {m("A ∩ B")}</div>
                        <p>• {m("A ∪ B")}: เอาหมดทั้ง A และ B (คำใบ้ในโจทย์: <b>"หรือ / อย่างน้อย 1 อย่าง"</b>)<br>
                        • {m("A ∩ B")}: เอาเฉพาะที่อยู่ซ้ำกัน (คำใบ้: <b>"และ / ทั้งสองอย่าง"</b>)</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">ผลต่าง & คอมพลีเมนต์</span>
                        <div class="mr-title">{m("A − B")} และ {m("A'")}</div>
                        <p>• {m("A − B")}: เอา A ล้วนๆ ตัดส่วนที่ติด B ทิ้ง (คำใบ้: <b>"A เพียงอย่างเดียว"</b>)<br>
                        • {m("A'")}: เอาทุกตัวใน {m("U")} ที่ไม่อยู่ใน A (คำใบ้: <b>"ไม่เอา A"</b>)</p>
                      </div>
                    </div>

                    <h3 class="sub-h3">2. สมบัติพีชคณิตเซต & กฎเดอมอร์แกน (ออกสอบบ่อยมาก)</h3>
                    <div class="cheat-grid">
                      <div class="cheat-card">
                        <div class="cc-formula">{m("(A ∪ B)' = A' ∩ B'")}<br>{m("(A ∩ B)' = A' ∪ B'")}</div>
                        <div class="cc-explain"><b>กฎเดอมอร์แกน (De Morgan's Laws):</b> วิธีจำคือ <b>"แจกขีด ' เข้าไป แล้วพลิกคว่ำ–หงายเครื่องหมายตรงกลาง"</b> เช่น {m("A' ∩ B'")} ก็คือ {m("(A ∪ B)'")} = คนที่อยู่นอกทั้ง A และ B นั่นเอง</div>
                      </div>
                      <div class="cheat-card">
                        <div class="cc-formula">{m("A − B = A ∩ B'")}<br>{m("(A')' = A")}</div>
                        <div class="cc-explain"><b>สูตรเปลี่ยนลบเป็นอินเตอร์เซก:</b> เจอเครื่องหมายลบเมื่อไหร่ เปลี่ยนเป็น "หน้า ∩ หลังคอมพลีเมนต์" เพื่อจัดรูปง่ายๆ เช่น {m("(A − B)' = (A ∩ B')' = A' ∪ B")}</div>
                      </div>
                    </div>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 3 · ใช้กฎเดอมอร์แกนพลิกเกมใน 2 บรรทัด</div>
                      <p class="ex-q">กำหนด {m("n(U) = 40")}, {m("n(A) = 21")}, {m("n(B) = 18")} และ {m("n(A' ∩ B') = 9")} จงหา {m("n(A ∩ B)")}</p>
                      <div class="ex-sol">
                        • ใช้เดอมอร์แกนแปลง {m("A' ∩ B' = (A ∪ B)'")} ⇒ แปลว่าอยู่นอกวง {m("A ∪ B")} จำนวน 9 ตัว<br>
                        • ดังนั้น {m("n(A ∪ B) = n(U) − n((A ∪ B)') = 40 − 9 = 31")}<br>
                        • หาส่วนที่ซ้ำ: {m("n(A ∩ B) = n(A) + n(B) − n(A ∪ B) = 21 + 18 − 31 = 8")}
                        <div><span class="ans-highlight">ตอบ n(A ∩ B) = 8</span></div>
                      </div>
                    </div>
                    """,
                },
                # --- Part 2, Theory Page 2 ---
                {
                    "title": "แผนภาพเวนน์ 2 วง – 3 วง และสูตรนับจำนวนสมาชิก",
                    "toc_title": "แผนภาพเวนน์ 2–3 วง และสูตรจำนวนสมาชิก",
                    "toc_desc": "สูตร 2 เซต / 3 เซต, เทคนิคเติมเลขจากในออกนอก และคำศัพท์ดักทางโจทย์",
                    "html": f"""
                    <div class="chapter-hero">
                      <span class="ch-tag">ส่วนที่ 2 · หน้า 2/2</span>
                      <h2 class="ch-title">แผนภาพเวนน์ 2–3 วง และสูตรนับจำนวนสมาชิก</h2>
                      <p class="ch-lead">ทำโจทย์ปัญหาเซตให้ไม่มึน มีกฎเหล็กข้อเดียวคือ <b>"วาดวงแล้วเติมตัวเลขจากใจกลางสุดไล่ออกมาข้างนอก"</b> เพราะถ้าเติมจากข้างนอกเข้าไปจะเผลอนับซ้ำทันที</p>
                    </div>

                    {SVG_VENN_2_AND_3}

                    <div class="formula-box">
                      <div class="fb-row"><b>สูตร 2 เซต:</b> &nbsp;{m("n(A ∪ B) = n(A) + n(B) − n(A ∩ B)")} &nbsp;&nbsp;|&nbsp;&nbsp; {m("n(A − B) = n(A) − n(A ∩ B)")}</div>
                      <div class="fb-row"><b>สูตร 3 เซต:</b> &nbsp;{m("n(A ∪ B ∪ C) = n(A) + n(B) + n(C) − n(A ∩ B) − n(A ∩ C) − n(B ∩ C) + n(A ∩ B ∩ C)")}</div>
                      <div class="fb-row"><b>ทริค A-Level (แยก 1–2–3 ชนิด):</b> &nbsp;ให้ {m("S<sub>1</sub>, S<sub>2</sub>, S<sub>3</sub>")} แทนจำนวนคนใน 1, 2, 3 วงพอดี จะได้ {m("n(A)+n(B)+n(C) = S<sub>1</sub> + 2S<sub>2</sub> + 3S<sub>3</sub>")}</div>
                    </div>

                    <div class="warn-strip">
                      <b>พจนานุกรมแปลภาษาไทยในโจทย์ปัญหา (ห้ามแปลผิดเด็ดขาด):</b><br>
                      • <b>"ชอบ A และ B"</b> = {m("A ∩ B")} (<b>รวม</b>ส่วนที่ชอบ C ด้วยนะ) &nbsp;vs&nbsp; <b>"ชอบ A และ B เท่านั้น"</b> = {m("(A ∩ B) − C")} (ต้องลบตรงกลางออก)<br>
                      • <b>"ชอบอย่างน้อย 1 อย่าง"</b> = {m("A ∪ B ∪ C")} &nbsp;|&nbsp; <b>"ไม่ชอบเลยสักอย่าง"</b> = {m("(A ∪ B ∪ C)'")} &nbsp;|&nbsp; <b>"ชอบอย่างน้อย 2 อย่าง"</b> = {m("S<sub>2</sub> + S<sub>3</sub>")}
                    </div>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 4 · วาด 3 วงเติมจากในออกนอก (ฉบับจับมือทำ)</div>
                      <p class="ex-q">นักเรียน 50 คน ชอบคณิต (A) 25 คน, อังกฤษ (B) 22 คน, วิทย์ (C) 20 คน, ชอบ A∩B 9 คน, A∩C 8 คน, B∩C 7 คน และชอบครบ 3 วิชา 3 คน จงหาจำนวนคนที่ <b>ไม่ชอบเลยสักวิชา</b></p>
                      <div class="ex-sol">
                        • <b>วิธีสูตรไว:</b> {m("n(A ∪ B ∪ C) = (25 + 22 + 20) − (9 + 8 + 7) + 3 = 67 − 24 + 3 = 46")} คน<br>
                        • <b>วิธีเช็กในแผนภาพ:</b> กลางสุด = 3 ⇒ ซ้ำ 2 วงอย่างเดียว = (6, 5, 4) ⇒ วิชาเดียวล้วน = (11, 9, 8) รวม = 46 คน<br>
                        • ดังนั้นคนที่ไม่ชอบเลยสักวิชา = {m("50 − 46 = 4")} คน
                        <div><span class="ans-highlight">ตอบ 4 คน</span></div>
                      </div>
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 11,
                    "tag": "ดำเนินการของเซต",
                    "body": (
                        f"กำหนด {m('U = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}')}, {m('A = {1, 2, 4, 6, 8}')}, {m('B = {2, 3, 5, 6, 9}')} และ {m('C = {3, 4, 6, 7, 10}')}<br>"
                        f"จงหาผลบวกของสมาชิกทั้งหมดในเซต {m('(A ∪ B)′ ∪ (C − B)')}"
                    ),
                    "short_ans": "21",
                    "sol_html": (
                        "<b>ขั้นที่ 1:</b> หา A ∪ B = {1, 2, 3, 4, 5, 6, 8, 9} ⇒ คอมพลีเมนต์เทียบ U ได้ (A ∪ B)′ = {7, 10}<br>"
                        "<b>ขั้นที่ 2:</b> หา C − B (เอาตัวใน C ที่ไม่อยู่ใน B ตัด 3 กับ 6 ออก) ⇒ C − B = {4, 7, 10}<br>"
                        "<b>ขั้นที่ 3:</b> ยูเนียนกันได้ {7, 10} ∪ {4, 7, 10} = {4, 7, 10} ⇒ ผลบวก = 4 + 7 + 10 = <b>21</b>"
                    ),
                },
                {
                    "num": 12,
                    "tag": "กฎเดอมอร์แกน",
                    "body": (
                        f"กำหนด {m('n(U) = 50')}, {m('n(A) = 26')}, {m('n(B) = 22')} และ {m('n(A′ ∩ B′) = 11')}<br>"
                        f"จงหาค่าของ {m('n(A ∩ B)')} และ {m('n(B − A)')}"
                    ),
                    "short_ans": "9 และ 13",
                    "sol_html": (
                        "<b>ขั้นที่ 1:</b> ใช้กฎเดอมอร์แกน A′ ∩ B′ = (A ∪ B)′ ⇒ n(A ∪ B) = 50 − 11 = 39<br>"
                        "<b>ขั้นที่ 2:</b> สูตร 2 เซต: n(A ∩ B) = n(A) + n(B) − n(A ∪ B) = 26 + 22 − 39 = <b>9</b><br>"
                        "<b>ขั้นที่ 3:</b> หา n(B − A) = n(B) − n(A ∩ B) = 22 − 9 = <b>13</b>"
                    ),
                },
                {
                    "num": 13,
                    "tag": "แผนภาพเวนน์ 2 วง",
                    "body": (
                        f"จากการสำรวจนักเรียนชั้น ม.4 จำนวน {m('60')} คน เกี่ยวกับเครื่องดื่มที่ชอบ พบว่า มีคนชอบชานมไข่มุก {m('38')} คน "
                        f"ชอบชาเขียวมัทฉะ {m('29')} คน และไม่ชอบทั้งสองอย่าง {m('8')} คน จงหาว่ามีนักเรียนที่ชอบ <b>ชานมไข่มุกเพียงอย่างเดียว</b> กี่คน"
                    ),
                    "short_ans": "23 คน",
                    "sol_html": (
                        "ให้ A = ชอบชานมไข่มุก (38), B = ชอบชาเขียวมัทฉะ (29)<br>"
                        "• ไม่ชอบทั้งสองอย่าง 8 คน ⇒ ชอบอย่างน้อยหนึ่งอย่าง n(A ∪ B) = 60 − 8 = 52 คน<br>"
                        "• ชอบทั้งสองอย่าง: n(A ∩ B) = 38 + 29 − 52 = 15 คน ⇒ ชานมไข่มุกอย่างเดียว = 38 − 15 = <b>23 คน</b>"
                    ),
                },
                {
                    "num": 14,
                    "tag": "แผนภาพเวนน์ 2 วง (%)",
                    "body": (
                        f"ในการสำรวจกลุ่มวัยรุ่นแห่งหนึ่ง พบว่า {m('65%')} ชอบดูซีรีส์, {m('55%')} ชอบเล่นเกมออนไลน์ และ {m('12%')} ไม่ชอบทั้งสองอย่าง "
                        f"ถ้ามีคนที่ชอบทั้งดูซีรีส์และเล่นเกมออนไลน์จำนวน {m('96')} คน จงหาว่ามีวัยรุ่นที่ตอบแบบสอบถามทั้งหมดกี่คน"
                    ),
                    "short_ans": "300 คน",
                    "sol_html": (
                        "คิดเป็นเปอร์เซ็นต์ (ทั้งหมด = 100%) ⇒ ชอบอย่างน้อย 1 อย่าง = 100% − 12% = 88%<br>"
                        "• สัดส่วนคนที่ชอบทั้งสองอย่าง = 65% + 55% − 88% = 32%<br>"
                        f"• เทียบจำนวนจริง: 32% เท่ากับ 96 คน ⇒ ทั้งหมด = {frac('96 × 100', '32')} = <b>300 คน</b>"
                    ),
                },
                {
                    "num": 15,
                    "tag": "แผนภาพเวนน์ 3 วง",
                    "body": (
                        f"จากการสำรวจนักเรียน {m('100')} คน เกี่ยวกับการสมัครชมรม 3 ชมรม ได้แก่ ดนตรี ({m('A')}), กีฬา ({m('B')}) และศิลปะ ({m('C')}) ได้ข้อมูลดังนี้:"
                        f'<div class="data-grid">'
                        f"<span>• ดนตรี {m('45')} คน, กีฬา {m('42')} คน, ศิลปะ {m('38')} คน</span>"
                        f"<span>• ดนตรีและกีฬา {m('16')} คน, ดนตรีและศิลปะ {m('14')} คน</span>"
                        f"<span>• กีฬาและศิลปะ {m('12')} คน</span>"
                        f"<span>• สมัครครบทั้ง 3 ชมรม {m('5')} คน</span>"
                        f"</div>"
                        f"จงหาจำนวนนักเรียนที่ <b>ไม่ได้สมัครชมรมใดเลย</b>"
                    ),
                    "short_ans": "12 คน",
                    "sol_html": (
                        "ใช้สูตร 3 เซต หาจำนวนคนที่สมัครอย่างน้อย 1 ชมรม:<br>"
                        "n(A ∪ B ∪ C) = (45 + 42 + 38) − (16 + 14 + 12) + 5 = 125 − 42 + 5 = 88 คน<br>"
                        "ดังนั้นนักเรียนที่ไม่ได้สมัครชมรมใดเลย = 100 − 88 = <b>12 คน</b>"
                    ),
                },
                {
                    "num": 16,
                    "tag": "แผนภาพเวนน์ 3 วง (หาตัวกลาง)",
                    "body": (
                        f"จากการสำรวจนักท่องเที่ยว {m('120')} คน ที่เคยไปเชียงใหม่ ({m('A')}), ภูเก็ต ({m('B')}) และกระบี่ ({m('C')}) พบว่า "
                        f"เคยไปเชียงใหม่ {m('62')} คน, ภูเก็ต {m('54')} คน, กระบี่ {m('48')} คน, เคยไปเชียงใหม่และภูเก็ต {m('24')} คน, "
                        f"เชียงใหม่และกระบี่ {m('20')} คน, ภูเก็ตและกระบี่ {m('18')} คน และไม่เคยไปทั้ง 3 จังหวัดนี้เลย {m('8')} คน "
                        f"จงหาว่ามีนักท่องเที่ยวที่เคยไป <b>ครบทั้ง 3 จังหวัด</b> กี่คน"
                    ),
                    "short_ans": "10 คน",
                    "sol_html": (
                        "ให้คนที่เคยไปครบทั้ง 3 จังหวัด = x คน และคนที่เคยไปอย่างน้อย 1 จังหวัด = 120 − 8 = 112 คน<br>"
                        "แทนสูตร 3 เซต: 112 = (62 + 54 + 48) − (24 + 20 + 18) + x<br>"
                        "จะได้ 112 = 164 − 62 + x ⇒ 112 = 102 + x ⇒ x = <b>10 คน</b>"
                    ),
                },
                {
                    "num": 17,
                    "tag": "แนว A-Level · เพียง 2 ชนิด",
                    "body": (
                        f"ร้านคาเฟ่แห่งหนึ่งสำรวจลูกค้า {m('90')} คน ที่สั่งเมนูหลัก 3 ชนิด คือ กาแฟ, ชา และโกโก้ โดย <b>ลูกค้าทุกคนสั่งอย่างน้อย 1 ชนิด</b> "
                        f"พบว่ามีคนสั่งกาแฟ {m('48')} คน, สั่งชา {m('44')} คน, สั่งโกโก้ {m('36')} คน และสั่งครบทั้ง 3 ชนิด {m('8')} คน "
                        f"จงหาว่ามีลูกค้าที่สั่งเครื่องดื่ม <b>เพียง 2 ชนิดเท่านั้น</b> กี่คน"
                    ),
                    "short_ans": "22 คน",
                    "sol_html": (
                        "ให้ S<sub>1</sub>, S<sub>2</sub>, S<sub>3</sub> แทนจำนวนคนที่สั่ง 1, 2, 3 ชนิดพอดี (S<sub>3</sub> = 8)<br>"
                        "• สมการที่ 1 (คนทั้งหมด): S<sub>1</sub> + S<sub>2</sub> + 8 = 90 ⇒ S<sub>1</sub> + S<sub>2</sub> = 82<br>"
                        "• สมการที่ 2 (ยอดสั่งแยกเมนู): S<sub>1</sub> + 2S<sub>2</sub> + 3(8) = 48 + 44 + 36 = 128 ⇒ S<sub>1</sub> + 2S<sub>2</sub> = 104<br>"
                        "นำสมการ (2) − (1): S<sub>2</sub> = 104 − 82 = <b>22 คน</b> (ไม่ต้องรู้ตัวเลขรายคู่เลย)"
                    ),
                },
                {
                    "num": 18,
                    "tag": "แนว A-Level · หารลงตัว",
                    "body": (
                        f"จำนวนเต็มบวกตั้งแต่ {m('1')} ถึง {m('300')} ที่ <b>หารด้วย 3 หรือ 5 ลงตัว แต่หารด้วย 7 ไม่ลงตัว</b> มีทั้งหมดกี่จำนวน"
                    ),
                    "short_ans": "120 จำนวน",
                    "sol_html": (
                        "ให้ A, B, C คือเซตใน 1..300 ที่หารด้วย 3, 5, 7 ลงตัว ต้องการ n(A ∪ B) − n((A ∪ B) ∩ C)<br>"
                        "• n(A ∪ B) = ⌊300/3⌋ + ⌊300/5⌋ − ⌊300/15⌋ = 100 + 60 − 20 = 140<br>"
                        "• กลุ่มที่หาร 7 ลงตัวด้วย: ⌊300/21⌋ + ⌊300/35⌋ − ⌊300/105⌋ = 14 + 8 − 2 = 20<br>"
                        "ดังนั้นจำนวนที่ต้องการ = 140 − 20 = <b>120 จำนวน</b>"
                    ),
                },
                {
                    "num": 19,
                    "tag": "แนว PAT 1 · ค่ามากสุด–น้อยสุด",
                    "body": (
                        f"ในการสำรวจนักเรียน {m('100')} คน พบว่าชอบวิชาคณิตศาสตร์ {m('74')} คน และชอบวิชาภาษาอังกฤษ {m('62')} คน "
                        f"ถ้า {m('M')} แทนจำนวนนักเรียนที่ชอบทั้งสองวิชา <b>มากที่สุด</b> ที่เป็นไปได้ และ {m('m')} แทนจำนวนนักเรียนที่ชอบทั้งสองวิชา <b>น้อยที่สุด</b> ที่เป็นไปได้ จงหาค่าของ {m('M + m')}"
                    ),
                    "short_ans": "98",
                    "sol_html": (
                        "ให้ n(U) = 100, n(A) = 74, n(B) = 62:<br>"
                        "• ค่ามากสุด M: เกิดเมื่อวงเล็กมุดเข้าวงใหญ่ทั้งหมด (B ⊂ A) ⇒ M = min(74, 62) = <b>62</b><br>"
                        "• ค่าน้อยสุด m: จาก n(A ∪ B) ≤ 100 ⇒ n(A ∩ B) ≥ 74 + 62 − 100 = <b>36</b><br>"
                        "ดังนั้น M + m = 62 + 36 = <b>98</b>"
                    ),
                },
                {
                    "num": 20,
                    "tag": "แนว PAT 1 · ประยุกต์รวมบท",
                    "body": (
                        f"กำหนด {m('A')} และ {m('B')} เป็นเซตจำกัด โดยที่ {m('n(P(A − B)) = 16')}, {m('n(P(B − A)) = 32')} และ {m('n(A ∪ B) = 14')}<br>"
                        f"จงหาค่าของ {m('n(P(A ∩ B)) + n(A) + n(B)')}"
                    ),
                    "short_ans": "51",
                    "sol_html": (
                        "<b>ขั้นที่ 1:</b> ถอดเพาเวอร์เซต: 2<sup>n(A−B)</sup> = 16 ⇒ n(A − B) = 4 และ 2<sup>n(B−A)</sup> = 32 ⇒ n(B − A) = 5<br>"
                        "<b>ขั้นที่ 2:</b> แยก 3 ส่วนใน A ∪ B ⇒ n(A ∩ B) = 14 − 4 − 5 = 5 ⇒ n(P(A ∩ B)) = 2<sup>5</sup> = 32<br>"
                        "<b>ขั้นที่ 3:</b> ได้ n(A) = 4 + 5 = 9 และ n(B) = 5 + 5 = 10 ⇒ คำตอบ = 32 + 9 + 10 = <b>51</b>"
                    ),
                },
            ],
        },
    ],
}


if __name__ == "__main__":
    verify_all_math()
    info = build_handout_pdf(SPEC, OUTPUT_PDF)
    print("BUILD COMPLETE:", info)
