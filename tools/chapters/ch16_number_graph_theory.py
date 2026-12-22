#!/usr/bin/env python3
"""
WannBreeze Math Handout บทที่ 16 : ทฤษฎีจำนวนเบื้องต้นและทฤษฎีกราฟ (Number Theory & Graph Theory)
---------------------------------------------------------------------------------------------------
- ส่วนที่ 1 : ทฤษฎีจำนวนเบื้องต้น (การหารลงตัว, ขั้นตอนวิธีแบบยุคลิด, ห.ร.ม. / ค.ร.น.,
              จำนวนเฉพาะ, จำนวนตัวประกอบ และเลขคณิตมอดูลาร์เบื้องต้น)
              (2 หน้าเนื้อหาเข้าใจง่าย + SVG ขั้นตอนยุคลิด + สูตรครบ + ตัวอย่าง + แบบฝึกหัด 10 ข้อ)
- ส่วนที่ 2 : ทฤษฎีกราฟเบื้องต้น (จุดยอด เส้นเชื่อม ดีกรี ทฤษฎีบทจับมือ กราฟออยเลอร์ และต้นไม้)
              (2 หน้าเนื้อหาเข้าใจง่าย + SVG กราฟแสดงจุดยอด-เส้นเชื่อม-ดีกรี และกราฟออยเลอร์ + แบบฝึกหัด 10 ข้อ)
- ตรวจคำตอบครบทั้ง 20 ข้อ (+ ตัวอย่างในเนื้อหา และกราฟในภาพประกอบ) ด้วย Python assert ก่อนสร้าง PDF
"""
import math
import os
import sys

sys.path.insert(0, "/Users/pongsakron/Documents/WannBreeze/tools")
from wannbreeze_handout_engine import build_handout_pdf, frac, m

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/WannBreeze_บทที่16_ทฤษฎีจำนวนและทฤษฎีกราฟ.pdf"


# ==============================================================================
# HELPER FUNCTIONS FOR BRUTE-FORCE & GRAPH VERIFICATION
# ==============================================================================
def positive_divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def is_graphical_havel_hakimi(deg_seq):
    """Verify via Havel-Hakimi algorithm that a degree sequence forms a simple graph."""
    seq = sorted(deg_seq, reverse=True)
    while seq:
        d = seq.pop(0)
        if d == 0:
            return True
        if d < 0 or d > len(seq):
            return False
        for i in range(d):
            seq[i] -= 1
            if seq[i] < 0:
                return False
        seq.sort(reverse=True)
    return True


def is_connected_simple_graphical(deg_seq):
    """A graphical sequence of n>=2 vertices can form a connected simple graph iff min>=1 and sum>=2(n-1)."""
    n = len(deg_seq)
    if n <= 1:
        return True
    return is_graphical_havel_hakimi(deg_seq) and min(deg_seq) >= 1 and sum(deg_seq) >= 2 * (n - 1)


def verify_euler_walk(edges_list, walk_vertices, closed=False):
    """Brute-force verify that walk_vertices uses every edge in edges_list exactly once."""
    expected = sorted(tuple(sorted(e)) for e in edges_list)
    used = sorted(tuple(sorted((walk_vertices[i], walk_vertices[i + 1]))) for i in range(len(walk_vertices) - 1))
    assert expected == used, f"Walk mismatch: expected {expected}, got {used}"
    if closed:
        assert walk_vertices[0] == walk_vertices[-1]
    else:
        assert walk_vertices[0] != walk_vertices[-1]


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL 20 PROBLEMS + EXAMPLES + DIAGRAMS)
# ==============================================================================
def verify_all_answers():
    # ------------------ WORKED EXAMPLES & DIAGRAM CHECKS ------------------
    # SVG Euclid: gcd(84, 30) = 6
    assert math.gcd(84, 30) == 6
    assert 84 == 30 * 2 + 24 and 30 == 24 * 1 + 6 and 24 == 6 * 4 + 0

    # Example 1: gcd(96, 36) = 12, lcm(96, 36) = 288
    assert math.gcd(96, 36) == 12
    assert math.lcm(96, 36) == 288
    assert 96 * 36 == math.gcd(96, 36) * math.lcm(96, 36)

    # Example 2: 180 = 2^2 * 3^2 * 5 => 18 positive divisors, sum = 546
    divs_180 = positive_divisors(180)
    assert len(divs_180) == 18 and sum(divs_180) == 546

    # Example 3: 2^50 mod 7 = 4
    assert pow(2, 50, 7) == 4

    # SVG Graph Basics: A-B, A-D, B-D, B-C (x2), C-E, D-E, loop(E) => 8 edges, degs = (2,4,3,3,4)
    svg_degs = {"A": 2, "B": 4, "C": 3, "D": 3, "E": 4}
    assert sum(svg_degs.values()) == 16 == 2 * 8
    assert sum(1 for d in svg_degs.values() if d % 2 == 1) == 2

    # Example 4: |E| = 14, 4 vertices deg 3, rest deg 4 => total 8 vertices
    assert 4 * 3 + 4 * 4 == 2 * 14 and 4 + 4 == 8
    assert is_connected_simple_graphical([4, 4, 4, 4, 3, 3, 3, 3])

    # SVG Euler Compare:
    # Left (bowtie): C-A-B-C-D-E-C
    bowtie_edges = [("C", "A"), ("A", "B"), ("B", "C"), ("C", "D"), ("D", "E"), ("E", "C")]
    verify_euler_walk(bowtie_edges, ["C", "A", "B", "C", "D", "E", "C"], closed=True)
    # Right (house): U-T-V-X-W-U-V
    house_edges = [("U", "T"), ("T", "V"), ("V", "X"), ("X", "W"), ("W", "U"), ("U", "V")]
    verify_euler_walk(house_edges, ["U", "T", "V", "X", "W", "U", "V"], closed=False)

    # Example 5: Tree with 10 vertices => 9 edges, sum deg = 18
    assert 10 - 1 == 9 and 2 * 9 == 18

    # ------------------ PART 1: NUMBER THEORY (10 Qs) ------------------
    # Q1: Division algorithm for a = -85 divided by b = 9 => q = -10, r = 5 => q + r = -5
    a1, b1 = -85, 9
    q1, r1 = divmod(a1, b1)
    assert (q1, r1) == (-10, 5)
    assert a1 == b1 * q1 + r1 and 0 <= r1 < b1
    assert q1 + r1 == -5

    # Q2: Euclidean algorithm for 612 and 255 => gcd = 51, lcm = 3060
    assert 612 == 255 * 2 + 102
    assert 255 == 102 * 2 + 51
    assert 102 == 51 * 2 + 0
    assert math.gcd(612, 255) == 51
    assert math.lcm(612, 255) == 3060
    assert 612 * 255 == 51 * 3060

    # Q3: gcd(a, b) = 18, lcm(a, b) = 540, a + b = 198 => {a, b} = {90, 108} => |a - b| = 18
    pairs_q3 = [
        (a, 198 - a)
        for a in range(1, 100)
        if math.gcd(a, 198 - a) == 18 and math.lcm(a, 198 - a) == 540
    ]
    assert pairs_q3 == [(90, 108)]
    assert abs(90 - 108) == 18

    # Q4: Largest positive integer d dividing 137, 192, 269 leaving remainders 5, 16, 5 => d = 44
    d_q4 = math.gcd(137 - 5, 192 - 16, 269 - 5)
    assert d_q4 == 44
    assert 137 % d_q4 == 5 and 192 % d_q4 == 16 and 269 % d_q4 == 5
    # Brute-force confirm it is indeed the largest
    all_valid_q4 = [d for d in range(1, 300) if 137 % d == 5 and 192 % d == 16 and 269 % d == 5]
    assert max(all_valid_q4) == 44

    # Q5: Positive divisors of 720 => total = 30, divisible by 6 => 16
    divs_720 = positive_divisors(720)
    assert len(divs_720) == 30
    assert len([d for d in divs_720 if d % 6 == 0]) == 16

    # Q6: Smallest positive integer n with exactly 12 positive divisors => n = 60, sum of divisors = 168
    smallest_12 = next(n for n in range(1, 500) if len(positive_divisors(n)) == 12)
    assert smallest_12 == 60
    assert sum(positive_divisors(60)) == 168

    # Q7: Count all integers n (positive, zero, negative) such that (n + 2) | (3n + 18) => 12 integers
    valid_n_q7 = [n for n in range(-100, 101) if n != -2 and (3 * n + 18) % (n + 2) == 0]
    assert len(valid_n_q7) == 12
    assert sorted(valid_n_q7) == [-14, -8, -6, -5, -4, -3, -1, 0, 1, 2, 4, 10]

    # Q8: Remainder of 3^2026 + 5^2026 when divided by 7 => 6
    rem_q8 = (pow(3, 2026, 7) + pow(5, 2026, 7)) % 7
    assert pow(3, 2026, 7) == 4 and pow(5, 2026, 7) == 2
    assert rem_q8 == 6

    # Q9: Today is Wednesday (day 3); 2^100 days later => day (3 + 2^100) % 7 = 5 (Friday / วันศุกร์)
    days_th = ["อาทิตย์", "จันทร์", "อังคาร", "พุธ", "พฤหัสบดี", "ศุกร์", "เสาร์"]
    shift_q9 = pow(2, 100, 7)
    assert shift_q9 == 2
    assert days_th[(3 + shift_q9) % 7] == "ศุกร์"

    # Q10: Smallest integer x > 100 with x ≡ 3 (mod 5) and x ≡ 4 (mod 7) => x = 123
    ans_q10 = next(x for x in range(101, 500) if x % 5 == 3 and x % 7 == 4)
    assert ans_q10 == 123

    # ------------------ PART 2: GRAPH THEORY (10 Qs) ------------------
    # Q1: Degrees 2, 3, 3, 4, 5, 5 => |E| = 11
    degs_p2_1 = [5, 5, 4, 3, 3, 2]
    assert sum(degs_p2_1) == 22 and sum(degs_p2_1) // 2 == 11
    assert is_connected_simple_graphical(degs_p2_1)

    # Q2: 5 vertices A,B,C,D,E; edges AB, AB, BC, CD, DE, EA, BD + loop(C) + loop(E)
    edges_p2_2 = [("A", "B"), ("A", "B"), ("B", "C"), ("C", "D"), ("D", "E"), ("E", "A"), ("B", "D")]
    loops_p2_2 = ["C", "E"]
    deg_p2_2 = {v: 0 for v in "ABCDE"}
    for u, v in edges_p2_2:
        deg_p2_2[u] += 1
        deg_p2_2[v] += 1
    for v in loops_p2_2:
        deg_p2_2[v] += 2
    assert deg_p2_2 == {"A": 3, "B": 4, "C": 4, "D": 3, "E": 4}
    assert deg_p2_2["C"] + deg_p2_2["E"] == 8
    assert sum(deg_p2_2.values()) == 18 == 2 * (len(edges_p2_2) + len(loops_p2_2))

    # Q3: Simple graph with 7 vertices, 13 edges; first 6 degrees = 5, 4, 4, 4, 3, 2 => 7th degree = 4
    deg7_q3 = 2 * 13 - sum([5, 4, 4, 4, 3, 2])
    assert deg7_q3 == 4
    assert is_connected_simple_graphical([5, 4, 4, 4, 4, 3, 2])

    # Q4: Graph has 22 edges; 3 vertices deg 4, 4 vertices deg 3, rest deg 5 => 4 remaining => total 11 vertices
    rem_deg_q4 = 2 * 22 - (3 * 4 + 4 * 3)
    assert rem_deg_q4 == 20 and rem_deg_q4 % 5 == 0
    k_deg5 = rem_deg_q4 // 5
    assert k_deg5 == 4 and 3 + 4 + k_deg5 == 11
    assert is_connected_simple_graphical([5] * 4 + [4] * 3 + [3] * 4)

    # Q5: Complete graph K_n has 66 edges => n = 12; after 3 leave, K_9 has 36 edges
    n_q5 = next(n for n in range(1, 50) if n * (n - 1) // 2 == 66)
    assert n_q5 == 12
    assert (n_q5 - 3) * (n_q5 - 4) // 2 == 36

    # Q6: Simple graph G on 9 vertices has 15 edges => complement G' has 21 edges, sum of deg in G' = 42
    k9_edges = 9 * 8 // 2
    assert k9_edges == 36
    comp_edges = k9_edges - 15
    assert comp_edges == 21 and 2 * comp_edges == 42

    # Q7: Connected graphs G1=[4,4,4,2,2], G2=[4,4,3,3,2], G3=[3,3,3,3], G4=[2,2,2,2,2,2]
    seqs_q7 = {
        "G1": [4, 4, 2, 2, 2],
        "G2": [4, 4, 3, 3, 2],
        "G3": [3, 3, 3, 3],
        "G4": [2, 2, 2, 2, 2, 2],
    }
    for name, seq in seqs_q7.items():
        assert is_connected_simple_graphical(seq), f"{name} not connected graphical!"
    euler_circuits = [k for k, s in seqs_q7.items() if all(d % 2 == 0 for d in s)]
    euler_trails_only = [k for k, s in seqs_q7.items() if sum(d % 2 for d in s) == 2]
    assert euler_circuits == ["G1", "G4"]
    assert euler_trails_only == ["G2"]

    # Q8: Connected graph with degrees 5, 4, 3, 3, 3, 2, 2, 2 => 4 odd vertices => min 2 edges to add
    seq_q8 = [5, 4, 3, 3, 3, 2, 2, 2]
    assert is_connected_simple_graphical(seq_q8)
    odd_cnt_q8 = sum(1 for d in seq_q8 if d % 2 == 1)
    assert odd_cnt_q8 == 4 and odd_cnt_q8 // 2 == 2

    # Q9: Tree with 1 deg-4, 2 deg-3, 3 deg-2, L leaves (deg-1) => L = 6, total vertices = 12
    L_q9 = next(L for L in range(1, 50) if 1 * 4 + 2 * 3 + 3 * 2 + L * 1 == 2 * ((1 + 2 + 3 + L) - 1))
    assert L_q9 == 6
    total_v_q9 = 1 + 2 + 3 + L_q9
    assert total_v_q9 == 12
    assert sum([4, 3, 3, 2, 2, 2] + [1] * 6) == 2 * (total_v_q9 - 1)

    # Q10: Forest with 25 vertices and 21 edges => k = 25 - 21 = 4 trees; add k - 1 = 3 edges to connect into 1 tree
    k_trees = 25 - 21
    add_edges = k_trees - 1
    assert k_trees == 4 and add_edges == 3
    assert 21 + add_edges == 25 - 1

    print("MATH CHECK PASSED: All 20 problems + 5 worked examples + 3 diagram graphs verified!")


# ==============================================================================
# 2. CRISP INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE, ZERO OVERLAP)
# ==============================================================================
SVG_EUCLID_STEPS = """
<svg viewBox="0 0 620 116" width="100%" height="112" xmlns="http://www.w3.org/2000/svg"
     style="display:block; margin: 2px auto 7px auto;">
  <defs>
    <marker id="arrE1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#EC74A8"/>
    </marker>
    <marker id="arrE2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#3B9EE3"/>
    </marker>
  </defs>

  <rect x="2" y="2" width="616" height="112" rx="11" fill="#FAFBFD" stroke="#D9E8F7" stroke-width="1.3"/>
  <text x="310" y="20" text-anchor="middle" font-size="11.2" font-weight="700" fill="#254B73">
    ภาพจำขั้นตอนวิธีแบบยุคลิด : หา ห.ร.ม. ของ 84 และ 30 (ยก "ตัวหาร" กับ "เศษ" มาตั้งหารต่อเรื่อยๆ)
  </text>

  <!-- Step 1 -->
  <rect x="16" y="30" width="166" height="54" rx="9" fill="#FFF0F6" stroke="#F7C2DA" stroke-width="1.5"/>
  <text x="99" y="47" text-anchor="middle" font-size="10.2" font-weight="700" fill="#BE3B78">ขั้นที่ 1 : เอา 30 ไปหาร 84</text>
  <text x="99" y="69" text-anchor="middle" font-size="13.2" font-weight="800" fill="#1E293B">
    84 = <tspan fill="#256BA8">30</tspan> × 2 + <tspan fill="#BE3B78">24</tspan>
  </text>

  <!-- Arrow 1->2 -->
  <line x1="184" y1="57" x2="220" y2="57" stroke="#EC74A8" stroke-width="2" marker-end="url(#arrE1)"/>
  <text x="202" y="49" text-anchor="middle" font-size="9.5" font-weight="700" fill="#BE3B78">ยกต่อ</text>

  <!-- Step 2 -->
  <rect x="226" y="30" width="166" height="54" rx="9" fill="#EEF8FF" stroke="#BAE0FA" stroke-width="1.5"/>
  <text x="309" y="47" text-anchor="middle" font-size="10.2" font-weight="700" fill="#256BA8">ขั้นที่ 2 : เอา 24 ไปหาร 30</text>
  <text x="309" y="69" text-anchor="middle" font-size="13.2" font-weight="800" fill="#1E293B">
    30 = <tspan fill="#256BA8">24</tspan> × 1 + <tspan fill="#BE3B78">6</tspan>
  </text>

  <!-- Arrow 2->3 -->
  <line x1="394" y1="57" x2="430" y2="57" stroke="#3B9EE3" stroke-width="2" marker-end="url(#arrE2)"/>
  <text x="412" y="49" text-anchor="middle" font-size="9.5" font-weight="700" fill="#256BA8">ยกต่อ</text>

  <!-- Step 3 -->
  <rect x="436" y="30" width="168" height="54" rx="9" fill="#FFF0F6" stroke="#EC74A8" stroke-width="1.8"/>
  <text x="520" y="47" text-anchor="middle" font-size="10.2" font-weight="700" fill="#BE3B78">ขั้นที่ 3 : หารลงตัว (เศษ 0!)</text>
  <text x="520" y="69" text-anchor="middle" font-size="13.2" font-weight="800" fill="#1E293B">
    24 = <tspan fill="#BE3B78">6</tspan> × 4 + 0
  </text>

  <!-- Bottom Result Strip -->
  <rect x="135" y="90" width="350" height="20" rx="10" fill="#EEF8FF" stroke="#BAE0FA" stroke-width="1.2"/>
  <text x="310" y="104" text-anchor="middle" font-size="10.6" font-weight="700" fill="#254B73">
    เศษตัวสุดท้ายที่ไม่ใช่ 0 คือ <tspan fill="#BE3B78">6</tspan>  ⇒  ดังนั้น ห.ร.ม.(84, 30) = <tspan fill="#BE3B78">6</tspan>
  </text>
</svg>
"""


SVG_GRAPH_BASICS = """
<svg viewBox="0 0 640 206" width="100%" height="196" xmlns="http://www.w3.org/2000/svg"
     style="display:block; margin: 2px auto 7px auto;">
  <!-- ============ LEFT PANEL: LABELED GRAPH ============ -->
  <rect x="4" y="4" width="388" height="198" rx="11" fill="#FAFBFD" stroke="#D9E8F7" stroke-width="1.3"/>
  <rect x="48" y="11" width="300" height="21" rx="10" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="198" y="25" text-anchor="middle" font-size="11" font-weight="700" fill="#256BA8">
    องค์ประกอบของกราฟ : จุดยอด (V), เส้นเชื่อม (E) และดีกรี
  </text>

  <!-- Normal Edges (Pastel Sky-Blue) -->
  <line x1="76" y1="84" x2="178" y2="62" stroke="#3B9EE3" stroke-width="2.4"/>
  <line x1="76" y1="84" x2="106" y2="162" stroke="#3B9EE3" stroke-width="2.4"/>
  <line x1="178" y1="62" x2="106" y2="162" stroke="#3B9EE3" stroke-width="2.4"/>
  <line x1="286" y1="84" x2="246" y2="160" stroke="#3B9EE3" stroke-width="2.4"/>
  <line x1="106" y1="162" x2="246" y2="160" stroke="#3B9EE3" stroke-width="2.4"/>

  <!-- Parallel Edges between B(178,62) and C(286,84) (Pastel Pink) -->
  <path d="M 178 62 Q 238 40 286 84" fill="none" stroke="#E05A9A" stroke-width="2.4"/>
  <path d="M 178 62 Q 226 98 286 84" fill="none" stroke="#E05A9A" stroke-width="2.4"/>
  <rect x="206" y="38" width="112" height="17" rx="8" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="262" y="50" text-anchor="middle" font-size="9.5" font-weight="700" fill="#BE3B78">เส้นขนาน (2 เส้น)</text>

  <!-- Self Loop at E(246,160) (Pastel Pink) -->
  <path d="M 258 152 C 306 124, 314 196, 258 168" fill="none" stroke="#E05A9A" stroke-width="2.4"/>
  <rect x="297" y="148" width="84" height="29" rx="8" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="339" y="160" text-anchor="middle" font-size="9.5" font-weight="700" fill="#BE3B78">วงวน (Loop)</text>
  <text x="339" y="172" text-anchor="middle" font-size="9.2" font-weight="600" fill="#BE3B78">นับดีกรี +2!</text>

  <!-- Vertices (Even=Blue, Odd=Pink) -->
  <!-- A (deg 2, even) -->
  <circle cx="76" cy="84" r="15" fill="#EEF8FF" stroke="#3B9EE3" stroke-width="2.4"/>
  <text x="76" y="88" text-anchor="middle" font-size="12.5" font-weight="800" fill="#254B73">A</text>
  <text x="41" y="88" text-anchor="middle" font-size="10" font-weight="700" fill="#256BA8">deg 2</text>

  <!-- B (deg 4, even) -->
  <circle cx="178" cy="62" r="15" fill="#EEF8FF" stroke="#3B9EE3" stroke-width="2.4"/>
  <text x="178" y="66" text-anchor="middle" font-size="12.5" font-weight="800" fill="#254B73">B</text>
  <text x="150" y="52" text-anchor="middle" font-size="10" font-weight="700" fill="#256BA8">deg 4</text>

  <!-- C (deg 3, odd) -->
  <circle cx="286" cy="84" r="15" fill="#FFF0F6" stroke="#E05A9A" stroke-width="2.4"/>
  <text x="286" y="88" text-anchor="middle" font-size="12.5" font-weight="800" fill="#BE3B78">C</text>
  <text x="328" y="88" text-anchor="middle" font-size="10" font-weight="700" fill="#BE3B78">deg 3 (คี่)</text>

  <!-- D (deg 3, odd) -->
  <circle cx="106" cy="162" r="15" fill="#FFF0F6" stroke="#E05A9A" stroke-width="2.4"/>
  <text x="106" y="166" text-anchor="middle" font-size="12.5" font-weight="800" fill="#BE3B78">D</text>
  <text x="64" y="166" text-anchor="middle" font-size="10" font-weight="700" fill="#BE3B78">deg 3 (คี่)</text>

  <!-- E (deg 4, even) -->
  <circle cx="246" cy="160" r="15" fill="#EEF8FF" stroke="#3B9EE3" stroke-width="2.4"/>
  <text x="246" y="164" text-anchor="middle" font-size="12.5" font-weight="800" fill="#254B73">E</text>
  <text x="246" y="191" text-anchor="middle" font-size="10" font-weight="700" fill="#256BA8">deg 4 (2 เส้น + วงวน)</text>

  <!-- ============ RIGHT PANEL: HANDSHAKING SUMMARY ============ -->
  <rect x="402" y="4" width="234" height="198" rx="11" fill="#FFF9FC" stroke="#F6D2E4" stroke-width="1.3"/>
  <rect x="424" y="11" width="190" height="21" rx="10" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="519" y="25" text-anchor="middle" font-size="11" font-weight="700" fill="#BE3B78">เช็กทฤษฎีบทจับมือจากรูปนี้</text>

  <!-- Stats -->
  <text x="418" y="54" font-size="11" font-weight="700" fill="#254B73">• จำนวนจุดยอด |V| = 5 จุด</text>
  <text x="418" y="72" font-size="11" font-weight="700" fill="#254B73">• จำนวนเส้นเชื่อม |E| = 8 เส้น</text>
  <text x="427" y="87" font-size="9.6" fill="#64748B">(เส้นปกติ 5 + เส้นขนาน 2 + วงวน 1)</text>

  <rect x="415" y="96" width="208" height="46" rx="8" fill="#FFFFFF" stroke="#DCE7F5" stroke-width="1.2"/>
  <text x="519" y="113" text-anchor="middle" font-size="10.8" font-weight="700" fill="#256BA8">
    ∑ deg(v) = 2 + 4 + 3 + 3 + 4 = 16
  </text>
  <text x="519" y="132" text-anchor="middle" font-size="11.2" font-weight="800" fill="#BE3B78">
    ตรงกับ 2|E| = 2(8) = 16 !
  </text>

  <rect x="415" y="150" width="208" height="42" rx="8" fill="#EEF8FF" stroke="#BAE0FA" stroke-width="1.2"/>
  <text x="519" y="167" text-anchor="middle" font-size="10.3" font-weight="700" fill="#254B73">
    สังเกตจุดดีกรีคี่ : มี 2 จุด (C กับ D)
  </text>
  <text x="519" y="183" text-anchor="middle" font-size="9.8" font-weight="600" fill="#256BA8">
    จำนวนจุดยอดดีกรีคี่ต้องเป็นเลขคู่เสมอ
  </text>
</svg>
"""


SVG_EULER_COMPARE = """
<svg viewBox="0 0 640 202" width="100%" height="192" xmlns="http://www.w3.org/2000/svg"
     style="display:block; margin: 2px auto 7px auto;">
  <!-- ============ LEFT PANEL: EULERIAN CIRCUIT ============ -->
  <rect x="4" y="4" width="310" height="194" rx="11" fill="#FAFBFD" stroke="#BAE0FA" stroke-width="1.4"/>
  <rect x="28" y="11" width="262" height="21" rx="10" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="159" y="25" text-anchor="middle" font-size="11" font-weight="700" fill="#256BA8">
    1) วงจรออยเลอร์ (Eulerian Circuit)
  </text>

  <!-- Bowtie Edges: C(159,108) to A(64,68), B(64,148), D(254,68), E(254,148) -->
  <line x1="159" y1="108" x2="64" y2="68" stroke="#3B9EE3" stroke-width="2.4"/>
  <line x1="64" y1="68" x2="64" y2="148" stroke="#3B9EE3" stroke-width="2.4"/>
  <line x1="64" y1="148" x2="159" y2="108" stroke="#3B9EE3" stroke-width="2.4"/>
  <line x1="159" y1="108" x2="254" y2="68" stroke="#E05A9A" stroke-width="2.4"/>
  <line x1="254" y1="68" x2="254" y2="148" stroke="#E05A9A" stroke-width="2.4"/>
  <line x1="254" y1="148" x2="159" y2="108" stroke="#E05A9A" stroke-width="2.4"/>

  <!-- Step Number Badges on Edges -->
  <circle cx="111" cy="88" r="8.5" fill="#FFFFFF" stroke="#3B9EE3" stroke-width="1.3"/>
  <text x="111" y="91.5" text-anchor="middle" font-size="9.5" font-weight="800" fill="#256BA8">1</text>

  <circle cx="64" cy="108" r="8.5" fill="#FFFFFF" stroke="#3B9EE3" stroke-width="1.3"/>
  <text x="64" y="111.5" text-anchor="middle" font-size="9.5" font-weight="800" fill="#256BA8">2</text>

  <circle cx="111" cy="128" r="8.5" fill="#FFFFFF" stroke="#3B9EE3" stroke-width="1.3"/>
  <text x="111" y="131.5" text-anchor="middle" font-size="9.5" font-weight="800" fill="#256BA8">3</text>

  <circle cx="207" cy="88" r="8.5" fill="#FFFFFF" stroke="#E05A9A" stroke-width="1.3"/>
  <text x="207" y="91.5" text-anchor="middle" font-size="9.5" font-weight="800" fill="#BE3B78">4</text>

  <circle cx="254" cy="108" r="8.5" fill="#FFFFFF" stroke="#E05A9A" stroke-width="1.3"/>
  <text x="254" y="111.5" text-anchor="middle" font-size="9.5" font-weight="800" fill="#BE3B78">5</text>

  <circle cx="207" cy="128" r="8.5" fill="#FFFFFF" stroke="#E05A9A" stroke-width="1.3"/>
  <text x="207" y="131.5" text-anchor="middle" font-size="9.5" font-weight="800" fill="#BE3B78">6</text>

  <!-- Bowtie Vertices (all even -> Blue) -->
  <circle cx="64" cy="68" r="13.5" fill="#EEF8FF" stroke="#3B9EE3" stroke-width="2.2"/>
  <text x="64" y="72" text-anchor="middle" font-size="11.5" font-weight="800" fill="#254B73">A</text>
  <text x="37" y="71" text-anchor="middle" font-size="9.2" font-weight="700" fill="#256BA8">deg 2</text>

  <circle cx="64" cy="148" r="13.5" fill="#EEF8FF" stroke="#3B9EE3" stroke-width="2.2"/>
  <text x="64" y="152" text-anchor="middle" font-size="11.5" font-weight="800" fill="#254B73">B</text>
  <text x="37" y="151" text-anchor="middle" font-size="9.2" font-weight="700" fill="#256BA8">deg 2</text>

  <circle cx="159" cy="108" r="15" fill="#EEF8FF" stroke="#256BA8" stroke-width="2.4"/>
  <text x="159" y="112" text-anchor="middle" font-size="12" font-weight="800" fill="#254B73">C</text>
  <text x="159" y="86" text-anchor="middle" font-size="9.4" font-weight="700" fill="#256BA8">เริ่ม/จบ (deg 4)</text>

  <circle cx="254" cy="68" r="13.5" fill="#EEF8FF" stroke="#3B9EE3" stroke-width="2.2"/>
  <text x="254" y="72" text-anchor="middle" font-size="11.5" font-weight="800" fill="#254B73">D</text>
  <text x="283" y="71" text-anchor="middle" font-size="9.2" font-weight="700" fill="#256BA8">deg 2</text>

  <circle cx="254" cy="148" r="13.5" fill="#EEF8FF" stroke="#3B9EE3" stroke-width="2.2"/>
  <text x="254" y="152" text-anchor="middle" font-size="11.5" font-weight="800" fill="#254B73">E</text>
  <text x="283" y="151" text-anchor="middle" font-size="9.2" font-weight="700" fill="#256BA8">deg 2</text>

  <rect x="14" y="168" width="290" height="22" rx="10" fill="#EEF8FF" stroke="#BAE0FA"/>
  <text x="159" y="182.5" text-anchor="middle" font-size="9.3" font-weight="700" fill="#254B73">
    ดีกรีคู่ทุกจุด → วนครบทุกเส้นกลับจุดเดิม (C→A→B→C→D→E→C)
  </text>

  <!-- ============ RIGHT PANEL: EULERIAN TRAIL ============ -->
  <rect x="326" y="4" width="310" height="194" rx="11" fill="#FFF9FC" stroke="#F7C2DA" stroke-width="1.4"/>
  <rect x="348" y="11" width="266" height="21" rx="10" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="481" y="25" text-anchor="middle" font-size="11" font-weight="700" fill="#BE3B78">
    2) แนวเดินออยเลอร์ (Eulerian Trail)
  </text>

  <!-- House Edges: T(481,54), U(412,98), V(550,98), W(412,150), X(550,150) -->
  <line x1="412" y1="98" x2="481" y2="54" stroke="#E05A9A" stroke-width="2.4"/>
  <line x1="481" y1="54" x2="550" y2="98" stroke="#E05A9A" stroke-width="2.4"/>
  <line x1="550" y1="98" x2="550" y2="150" stroke="#3B9EE3" stroke-width="2.4"/>
  <line x1="550" y1="150" x2="412" y2="150" stroke="#3B9EE3" stroke-width="2.4"/>
  <line x1="412" y1="150" x2="412" y2="98" stroke="#3B9EE3" stroke-width="2.4"/>
  <line x1="412" y1="98" x2="550" y2="98" stroke="#E05A9A" stroke-width="2.4"/>

  <!-- Step Badges -->
  <circle cx="446" cy="76" r="8.5" fill="#FFFFFF" stroke="#E05A9A" stroke-width="1.3"/>
  <text x="446" y="79.5" text-anchor="middle" font-size="9.5" font-weight="800" fill="#BE3B78">1</text>

  <circle cx="516" cy="76" r="8.5" fill="#FFFFFF" stroke="#E05A9A" stroke-width="1.3"/>
  <text x="516" y="79.5" text-anchor="middle" font-size="9.5" font-weight="800" fill="#BE3B78">2</text>

  <circle cx="550" cy="124" r="8.5" fill="#FFFFFF" stroke="#3B9EE3" stroke-width="1.3"/>
  <text x="550" y="127.5" text-anchor="middle" font-size="9.5" font-weight="800" fill="#256BA8">3</text>

  <circle cx="481" cy="150" r="8.5" fill="#FFFFFF" stroke="#3B9EE3" stroke-width="1.3"/>
  <text x="481" y="153.5" text-anchor="middle" font-size="9.5" font-weight="800" fill="#256BA8">4</text>

  <circle cx="412" cy="124" r="8.5" fill="#FFFFFF" stroke="#3B9EE3" stroke-width="1.3"/>
  <text x="412" y="127.5" text-anchor="middle" font-size="9.5" font-weight="800" fill="#256BA8">5</text>

  <circle cx="481" cy="98" r="8.5" fill="#FFFFFF" stroke="#E05A9A" stroke-width="1.3"/>
  <text x="481" y="101.5" text-anchor="middle" font-size="9.5" font-weight="800" fill="#BE3B78">6</text>

  <!-- House Vertices -->
  <circle cx="481" cy="54" r="13.5" fill="#EEF8FF" stroke="#3B9EE3" stroke-width="2.2"/>
  <text x="481" y="58" text-anchor="middle" font-size="11.5" font-weight="800" fill="#254B73">T</text>
  <text x="515" y="52" text-anchor="middle" font-size="9.2" font-weight="700" fill="#256BA8">deg 2</text>

  <!-- U (Odd - Start) -->
  <circle cx="412" cy="98" r="14.5" fill="#FFF0F6" stroke="#E05A9A" stroke-width="2.5"/>
  <text x="412" y="102" text-anchor="middle" font-size="11.8" font-weight="800" fill="#BE3B78">U</text>
  <text x="366" y="95" text-anchor="middle" font-size="9.4" font-weight="800" fill="#BE3B78">เริ่ม (คี่)</text>
  <text x="366" y="107" text-anchor="middle" font-size="9.1" font-weight="600" fill="#BE3B78">deg 3</text>

  <!-- V (Odd - End) -->
  <circle cx="550" cy="98" r="14.5" fill="#FFF0F6" stroke="#E05A9A" stroke-width="2.5"/>
  <text x="550" y="102" text-anchor="middle" font-size="11.8" font-weight="800" fill="#BE3B78">V</text>
  <text x="595" y="95" text-anchor="middle" font-size="9.4" font-weight="800" fill="#BE3B78">จบ (คี่)</text>
  <text x="595" y="107" text-anchor="middle" font-size="9.1" font-weight="600" fill="#BE3B78">deg 3</text>

  <circle cx="412" cy="150" r="13" fill="#EEF8FF" stroke="#3B9EE3" stroke-width="2.2"/>
  <text x="412" y="154" text-anchor="middle" font-size="11.2" font-weight="800" fill="#254B73">W</text>
  <text x="380" y="154" text-anchor="middle" font-size="9.2" font-weight="700" fill="#256BA8">deg 2</text>

  <circle cx="550" cy="150" r="13" fill="#EEF8FF" stroke="#3B9EE3" stroke-width="2.2"/>
  <text x="550" y="154" text-anchor="middle" font-size="11.2" font-weight="800" fill="#254B73">X</text>
  <text x="582" y="154" text-anchor="middle" font-size="9.2" font-weight="700" fill="#256BA8">deg 2</text>

  <rect x="340" y="168" width="282" height="22" rx="10" fill="#FFF0F6" stroke="#F7C2DA"/>
  <text x="481" y="182.5" text-anchor="middle" font-size="10.1" font-weight="700" fill="#BE3B78">
    มีจุดดีกรีคี่ 2 จุด (U, V) → ต้องเริ่มจุดคี่ แล้วจบที่อีกจุดคี่
  </text>
</svg>
"""


# ==============================================================================
# 3. THEORY PAGES (CLEAR TUTOR STYLE, COMFORTABLY SIZED PER A4 PAGE)
# ==============================================================================
P1_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
  <h2 class="ch-title">การหารลงตัว, ขั้นตอนวิธีแบบยุคลิด และ ห.ร.ม. – ค.ร.น.</h2>
  <p class="ch-lead">ทฤษฎีจำนวนคือศิลปะของการเล่นกับ "จำนวนเต็ม" ตั้งแต่การหารเหลือเศษไปจนถึงการหาตัวหารร่วมมากแบบไวมาก โดยไม่ต้องมานั่งสุ่มแยกตัวประกอบทีละตัว</p>
</div>

<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">1. การหารลงตัว (Divisibility)</span>
    <div class="mr-title">{m('a | b')} อ่านว่า "{m('a')} หาร {m('b')} ลงตัว"</div>
    <p>แปลว่ามีจำนวนเต็ม {m('k')} ที่ทำให้ <b>{m('b = a · k')}</b> (โดย {m('a ≠ 0')})<br>
    • เช่น {m('4 | 20')} เพราะ {m('20 = 4(5)')}<br>
    • สมบัติฮิต: ถ้า {m('a | b')} และ {m('a | c')} แล้ว {m('a | (bx + cy)')} ทุกจำนวนเต็ม {m('x, y')}</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">2. ขั้นตอนวิธีการหาร (Division Algorithm)</span>
    <div class="mr-title">{m('a = bq + r')} โดย {m('0 ≤ r < |b|')}</div>
    <p>จับ {m('a')} ตั้งแล้วหารด้วย {m('b')} ได้ผลหาร {m('q')} และเศษ {m('r')}<br>
    • <b>กติกาเหล็ก:</b> เศษ {m('r')} <b>ห้ามติดลบ</b> และต้องน้อยกว่า {m('|b|')} เสมอ<br>
    • เช่น {m('−17')} หารด้วย {m('5')}: เขียน {m('−17 = 5(−4) + 3')} (ไม่ใช่เศษ {m('−2')}!)</p>
  </div>
</div>

<div class="warn-strip">
  <b>ระวังโดนหลอก</b> เครื่องหมายขีดตั้ง <b>{m('a | b')}</b> แปลว่า "{m('a')} เป็นตัวหารของ {m('b')}" (ตัวหน้าไปหารตัวหลัง) <b>อย่าสับสนกับเศษส่วน {m('a / b')}</b> และจำไว้ว่าทุกจำนวนที่ไม่ใช่ศูนย์หาร {m('0')} ลงตัว ({m('a | 0')} เสมอ เพราะ {m('0 = a · 0')}) แต่ {m('0')} ห้ามไปหารใครเด็ดขาด
</div>

<h3 class="sub-h3">ขั้นตอนวิธีแบบยุคลิด (Euclidean Algorithm) หา ห.ร.ม. เลขใหญ่ใน 3 บรรทัด</h3>
<p class="prose">ไอเดียลัดของยุคลิดคือ <b>{m('ห.ร.ม.(a, b) = ห.ร.ม.(b, r)')}</b> แปลว่าเราจับตัวมากตั้ง หารด้วยตัวน้อย ดูเศษเหลือ แล้วยก "ตัวหาร" กับ "เศษ" มาหารต่อเป็นทอดๆ จนกว่าเศษจะเป็น {m('0')} — <b>เศษตัวสุดท้ายก่อนจะเป็นศูนย์คือ ห.ร.ม. ทันที</b></p>

{SVG_EUCLID_STEPS}

<div class="formula-hero">
  <div class="fh-eq">{m('a · b = ห.ร.ม.(a, b) × ค.ร.น.(a, b)')}</div>
  <div class="fh-meta">
    <b>สูตรทองคำเชื่อม ห.ร.ม. กับ ค.ร.น.</b> (ใช้ได้กับจำนวนเต็มบวก <b>2 จำนวน</b> เท่านั้น)<br>
    • ถ้าให้ {m('d = ห.ร.ม.(a, b)')} เราจะเขียนได้เสมอว่า {m('a = dx')} และ {m('b = dy')} โดย <b>{m('ห.ร.ม.(x, y) = 1')}</b><br>
    <div class="fh-note">และจะได้ทันทีว่า ค.ร.น.(a, b) = dxy เทคนิคนี้ใช้แก้โจทย์ข้อสอบ A-Level ได้แทบทุกข้อ</div>
  </div>
</div>

<div class="example-box">
  <span class="ex-label">ตัวอย่างที่ 1 · ใช้ขั้นตอนยุคลิด + สูตรทองคำ</span>
  <p class="ex-q">จงหา ห.ร.ม. และ ค.ร.น. ของ {m('96')} และ {m('36')}</p>
  <div class="ex-sol">
    <b>ขั้นที่ 1 (หา ห.ร.ม. แบบยุคลิด):</b> {m('96 = 36(2) + 24')} → {m('36 = 24(1) + 12')} → {m('24 = 12(2) + 0')} ได้ <b>ห.ร.ม. {m('= 12')}</b><br>
    <b>ขั้นที่ 2 (หา ค.ร.น. จากสูตร):</b> {m('ค.ร.น.(96, 36) = ' + frac('96 × 36', '12') + ' = 96 × 3 = 288')}
    <div><span class="ans-highlight">คำตอบ: ห.ร.ม. = 12 และ ค.ร.น. = 288</span></div>
  </div>
</div>
"""


P1_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 1 · หน้า 2/2</div>
  <h2 class="ch-title">จำนวนเฉพาะ, สูตรนับตัวประกอบ และเลขคณิตมอดูลาร์ (Mod)</h2>
  <p class="ch-lead">จำนวนเฉพาะเปรียบเหมือน "เลโก้ชิ้นพื้นฐาน" ที่ประกอบขึ้นมาเป็นจำนวนเต็มบวกทุกตัว พอแยกชิ้นส่วนได้ เราก็นับตัวประกอบได้ทุกแบบ แถมยังมีเครื่องมือ "นาฬิกาวนรอบ (Mod)" ไว้หาเศษเลขยกกำลังหลักพันได้สบาย</p>
</div>

<h3 class="sub-h3">1. จำนวนเฉพาะ & สูตรนับจำนวนตัวประกอบบวก</h3>
<p class="prose"><b>จำนวนเฉพาะ (Prime Number)</b> คือจำนวนเต็มบวกที่มากกว่า {m('1')} ที่มีตัวประกอบบวกเพียง {m('2')} ตัวคือ {m('1')} กับตัวมันเอง (เช่น {m('2, 3, 5, 7, 11, 13, ...')} — จำไว้ว่า <b>{m('1')} ไม่ใช่จำนวนเฉพาะ</b> และ <b>{m('2')} เป็นจำนวนเฉพาะคู่เพียงตัวเดียว</b>)</p>

<div class="formula-box">
  <div class="fb-row"><b>เมื่อแยกตัวประกอบของจำนวนเต็มบวก {m('n > 1')} เป็นรูปมาตรฐาน:</b> &nbsp; {m('n = p₁<sup>e₁</sup> · p₂<sup>e₂</sup> · … · p<sub>k</sub><sup>e<sub>k</sub></sup>')}</div>
  <div class="fb-row">• <b>จำนวนตัวประกอบบวกทั้งหมด</b> {m('= (e₁ + 1)(e₂ + 1) … (e<sub>k</sub> + 1)')} &nbsp; <span style="color:#C94584; font-weight:600;">(เอาเลขชี้กำลังบวก 1 แล้วจับคูณกัน)</span></div>
  <div class="fb-row">• <b>จำนวนตัวประกอบทั้งหมด (รวมลบ)</b> {m('= 2 ×')} จำนวนตัวประกอบบวก</div>
  <div class="fb-row">• <b>ผลรวมตัวประกอบบวกทั้งหมด</b> {m('= (1 + p₁ + … + p₁<sup>e₁</sup>)(1 + p₂ + … + p₂<sup>e₂</sup>) … (1 + p<sub>k</sub> + … + p<sub>k</sub><sup>e<sub>k</sub></sup>)')}</div>
</div>

<div class="example-box">
  <span class="ex-label">ตัวอย่างที่ 2 · นับและรวมตัวประกอบบวกของ 180</span>
  <p class="ex-q">จงหาจำนวนตัวประกอบบวกทั้งหมด และผลรวมของตัวประกอบบวกทั้งหมดของ {m('180')}</p>
  <div class="ex-sol">
    แยกตัวประกอบได้ {m('180 = 2² × 3² × 5¹')} (เลขชี้กำลังคือ {m('2, 2, 1')})<br>
    • <b>จำนวนตัวประกอบบวก</b> {m('= (2 + 1)(2 + 1)(1 + 1) = 3 × 3 × 2 = 18')} ตัว<br>
    • <b>ผลรวมตัวประกอบบวก</b> {m('= (1 + 2 + 4)(1 + 3 + 9)(1 + 5) = 7 × 13 × 6 = 546')}
    <div><span class="ans-highlight">คำตอบ: มี 18 ตัว และผลรวมเท่ากับ 546</span></div>
  </div>
</div>

<h3 class="sub-h3">2. เลขคณิตมอดูลาร์เบื้องต้น (Modular Arithmetic) คณิตศาสตร์แบบหน้าปัดนาฬิกา</h3>
<p class="prose">เขียนว่า <b>{m('a ≡ b (mod n)')}</b> (อ่านว่า {m('a')} คอนกรูเอนต์กับ {m('b')} มอดูโล {m('n')}) แปลสั้นๆ ว่า <b>"{m('a')} กับ {m('b')} หารด้วย {m('n')} แล้วเหลือเศษเท่ากัน"</b> หรือเขียนเป็นสมการได้คือ <b>{m('n | (a − b)')}</b> (เหมือนเวลา 15 นาฬิกา ตรงกับ บ่าย 3 โมง เพราะ {m('15 ≡ 3 (mod 12)')})</p>

<div class="three-col">
  <div class="mini-rule">
    <span class="mr-badge">กฎบวก – ลบ</span>
    <div class="mr-title">จับเศษมาบวกลบกันได้เลย</div>
    <p>ถ้า {m('a ≡ b')} และ {m('c ≡ d (mod n)')}<br>แล้ว {m('a ± c ≡ b ± d (mod n)')}</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">กฎคูณ – ยกกำลัง</span>
    <div class="mr-title">เปลี่ยนฐานเป็นเศษก่อนยกกำลัง</div>
    <p>จะได้ {m('ac ≡ bd (mod n)')}<br>และ {m('a<sup>k</sup> ≡ b<sup>k</sup> (mod n)')} ทุก {m('k ∈ ℤ⁺')}</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">ทริคเศษติดลบ</span>
    <div class="mr-title">ใช้ {m('−1')} ช่วยยกกำลังไวสุด</div>
    <p>เช่น {m('6 ≡ −1 (mod 7)')}<br>ดังนั้น {m('6¹⁰⁰ ≡ (−1)¹⁰⁰ = 1 (mod 7)')}</p>
  </div>
</div>

<div class="example-box">
  <span class="ex-label">ตัวอย่างที่ 3 · หาเศษของเลขยกกำลังใหญ่</span>
  <p class="ex-q">จงหาเศษเหลือจากการหาร {m('2⁵⁰')} ด้วย {m('7')}</p>
  <div class="ex-sol">
    มองหาเลขยกกำลังของ {m('2')} ที่ใกล้ตัวคูณของ {m('7')} มากที่สุด: จะเห็นว่า <b>{m('2³ = 8 ≡ 1 (mod 7)')}</b>!<br>
    แยกเลขชี้กำลัง {m('50 = 3(16) + 2')} จะได้ {m('2⁵⁰ = (2³)¹⁶ · 2² ≡ 1¹⁶ · 4 = 4 (mod 7)')}
    <div><span class="ans-highlight">คำตอบ: เศษเหลือเท่ากับ 4</span></div>
  </div>
</div>

<div class="warn-strip" style="margin-bottom:0;">
  <b>ระวังโดนหลอก</b> ในระบบ {m('mod n')} เรา <b>ห้ามตัดตัวคูณร่วมทิ้งดื้อๆ</b> (เช่น {m('2 × 3 ≡ 2 × 6 (mod 6)')} แต่ตัด {m('2')} ทิ้งแล้ว {m('3 ≢ 6 (mod 6)')}!) จะตัด {m('c')} ทิ้งจาก {m('ca ≡ cb (mod n)')} ได้ก็ต่อเมื่อ <b>{m('ห.ร.ม.(c, n) = 1')}</b> เท่านั้น
</div>
"""


P2_THEORY_1 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
  <h2 class="ch-title">รู้จักกราฟเบื้องต้น : จุดยอด, เส้นเชื่อม, ดีกรี และทฤษฎีบทจับมือ</h2>
  <p class="ch-lead">คำว่า "กราฟ" ในบทนี้ไม่ใช่กราฟแกน {m('x–y')} แต่คือ "แผนผังความสัมพันธ์" เช่น แผนที่รถไฟฟ้า เส้นทางบิน หรือเครือข่ายเพื่อน ที่ประกอบด้วย <b>จุด (จุดยอด)</b> กับ <b>เส้นที่โยงหากัน (เส้นเชื่อม)</b></p>
</div>

<div class="three-col">
  <div class="mini-rule">
    <span class="mr-badge">จุดยอด & เส้นเชื่อม</span>
    <div class="mr-title">{m('G = (V, E)')}</div>
    <p>• {m('V')} = เซตของจุดยอด (Vertices)<br>• {m('E')} = เซตของเส้นเชื่อม (Edges)<br>• กราฟที่ไม่มีวงวนและไม่มีเส้นขนาน เรียกว่า <b>กราฟอย่างง่าย (Simple Graph)</b></p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">ดีกรี (Degree)</span>
    <div class="mr-title">จำนวนปลายเส้นที่จิ้มจุดนั้น</div>
    <p>• เขียนแทนด้วย <b>{m('deg(v)')}</b><br>• จุดที่ {m('deg(v) = 0')} เรียก <b>จุดยอดเอกเทศ</b><br>• <b>จำแม่นๆ:</b> วงวน (Loop) 1 วงมีปลายจิ้มจุดเดิม 2 ข้าง จึงนับดีกรีเป็น <b>+2</b></p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">กราฟบริบูรณ์ {m('Kₙ')}</span>
    <div class="mr-title">ทุกคู่จุดมีเส้นเชื่อมหากันหมด</div>
    <p>• มีจุดยอด {m('n')} จุด แต่ละจุดมีดีกรี {m('n − 1')}<br>• จำนวนเส้นเชื่อมทั้งหมดคือ<br>&nbsp; <b>{m('|E(Kₙ)| = ' + frac('n(n − 1)', '2'))}</b></p>
  </div>
</div>

{SVG_GRAPH_BASICS}

<div class="formula-hero">
  <div class="fh-eq">{m('∑ deg(v) = 2|E|')}</div>
  <div class="fh-meta">
    <b>ทฤษฎีบทจับมือ (Handshaking Lemma)</b> ผลรวมดีกรีของจุดยอดทุกจุดเท่ากับ <b>2 เท่าของจำนวนเส้นเชื่อม</b>เสมอ<br>
    • <b>เหตุผลง่ายมาก:</b> เส้นเชื่อม 1 เส้นมีปลาย 2 ข้าง (เหมือนคน 2 คนจับมือกัน ใช้มือ 2 ข้าง) พอนับปลายรวมกันจึงได้ {m('2|E|')} พอดี<br>
    <div class="fh-note">ผลสืบเนื่องสุดฮิต: ในทุกกราฟ "จำนวนจุดยอดที่มีดีกรีเป็นจำนวนคี่" ต้องเป็น "จำนวนคู่" เสมอ (0, 2, 4, … จุด)</div>
  </div>
</div>

<div class="example-box">
  <span class="ex-label">ตัวอย่างที่ 4 · ประยุกต์ทฤษฎีบทจับมือหาจำนวนจุดยอด</span>
  <p class="ex-q">กราฟ {m('G')} มีเส้นเชื่อมทั้งหมด {m('14')} เส้น โดยมีจุดยอดที่มีดีกรี {m('3')} อยู่ {m('4')} จุด และจุดยอดที่เหลือทุกจุดมีดีกรี {m('4')} จงหาว่ากราฟนี้มีจุดยอดทั้งหมดกี่จุด</p>
  <div class="ex-sol">
    ให้จำนวนจุดยอดที่มีดีกรี {m('4')} เท่ากับ {m('k')} จุด จากทฤษฎีบทจับมือ {m('∑ deg(v) = 2|E|')}:<br>
    จะได้ {m('4(3) + k(4) = 2(14)')} → {m('12 + 4k = 28')} → {m('4k = 16')} → {m('k = 4')} จุด<br>
    รวมจำนวนจุดยอดทั้งหมด {m('= 4 + 4 = 8')} จุด
    <div><span class="ans-highlight">คำตอบ: 8 จุด</span></div>
  </div>
</div>
"""


P2_THEORY_2 = f"""
<div class="chapter-hero">
  <div class="ch-tag">ส่วนที่ 2 · หน้า 2/2</div>
  <h2 class="ch-title">กราฟออยเลอร์ (Eulerian Graph) และต้นไม้ (Tree)</h2>
  <p class="ch-lead">เคยเล่นเกม "ลากเส้นรวดเดียวไม่ยกปากกา และไม่ลากทับเส้นเดิม" ไหม? ออยเลอร์ค้นพบวิธีดูแค่ <b>ดีกรีของแต่ละจุด</b> ก็ตอบได้ทันทีใน 3 วินาทีว่าลากได้หรือไม่ได้ แถมปิดท้ายด้วยกราฟโครงสร้างประหยัดเส้นที่สุดอย่าง <b>ต้นไม้ (Tree)</b></p>
</div>

<div class="cheat-grid">
  <div class="cheat-card">
    <div class="cc-formula">วงจรออยเลอร์<br><span style="font-size:11px; color:#256BA8;">(Eulerian Circuit)</span></div>
    <div class="cc-explain">เดินผ่าน <b>ทุกเส้นเชื่อมครั้งเดียวพอดี</b> แล้ว <b>กลับมาจบที่จุดเริ่มต้น</b><br><b>เงื่อนไข:</b> กราฟต้องเชื่อมโยง และ <b>จุดยอดทุกจุดมีดีกรีเป็นเลขคู่ (จุดคี่ = 0 จุด)</b></div>
  </div>
  <div class="cheat-card">
    <div class="cc-formula">แนวเดินออยเลอร์<br><span style="font-size:11px; color:#C94584;">(Eulerian Trail)</span></div>
    <div class="cc-explain">เดินผ่าน <b>ทุกเส้นเชื่อมครั้งเดียวพอดี</b> (ไม่จำเป็นต้องจบที่จุดเดิม)<br><b>เงื่อนไข:</b> กราฟเชื่อมโยง และมี <b>จุดดีกรีคี่ไม่เกิน 2 จุด</b> (ถ้ามี 2 จุด ต้องเริ่มจุดคี่หนึ่ง แล้วจบอีกจุดคี่)</div>
  </div>
</div>

{SVG_EULER_COMPARE}

<h3 class="sub-h3">ต้นไม้ (Tree) และต้นไม้แผ่ทั่ว (Spanning Tree)</h3>
<div class="two-col">
  <div class="mini-rule">
    <span class="mr-badge">สมบัติเด่นของต้นไม้</span>
    <div class="mr-title">เชื่อมโยง + ไม่มีวัฏจักร (No Cycle)</div>
    <p>• ต้นไม้ที่มี {m('n')} จุดยอด จะมีเส้นเชื่อมพอดี <b>{m('|E| = n − 1')}</b> เส้น<br>
    • ผลรวมดีกรีของต้นไม้คือ <b>{m('∑ deg(v) = 2(n − 1)')}</b><br>
    • จุดยอดที่มีดีกรี {m('1')} เรียกว่า <b>ใบ (Leaf)</b> หรือจุดยอดปลาย</p>
  </div>
  <div class="mini-rule">
    <span class="mr-badge">ต้นไม้แผ่ทั่ว & ป่า (Forest)</span>
    <div class="mr-title">ตัดเส้นส่วนเกินออกให้เหลือโครงหลัก</div>
    <p>• <b>ต้นไม้แผ่ทั่ว</b> ของกราฟเชื่อมโยง {m('n')} จุด ต้องเหลือ {m('n − 1')} เส้น (ต้องตัดออก {m('|E| − (n − 1)')} เส้น)<br>
    • <b>ป่า (Forest)</b> ที่ประกอบด้วยต้นไม้ {m('k')} ต้น จะมี <b>{m('|E| = n − k')}</b></p>
  </div>
</div>

<div class="example-box">
  <span class="ex-label">ตัวอย่างที่ 5 · เช็กจำนวนเส้นเชื่อมและดีกรีของต้นไม้</span>
  <p class="ex-q">ต้นไม้ {m('T')} มีจุดยอดทั้งหมด {m('10')} จุด จงหาจำนวนเส้นเชื่อม และผลรวมดีกรีของจุดยอดทุกจุดใน {m('T')}</p>
  <div class="ex-sol">
    เพราะ {m('T')} เป็นต้นไม้ จะมีเส้นเชื่อม {m('|E| = n − 1 = 10 − 1 = 9')} เส้น<br>
    และจากทฤษฎีบทจับมือ จะได้ผลรวมดีกรี {m('∑ deg(v) = 2|E| = 2(9) = 18')}
    <div><span class="ans-highlight">คำตอบ: มี 9 เส้นเชื่อม และผลรวมดีกรีเท่ากับ 18</span></div>
  </div>
</div>

<div class="tip-card" style="margin-bottom:0;">
  <div class="tip-title">ทริคจำสั้นๆ หน้าห้องสอบ</div>
  <p>• <b>จุดดีกรีคี่ 0 จุด</b> → ลากครบรอบกลับมาจบจุดเดิมได้ (มีวงจรออยเลอร์) &nbsp; | &nbsp; <b>จุดดีกรีคี่ 2 จุด</b> → ลากครบได้แต่ไม่ครบรอบ &nbsp; | &nbsp; <b>จุดคี่ 4 จุดขึ้นไป</b> → ลากเส้นเดียวไม่ยกปากกาไม่ได้<br>
  • <b>ถ้าโจทย์บอกว่าเป็น "ต้นไม้"</b> ปุ๊บ ให้หยิบสูตร <b>{m('|E| = |V| − 1')}</b> ขึ้นมาจับคู่กับ <b>{m('∑ deg(v) = 2|E|')}</b> ทันที</p>
</div>
"""


# ==============================================================================
# 4. EXERCISES & DETAILED SOLUTIONS (10 + 10 = 20 FRESH VERIFIED PROBLEMS)
# ==============================================================================
P1_QUESTIONS = [
    {
        "num": 1,
        "tag": "ขั้นตอนวิธีการหาร",
        "body": f"จากขั้นตอนวิธีการหาร {m('a = bq + r')} โดย {m('0 ≤ r < |b|')} เมื่อหาร {m('−85')} ด้วย {m('9')} จะได้ผลหาร {m('q')} และเศษเหลือ {m('r')} จงหาค่าของ {m('q + r')}",
        "short_ans": m("−5"),
        "sol_html": f"""<p><b>แนวคิด:</b> เศษเหลือ r ต้องไม่ติดลบและน้อยกว่า 9 (ห้ามตอบเศษ −4 เด็ดขาด)<br>
        หาพหุคูณของ 9 ที่น้อยกว่าหรือเท่ากับ −85 มากที่สุด คือ {m('9(−10) = −90')}<br>
        เขียนใหม่ได้เป็น {m('−85 = 9(−10) + 5')} ซึ่ง 0 ≤ 5 &lt; 9 ถูกต้องตามนิยาม<br>
        ดังนั้น q = −10, r = 5 ⇒ <b>{m('q + r = −10 + 5 = −5')}</b></p>""",
    },
    {
        "num": 2,
        "tag": "ขั้นตอนวิธีแบบยุคลิด",
        "body": f"จงใช้ขั้นตอนวิธีแบบยุคลิดเพื่อหา ห.ร.ม. ของ {m('612')} และ {m('255')} จากนั้นหาค่า ค.ร.น. ของจำนวนทั้งสองนี้",
        "short_ans": "51 และ 3,060",
        "sol_html": f"""<p><b>ขั้นที่ 1 (ขั้นตอนวิธีแบบยุคลิด):</b> ตั้งหารแล้วยกตัวหารกับเศษมาหารต่อ<br>
        • 612 = 255(2) + 102 → 255 = 102(2) + 51 → 102 = 51(2) + 0 (เศษเป็น 0 แล้วหยุด)<br>
        เศษตัวสุดท้ายที่ไม่ใช่ศูนย์คือ 51 ⇒ <b>ห.ร.ม.(612, 255) = 51</b><br>
        <b>ขั้นที่ 2 (สูตร a·b = ห.ร.ม. × ค.ร.น.):</b> ค.ร.น. = {frac('612 × 255', '51')} = 612 × 5 = <b>3,060</b></p>""",
    },
    {
        "num": 3,
        "tag": "ห.ร.ม. และ ค.ร.น.",
        "body": f"กำหนดให้ {m('a')} และ {m('b')} เป็นจำนวนเต็มบวกสองจำนวนที่มี ห.ร.ม. เท่ากับ {m('18')}, ค.ร.น. เท่ากับ {m('540')} และ {m('a + b = 198')} จงหาค่าของ {m('|a − b|')}",
        "short_ans": m("18"),
        "sol_html": f"""<p>จาก ห.ร.ม.(a, b) = 18 เขียนให้ {m('a = 18x, b = 18y')} โดยที่ ห.ร.ม.(x, y) = 1<br>
        • จาก a + b = 198 ⇒ 18(x + y) = 198 ⇒ <b>x + y = 11</b><br>
        • จาก ค.ร.น. = 18xy = 540 ⇒ <b>xy = 30</b> (ได้คู่จำนวนเต็มบวกคือ 5 กับ 6 ซึ่ง ห.ร.ม.(5, 6) = 1)<br>
        ดังนั้น {m('{a, b} = {90, 108}')} ⇒ <b>|a − b| = |90 − 108| = 18</b></p>""",
    },
    {
        "num": 4,
        "tag": "การหารเหลือเศษ & ห.ร.ม.",
        "body": f"จงหาจำนวนเต็มบวก {m('d')} ที่มากที่สุด ซึ่งเมื่อนำไปหาร {m('137, 192')} และ {m('269')} แล้วจะเหลือเศษ {m('5, 16')} และ {m('5')} ตามลำดับ",
        "short_ans": m("44"),
        "sol_html": """<p><b>ทริคเด็ด:</b> "หารแล้วเหลือเศษ" แปลว่าถ้า <b>หักเศษออกก่อน</b> จะต้องหารลงตัวพอดี<br>
        • d | (137 − 5) ⇒ d | 132 &nbsp;|&nbsp; d | (192 − 16) ⇒ d | 176 &nbsp;|&nbsp; d | (269 − 5) ⇒ d | 264<br>
        อยากได้ d มากที่สุดจึงหา ห.ร.ม.(132, 176, 264) ซึ่ง 132 = 44×3, 176 = 44×4, 264 = 44×6<br>
        ได้ <b>d = 44</b> (เช็กเงื่อนไขเศษ: 44 &gt; 16 ใช้ได้จริง)</p>""",
    },
    {
        "num": 5,
        "tag": "จำนวนตัวประกอบบวก",
        "body": f"จงหาว่า {m('720')} มีตัวประกอบบวกทั้งหมดกี่ตัว และในบรรดาตัวประกอบบวกเหล่านั้น มีกี่ตัวที่หารด้วย {m('6')} ลงตัว",
        "short_ans": "30 ตัว (หาร 6 ลงตัว 16 ตัว)",
        "sol_html": f"""<p>แยกตัวประกอบได้ {m('720 = 72 × 10 = 2⁴ × 3² × 5¹')}<br>
        • <b>ตัวประกอบบวกทั้งหมด</b> = (4 + 1)(2 + 1)(1 + 1) = 5 × 3 × 2 = <b>30 ตัว</b><br>
        • <b>ที่หาร 6 ลงตัว:</b> ดึง 6 = 2¹ × 3¹ กันไว้นอกวงเล็บก่อน: {m('720 = 6 × (2³ × 3¹ × 5¹)')}<br>
        นับตัวประกอบของก้อนที่เหลือ = (3 + 1)(1 + 1)(1 + 1) = 4 × 2 × 2 = <b>16 ตัว</b></p>""",
    },
    {
        "num": 6,
        "tag": "ตัวประกอบ & ผลรวมตัวประกอบ",
        "body": f"จงหาจำนวนเต็มบวก {m('n')} ที่น้อยที่สุดซึ่งมีตัวประกอบบวกทั้งหมด {m('12')} ตัว พร้อมทั้งหาผลรวมของตัวประกอบบวกทั้งหมดของ {m('n')}",
        "short_ans": "n = 60, ผลรวม = 168",
        "sol_html": f"""<p>แยก 12 เป็นผลคูณของ (eᵢ + 1) แล้วใส่ฐานจำนวนเฉพาะที่เล็กที่สุดให้เลขชี้กำลังมากสุด:<br>
        • 12 → 2¹¹ = 2,048 &nbsp;|&nbsp; 6×2 → 2⁵·3 = 96 &nbsp;|&nbsp; 4×3 → 2³·3² = 72 &nbsp;|&nbsp; 3×2×2 → <b>{m('2²·3·5 = 60')} (น้อยสุด)</b><br>
        • <b>ผลรวมตัวประกอบบวกของ 60</b> = (1 + 2 + 4)(1 + 3)(1 + 5) = 7 × 4 × 6 = <b>168</b></p>""",
    },
    {
        "num": 7,
        "tag": "สมบัติการหารลงตัว",
        "body": f"จงหาจำนวนของจำนวนเต็ม {m('n')} ทั้งหมด (ทั้งบวก ศูนย์ และลบ) ที่ทำให้ {m('(n + 2) | (3n + 18)')}",
        "short_ans": "12 จำนวน",
        "sol_html": f"""<p><b>เทคนิคกำจัดตัวแปร:</b> เขียน {m('3n + 18 = 3(n + 2) + 12')}<br>
        เพราะ (n + 2) หาร 3(n + 2) ลงตัวอยู่แล้ว เงื่อนไขจึงลดรูปเหลือเพียง <b>(n + 2) | 12</b><br>
        แยกตัวประกอบ 12 = 2² × 3¹ มีตัวประกอบบวก (2 + 1)(1 + 1) = 6 ตัว (คือ 1, 2, 3, 4, 6, 12)<br>
        <b>ระวังจุดหลอก</b> โจทย์ถามจำนวนเต็ม n ทั้งหมด ต้องนับตัวประกอบลบด้วย รวมเป็น 2 × 6 = <b>12 จำนวน</b></p>""",
    },
    {
        "num": 8,
        "tag": "เลขคณิตมอดูลาร์ (Mod)",
        "body": f"จงหาเศษเหลือจากการหาร {m('3²⁰²⁶ + 5²⁰²⁶')} ด้วย {m('7')}",
        "short_ans": m("6"),
        "sol_html": f"""<p><b>หาคาบวนใน mod 7 ของแต่ละพจน์:</b> (แบ่ง 2026 = 6(337) + 4)<br>
        • 3³ = 27 ≡ −1 (mod 7) ⇒ 3⁶ ≡ 1 ⇒ {m('3²⁰²⁶ ≡ (3⁶)³³⁷ · 3⁴ ≡ 81 ≡ 4 (mod 7)')}<br>
        • 5³ = 125 ≡ −1 (mod 7) ⇒ 5⁶ ≡ 1 ⇒ {m('5²⁰²⁶ ≡ 5⁴ = (5²)² ≡ 4² = 16 ≡ 2 (mod 7)')}<br>
        นำเศษมาบวกกัน: 3²⁰²⁶ + 5²⁰²⁶ ≡ 4 + 2 = 6 (mod 7) ⇒ ตอบเศษเหลือเท่ากับ <b>6</b></p>""",
    },
    {
        "num": 9,
        "tag": "Mod ประยุกต์ (ปฏิทิน)",
        "body": f"ถ้าวันนี้ตรงกับ <b>วันพุธ</b> จงหาว่าอีก {m('2¹⁰⁰')} วันข้างหน้าจะตรงกับวันอะไรในสัปดาห์",
        "short_ans": "วันศุกร์",
        "sol_html": f"""<p>วันในสัปดาห์วนซ้ำทุก 7 วัน จึงหาเศษของ 2¹⁰⁰ เมื่อหารด้วย 7<br>
        สังเกตว่า <b>2³ = 8 ≡ 1 (mod 7)</b> และแยกเลขชี้กำลัง 100 = 3(33) + 1<br>
        จะได้ {m('2¹⁰⁰ = (2³)³³ · 2¹ ≡ 1³³ · 2 = 2 (mod 7)')}<br>
        นับถัดจากวันพุธไปอีก 2 วัน (พฤหัสบดี → ศุกร์) ⇒ ตรงกับ <b>วันศุกร์</b></p>""",
    },
    {
        "num": 10,
        "tag": "ระบบคอนกรูเอนซ์ (ท้าทาย)",
        "body": f"จงหาจำนวนเต็มบวก {m('x')} ที่น้อยที่สุดซึ่ง <b>มากกว่า {m('100')}</b> และสอดคล้องกับเงื่อนไข {m('x ≡ 3 (mod 5)')} และ {m('x ≡ 4 (mod 7)')}",
        "short_ans": m("123"),
        "sol_html": """<p>จากเงื่อนไขตัวหารใหญ่กว่า x ≡ 4 (mod 7) เขียนเป็น x = 7k + 4<br>
        ไล่ค่า k = 0, 1, 2 เพื่อหาตัวแรกที่หาร 5 เหลือเศษ 3: 4, 11, <b>18</b> (เพราะ 18 = 5(3) + 3)<br>
        เพราะ ค.ร.น.(5, 7) = 35 คำตอบจะวนซ้ำทุก 35 นั่นคือ x ≡ 18 (mod 35)<br>
        ไล่ค่าจาก 18 บวกทีละ 35: 18, 53, 88, <b>123</b>, … ⇒ ตัวแรกที่มากกว่า 100 คือ <b>123</b></p>""",
    },
]


P2_QUESTIONS = [
    {
        "num": 1,
        "tag": "ทฤษฎีบทจับมือพื้นฐาน",
        "body": f"กราฟ {m('G')} มีจุดยอด {m('6')} จุด โดยมีดีกรีของจุดยอดแต่ละจุดเท่ากับ {m('2, 3, 3, 4, 5')} และ {m('5')} ตามลำดับ จงหาว่ากราฟ {m('G')} มีเส้นเชื่อมทั้งหมดกี่เส้น",
        "short_ans": "11 เส้น",
        "sol_html": """<p>จากทฤษฎีบทจับมือ (Handshaking Lemma): <b>∑ deg(v) = 2|E|</b><br>
        ผลรวมดีกรีทุกจุด = 2 + 3 + 3 + 4 + 5 + 5 = 22<br>
        ดังนั้น 2|E| = 22 ⇒ <b>|E| = 11 เส้น</b></p>""",
    },
    {
        "num": 2,
        "tag": "วงวนและเส้นเชื่อมขนาน",
        "body": f"กราฟ {m('G')} มีจุดยอด {m('5')} จุด คือ {m('A, B, C, D, E')} มีเส้นเชื่อมระหว่างจุดต่างกัน {m('7')} เส้น ได้แก่ {m('AB, AB')} (เส้นขนาน), {m('BC, CD, DE, EA, BD')} และมี <b>วงวน (Loop)</b> ที่จุด {m('C')} จำนวน {m('1')} วง กับที่จุด {m('E')} อีก {m('1')} วง จงหาค่าของ {m('deg(C) + deg(E)')} และผลรวมดีกรีทั้งหมดของกราฟนี้",
        "short_ans": "8 และ 18",
        "sol_html": """<p><b>จำจุดหลอก:</b> วงวน 1 วงนับดีกรีเป็น <b>+2</b> ส่วนเส้นขนานนับทีละเส้นตามปกติ<br>
        • จุด C: เส้น BC, CD (2) + วงวนที่ C (+2) ⇒ deg(C) = 4 &nbsp;|&nbsp; จุด E: เส้น DE, EA (2) + วงวนที่ E (+2) ⇒ deg(E) = 4<br>
        • ดังนั้น <b>deg(C) + deg(E) = 4 + 4 = 8</b><br>
        • เส้นเชื่อมรวม |E| = 7 + 2 = 9 เส้น ⇒ ผลรวมดีกรี ∑ deg(v) = 2(9) = <b>18</b></p>""",
    },
    {
        "num": 3,
        "tag": "หาดีกรีที่หายไป",
        "body": f"กราฟอย่างง่าย (Simple Graph) มีจุดยอด {m('7')} จุด และมีเส้นเชื่อมทั้งหมด {m('13')} เส้น ถ้าจุดยอด {m('6')} จุดแรกมีดีกรีเท่ากับ {m('5, 4, 4, 4, 3')} และ {m('2')} จงหาดีกรีของจุดยอดที่เหลือ",
        "short_ans": m("4"),
        "sol_html": """<p>ให้ดีกรีของจุดยอดที่ 7 เป็น x จากสูตร ∑ deg(v) = 2|E|:<br>
        (5 + 4 + 4 + 4 + 3 + 2) + x = 2(13) ⇒ 22 + x = 26 ⇒ <b>x = 4</b><br>
        (เช็กเพิ่มเติม: ลำดับดีกรี 5, 4, 4, 4, 4, 3, 2 มีจุดคี่ 2 จุด และสร้างเป็นกราฟอย่างง่ายได้จริง)</p>""",
    },
    {
        "num": 4,
        "tag": "หาจำนวนจุดยอดทั้งหมด",
        "body": f"กราฟ {m('G')} มีเส้นเชื่อมทั้งหมด {m('22')} เส้น โดยมีจุดยอดที่มีดีกรี {m('4')} อยู่ {m('3')} จุด, จุดยอดที่มีดีกรี {m('3')} อยู่ {m('4')} จุด และจุดยอดที่เหลือทุกจุดมีดีกรี {m('5')} จงหาว่ากราฟนี้มีจุดยอดทั้งหมดกี่จุด",
        "short_ans": "11 จุด",
        "sol_html": """<p>ให้จำนวนจุดยอดที่มีดีกรี 5 เท่ากับ k จุด ตั้งสมการจากทฤษฎีบทจับมือ:<br>
        3(4) + 4(3) + k(5) = 2(22) ⇒ 12 + 12 + 5k = 44 ⇒ 5k = 20 ⇒ k = 4 จุด<br>
        รวมจำนวนจุดยอดทั้งหมดในกราฟ = 3 + 4 + 4 = <b>11 จุด</b></p>""",
    },
    {
        "num": 5,
        "tag": "กราฟบริบูรณ์ Kₙ (โจทย์จับมือ)",
        "body": f"ในค่ายคณิตศาสตร์มีนักเรียน {m('n')} คน ทุกคนจับมือทักทายกันคนละหนึ่งครั้ง นับจำนวนการจับมือรวมได้ {m('66')} ครั้ง ต่อมามีนักเรียนขอตัวกลับก่อน {m('3')} คน แล้วคนที่เหลือจับมืออำลากันทุกคนอีกครั้ง จะมีการจับมืออำลากี่ครั้ง",
        "short_ans": "36 ครั้ง",
        "sol_html": f"""<p>การจับมือกันทุกคนตรงกับจำนวนเส้นเชื่อมของกราฟบริบูรณ์ Kₙ: {frac('n(n − 1)', '2')} = 66<br>
        จะได้ n(n − 1) = 132 = 12 × 11 ⇒ เดิมมีนักเรียน n = 12 คน<br>
        กลับก่อน 3 คน เหลือ 9 คน ⇒ จับมือรอบอำลา = {frac('9 × 8', '2')} = <b>36 ครั้ง</b></p>""",
    },
    {
        "num": 6,
        "tag": "กราฟเติมเต็ม (Complement)",
        "body": f"กราฟอย่างง่าย {m('G')} มีจุดยอด {m('9')} จุด และมีเส้นเชื่อม {m('15')} เส้น ให้ {m('G′')} เป็นกราฟเติมเต็มของ {m('G')} (คือกราฟที่มีจุดยอดชุดเดิม แต่ลากเส้นเฉพาะคู่จุดที่ <b>ไม่ได้เชื่อมกัน</b> ใน {m('G')}) จงหาจำนวนเส้นเชื่อม และผลรวมดีกรีทั้งหมดของ {m('G′')}",
        "short_ans": "21 เส้น, ∑deg = 42",
        "sol_html": f"""<p>เส้นเชื่อมของ G รวมกับ G′ จะเติมเต็มกันเป็นกราฟบริบูรณ์ K₉ พอดี<br>
        จำนวนเส้นเชื่อมสูงสุดใน K₉ คือ {frac('9 × 8', '2')} = 36 เส้น<br>
        • จำนวนเส้นเชื่อมใน G′: |E(G′)| = 36 − 15 = <b>21 เส้น</b><br>
        • ผลรวมดีกรีทั้งหมดใน G′: ∑ deg(v) = 2(21) = <b>42</b></p>""",
    },
    {
        "num": 7,
        "tag": "เงื่อนไขกราฟออยเลอร์",
        "body": f"""กำหนดกราฟเชื่อมโยง {m('4')} กราฟ พร้อมลำดับดีกรีของจุดยอดทุกจุดดังนี้:
        <div class="data-grid">
          <div>• {m('G₁')}: {m('4, 4, 2, 2, 2')}</div>
          <div>• {m('G₂')}: {m('4, 4, 3, 3, 2')}</div>
          <div>• {m('G₃')}: {m('3, 3, 3, 3')}</div>
          <div>• {m('G₄')}: {m('2, 2, 2, 2, 2, 2')}</div>
        </div>
        จงระบุว่ากราฟใดบ้างที่มี <b>วงจรออยเลอร์</b> และกราฟใดมี <b>แนวเดินออยเลอร์ที่ไม่ใช่วงจร</b>""",
        "short_ans": "วงจร: G₁, G₄ | แนวเดิน: G₂",
        "sol_html": """<p>เช็กจำนวน <b>จุดยอดดีกรีคี่</b> ของแต่ละกราฟ (ทุกกราฟเชื่อมโยงอยู่แล้ว):<br>
        • G₁ มีจุดคี่ 0 จุด (คู่หมด) → มี <b>วงจรออยเลอร์</b> &nbsp;|&nbsp; • G₂ มีจุดคี่ 2 จุด → มี <b>แนวเดินออยเลอร์ (ไม่ใช่วงจร)</b><br>
        • G₃ มีจุดคี่ 4 จุด → ไม่มีทั้งสองแบบ &nbsp;|&nbsp; • G₄ มีจุดคี่ 0 จุด (คู่หมด) → มี <b>วงจรออยเลอร์</b></p>""",
    },
    {
        "num": 8,
        "tag": "เติมเส้นเชื่อมเป็นกราฟออยเลอร์",
        "body": f"กราฟเชื่อมโยง {m('G')} มีจุดยอด {m('8')} จุด ซึ่งมีดีกรีเท่ากับ {m('5, 4, 3, 3, 3, 2, 2')} และ {m('2')} ถ้าต้องการ <b>เติมเส้นเชื่อมเพิ่มให้น้อยที่สุด</b> เพื่อให้กราฟใหม่มีวงจรออยเลอร์ จะต้องเติมเพิ่มอย่างน้อยกี่เส้น",
        "short_ans": "2 เส้น",
        "sol_html": f"""<p>อยากได้ <b>วงจรออยเลอร์</b> แปลว่าต้องทำให้จุดยอดทุกจุดมีดีกรีเป็นเลขคู่<br>
        นับจุดดีกรีคี่ในกราฟเดิม: ได้แก่จุดดีกรี 5, 3, 3, 3 รวมทั้งหมด <b>4 จุด</b><br>
        เติมเส้นเชื่อม 1 เส้นเชื่อมระหว่างจุดคี่ 2 จุด จะทำให้ทั้งสองจุดกลายเป็นดีกรีคู่พร้อมกัน ⇒ ต้องเติมอย่างน้อย {frac('4', '2')} = <b>2 เส้น</b></p>""",
    },
    {
        "num": 9,
        "tag": "ต้นไม้ (Tree) และใบ",
        "body": f"ต้นไม้ {m('T')} มีจุดยอดที่มีดีกรี {m('4')} อยู่ {m('1')} จุด, ดีกรี {m('3')} อยู่ {m('2')} จุด, ดีกรี {m('2')} อยู่ {m('3')} จุด และจุดยอดที่เหลือทั้งหมดเป็น <b>ใบ (ดีกรี {m('1')})</b> จงหาว่าต้นไม้ {m('T')} มีใบกี่ใบ และมีจุดยอดทั้งหมดกี่จุด",
        "short_ans": "6 ใบ, รวม 12 จุด",
        "sol_html": """<p>ให้จำนวนใบ (จุดยอดดีกรี 1) เท่ากับ L จุด จะได้จำนวนจุดยอดทั้งหมด |V| = 1 + 2 + 3 + L = 6 + L จุด<br>
        เพราะเป็นต้นไม้ จึงมี |E| = |V| − 1 = 5 + L เส้น ⇒ ผลรวมดีกรี = 2(5 + L) = 10 + 2L<br>
        จับเท่ากับผลรวมดีกรีทีละกลุ่ม: 1(4) + 2(3) + 3(2) + L(1) = 10 + 2L ⇒ 16 + L = 10 + 2L ⇒ <b>L = 6 ใบ</b><br>
        ดังนั้นมีจุดยอดทั้งหมด 6 + 6 = <b>12 จุด</b></p>""",
    },
    {
        "num": 10,
        "tag": "ป่า (Forest) & ต้นไม้แผ่ทั่ว",
        "body": f"<b>ป่า (Forest)</b> คือกราฟที่ไม่มีวัฏจักรซึ่งประกอบด้วยต้นไม้ที่ไม่เชื่อมโยงกันหลายต้น ถ้าป่าแห่งหนึ่งมีจุดยอดทั้งหมด {m('25')} จุด และมีเส้นเชื่อมรวม {m('21')} เส้น จงหาว่าป่านี้ประกอบด้วยต้นไม้กี่ต้น และต้องเติมเส้นเชื่อมอย่างน้อยกี่เส้นจึงจะเชื่อมทุกต้นให้กลายเป็นต้นไม้ใหญ่ต้นเดียวกัน",
        "short_ans": "4 ต้น, เติม 3 เส้น",
        "sol_html": """<p>ให้ป่านี้มีต้นไม้ k ต้น โดยต้นที่ i มีจุดยอด nᵢ จุด และเส้นเชื่อม nᵢ − 1 เส้น<br>
        รวมเส้นเชื่อมทุกต้น: |E| = (n₁ − 1) + (n₂ − 1) + … + (nₖ − 1) = |V| − k<br>
        แทนค่า 21 = 25 − k ⇒ ป่านี้ประกอบด้วยต้นไม้ <b>k = 4 ต้น</b><br>
        จะเชื่อม 4 ต้นให้เป็นต้นไม้ต้นเดียว (25 จุดต้องมี 24 เส้น) ต้องเติมเพิ่มอีก 24 − 21 = <b>3 เส้น</b> (เท่ากับ k − 1)</p>""",
    },
]


# ==============================================================================
# 5. BUILD HANDOUT SPEC & GENERATE PDF
# ==============================================================================
SPEC = {
    "chapter_no": "16",
    "kicker": "คณิตศาสตร์ ม.ปลาย · บทที่ 16",
    "title_main": "ทฤษฎีจำนวนเบื้องต้น",
    "title_accent": "และทฤษฎีกราฟ",
    "subtitle": (
        "สรุปครบตั้งแต่การหารลงตัว ขั้นตอนวิธีแบบยุคลิด ห.ร.ม.–ค.ร.น. ตัวประกอบ และ Mod "
        "ไปจนถึงทฤษฎีบทจับมือ กราฟออยเลอร์ และต้นไม้ พร้อมภาพประกอบและโจทย์ฝึกคิด 20 ข้อ"
    ),
    "parts": [
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "ทฤษฎีจำนวนเบื้องต้น (Number Theory)",
            "toc_desc": "การหารลงตัว, ขั้นตอนวิธีแบบยุคลิด, ห.ร.ม.–ค.ร.น., ตัวประกอบ และ Mod",
            "theory_pages": [
                {
                    "title": "การหารลงตัว, ขั้นตอนยุคลิด และ ห.ร.ม. – ค.ร.น.",
                    "toc_title": "1.1 การหารลงตัว, ขั้นตอนยุคลิด และสูตร ห.ร.ม.–ค.ร.น.",
                    "toc_desc": "a | b, a = bq + r, Euclidean Algorithm และ a·b = ห.ร.ม. × ค.ร.น.",
                    "html": P1_THEORY_1,
                },
                {
                    "title": "จำนวนเฉพาะ, สูตรตัวประกอบ และเลขคณิตมอดูลาร์",
                    "toc_title": "1.2 จำนวนเฉพาะ, สูตรนับตัวประกอบ และ Mod เบื้องต้น",
                    "toc_desc": "สูตร (e₁+1)(e₂+1)…, ผลรวมตัวประกอบ และกฎการหาเศษ Mod",
                    "html": P1_THEORY_2,
                },
            ],
            "questions": P1_QUESTIONS,
            "ex_per_page": 3,
        },
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "ทฤษฎีกราฟเบื้องต้น (Graph Theory)",
            "toc_desc": "จุดยอด, เส้นเชื่อม, ดีกรี, ทฤษฎีบทจับมือ, กราฟออยเลอร์ และต้นไม้",
            "theory_pages": [
                {
                    "title": "จุดยอด เส้นเชื่อม ดีกรี และทฤษฎีบทจับมือ",
                    "toc_title": "2.1 จุดยอด เส้นเชื่อม ดีกรี และทฤษฎีบทจับมือ",
                    "toc_desc": "ภาพประกอบกราฟ, วงวน–เส้นขนาน และสูตร ∑ deg(v) = 2|E|",
                    "html": P2_THEORY_1,
                },
                {
                    "title": "กราฟออยเลอร์ (Eulerian) และต้นไม้ (Tree)",
                    "toc_title": "2.2 กราฟออยเลอร์ (วงจร/แนวเดิน) และต้นไม้",
                    "toc_desc": "ภาพเทียบวงจร–แนวเดินออยเลอร์, สูตรต้นไม้ |E| = |V| − 1 และป่า",
                    "html": P2_THEORY_2,
                },
            ],
            "questions": P2_QUESTIONS,
            "ex_per_page": 3,
        },
    ],
}


def verify_no_forbidden_phrases():
    raw_html_path = os.path.join(
        os.path.dirname(OUTPUT_PDF),
        "raw_html",
        os.path.splitext(os.path.basename(OUTPUT_PDF))[0] + ".html",
    )
    with open(raw_html_path, "r", encoding="utf-8") as f:
        html_text = f.read()
    for bad in ("ฉบับปรับปรุงใหม่", "ภาษามนุษย์"):
        assert bad not in html_text, f"Forbidden phrase found in HTML: {bad}"
    print("COPY CHECK PASSED: Zero forbidden phrases in generated HTML!")


if __name__ == "__main__":
    verify_all_answers()
    result = build_handout_pdf(SPEC, OUTPUT_PDF)
    verify_no_forbidden_phrases()
    print("BUILD RESULT:", result)
