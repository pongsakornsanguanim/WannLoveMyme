#!/usr/bin/env python3
"""
WannBreeze Math Handout บทที่ 02 : ตรรกศาสตร์ (Logic)
สร้าง PDF ด้วย engine กลาง wannbreeze_handout_engine.py
พร้อมตรวจคำตอบครบทุกข้อ (20 ข้อ) ด้วย Python truth-table & quantifier asserts ก่อนเรนเดอร์
"""
import itertools
import os
import sys

# ให้ import engine กลางได้ไม่ว่าจะรันจากโฟลเดอร์ไหน
TOOLS_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from wannbreeze_handout_engine import build_handout_pdf, m


# ==============================================================================
# Logic Helpers สำหรับตรวจสอบคำตอบทุกข้อด้วย Python (100% Exact)
# ==============================================================================
def imp(a: bool, b: bool) -> bool:
    return (not a) or b


def iff(a: bool, b: bool) -> bool:
    return a == b


def all_assignments(n: int):
    return list(itertools.product([True, False], repeat=n))


def is_tautology(fn, n: int) -> bool:
    return all(fn(*vals) for vals in all_assignments(n))


def is_contradiction(fn, n: int) -> bool:
    return all(not fn(*vals) for vals in all_assignments(n))


def is_equivalent(f1, f2, n: int) -> bool:
    return all(f1(*vals) == f2(*vals) for vals in all_assignments(n))


def verify_all_problems():
    """ตรวจคำตอบคณิตศาสตร์ทุกข้อ (ข้อ 1–20) และตัวอย่างในเนื้อหาด้วย Python assert"""

    # --- ตรวจตัวอย่างในเนื้อหา ---
    # ตัวอย่าง 1: (p ∧ ~q) → r เป็นเท็จ => p=T, q=F, r=F => (~p ∨ q) ↔ r = F ↔ F = T
    ex1_sols = [
        (p, q, r) for p, q, r in all_assignments(3)
        if not imp(p and (not q), r)
    ]
    assert ex1_sols == [(True, False, False)]
    p, q, r = ex1_sols[0]
    assert iff((not p) or q, r) is True

    # ตัวอย่าง 2: [(p → q) ∧ p] → q เป็นสัจนิรันดร์
    assert is_tautology(lambda p, q: imp(imp(p, q) and p, q), 2)

    # ตัวอย่าง 3 (การอ้างเหตุผล): p→q, ~q∨r, ~r |- ~p  => สมเหตุสมผล
    assert is_tautology(
        lambda p, q, r: imp(imp(p, q) and ((not q) or r) and (not r), not p), 3
    )

    # ตัวอย่าง 4 (ตัวบ่งปริมาณ): U = {-1, 0, 1}, ∀x∃y [x + y = 0] => True
    U_ex4 = [-1, 0, 1]
    assert all(any(x + y == 0 for y in U_ex4) for x in U_ex4) is True

    # ==========================================================================
    # ส่วนที่ 1 : ข้อ 1 – 10
    # ==========================================================================

    # ข้อ 1: (ก) π อตรรกยะ ∨ 2^5=32 -> T∨T = T; (ค) 7 เป็นจำนวนเฉพาะ → 7 เป็นจำนวนคู่ -> T→F = F
    q1_a = True or (2**5 == 32)
    q1_c = imp(True, (7 % 2 == 0))
    assert q1_a is True and q1_c is False

    # ข้อ 2: p=T, q=T, r=F, s=F
    p, q, r, s = True, True, False, False
    q2_1 = imp(p and (not r), iff(q, s))
    q2_2 = iff((not q) or (not r), imp(not p, s))
    assert q2_1 is False and q2_2 is True

    # ข้อ 3: [(p ∧ ~q) ∨ r] → (~p ∨ s) เป็น F และ r เป็น F
    q3_sols = [
        (p, q, r, s) for p, q, r, s in all_assignments(4)
        if (not imp((p and (not q)) or r, (not p) or s)) and (r is False)
    ]
    assert q3_sols == [(True, False, False, False)]
    p, q, r, s = q3_sols[0]
    q3_ans = imp(q, s) and iff(p, not r)
    assert q3_ans is True

    # ข้อ 4: (p → q) → r เป็น F => หาค่าความจริงของ (p ∧ ~q) ∨ (r ∧ s)
    q4_valid = [
        (p, q, r, s) for p, q, r, s in all_assignments(4)
        if not imp(imp(p, q), r)
    ]
    assert len(q4_valid) == 6  # (p,q) มี 3 แบบ, r=F, s มี 2 แบบ
    q4_vals = {(p and (not q)) or (r and s) for p, q, r, s in q4_valid}
    assert q4_vals == {False}

    # ข้อ 5: นิเสธของ (~p ∨ q) → (~q ∨ r) คือ q ∧ ~r
    assert is_equivalent(
        lambda p, q, r: not imp((not p) or q, (not q) or r),
        lambda p, q, r: q and (not r),
        3,
    )
    # ตรวจรูปขั้นกลาง (~p ∨ q) ∧ q ∧ ~r ด้วย
    assert is_equivalent(
        lambda p, q, r: not imp((not p) or q, (not q) or r),
        lambda p, q, r: ((not p) or q) and q and (not r),
        3,
    )

    # ข้อ 6: ข้อใดสมมูลกับ (p ∧ q) → r
    base_q6 = lambda p, q, r: imp(p and q, r)
    assert is_equivalent(base_q6, lambda p, q, r: imp(p, imp(q, r)), 3) is True          # (ก)
    assert is_equivalent(base_q6, lambda p, q, r: imp(p, r) or imp(q, r), 3) is True     # (ข)
    assert is_equivalent(base_q6, lambda p, q, r: imp(p, r) and imp(q, r), 3) is False   # (ค)
    assert is_equivalent(base_q6, lambda p, q, r: imp(not r, (not p) or (not q)), 3) is True  # (ง)

    # ข้อ 7: แย้งสลับที่และนิเสธของ (p ∧ q) → r
    assert is_equivalent(
        lambda p, q, r: imp(p and q, r),
        lambda p, q, r: imp(not r, (not p) or (not q)),
        3,
    )
    assert is_equivalent(
        lambda p, q, r: not imp(p and q, r),
        lambda p, q, r: p and q and (not r),
        3,
    )

    # ข้อ 8: สัจนิรันดร์
    q8_a = is_tautology(lambda p, q: imp(imp(p, q) and (not q), not p), 2)
    q8_b = is_tautology(lambda p, q: imp(imp(p, q) and q, p), 2)
    q8_c = is_tautology(lambda p, q: imp((p or q) and (not p), q), 2)
    q8_d = is_tautology(lambda p, q: imp(imp(p, q), imp(not p, not q)), 2)
    assert (q8_a, q8_b, q8_c, q8_d) == (True, False, True, False)

    # ข้อ 9: A ขัดแย้ง, B สัจนิรันดร์
    assert is_contradiction(lambda p, q: imp(p, q) and (p and (not q)), 2) is True
    assert is_tautology(lambda p, q: iff(p, q) or iff(p, not q), 2) is True

    # ข้อ 10: จำนวนกรณีที่ S = [(p ∨ q) → r] ∧ (~p ∨ r) เป็นจริง จาก 8 กรณี
    q10_true_cases = [
        (p, q, r) for p, q, r in all_assignments(3)
        if imp(p or q, r) and ((not p) or r)
    ]
    assert len(q10_true_cases) == 5

    # ==========================================================================
    # ส่วนที่ 2 : ข้อ 11 – 20
    # ==========================================================================

    # ข้อ 11: เหตุ p→(q∨r), ~q∧~r, ~p→s |- s => สมเหตุสมผล
    assert is_tautology(
        lambda p, q, r, s: imp(
            imp(p, q or r) and ((not q) and (not r)) and imp(not p, s),
            s,
        ),
        4,
    ) is True

    # ข้อ 12: เหตุ p→q, q∨r, ~r |- p => ไม่สมเหตุสมผล (ตัวอย่างค้าน p=F, q=T, r=F)
    q12_counter = [
        (p, q, r) for p, q, r in all_assignments(3)
        if imp(p, q) and (q or r) and (not r) and (not p)
    ]
    assert q12_counter == [(False, True, False)]

    # ข้อ 13: เหตุ ~p∨q, q→~r, r∨s |- (ก) p→s, (ข) ~s→~p, (ค) s→p
    prem13 = lambda p, q, r, s: ((not p) or q) and imp(q, not r) and (r or s)
    assert is_tautology(lambda p, q, r, s: imp(prem13(p, q, r, s), imp(p, s)), 4) is True
    assert is_tautology(lambda p, q, r, s: imp(prem13(p, q, r, s), imp(not s, not p)), 4) is True
    assert is_tautology(lambda p, q, r, s: imp(prem13(p, q, r, s), imp(s, p)), 4) is False

    # ข้อ 14: p→q, ~q→r, ~r |- p => ไม่สมเหตุสมผล (ตัวอย่างค้าน p=F, q=T, r=F)
    q14_counter = [
        (p, q, r) for p, q, r in all_assignments(3)
        if imp(p, q) and imp(not q, r) and (not r) and (not p)
    ]
    assert q14_counter == [(False, True, False)]

    # ข้อ 15: U = {-2, -1, 0, 1, 2}
    U15 = [-2, -1, 0, 1, 2]
    q15_a = all(x**2 >= x for x in U15)
    q15_b = any(x**2 + x == 6 for x in U15)
    q15_c = all(imp(x > 0, x**2 > 1) for x in U15)
    assert (q15_a, q15_b, q15_c) == (True, True, False)

    # ข้อ 16: U = R (ทดสอบเชิงวิเคราะห์ + ตัวอย่างค้าน)
    # (ก) ∀x [x^2 > 0 → x > 0] เท็จที่ x = -1
    assert imp((-1) ** 2 > 0, -1 > 0) is False
    # (ข) ∃x [x^2 + 4x + 5 = 0] เท็จเพราะ discriminant = 16 - 20 = -4 < 0
    assert (4**2 - 4 * 1 * 5) < 0
    # (ค) ∀x [x^2 < 0 → x = 999] จริงเพราะ x^2 < 0 เป็นเท็จเสมอใน R
    assert all(imp((x / 10) ** 2 < 0, (x / 10) == 999) for x in range(-100, 101)) is True

    # ข้อ 17: นิเสธตัวบ่งปริมาณ (ตรวจสอบบนโดเมนตัวอย่างที่ครอบคลุมทุกกรณี)
    dom17 = [-4, -3, 0, 2, 3, 4, 5, 6, 10]
    lhs17_1 = not all(imp(x > 3, x**2 > 9) for x in dom17)
    rhs17_1 = any((x > 3) and (x**2 <= 9) for x in dom17)
    assert lhs17_1 == rhs17_1
    # ทดสอบระดับจุด x ทุกค่าว่า ~(x>3 → x^2>9) == (x>3 ∧ x^2≤9)
    for x in dom17:
        assert (not imp(x > 3, x**2 > 9)) == ((x > 3) and (x**2 <= 9))
    for x in dom17:
        for y in dom17:
            assert (not ((x + y <= 10) or (x * y == 0))) == ((x + y > 10) and (x * y != 0))
    # ตรวจระดับตัวบ่งปริมาณด้วย
    lhs17_2 = not any(all((x + y <= 10) or (x * y == 0) for y in dom17) for x in dom17)
    rhs17_2 = all(any((x + y > 10) and (x * y != 0) for y in dom17) for x in dom17)
    assert lhs17_2 == rhs17_2

    # ข้อ 18: U = {-2, -1, 0, 1, 2}
    U18 = [-2, -1, 0, 1, 2]
    q18_a = all(any(x + y == 0 for y in U18) for x in U18)
    q18_b = any(all(x + y == 0 for x in U18) for y in U18)
    q18_c = any(all(x * y == 0 for y in U18) for x in U18)
    assert (q18_a, q18_b, q18_c) == (True, False, True)

    # ข้อ 19: จำนวนเต็ม k น้อยที่สุดที่ทำให้ ∀x∈R [x^2 - 6x + k > 0] เป็นจริง
    # ค่าต่ำสุดของ x^2 - 6x + k = (x-3)^2 + (k-9) คือ k - 9 > 0 => k > 9 => k_min = 10
    valid_ks = [k for k in range(-20, 30) if ((-6) ** 2 - 4 * 1 * k) < 0]
    assert min(valid_ks) == 10
    assert (3**2 - 6 * 3 + 9) == 0  # k=9 ไม่ผ่านที่ x=3
    assert (3**2 - 6 * 3 + 10) == 1 > 0  # k=10 ผ่านทุก x∈R

    # ข้อ 20: U = {-1, 0, 1, 2}
    U20 = [-1, 0, 1, 2]
    q20_a = imp(all(x**2 >= 0 for x in U20), any(x**2 == 3 for x in U20))
    q20_b = any(x**2 == 4 for x in U20) and all(x + 2 > 0 for x in U20)
    q20_c = iff(all(imp(x**2 == 1, x == 1) for x in U20), any(2 * x - 1 == 0 for x in U20))
    assert (q20_a, q20_b, q20_c) == (False, True, True)

    print("MATH VERIFICATION PASSED: 20/20 problems + 4 worked examples verified!")


# ==============================================================================
# Inline SVG Diagrams (Pastel Pink #E05A9A/#F472B6 & Pastel Sky-Blue #3B9EE3/#38BDF8)
# ==============================================================================
SVG_CONNECTIVES = """
<svg viewBox="0 0 640 86" width="100%" height="84" xmlns="http://www.w3.org/2000/svg" style="display:block;margin:4px 0 8px 0;">
  <!-- Card 1: AND -->
  <rect x="2" y="4" width="150" height="78" rx="11" fill="#EEF8FF" stroke="#BAE0FA" stroke-width="1.5"/>
  <rect x="12" y="12" width="38" height="22" rx="11" fill="#3B9EE3"/>
  <text x="31" y="27" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">∧</text>
  <text x="58" y="27" font-size="12" font-weight="700" fill="#254B73">และ (สาย)</text>
  <text x="77" y="51" text-anchor="middle" font-size="13" font-weight="800" fill="#256BA8">T ∧ T = T</text>
  <text x="77" y="70" text-anchor="middle" font-size="10.5" fill="#475569">กรณีอื่นเป็นเท็จหมด</text>

  <!-- Card 2: OR -->
  <rect x="164" y="4" width="150" height="78" rx="11" fill="#FFF2F8" stroke="#F7C2DA" stroke-width="1.5"/>
  <rect x="174" y="12" width="38" height="22" rx="11" fill="#E05A9A"/>
  <text x="193" y="27" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">∨</text>
  <text x="220" y="27" font-size="12" font-weight="700" fill="#254B73">หรือ (สายชิล)</text>
  <text x="239" y="51" text-anchor="middle" font-size="13" font-weight="800" fill="#BE3B78">F ∨ F = F</text>
  <text x="239" y="70" text-anchor="middle" font-size="10.5" fill="#475569">กรณีอื่นเป็นจริงหมด</text>

  <!-- Card 3: IMPLIES -->
  <rect x="326" y="4" width="150" height="78" rx="11" fill="#EEF8FF" stroke="#BAE0FA" stroke-width="1.5"/>
  <rect x="336" y="12" width="38" height="22" rx="11" fill="#3B9EE3"/>
  <text x="355" y="27" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">→</text>
  <text x="382" y="27" font-size="12" font-weight="700" fill="#254B73">ถ้า…แล้ว</text>
  <text x="401" y="51" text-anchor="middle" font-size="13" font-weight="800" fill="#256BA8">T → F = F</text>
  <text x="401" y="70" text-anchor="middle" font-size="10.5" fill="#475569">ผิดสัญญาแค่กรณีเดียว</text>

  <!-- Card 4: IFF -->
  <rect x="488" y="4" width="150" height="78" rx="11" fill="#FFF2F8" stroke="#F7C2DA" stroke-width="1.5"/>
  <rect x="498" y="12" width="38" height="22" rx="11" fill="#E05A9A"/>
  <text x="517" y="27" text-anchor="middle" font-size="13" font-weight="700" fill="#FFFFFF">↔</text>
  <text x="544" y="27" font-size="12" font-weight="700" fill="#254B73">ก็ต่อเมื่อ</text>
  <text x="563" y="51" text-anchor="middle" font-size="12.5" font-weight="800" fill="#BE3B78">เหมือนกัน = T</text>
  <text x="563" y="70" text-anchor="middle" font-size="10.5" fill="#475569">ต่างกัน = F (ใจตรงกัน)</text>
</svg>
"""

SVG_CONTRADICTION_TREE = """
<svg viewBox="0 0 250 156" width="246" height="154" xmlns="http://www.w3.org/2000/svg" style="display:block;">
  <rect x="2" y="2" width="246" height="152" rx="10" fill="#FFFFFF" stroke="#DCE7F5" stroke-width="1.2"/>
  <!-- Root -->
  <rect x="52" y="10" width="146" height="24" rx="8" fill="#FFF0F6" stroke="#F472B6" stroke-width="1.3"/>
  <text x="125" y="26" text-anchor="middle" font-size="11.5" font-weight="700" fill="#254B73">[(p → q) ∧ p] → q  = F</text>

  <!-- Root branches -->
  <line x1="92" y1="34" x2="66" y2="54" stroke="#3B9EE3" stroke-width="1.5"/>
  <line x1="158" y1="34" x2="188" y2="54" stroke="#E05A9A" stroke-width="1.5"/>

  <!-- Level 2 Left -->
  <rect x="14" y="54" width="114" height="23" rx="7" fill="#EEF8FF" stroke="#38BDF8" stroke-width="1.2"/>
  <text x="71" y="69" text-anchor="middle" font-size="11" font-weight="700" fill="#256BA8">(p → q) ∧ p = T</text>

  <!-- Level 2 Right -->
  <rect x="150" y="54" width="84" height="23" rx="7" fill="#FFF0F6" stroke="#F472B6" stroke-width="1.2"/>
  <text x="192" y="69" text-anchor="middle" font-size="11" font-weight="700" fill="#BE3B78">q = F</text>

  <!-- Level 2 Left branches -->
  <line x1="50" y1="77" x2="45" y2="96" stroke="#3B9EE3" stroke-width="1.4"/>
  <line x1="92" y1="77" x2="112" y2="96" stroke="#3B9EE3" stroke-width="1.4"/>

  <!-- Level 3 -->
  <rect x="12" y="96" width="76" height="22" rx="7" fill="#EEF8FF" stroke="#38BDF8" stroke-width="1.2"/>
  <text x="50" y="111" text-anchor="middle" font-size="10.8" font-weight="700" fill="#256BA8">p → q = T</text>

  <rect x="96" y="96" width="52" height="22" rx="7" fill="#EEF8FF" stroke="#38BDF8" stroke-width="1.2"/>
  <text x="122" y="111" text-anchor="middle" font-size="10.8" font-weight="700" fill="#256BA8">p = T</text>

  <!-- Conflict badge -->
  <rect x="8" y="125" width="234" height="22" rx="8" fill="#E05A9A"/>
  <text x="125" y="139.5" text-anchor="middle" font-size="9.6" font-weight="700" fill="#FFFFFF">p=T, q=F ⇒ T→F = F ⚡ ขัดแย้ง (สัจนิรันดร์)</text>
</svg>
"""

SVG_ARG_FLOW = """
<svg viewBox="0 0 640 88" width="100%" height="86" xmlns="http://www.w3.org/2000/svg" style="display:block;margin:4px 0 8px 0;">
  <!-- Step 1 -->
  <rect x="2" y="10" width="184" height="68" rx="10" fill="#EEF8FF" stroke="#38BDF8" stroke-width="1.5"/>
  <text x="94" y="29" text-anchor="middle" font-size="11.5" font-weight="800" fill="#256BA8">ขั้นที่ 1 : สมมติให้ล่ม (F)</text>
  <text x="94" y="48" text-anchor="middle" font-size="11" fill="#334155">จับ เหตุ 1, 2, … ทุกข้อ = T</text>
  <text x="94" y="65" text-anchor="middle" font-size="11" fill="#BE3B78" font-weight="700">จับ ผลสรุป = F</text>

  <!-- Arrow 1 -->
  <line x1="188" y1="44" x2="212" y2="44" stroke="#A78BFA" stroke-width="2.2"/>
  <polygon points="212,38 222,44 212,50" fill="#A78BFA"/>

  <!-- Step 2 -->
  <rect x="224" y="10" width="174" height="68" rx="10" fill="#FFF2F8" stroke="#F472B6" stroke-width="1.5"/>
  <text x="311" y="29" text-anchor="middle" font-size="11.5" font-weight="800" fill="#BE3B78">ขั้นที่ 2 : ไล่หาค่าตัวแปร</text>
  <text x="311" y="48" text-anchor="middle" font-size="11" fill="#334155">เริ่มจากก้อนที่บังคับค่าชัด</text>
  <text x="311" y="65" text-anchor="middle" font-size="10.8" fill="#475569">(ตัวเดี่ยว, ∧ เป็น T, ∨ เป็น F)</text>

  <!-- Arrows to Outcomes -->
  <line x1="400" y1="32" x2="428" y2="25" stroke="#3B9EE3" stroke-width="2"/>
  <polygon points="426,20 436,24 428,31" fill="#3B9EE3"/>
  <line x1="400" y1="56" x2="428" y2="63" stroke="#E05A9A" stroke-width="2"/>
  <polygon points="428,57 436,64 426,68" fill="#E05A9A"/>

  <!-- Outcome 1: Valid -->
  <rect x="438" y="6" width="198" height="34" rx="9" fill="#3B9EE3"/>
  <text x="537" y="21" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">⚡ เจอขัดแย้ง (ตัวแปรชนกัน)</text>
  <text x="537" y="34" text-anchor="middle" font-size="10.5" fill="#E0F2FE">⇒ การอ้างเหตุผล สมเหตุสมผล</text>

  <!-- Outcome 2: Invalid -->
  <rect x="438" y="48" width="198" height="34" rx="9" fill="#E05A9A"/>
  <text x="537" y="63" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">✓ รอดครบทุกเหตุ ไม่ขัดแย้ง</text>
  <text x="537" y="76" text-anchor="middle" font-size="10.5" fill="#FFE4F0">⇒ การอ้างเหตุผล ไม่สมเหตุสมผล</text>
</svg>
"""

SVG_QUANTIFIERS = """
<svg viewBox="0 0 640 88" width="100%" height="86" xmlns="http://www.w3.org/2000/svg" style="display:block;margin:4px 0 8px 0;">
  <!-- For All -->
  <rect x="2" y="6" width="218" height="76" rx="11" fill="#EEF8FF" stroke="#38BDF8" stroke-width="1.5"/>
  <circle cx="30" cy="30" r="15" fill="#3B9EE3"/>
  <text x="30" y="35" text-anchor="middle" font-size="15" font-weight="800" fill="#FFFFFF">∀x</text>
  <text x="53" y="28" font-size="12" font-weight="800" fill="#254B73">สำหรับทุก x (สาย)</text>
  <text x="53" y="44" font-size="10.2" fill="#256BA8" font-weight="600">ต้องจริงทุกตัวในเซต U</text>
  <text x="111" y="69" text-anchor="middle" font-size="10.5" fill="#475569">⚡ เจอตัวพังแค่ 1 ตัว = เท็จทันที</text>

  <!-- Center Negation Switch -->
  <rect x="234" y="14" width="172" height="60" rx="11" fill="#FAF5FF" stroke="#C4B5FD" stroke-width="1.5"/>
  <text x="320" y="34" text-anchor="middle" font-size="11.5" font-weight="800" fill="#6D28D9">กฎใส่นิเสธ (~)</text>
  <text x="320" y="52" text-anchor="middle" font-size="12" font-weight="800" fill="#BE3B78">∀ ↔ ∃  แล้วแจก ~ เข้าใน</text>
  <text x="320" y="67" text-anchor="middle" font-size="10" fill="#475569">&lt;↔≥   &gt;↔≤   =↔≠</text>

  <!-- Exists -->
  <rect x="420" y="6" width="218" height="76" rx="11" fill="#FFF2F8" stroke="#F472B6" stroke-width="1.5"/>
  <circle cx="448" cy="30" r="15" fill="#E05A9A"/>
  <text x="448" y="35" text-anchor="middle" font-size="15" font-weight="800" fill="#FFFFFF">∃x</text>
  <text x="471" y="28" font-size="12" font-weight="800" fill="#254B73">มี x อย่างน้อย 1 ตัว (สายชิล)</text>
  <text x="471" y="44" font-size="10.2" fill="#BE3B78" font-weight="600">ขอแค่มีตัวช่วยใน U อย่างน้อย 1 ตัว</text>
  <text x="529" y="69" text-anchor="middle" font-size="10.5" fill="#475569">เจอตัวรอดแค่ 1 ตัว = จริงทันที</text>
</svg>
"""


# ==============================================================================
# Chapter Specification
# ==============================================================================
SPEC = {
    "chapter_no": "02",
    "kicker": "คณิตศาสตร์ ม.ปลาย · บทที่ 2",
    "title_main": "ตรรกศาสตร์",
    "title_accent": "(Logic)",
    "subtitle": (
        "สรุปตรรกศาสตร์ ม.ปลาย ครบทั้งประพจน์ ตัวเชื่อม ค่าความจริง สมมูล นิเสธ สัจนิรันดร์ "
        "การอ้างเหตุผล และตัวบ่งปริมาณ (∀, ∃) พร้อมวิธีจำและโจทย์ฝึก 20 ข้อ"
    ),
    "parts": [
        # ======================================================================
        # PART 1: ประพจน์ ตัวเชื่อม ค่าความจริง สมมูล และนิเสธ
        # ======================================================================
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "ประพจน์ ตัวเชื่อม ค่าความจริง สมมูล และนิเสธ",
            "toc_desc": "แยกประพจน์ คีย์ลัด 4 ตัวเชื่อม ต้นไม้หาค่าย้อนกลับ สูตรสมมูล-นิเสธ และสัจนิรันดร์",
            "ex_per_page": 3,
            "theory_pages": [
                # --- P1 Theory Page 1 ---
                {
                    "title": "ประพจน์และตารางค่าความจริงฉบับคีย์ลัด",
                    "toc_title": "ประพจน์และคีย์ลัด 4 ตัวเชื่อม",
                    "toc_desc": "แยกประโยคที่เป็นประพจน์ + คีย์ลัด 1 บรรทัดต่อตัวเชื่อม + หาค่าความจริงย้อนกลับ",
                    "html": f"""
                    <div class="chapter-hero">
                      <span class="ch-tag">ส่วนที่ 1 · หน้า 1/2</span>
                      <h2 class="ch-title">ประพจน์ ตัวเชื่อม และตารางค่าความจริงฉบับคีย์ลัด</h2>
                      <p class="ch-lead">ตรรกศาสตร์ไม่ใช่เรื่องท่องตารางยาวเป็นหางว่าว แค่จำ <b>"กรณีพิเศษตัวละ 1 บรรทัด"</b> ก็ทำโจทย์ได้ทั้งบท</p>
                    </div>

                    <h3 class="sub-h3">1. ประพจน์ (Proposition) คืออะไร?</h3>
                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">เป็นประพจน์ ✓</span>
                        <div class="mr-title">ประโยคบอกเล่าที่บอกได้ชัดว่า "จริง" หรือ "เท็จ"</div>
                        <p>
                          • "7 เป็นจำนวนเฉพาะ" → จริง (T)<br>
                          • "2 + 5 = 9" → เท็จ (F) <i>(ถึงจะผิดก็ยังเป็นประพจน์นะ)</i><br>
                          • "เชียงใหม่อยู่ภาคใต้" → เท็จ (F)
                        </p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">ไม่เป็นประพจน์ ✗</span>
                        <div class="mr-title">ฟันธงจริง/เท็จไม่ได้ หรือติดตัวแปร</div>
                        <p>
                          • คำถาม / คำสั่ง / ขอร้อง / อุทาน (เช่น "กินข้าวหรือยัง?", "ห้ามเสียงดัง")<br>
                          • ประโยคเปิดที่ยังไม่รู้ค่าตัวแปร (เช่น {m("x + 3 = 7")}, "เขาเป็นนักร้อง")<br>
                          • ความเห็นลอยๆ ที่ไม่มีเกณฑ์ชัดเจน
                        </p>
                      </div>
                    </div>

                    <h3 class="sub-h3">2. คีย์ลัดตัวเชื่อม 1 บรรทัด (ไม่ต้องท่องทั้งตาราง)</h3>
                    {SVG_CONNECTIVES}
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th>ตัวเชื่อม</th>
                          <th>ชื่อเรียก</th>
                          <th>คีย์ลัดจำใน 3 วิ</th>
                          <th>ความหมาย</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>{m("~p")}</b></td>
                          <td>นิเสธ (ไม่…)</td>
                          <td><b>กลับด้านตรงข้าม</b></td>
                          <td style="text-align:left;">T กลายเป็น F และ F กลายเป็น T</td>
                        </tr>
                        <tr>
                          <td><b>{m("p ∧ q")}</b></td>
                          <td>และ (And)</td>
                          <td><b>T ∧ T = T</b> เท่านั้น</td>
                          <td style="text-align:left;">แม่บอก "กวาดบ้าน <b>และ</b> ล้างจาน" ต้องทำครบทั้งคู่ถึงรอด</td>
                        </tr>
                        <tr>
                          <td><b>{m("p ∨ q")}</b></td>
                          <td>หรือ (Or)</td>
                          <td><b>F ∨ F = F</b> เท่านั้น</td>
                          <td style="text-align:left;">"ดื่มชา <b>หรือ</b> กาแฟ" แค่มีอย่างใดอย่างหนึ่งก็จริงแล้ว</td>
                        </tr>
                        <tr>
                          <td><b>{m("p → q")}</b></td>
                          <td>ถ้า…แล้ว (If…then)</td>
                          <td><b>T → F = F</b> กรณีเดียว</td>
                          <td style="text-align:left;">สัญญา "ถ้าสอบผ่าน จะเลี้ยงชานม" จะโดนด่าว่าโกหกเฉพาะตอน <b>สอบผ่าน (T) แต่ไม่เลี้ยง (F)</b></td>
                        </tr>
                        <tr>
                          <td><b>{m("p ↔ q")}</b></td>
                          <td>ก็ต่อเมื่อ (Iff)</td>
                          <td><b>เหมือนกัน = T</b></td>
                          <td style="text-align:left;">T↔T หรือ F↔F ได้จริง • ถ้าคนละฝั่ง (T↔F) ได้เท็จ</td>
                        </tr>
                      </tbody>
                    </table>

                    <div class="example-box">
                      <span class="ex-label">ตัวอย่าง 1 · หาค่าความจริงย้อนกลับ (ออกสอบทุกปี)</span>
                      <p class="ex-q">กำหนดให้ {m("(p ∧ ~q) → r")} มีค่าความจริงเป็น <b>เท็จ (F)</b> จงหาค่าความจริงของ {m("(~p ∨ q) ↔ r")}</p>
                      <div class="ex-sol">
                        <b>วิธีคิดแบบแกะปม:</b> ก้อนใหญ่เชื่อมด้วย <b>{m("→")}</b> แล้วได้ <b>F</b> มีทางเดียวเท่านั้นคือ <b>หน้า = T, หลัง = F</b><br>
                        • หลัง = F ⇒ ได้ทันทีว่า <b>{m("r = F")}</b><br>
                        • หน้า = T ⇒ {m("p ∧ ~q = T")} (เชื่อมด้วย "และ" ต้องจริงคู่) ⇒ ได้ <b>{m("p = T")}</b> และ {m("~q = T")} ⇒ <b>{m("q = F")}</b><br>
                        • นำ {m("p = T, q = F, r = F")} ไปแทนในโจทย์: {m("(~T ∨ F) ↔ F = (F ∨ F) ↔ F = F ↔ F = T")}<br>
                        <span class="ans-highlight">ตอบ: มีค่าความจริงเป็น จริง (T)</span>
                      </div>
                    </div>

                    <div class="tip-card">
                      <div class="tip-title">ทริคจำง่ายตอนทำข้อสอบหาค่าย้อนกลับ</div>
                      <p>เจอ <b>{m("→")} เป็น F</b>, <b>{m("∧")} เป็น T</b> หรือ <b>{m("∨")} เป็น F</b> ให้รีบพุ่งชนก่อนเลย เพราะทั้ง 3 ตัวนี้ <b>บังคับค่าทั้งสองฝั่งได้ 100%</b> ไม่มีทางแยกกรณี</p>
                    </div>
                    """,
                },
                # --- P1 Theory Page 2 ---
                {
                    "title": "สมมูล นิเสธ และสัจนิรันดร์",
                    "toc_title": "สูตรสมมูล นิเสธ และวิธีเช็กสัจนิรันดร์",
                    "toc_desc": "สูตรสมมูล-นิเสธที่ออกสอบบ่อย + เทคนิคต้นไม้สมมติเท็จจับผิดสัจนิรันดร์",
                    "html": f"""
                    <div class="chapter-hero">
                      <span class="ch-tag">ส่วนที่ 1 · หน้า 2/2</span>
                      <h2 class="ch-title">สมมูล นิเสธ และสัจนิรันดร์ สูตรเด็ดออกสอบบ่อย</h2>
                      <p class="ch-lead"><b>สมมูล (≡)</b> คือ "หน้าตาต่างกัน แต่ตารางค่าความจริงเหมือนกันทุกบรรทัด" ใช้แปลงร่างประพจน์ให้คิดง่ายขึ้น</p>
                    </div>

                    <h3 class="sub-h3">1. สูตรสมมูล & นิเสธตัวท็อป (จำชุดนี้รอดทั้ง PAT 1 / A-Level)</h3>
                    <div class="two-col">
                      <div class="formula-box" style="margin-bottom:0;">
                        <div class="mr-title" style="margin-top:0;margin-bottom:4px;">กลุ่มสมมูล (ใช้แปลงร่าง)</div>
                        <div class="fb-row">1) <b>เปลี่ยนถ้าแล้ว:</b> {m("p → q ≡ ~p ∨ q")}</div>
                        <div class="fb-row">2) <b>แย้งสลับที่:</b> {m("p → q ≡ ~q → ~p")}</div>
                        <div class="fb-row">3) <b>เปลี่ยนก็ต่อเมื่อ:</b> {m("p ↔ q ≡ (p → q) ∧ (q → p)")}</div>
                        <div class="fb-row">4) <b>กระจาย:</b> {m("p ∧ (q ∨ r) ≡ (p ∧ q) ∨ (p ∧ r)")}</div>
                        <div class="fb-row" style="padding-left:44px;">{m("p ∨ (q ∧ r) ≡ (p ∨ q) ∧ (p ∨ r)")}</div>
                      </div>
                      <div class="formula-box" style="margin-bottom:0;background:linear-gradient(95deg,#FFF2F8 0%,#FAF5FF 100%);border-color:#F5C2DC;">
                        <div class="mr-title" style="margin-top:0;margin-bottom:4px;color:#BE3B78;">กลุ่มนิเสธ (แจก ~ เข้าไป)</div>
                        <div class="fb-row">1) <b>De Morgan:</b> {m("~(p ∧ q) ≡ ~p ∨ ~q")}</div>
                        <div class="fb-row" style="padding-left:68px;">{m("~(p ∨ q) ≡ ~p ∧ ~q")}</div>
                        <div class="fb-row">2) <b>นิเสธถ้าแล้ว:</b> {m("~(p → q) ≡ p ∧ ~q")} <span style="color:#BE3B78;font-weight:700;">★ ออกบ่อยสุด</span></div>
                        <div class="fb-row">3) <b>นิเสธก็ต่อเมื่อ:</b> {m("~(p ↔ q) ≡ ~p ↔ q ≡ p ↔ ~q")}</div>
                        <div class="fb-row">4) <b>นิเสธซ้อน:</b> {m("~(~p) ≡ p")}</div>
                      </div>
                    </div>

                    <div class="warn-strip" style="margin-top:8px;">
                      <b>ระวังโดนหลอก</b> (1) {m("p → q")} <b>ไม่สมมูล</b> กับ {m("q → p")} และไม่สมมูลกับ {m("~p → ~q")} นะ (ต้องสลับที่ <b>พร้อม</b> ใส่ {m("~")} ทั้งคู่ถึงจะสมมูล) &nbsp;
                      (2) นิเสธของ {m("p → q")} คือ {m("p ∧ ~q")} (หน้าจริง <b>และ</b> หลังเท็จ) <b>ไม่ใช่</b> {m("p → ~q")}!
                    </div>

                    <h3 class="sub-h3">2. สัจนิรันดร์ (Tautology) & ประพจน์ขัดแย้ง (Contradiction)</h3>
                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">สัจนิรันดร์</span>
                        <div class="mr-title">เป็นจริง (T) ทุกกรณี 100%</div>
                        <p>ไม่ว่าประพจน์ย่อยจะเป็น T หรือ F คำตอบก็ยังเป็น <b>T เสมอ</b> เช่น {m("p ∨ ~p")} หรือ {m("[(p → q) ∧ p] → q")}</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">ประพจน์ขัดแย้ง</span>
                        <div class="mr-title">เป็นเท็จ (F) ทุกกรณี 100%</div>
                        <p>ไม่มีทางเป็นจริงได้เลยสักกรณี เช่น {m("p ∧ ~p")} หรือ {m("(p → q) ∧ (p ∧ ~q)")}</p>
                      </div>
                    </div>

                    <div class="example-box">
                      <span class="ex-label">ตัวอย่าง 2 · เช็กสัจนิรันดร์ด้วย "วิธีสมมติให้เป็นเท็จ (F)"</span>
                      <p class="ex-q">จงตรวจสอบว่า {m("[(p → q) ∧ p] → q")} เป็นสัจนิรันดร์หรือไม่</p>
                      <div class="ex-split">
                        <div class="ex-split-svg">{SVG_CONTRADICTION_TREE}</div>
                        <div class="ex-split-text">
                          <b>แนวคิด:</b> อยากรู้ว่ามัน "จริงตลอดกาล" ไหม? ให้ลองแกล้งจับมันเป็น <b>เท็จ (F)</b> ดู ถ้าจับเป็น F แล้วเกิดเรื่องขัดแย้งกันเอง แปลว่ามันไม่มีทางเป็น F ได้เลย ⇒ <b>เป็นสัจนิรันดร์</b><br>
                          1) สมมติทั้งก้อนเป็น <b>F</b> ⇒ {m("(p → q) ∧ p = T")} และ <b>{m("q = F")}</b><br>
                          2) ก้อนซ้ายเชื่อมด้วย {m("∧")} ได้ T ⇒ {m("p → q = T")} และ <b>{m("p = T")}</b><br>
                          3) นำ {m("p = T, q = F")} ไปเช็กใน {m("p → q")} ได้ {m("T → F = F")} ชนกับข้อ 2 ที่ต้องเป็น T!<br>
                          <span class="ans-highlight">เกิดข้อขัดแย้ง ⇒ เป็นสัจนิรันดร์ ✓</span>
                        </div>
                      </div>
                    </div>

                    <div class="tip-card">
                      <div class="tip-title">สรุปสั้นๆ วิธีเช็กสัจนิรันดร์ (เมื่อตัวเชื่อมหลักคือ → หรือ ∨)</div>
                      <p><b>สมมติทั้งก้อน = F</b> → ไล่หาค่าตัวแปร → <b>เจอขัดแย้ง = เป็นสัจนิรันดร์</b> | <b>หาชุดค่าความจริงที่ทำให้เป็น F ได้ครบโดยไม่ขัดแย้ง = ไม่เป็นสัจนิรันดร์</b></p>
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 1,
                    "tag": "ประพจน์พื้นฐาน",
                    "body": (
                        "พิจารณาข้อความต่อไปนี้ 4 ข้อความ:<div class='sub-list'>"
                        f"<div>(ก) {m('π')} เป็นจำนวนอตรรกยะ หรือ {m('2<sup>5</sup> = 32')}</div>"
                        "<div>(ข) กรุณาปิดไฟก่อนออกจากห้องเรียน</div>"
                        "<div>(ค) ถ้า 7 เป็นจำนวนเฉพาะ แล้ว 7 เป็นจำนวนคู่</div>"
                        f"<div>(ง) {m('x<sup>2</sup> − 9 = 0')}</div>"
                        "</div>ข้อความใดบ้างที่เป็น <b>ประพจน์</b> และแต่ละประพจน์มีค่าความจริงเป็นอะไร?"
                    ),
                    "short_ans": "(ก) จริง, (ค) เท็จ",
                    "sol_html": (
                        "<div><b>แยกประพจน์ทีละข้อ:</b></div>"
                        "<div>• <b>(ก) เป็นประพจน์:</b> 'π เป็นจำนวนอตรรกยะ' (T) เชื่อม 'หรือ' กับ '2<sup>5</sup> = 32' (T) ได้ T ∨ T = <b>จริง (T)</b></div>"
                        "<div>• <b>(ข) ไม่เป็นประพจน์:</b> เป็นประโยคขอร้อง/คำสั่ง บอกไม่ได้ว่าจริงหรือเท็จ</div>"
                        "<div>• <b>(ค) เป็นประพจน์:</b> '7 เป็นจำนวนเฉพาะ' (T) เชื่อม 'ถ้า…แล้ว' กับ '7 เป็นจำนวนคู่' (F) ได้ T → F = <b>เท็จ (F)</b></div>"
                        "<div>• <b>(ง) ไม่เป็นประพจน์:</b> เป็นประโยคเปิด เพราะยังไม่ทราบค่าตัวแปร x</div>"
                    ),
                },
                {
                    "num": 2,
                    "tag": "หาค่าความจริง",
                    "body": (
                        f"กำหนดให้ {m('p, q')} มีค่าความจริงเป็น <b>จริง (T)</b> และ {m('r, s')} มีค่าความจริงเป็น <b>เท็จ (F)</b> "
                        "จงหาค่าความจริงของประพจน์ต่อไปนี้<div class='sub-list'>"
                        f"<div>1) {m('(p ∧ ~r) → (q ↔ s)')}</div>"
                        f"<div>2) {m('(~q ∨ ~r) ↔ (~p → s)')}</div>"
                        "</div>"
                    ),
                    "short_ans": "1) เท็จ, 2) จริง",
                    "sol_html": (
                        "<div>แทนค่า p = T, q = T, r = F, s = F (ดังนั้น ~p = F, ~q = F, ~r = T):</div>"
                        "<div>• <b>ข้อ 1)</b> (T ∧ T) → (T ↔ F) = T → F = <b>เท็จ (F)</b></div>"
                        "<div>• <b>ข้อ 2)</b> (F ∨ T) ↔ (F → F) = T ↔ T = <b>จริง (T)</b> <i>(ระวัง: F → F ได้ T นะ เพราะไม่ได้ผิดสัญญา)</i></div>"
                    ),
                },
                {
                    "num": 3,
                    "tag": "หาค่าย้อนกลับ",
                    "body": (
                        f"กำหนดให้ประพจน์ {m('[(p ∧ ~q) ∨ r] → (~p ∨ s)')} มีค่าความจริงเป็น <b>เท็จ (F)</b> "
                        f"และทราบว่า {m('r')} มีค่าความจริงเป็น <b>เท็จ (F)</b><br>"
                        f"จงหาค่าความจริงของ {m('(q → s) ∧ (p ↔ ~r)')}"
                    ),
                    "short_ans": "จริง (T)",
                    "sol_html": (
                        "<div><b>ขั้นที่ 1 แกะค่าย้อนกลับ:</b> ก้อนใหญ่เชื่อมด้วย → ได้ F ⇒ หน้า = T, หลัง = F</div>"
                        "<div>• หลัง = F: ~p ∨ s = F (เชื่อม 'หรือ' เป็น F ต้องเท็จคู่) ⇒ ~p = F (ได้ <b>p = T</b>) และ <b>s = F</b></div>"
                        "<div>• หน้า = T: (p ∧ ~q) ∨ r = T แต่โจทย์ให้ <b>r = F</b> ⇒ บังคับ p ∧ ~q = T ⇒ ~q = T (ได้ <b>q = F</b>)</div>"
                        "<div><b>ขั้นที่ 2 แทนค่า:</b> (q → s) ∧ (p ↔ ~r) = (F → F) ∧ (T ↔ T) = T ∧ T = <b>จริง (T)</b></div>"
                    ),
                },
                {
                    "num": 4,
                    "tag": "แนวข้อสอบ · คิดไว",
                    "body": (
                        f"กำหนดให้ประพจน์ {m('(p → q) → r')} มีค่าความจริงเป็น <b>เท็จ (F)</b> "
                        f"(โดยไม่ทราบค่าความจริงแน่นอนของ {m('p, q')} และให้ {m('s')} เป็นประพจน์ใดๆ)<br>"
                        f"จงหาค่าความจริงของประพจน์ {m('(p ∧ ~q) ∨ (r ∧ s)')}"
                    ),
                    "short_ans": "เท็จ (F)",
                    "sol_html": (
                        "<div><b>แกะเงื่อนไขจากโจทย์:</b> (p → q) → r = F บังคับได้ 2 ก้อนทันที คือ <b>p → q = T</b> และ <b>r = F</b></div>"
                        "<div>• ก้อนแรก p ∧ ~q คือนิเสธของ (p → q) พอดี ในเมื่อ p → q = T นิเสธของมันจึงเป็น <b>F</b> เสมอ</div>"
                        "<div>• ก้อนหลัง r ∧ s = F ∧ s = F เสมอ ไม่ว่า s จะเป็นอะไรก็ตาม</div>"
                        "<div>• รวมกันได้ F ∨ F = <b>เท็จ (F)</b> <i>(ทริค: ไม่ต้องรู้ค่า p, q, s ทุกตัวก็ตอบได้)</i></div>"
                    ),
                },
                {
                    "num": 5,
                    "tag": "นิเสธประพจน์",
                    "body": (
                        f"จงหานิเสธของประพจน์ {m('(~p ∨ q) → (~q ∨ r)')} "
                        f"ในรูปอย่างง่ายที่สุดที่ไม่มีเครื่องหมาย {m('→')}"
                    ),
                    "short_ans": m("q ∧ ~r"),
                    "sol_html": (
                        "<div>ใช้สูตรนิเสธถ้าแล้ว ~(A → B) ≡ A ∧ ~B แล้วกระจาย De Morgan:</div>"
                        "<div>• ~[(~p ∨ q) → (~q ∨ r)] ≡ (~p ∨ q) ∧ ~(~q ∨ r) ≡ (~p ∨ q) ∧ (q ∧ ~r)</div>"
                        "<div>• สังเกตส่วน (~p ∨ q) ∧ q: ถ้า q = T ได้ T ∧ T = T, ถ้า q = F ได้ (…) ∧ F = F (กฎดูดกลืน ≡ q)</div>"
                        "<div>• ดังนั้นนิเสธอย่างง่ายที่สุดคือ <b>q ∧ ~r</b></div>"
                    ),
                },
                {
                    "num": 6,
                    "tag": "ตรวจสอบสมมูล",
                    "body": (
                        f"พิจารณาประพจน์ต่อไปนี้ ข้อใดบ้างที่ <b>สมมูล</b> กับ {m('(p ∧ q) → r')}<div class='data-grid'>"
                        f"<div>(ก) {m('p → (q → r)')}</div>"
                        f"<div>(ข) {m('(p → r) ∨ (q → r)')}</div>"
                        f"<div>(ค) {m('(p → r) ∧ (q → r)')}</div>"
                        f"<div>(ง) {m('~r → (~p ∨ ~q)')}</div>"
                        "</div>"
                    ),
                    "short_ans": "(ก), (ข), (ง)",
                    "sol_html": (
                        "<div><b>แปลงตัวตั้งก่อน:</b> (p ∧ q) → r ≡ ~(p ∧ q) ∨ r ≡ ~p ∨ ~q ∨ r</div>"
                        "<div>• <b>(ก)</b> p → (q → r) ≡ ~p ∨ (~q ∨ r) ≡ ~p ∨ ~q ∨ r → <b>สมมูล ✓</b></div>"
                        "<div>• <b>(ข)</b> (p → r) ∨ (q → r) ≡ (~p ∨ r) ∨ (~q ∨ r) ≡ ~p ∨ ~q ∨ r → <b>สมมูล ✓</b></div>"
                        "<div>• <b>(ค)</b> (p → r) ∧ (q → r) ≡ (~p ∨ r) ∧ (~q ∨ r) ≡ (~p ∧ ~q) ∨ r ≡ (p ∨ q) → r → <b>ไม่สมมูล ✗</b></div>"
                        "<div>• <b>(ง)</b> แย้งสลับที่ของตัวตั้ง: ~r → ~(p ∧ q) ≡ ~r → (~p ∨ ~q) → <b>สมมูล ✓</b></div>"
                    ),
                },
                {
                    "num": 7,
                    "tag": "สมมูล-นิเสธภาษาไทย",
                    "body": (
                        "พิจารณาข้อความ: <i>\"ถ้ามินนี่อ่านหนังสือครบและนอนหลับเพียงพอ แล้วเธอจะสอบผ่าน\"</i><br>"
                        f"(กำหนด {m('p')}: อ่านหนังสือครบ, {m('q')}: นอนหลับเพียงพอ, {m('r')}: สอบผ่าน)<div class='sub-list'>"
                        "<div>1) จงเขียนข้อความที่ <b>สมมูล</b> ในรูปแย้งสลับที่ (\"ถ้า…แล้ว…\")</div>"
                        "<div>2) จงเขียน <b>นิเสธ</b> ของข้อความนี้เป็นประโยคภาษาไทย</div>"
                        "</div>"
                    ),
                    "short_ans": f"1) {m('~r→(~p∨~q)')}, 2) {m('p∧q∧~r')}",
                    "sol_html": (
                        "<div>ข้อความเดิมเขียนเป็นสัญลักษณ์ได้ (p ∧ q) → r</div>"
                        "<div>• <b>1) แย้งสลับที่:</b> ~r → ~(p ∧ q) ≡ ~r → (~p ∨ ~q) → <b>\"ถ้ามินนี่สอบไม่ผ่าน แล้วเธออ่านหนังสือไม่ครบหรือนอนหลับไม่เพียงพอ\"</b> <i>(ระวัง 'และ' ต้องเปลี่ยนเป็น 'หรือ' ด้วย De Morgan)</i></div>"
                        "<div>• <b>2) นิเสธ:</b> ~[(p ∧ q) → r] ≡ p ∧ q ∧ ~r → <b>\"มินนี่อ่านหนังสือครบและนอนหลับเพียงพอ แต่มินนี่สอบไม่ผ่าน\"</b></div>"
                    ),
                },
                {
                    "num": 8,
                    "tag": "ตรวจสอบสัจนิรันดร์",
                    "body": (
                        "ประพจน์ต่อไปนี้ มีกี่ข้อที่เป็น <b>สัจนิรันดร์</b> (ระบุด้วยว่าข้อใดเป็นบ้าง)<div class='data-grid'>"
                        f"<div>(ก) {m('[(p → q) ∧ ~q] → ~p')}</div>"
                        f"<div>(ข) {m('[(p → q) ∧ q] → p')}</div>"
                        f"<div>(ค) {m('[(p ∨ q) ∧ ~p] → q')}</div>"
                        f"<div>(ง) {m('(p → q) → (~p → ~q)')}</div>"
                        "</div>"
                    ),
                    "short_ans": "2 ข้อ: (ก), (ค)",
                    "sol_html": (
                        "<div>เช็กทีละข้อด้วยวิธี <b>สมมติให้เป็นเท็จ (F)</b>:</div>"
                        "<div>• <b>(ก) เป็นสัจนิรันดร์:</b> สมมติ = F ⇒ ~p = F (p = T), ~q = T (q = F), p → q = T แต่ T → F = F ขัดแย้ง</div>"
                        "<div>• <b>(ข) ไม่เป็น:</b> ลอง p = F, q = T จะได้ [(F → T) ∧ T] → F = T → F = F (หาตัวค้านได้)</div>"
                        "<div>• <b>(ค) เป็นสัจนิรันดร์:</b> สมมติ = F ⇒ q = F, ~p = T (p = F), p ∨ q = T แต่ F ∨ F = F ขัดแย้ง</div>"
                        "<div>• <b>(ง) ไม่เป็น:</b> ลอง p = F, q = T จะได้ (F → T) → (T → F) = T → F = F</div>"
                    ),
                },
                {
                    "num": 9,
                    "tag": "สัจนิรันดร์ vs ขัดแย้ง",
                    "body": (
                        f"พิจารณาประพจน์ {m('A')} และ {m('B')} ต่อไปนี้<div class='sub-list'>"
                        f"<div>{m('A : (p → q) ∧ (p ∧ ~q)')}</div>"
                        f"<div>{m('B : (p ↔ q) ∨ (p ↔ ~q)')}</div>"
                        "</div>จงตรวจสอบว่าแต่ละข้อเป็น <b>สัจนิรันดร์</b>, <b>ประพจน์ขัดแย้ง</b> หรือ <b>ไม่เป็นทั้งสองอย่าง</b>"
                    ),
                    "short_ans": "A ขัดแย้ง, B สัจนิรันดร์",
                    "sol_html": (
                        "<div>• <b>พิจารณา A:</b> สังเกตว่า p ∧ ~q ≡ ~(p → q) ดังนั้น A อยู่ในรูป X ∧ ~X ซึ่งไม่มีทางเป็นจริงคู่ได้เลย ⇒ เป็นเท็จทุกกรณี ⇒ <b>ประพจน์ขัดแย้ง</b></div>"
                        "<div>• <b>พิจารณา B:</b> สังเกตว่า p ↔ ~q ≡ ~(p ↔ q) ดังนั้น B อยู่ในรูป Y ∨ ~Y (ไม่ว่า p, q จะเหมือนหรือต่างกัน ต้องมีฝั่งใดฝั่งหนึ่งเป็น T เสมอ) ⇒ เป็นจริงทุกกรณี ⇒ <b>สัจนิรันดร์</b></div>"
                    ),
                },
                {
                    "num": 10,
                    "tag": "แนว A-Level · นับกรณี",
                    "body": (
                        f"กำหนดให้ประพจน์ {m('S')} ซึ่งประกอบด้วยประพจน์ย่อย {m('p, q, r')} คือ<br>"
                        f"<div style='text-align:center;margin:6px 0;font-weight:700;'>{m('S ≡ [(p ∨ q) → r] ∧ (~p ∨ r)')}</div>"
                        f"จากตารางค่าความจริงทั้งหมด {m('2<sup>3</sup> = 8')} กรณี มีกี่กรณีที่ทำให้ {m('S')} มีค่าความจริงเป็น <b>จริง (T)</b>?"
                    ),
                    "short_ans": "5 กรณี",
                    "sol_html": (
                        "<div><b>วิธีแยกกรณีตาม r (ไวมาก ไม่ต้องตีตาราง 8 บรรทัด):</b></div>"
                        "<div>• <b>กรณีที่ 1 (r = T):</b> ทั้ง (p ∨ q) → T และ ~p ∨ T เป็น <b>T เสมอ</b> ไม่ว่า p, q จะเป็นอะไร ⇒ ได้ 2 × 2 = <b>4 กรณี</b></div>"
                        "<div>• <b>กรณีที่ 2 (r = F):</b> วงเล็บแรก (p ∨ q) → F จะเป็น T เมื่อ p ∨ q = F เท่านั้น ⇒ บังคับ <b>p = F, q = F</b> เช็กวงเล็บหลัง ~F ∨ F = T (ผ่าน) ⇒ ได้อีก <b>1 กรณี</b> คือ (F, F, F)</div>"
                        "<div>• รวมกรณีที่ทำให้ S เป็นจริงทั้งหมด = <b>4 + 1 = 5 กรณี</b></div>"
                    ),
                },
            ],
        },
        # ======================================================================
        # PART 2: การอ้างเหตุผล และตัวบ่งปริมาณ (∀, ∃)
        # ======================================================================
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "การอ้างเหตุผล และตัวบ่งปริมาณ (∀, ∃)",
            "toc_desc": "เช็กอ้างเหตุผลแบบสมมติเท็จ + ประโยคเปิด + นิเสธและค่าความจริงของ ∀x, ∃x",
            "ex_per_page": 3,
            "theory_pages": [
                # --- P2 Theory Page 1 ---
                {
                    "title": "การอ้างเหตุผล (Arguments)",
                    "toc_title": "การอ้างเหตุผลและวิธีเช็กแบบสมมติเท็จ",
                    "toc_desc": "นิยามความสมเหตุสมผล + 3 สเต็ปจับผิด + กฎยอดฮิตที่ควรรู้จัก",
                    "html": f"""
                    <div class="chapter-hero">
                      <span class="ch-tag">ส่วนที่ 2 · หน้า 1/2</span>
                      <h2 class="ch-title">การอ้างเหตุผล เช็กความสมเหตุสมผลให้ใน 30 วิ</h2>
                      <p class="ch-lead">การอ้างเหตุผลประกอบด้วย <b>เหตุ</b> ({m("P<sub>1</sub>, P<sub>2</sub>, …, P<sub>n</sub>")}) และ <b>ผลสรุป</b> ({m("C")}) จะ<b>สมเหตุสมผล</b>ก็ต่อเมื่อ {m("(P<sub>1</sub> ∧ P<sub>2</sub> ∧ … ∧ P<sub>n</sub>) → C")} เป็นสัจนิรันดร์</p>
                    </div>

                    <h3 class="sub-h3">1. แผนผัง 3 สเต็ปจับผิดการอ้างเหตุผล (ไม่ต้องท่องชื่อกฎก็ทำได้ทุกข้อ)</h3>
                    {SVG_ARG_FLOW}

                    <h3 class="sub-h3">2. รูปแบบการอ้างเหตุผลยอดฮิต vs หลุมพรางที่ออกสอบบ่อย</h3>
                    <div class="two-col">
                      <div class="mini-rule">
                        <span class="mr-badge">สมเหตุสมผล ✓ (จำไว้ใช้ไว)</span>
                        <div class="mr-title">4 กฎทองของการสรุปผล</div>
                        <p>
                          • {m("p → q")} และ {m("p")} <b>∴ {m("q")}</b> (ตัดหน้า)<br>
                          • {m("p → q")} และ {m("~q")} <b>∴ {m("~p")}</b> (ตัดหลังแบบใส่นิเสธ)<br>
                          • {m("p → q")} และ {m("q → r")} <b>∴ {m("p → r")}</b> (เชื่อมลูกโซ่)<br>
                          • {m("p ∨ q")} และ {m("~p")} <b>∴ {m("q")}</b> (ตัดตัวเลือกทิ้ง)
                        </p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">หลุมพราง ✗ (ไม่สมเหตุสมผล)</span>
                        <div class="mr-title">2 แพทเทิร์นลวงที่เด็กตอบผิดบ่อยสุด</div>
                        <p>
                          • {m("p → q")} และ {m("q")} สรุป {m("p")} → <b>ผิด</b><br>
                          <i>(ฝนตก→ถนนเปียก, เห็นถนนเปียก ไม่ได้แปลว่าฝนตก อาจมีคนรดน้ำต้นไม้)</i><br>
                          • {m("p → q")} และ {m("~p")} สรุป {m("~q")} → <b>ผิด</b><br>
                          <i>(ฝนไม่ตก ไม่ได้แปลว่าถนนจะไม่เปียก)</i>
                        </p>
                      </div>
                    </div>

                    <div class="example-box">
                      <span class="ex-label">ตัวอย่าง 3 · ตรวจสอบการอ้างเหตุผลด้วยวิธีสมมติเท็จ</span>
                      <p class="ex-q">
                        <b>เหตุ 1)</b> {m("p → q")} &nbsp;&nbsp; <b>เหตุ 2)</b> {m("~q ∨ r")} &nbsp;&nbsp; <b>เหตุ 3)</b> {m("~r")} &nbsp;&nbsp;|&nbsp;&nbsp; <b>ผล:</b> {m("~p")}
                      </p>
                      <div class="ex-sol">
                        <b>ขั้นที่ 1:</b> จับ <b>เหตุ 1, 2, 3 = T</b> และจับ <b>ผล ({m("~p")}) = F</b><br>
                        <b>ขั้นที่ 2:</b> ไล่จากตัวเดี่ยวที่บังคับค่าชัดที่สุดก่อน<br>
                        • จาก ผล {m("~p = F")} ⇒ ได้ <b>{m("p = T")}</b> &nbsp;|&nbsp; จาก เหตุ 3 {m("~r = T")} ⇒ ได้ <b>{m("r = F")}</b><br>
                        • แทน {m("p = T")} ในเหตุ 1 ({m("p → q = T")}) ⇒ {m("T → q = T")} บังคับให้ <b>{m("q = T")}</b><br>
                        • แทน {m("q = T, r = F")} ในเหตุ 2 ({m("~q ∨ r")}) ⇒ ได้ {m("F ∨ F = F")} ชนกับเหตุ 2 ที่ต้องเป็น T!<br>
                        <span class="ans-highlight">เกิดข้อขัดแย้ง ⇒ การอ้างเหตุผลนี้ สมเหตุสมผล ✓</span>
                      </div>
                    </div>

                    <div class="warn-strip">
                      <b>ระวังโดนหลอก</b> คำว่า <b>"สมเหตุสมผล"</b> ดูแค่ <i>โครงสร้างตรรกะ</i> ไม่ได้ดูว่าข้อเท็จจริงในโลกจริงถูกไหม แม้เหตุจะฟังดูเพี้ยน (เช่น "ถ้าแมวบินได้ แล้ว 1+1=5") แต่ถ้าโครงสร้างสรุปผลไม่มีทางผิดพลาดเลย ก็ถือว่า <b>สมเหตุสมผล</b>
                    </div>
                    """,
                },
                # --- P2 Theory Page 2 ---
                {
                    "title": "ตัวบ่งปริมาณ (∀, ∃) และนิเสธประโยคเปิด",
                    "toc_title": "ตัวบ่งปริมาณ ∀, ∃ นิเสธ และ 2 ตัวแปร",
                    "toc_desc": "วิธีเช็กค่าความจริง ∀x, ∃x + กฎนิเสธอสมการ + ลำดับตัวบ่งปริมาณ 2 ตัวแปร",
                    "html": f"""
                    <div class="chapter-hero">
                      <span class="ch-tag">ส่วนที่ 2 · หน้า 2/2</span>
                      <h2 class="ch-title">ประโยคเปิด ตัวบ่งปริมาณ ({m("∀, ∃")}) และนิเสธ</h2>
                      <p class="ch-lead">ประโยคเปิด (เช่น {m("x > 5")}) ยังไม่เป็นประพจน์ แต่พอเติม <b>ตัวบ่งปริมาณ</b> และกำหนด <b>เอกภพสัมพัทธ์ ({m("U")})</b> ปุ๊บ จะกลายเป็นประพจน์ทันที</p>
                    </div>

                    <h3 class="sub-h3">1. รู้จัก {m("∀")} vs {m("∃")} และสวิตช์นิเสธ</h3>
                    {SVG_QUANTIFIERS}

                    <div class="two-col">
                      <div class="formula-box" style="margin-bottom:0;">
                        <div class="mr-title" style="margin-top:0;margin-bottom:4px;">สูตรนิเสธตัวบ่งปริมาณ</div>
                        <div class="fb-row">• {m("~∀x [P(x)] ≡ ∃x [~P(x)]")}</div>
                        <div class="fb-row">• {m("~∃x [P(x)] ≡ ∀x [~P(x)]")}</div>
                        <div class="fb-row">• {m("~∀x∃y [P(x,y)] ≡ ∃x∀y [~P(x,y)]")}</div>
                        <div class="fb-row" style="font-size:11.6px;color:#BE3B78;"><b>อย่าลืมกลับอสมการ:</b> {m("< ↔ ≥")}, {m("> ↔ ≤")}, {m("= ↔ ≠")}</div>
                      </div>
                      <div class="formula-box" style="margin-bottom:0;background:linear-gradient(95deg,#FFF2F8 0%,#EEF8FF 100%);">
                        <div class="mr-title" style="margin-top:0;margin-bottom:4px;">2 ตัวแปร: ลำดับต่าง = ความหมายเปลี่ยน</div>
                        <div class="fb-row">• <b>{m("∀x ∃y [P(x,y)]")}</b>: หยิบ {m("x")} มาก่อน → แล้วค่อยเลือก {m("y")} <b>ปรับตาม {m("x")} ได้</b></div>
                        <div class="fb-row">• <b>{m("∃y ∀x [P(x,y)]")}</b>: ต้องล็อก <b>{m("y")} ตัวเดียว</b> ที่รับมือ {m("x")} ได้ทุกตัว</div>
                        <div class="fb-row" style="font-size:11.4px;color:#256BA8;"><i>เทียบง่ายๆ: "ทุกคนมีวันเกิดของตัวเอง" (∀x∃y จริง) ≠ "มีวันเดียวที่เป็นวันเกิดของทุกคน" (∃y∀x เท็จ)</i></div>
                      </div>
                    </div>

                    <div class="example-box" style="margin-top:8px;">
                      <span class="ex-label">ตัวอย่าง 4 · เช็กค่าความจริง 2 ตัวแปร & หานิเสธ</span>
                      <p class="ex-q">
                        1) กำหนด {m("U = {−1, 0, 1}")} จงหาค่าความจริงของ {m("∀x ∃y [x + y = 0]")} <br>
                        2) จงหานิเสธของ {m("∀x [x ≥ 2 → x<sup>2</sup> ≥ 4]")} ในรูปไม่มี {m("→")}
                      </p>
                      <div class="ex-sol">
                        • <b>ข้อ 1)</b> ลองหยิบ {m("x")} ทีละตัวแล้วหา {m("y ∈ U")} ที่บวกกันได้ 0: ถ้า {m("x = −1")} เลือก {m("y = 1")}, ถ้า {m("x = 0")} เลือก {m("y = 0")}, ถ้า {m("x = 1")} เลือก {m("y = −1")} — หาคู่ได้ครบทุกตัว ⇒ <span class="ans-highlight">จริง (T)</span><br>
                        • <b>ข้อ 2)</b> สลับ {m("∀")} เป็น {m("∃")} แล้วใช้นิเสธถ้าแล้ว {m("~(A → B) ≡ A ∧ ~B")}:<br>
                        &nbsp;&nbsp;{m("~∀x [x ≥ 2 → x<sup>2</sup> ≥ 4] ≡ ∃x [x ≥ 2 ∧ ~(x<sup>2</sup> ≥ 4)]")} ⇒ <span class="ans-highlight">{m("∃x [x ≥ 2 ∧ x<sup>2</sup> < 4]")}</span>
                      </div>
                    </div>

                    <div class="warn-strip">
                      <b>ระวังโดนหลอก 2 จุดใหญ่</b> (1) เช็ก <b>เอกภพสัมพัทธ์ {m("U")}</b> ทุกครั้ง ({m("R")} กับ {m("Z")} หรือเซตจำกัดให้คำตอบต่างกันได้) &nbsp;
                      (2) ในประโยค {m("∀x [P(x) → Q(x)]")} ถ้าบางตัวทำให้ {m("P(x)")} เป็นเท็จ (F) จะได้ {m("F → … = T")} <b>ถือว่าผ่านนะ</b> (เช็กตัวค้านเฉพาะตัวที่ทำให้หน้าจริงแต่หลังเท็จ)
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 11,
                    "tag": "อ้างเหตุผล · พื้นฐาน",
                    "body": (
                        "จงตรวจสอบว่าการอ้างเหตุผลต่อไปนี้ <b>สมเหตุสมผล</b> หรือ <b>ไม่สมเหตุสมผล</b><div class='sub-list'>"
                        f"<div><b>เหตุ 1)</b> {m('p → (q ∨ r)')}</div>"
                        f"<div><b>เหตุ 2)</b> {m('~q ∧ ~r')}</div>"
                        f"<div><b>เหตุ 3)</b> {m('~p → s')}</div>"
                        f"<div><b>ผล:</b> {m('s')}</div>"
                        "</div>"
                    ),
                    "short_ans": "สมเหตุสมผล",
                    "sol_html": (
                        "<div><b>ใช้วิธีสมมติเท็จ:</b> จับ เหตุ 1, 2, 3 = T และจับ ผล <b>s = F</b></div>"
                        "<div>• จากเหตุ 3 (~p → s = T) เมื่อ s = F บังคับให้ ~p = F ⇒ <b>p = T</b></div>"
                        "<div>• จากเหตุ 2 (~q ∧ ~r = T) ต้องจริงคู่ ⇒ ~q = T, ~r = T ⇒ <b>q = F, r = F</b></div>"
                        "<div>• แทนลงในเหตุ 1 (p → (q ∨ r)): ได้ T → (F ∨ F) = T → F = F ⚡ <b>ขัดแย้งกับเหตุ 1 ที่ต้องเป็น T!</b> ⇒ <b>สมเหตุสมผล</b></div>"
                    ),
                },
                {
                    "num": 12,
                    "tag": "อ้างเหตุผล · หาตัวค้าน",
                    "body": (
                        "จงตรวจสอบว่าการอ้างเหตุผลต่อไปนี้ <b>สมเหตุสมผล</b> หรือ <b>ไม่สมเหตุสมผล</b> "
                        f"(หากไม่สมเหตุสมผล ให้ระบุค่าความจริงของ {m('p, q, r')} ที่เป็นตัวอย่างค้าน)<div class='sub-list'>"
                        f"<div><b>เหตุ 1)</b> {m('p → q')} &nbsp;&nbsp;&nbsp; <b>เหตุ 2)</b> {m('q ∨ r')} &nbsp;&nbsp;&nbsp; <b>เหตุ 3)</b> {m('~r')}</div>"
                        f"<div><b>ผล:</b> {m('p')}</div>"
                        "</div>"
                    ),
                    "short_ans": "ไม่สมเหตุสมผล",
                    "sol_html": (
                        "<div><b>ใช้วิธีสมมติเท็จ:</b> จับ เหตุ 1, 2, 3 = T และจับ ผล <b>p = F</b></div>"
                        "<div>• จากเหตุ 3 (~r = T) ⇒ ได้ <b>r = F</b> &nbsp;|&nbsp; แทนในเหตุ 2 (q ∨ F = T) ⇒ บังคับให้ <b>q = T</b></div>"
                        "<div>• เช็กเหตุ 1 (p → q): แทน p = F, q = T ได้ F → T = T ✓ <b>ไม่ขัดแย้งเลย รอดครบทุกเหตุ</b></div>"
                        "<div>• สรุป: <b>ไม่สมเหตุสมผล</b> (ตัวอย่างค้านคือ p = F, q = T, r = F)</div>"
                    ),
                },
                {
                    "num": 13,
                    "tag": "แนว A-Level · หาผลสรุป",
                    "body": (
                        "กำหนดเหตุ 3 ข้อ ดังนี้:<div class='sub-list'>"
                        f"<div><b>เหตุ 1)</b> {m('~p ∨ q')} &nbsp;&nbsp;&nbsp; <b>เหตุ 2)</b> {m('q → ~r')} &nbsp;&nbsp;&nbsp; <b>เหตุ 3)</b> {m('r ∨ s')}</div>"
                        "</div>ผลสรุปข้อใดบ้างที่ทำให้การอ้างเหตุผล <b>สมเหตุสมผล</b>?<div class='sub-list'>"
                        f"<div>(ก) {m('p → s')} &nbsp;&nbsp;&nbsp;&nbsp; (ข) {m('~s → ~p')} &nbsp;&nbsp;&nbsp;&nbsp; (ค) {m('s → p')}</div>"
                        "</div>"
                    ),
                    "short_ans": "(ก) และ (ข)",
                    "sol_html": (
                        "<div><b>ทริคแปลงทุกเหตุเป็นลูกโซ่ 'ถ้า…แล้ว':</b> เหตุ 1: p → q | เหตุ 2: q → ~r | เหตุ 3: ~r → s</div>"
                        "<div>• เชื่อมลูกโซ่: p → q → ~r → s สรุปได้ทันทีว่า <b>p → s</b> → <b>(ก) สมเหตุสมผล ✓</b></div>"
                        "<div>• <b>(ข)</b> ~s → ~p เป็นแย้งสลับที่ของ p → s (สมมูลกัน 100%) → <b>สมเหตุสมผล ✓</b></div>"
                        "<div>• <b>(ค)</b> s → p <b>ไม่สมเหตุสมผล ✗</b> (ตัวอย่างค้าน: p = F, q = F, r = F, s = T ทำให้เหตุทั้ง 3 จริง แต่ s → p = F)</div>"
                    ),
                },
                {
                    "num": 14,
                    "tag": "อ้างเหตุผล · ภาษาไทย",
                    "body": (
                        "พิจารณาข้อความการอ้างเหตุผลต่อไปนี้:<div class='sub-list'>"
                        "<div><b>เหตุ 1)</b> ถ้าน้ำหวานซ้อมเปียโนทุกวัน แล้วเธอจะได้ขึ้นแสดงคอนเสิร์ต</div>"
                        "<div><b>เหตุ 2)</b> ถ้าน้ำหวานไม่ได้ขึ้นแสดงคอนเสิร์ต แล้วเธอจะไปเที่ยวเชียงใหม่</div>"
                        "<div><b>เหตุ 3)</b> น้ำหวานไม่ได้ไปเที่ยวเชียงใหม่</div>"
                        "<div><b>ผล:</b> น้ำหวานซ้อมเปียโนทุกวัน</div>"
                        "</div>การอ้างเหตุผลนี้ <b>สมเหตุสมผล</b> หรือ <b>ไม่สมเหตุสมผล</b>?"
                    ),
                    "short_ans": "ไม่สมเหตุสมผล",
                    "sol_html": (
                        "<div>กำหนด p: ซ้อมเปียโนทุกวัน, q: ขึ้นแสดงคอนเสิร์ต, r: เที่ยวเชียงใหม่ → เหตุ: p → q, ~q → r, ~r | ผล: p</div>"
                        "<div>• สมมติเท็จ: จับเหตุ 1, 2, 3 = T และผล <b>p = F</b></div>"
                        "<div>• จากเหตุ 3 (~r = T) ⇒ r = F → แทนในเหตุ 2 (~q → F = T) ⇒ ~q = F ⇒ <b>q = T</b></div>"
                        "<div>• เช็กเหตุ 1 (p → q): ได้ F → T = T ไม่ขัดแย้ง ⇒ <b>ไม่สมเหตุสมผล</b> <i>(สรุปได้แค่ว่า 'ขึ้นแสดง' ไม่ได้แปลว่า 'ซ้อมทุกวัน'!)</i></div>"
                    ),
                },
                {
                    "num": 15,
                    "tag": "ตัวบ่งปริมาณ · เซตจำกัด",
                    "body": (
                        f"กำหนดเอกภพสัมพัทธ์ {m('U = {−2, −1, 0, 1, 2}')} จงหาค่าความจริงของประโยคต่อไปนี้<div class='sub-list'>"
                        f"<div>(ก) {m('∀x [x<sup>2</sup> ≥ x]')}</div>"
                        f"<div>(ข) {m('∃x [x<sup>2</sup> + x = 6]')}</div>"
                        f"<div>(ค) {m('∀x [x > 0 → x<sup>2</sup> > 1]')}</div>"
                        "</div>"
                    ),
                    "short_ans": "(ก) T, (ข) T, (ค) F",
                    "sol_html": (
                        "<div>• <b>(ก) จริง (T):</b> เช็กครบทั้ง 5 ตัวใน U: 4≥−2, 1≥−1, 0≥0, 1≥1, 4≥2 จริงหมด <i>(ถ้า U = R จะเท็จที่ 0.5 แต่นี่คือเซตจำกัด)</i></div>"
                        "<div>• <b>(ข) จริง (T):</b> แก้สมการ (x + 3)(x − 2) = 0 ได้ x = −3, 2 ซึ่งมี <b>x = 2 ∈ U</b> เป็นตัวช่วย</div>"
                        "<div>• <b>(ค) เท็จ (F):</b> ลอง x = 1 ∈ U ได้ 1 > 0 (T) แต่ 1<sup>2</sup> > 1 เป็น F ⇒ T → F = F เจอตัวค้านทันที</div>"
                    ),
                },
                {
                    "num": 16,
                    "tag": "ตัวบ่งปริมาณ · หลุมพราง R",
                    "body": (
                        f"กำหนดเอกภพสัมพัทธ์ {m('U = R')} (เซตของจำนวนจริง) จงหาค่าความจริงของประโยคต่อไปนี้<div class='sub-list'>"
                        f"<div>(ก) {m('∀x [x<sup>2</sup> > 0 → x > 0]')}</div>"
                        f"<div>(ข) {m('∃x [x<sup>2</sup> + 4x + 5 = 0]')}</div>"
                        f"<div>(ค) {m('∀x [x<sup>2</sup> < 0 → x = 999]')}</div>"
                        "</div>"
                    ),
                    "short_ans": "(ก) F, (ข) F, (ค) T",
                    "sol_html": (
                        "<div>• <b>(ก) เท็จ (F):</b> ตัวค้านคือ x = −1 เพราะ (−1)<sup>2</sup> = 1 > 0 (T) แต่ −1 > 0 (F) ⇒ T → F = F</div>"
                        "<div>• <b>(ข) เท็จ (F):</b> จัดรูป x<sup>2</sup> + 4x + 5 = (x + 2)<sup>2</sup> + 1 ≥ 1 > 0 เสมอ จึงไม่มีจำนวนจริงใดทำให้เท่ากับ 0</div>"
                        "<div>• <b>(ค) จริง (T):</b> หลุมพรางระดับตำนาน สำหรับทุก x ∈ R, x<sup>2</sup> ≥ 0 เสมอ ดังนั้น x<sup>2</sup> < 0 เป็น <b>F เสมอ</b> และ F → อะไรก็ตาม = <b>T เสมอ</b></div>"
                    ),
                },
                {
                    "num": 17,
                    "tag": "นิเสธตัวบ่งปริมาณ",
                    "body": (
                        f"จงเขียน <b>นิเสธ</b> ของประโยคต่อไปนี้ในรูปที่ไม่มีเครื่องหมาย {m('~')} และไม่มีเครื่องหมาย {m('→')}<div class='sub-list'>"
                        f"<div>1) {m('∀x [x > 3 → x<sup>2</sup> > 9]')}</div>"
                        f"<div>2) {m('∃x ∀y [x + y ≤ 10 ∨ xy = 0]')}</div>"
                        "</div>"
                    ),
                    "short_ans": f"1) {m('∃x[x>3∧x<sup>2</sup>≤9]')}, 2) {m('∀x∃y[x+y>10∧xy≠0]')}",
                    "sol_html": (
                        "<div>จำกฎสวิตช์: <b>สลับ ∀ ↔ ∃ แล้วแจก ~ เข้าข้างใน</b> (พร้อมกลับเครื่องหมายอสมการ)</div>"
                        "<div>• <b>ข้อ 1)</b> ~∀x [x > 3 → x<sup>2</sup> > 9] ≡ ∃x [~(x > 3 → x<sup>2</sup> > 9)] ≡ <b>∃x [x > 3 ∧ x<sup>2</sup> ≤ 9]</b> <i>(ใช้ ~(A→B) ≡ A∧~B)</i></div>"
                        "<div>• <b>ข้อ 2)</b> ~∃x ∀y [x + y ≤ 10 ∨ xy = 0] ≡ ∀x ∃y [~(x + y ≤ 10 ∨ xy = 0)] ≡ <b>∀x ∃y [x + y > 10 ∧ xy ≠ 0]</b></div>"
                    ),
                },
                {
                    "num": 18,
                    "tag": "ตัวบ่งปริมาณ 2 ตัวแปร",
                    "body": (
                        f"กำหนดเอกภพสัมพัทธ์ {m('U = {−2, −1, 0, 1, 2}')} จงหาค่าความจริงของประโยคต่อไปนี้<div class='sub-list'>"
                        f"<div>(ก) {m('∀x ∃y [x + y = 0]')}</div>"
                        f"<div>(ข) {m('∃y ∀x [x + y = 0]')}</div>"
                        f"<div>(ค) {m('∃x ∀y [xy = 0]')}</div>"
                        "</div>"
                    ),
                    "short_ans": "(ก) T, (ข) F, (ค) T",
                    "sol_html": (
                        "<div>• <b>(ก) จริง (T):</b> หยิบ x ตัวไหนมาก็ตามใน U เลือก y = −x ∈ U มาบวกให้ได้ 0 ได้ครบทุกตัว (เช่น −2 คู่ 2, 0 คู่ 0)</div>"
                        "<div>• <b>(ข) เท็จ (F):</b> ต้องหา y <i>ตัวเดียวตายตัว</i> ที่บวกกับทุก x แล้วได้ 0 ไม่มี เพราะถ้า 0+y=0 ต้องใช้ y=0 แต่พอเจอ x=1 จะได้ 1+0≠0</div>"
                        "<div>• <b>(ค) จริง (T):</b> ล็อกตัวพระเอก <b>x = 0 ∈ U</b> จะได้ 0 · y = 0 จริงสำหรับทุก y ∈ U ทันที</div>"
                    ),
                },
                {
                    "num": 19,
                    "tag": "แนว PAT 1 · หาค่า k",
                    "body": (
                        f"กำหนดเอกภพสัมพัทธ์ {m('U = R')} จงหา <b>จำนวนเต็ม {m('k')} ที่น้อยที่สุด</b> "
                        f"ที่ทำให้ประโยค {m('∀x [x<sup>2</sup> − 6x + k > 0]')} มีค่าความจริงเป็น <b>จริง (T)</b>"
                    ),
                    "short_ans": m("k = 10"),
                    "sol_html": (
                        "<div><b>วิธีที่ 1 จัดกำลังสองสมบูรณ์:</b> x<sup>2</sup> − 6x + k = (x − 3)<sup>2</sup> + (k − 9)</div>"
                        "<div>• เนื่องจาก (x − 3)<sup>2</sup> ≥ 0 เสมอ (ค่าต่ำสุดคือ 0 เมื่อ x = 3) จึงต้องให้ค่าต่ำสุด k − 9 > 0 ⇒ <b>k > 9</b></div>"
                        "<div><b>วิธีที่ 2 เช็กดิสคริมิแนนต์:</b> พาราโบลาหงายไม่ตัดแกน X ⇒ b<sup>2</sup> − 4ac < 0 ⇒ 36 − 4k < 0 ⇒ k > 9</div>"
                        "<div>• ดังนั้นจำนวนเต็ม k ที่น้อยที่สุดคือ <b>k = 10</b> <i>(ระวัง: ถ้า k = 9 จะได้ 0 ที่ x = 3 ซึ่งไม่มากกว่า 0!)</i></div>"
                    ),
                },
                {
                    "num": 20,
                    "tag": "แนว A-Level · ผสมครบเครื่อง",
                    "body": (
                        f"กำหนดเอกภพสัมพัทธ์ {m('U = {−1, 0, 1, 2}')} พิจารณาประพจน์ 3 ข้อต่อไปนี้<div class='sub-list'>"
                        f"<div>(ก) {m('∀x [x<sup>2</sup> ≥ 0] → ∃x [x<sup>2</sup> = 3]')}</div>"
                        f"<div>(ข) {m('∃x [x<sup>2</sup> = 4] ∧ ∀x [x + 2 > 0]')}</div>"
                        f"<div>(ค) {m('∀x [x<sup>2</sup> = 1 → x = 1] ↔ ∃x [2x − 1 = 0]')}</div>"
                        "</div>ข้อใดบ้างที่มีค่าความจริงเป็น <b>จริง (T)</b>?"
                    ),
                    "short_ans": "(ข) และ (ค)",
                    "sol_html": (
                        "<div>• <b>(ก) เท็จ (F):</b> ∀x[x<sup>2</sup> ≥ 0] เป็น <b>T</b> แต่ ∃x[x<sup>2</sup> = 3] เป็น <b>F</b> (ไม่มีใน U) ⇒ T → F = F</div>"
                        "<div>• <b>(ข) จริง (T):</b> ∃x[x<sup>2</sup> = 4] เป็น <b>T</b> (มี x = 2) และ ∀x[x + 2 > 0] เป็น <b>T</b> (ได้ 1, 2, 3, 4 &gt; 0 ครบ) ⇒ T ∧ T = T</div>"
                        "<div>• <b>(ค) จริง (T):</b> ฝั่งซ้าย ∀x[x<sup>2</sup> = 1 → x = 1] เป็น <b>F</b> (พังที่ x = −1) และฝั่งขวา ∃x[2x − 1 = 0] เป็น <b>F</b> (x = 0.5 ∉ U) ⇒ F ↔ F = T!</div>"
                    ),
                },
            ],
        },
    ],
}


if __name__ == "__main__":
    verify_all_problems()
    out_pdf = "/Users/pongsakron/Documents/WannBreeze/handouts/WannBreeze_บทที่02_ตรรกศาสตร์.pdf"
    info = build_handout_pdf(SPEC, out_pdf)
    print("BUILD SUMMARY:", info)
