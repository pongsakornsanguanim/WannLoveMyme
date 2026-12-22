#!/usr/bin/env python3
"""
WannBreeze คณิตศาสตร์ ม.ต้น — บทที่ 09 : ระบบสมการเชิงเส้นสองตัวแปร
--------------------------------------------------------------------
ระดับ ม.3 (สสวท.)
- ส่วนที่ 1: กราฟของระบบสมการ วิธีแทนค่า และวิธีกำจัดตัวแปร (2 หน้าเนื้อหา + 10 ข้อ)
- ส่วนที่ 2: โจทย์ปัญหาระบบสมการเชิงเส้นสองตัวแปร (2 หน้าเนื้อหา + 10 ข้อ)
ทุกตัวอย่างและแบบฝึกหัดทั้ง 20 ข้อ ตรวจความถูกต้องด้วย Python assert (Fraction) ก่อนสร้าง PDF
"""
import os
import sys
from fractions import Fraction

TOOLS_DIR = "/Users/pongsakron/Documents/WannBreeze/tools"
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from wannbreeze_handout_engine import build_handout_pdf, frac, m

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/ม.ต้น/WannBreeze_มต้น_บทที่09_ระบบสมการเชิงเส้นสองตัวแปร.pdf"


def solve_2x2(a1, b1, c1, a2, b2, c2):
    """Exact Fraction solver for a1*x + b1*y = c1, a2*x + b2*y = c2."""
    a1, b1, c1 = Fraction(a1), Fraction(b1), Fraction(c1)
    a2, b2, c2 = Fraction(a2), Fraction(b2), Fraction(c2)
    det = a1 * b2 - a2 * b1
    assert det != 0, "System does not have a unique solution"
    x = (c1 * b2 - c2 * b1) / det
    y = (a1 * c2 - a2 * c1) / det
    assert a1 * x + b1 * y == c1
    assert a2 * x + b2 * y == c2
    return x, y


# ==============================================================================
# 1. PYTHON VERIFICATION (ALL WORKED EXAMPLES + ALL 20 EXERCISES)
# ==============================================================================
def verify_all_math():
    # --- Worked Examples Part 1 ---
    # Ex 1.1: ตรวจสอบจำนวนคำตอบ (a) 2x + y = 5, 4x + 2y = 7 -> ขนานกัน (ไม่มีคำตอบ)
    #         (b) x + y = 5, x - y = 1 -> ตัดกันที่ (3, 2)
    assert Fraction(2, 4) == Fraction(1, 2) and Fraction(1, 2) != Fraction(5, 7)
    assert solve_2x2(1, 1, 5, 1, -1, 1) == (3, 2)

    # Ex 1.2 (Substitution): y = 2x - 1, 3x + 2y = 12 -> (2, 3)
    assert solve_2x2(2, -1, 1, 3, 2, 12) == (2, 3)

    # Ex 1.3 (Elimination): 2x + 3y = 16, 3x - 2y = 11 -> (5, 2)
    assert solve_2x2(2, 3, 16, 3, -2, 11) == (5, 2)

    # --- Worked Examples Part 2 ---
    # Ex 2.1 (Chickens & Cows): x + y = 25, 2x + 4y = 70 -> x = 15 (ไก่), y = 10 (วัว)
    assert solve_2x2(1, 1, 25, 2, 4, 70) == (15, 10)

    # Ex 2.2 (Two goods): 3x + 2y = 85, 5x + 4y = 155 -> x = 15 (ปากกา), y = 20 (สมุด)
    assert solve_2x2(3, 2, 85, 5, 4, 155) == (15, 20)

    # Ex 2.3 (Reversed two-digit): x + y = 9, (10y + x) - (10x + y) = 27 -> -x + y = 3 -> x = 3, y = 6 -> 36
    x23, y23 = solve_2x2(1, 1, 9, -1, 1, 3)
    assert (x23, y23) == (3, 6) and 10 * x23 + y23 == 36 and 10 * y23 + x23 - (10 * x23 + y23) == 27

    # Ex 2.4 (Boat): x + y = 36/2 = 18, x - y = 36/3 = 12 -> x = 15, y = 3
    assert solve_2x2(1, 1, Fraction(36, 2), 1, -1, Fraction(36, 3)) == (15, 3)

    # --- Exercises Part 1 (Q1–Q10) ---
    # Q1: x + y = 11, x - y = 3 -> (7, 4)
    assert solve_2x2(1, 1, 11, 1, -1, 3) == (7, 4)

    # Q2: y = 3x - 2, 2x + y = 13 -> (3, 7)
    assert solve_2x2(3, -1, 2, 2, 1, 13) == (3, 7)

    # Q3: 3x + 2y = 18, 3x - y = 9 -> (4, 3)
    assert solve_2x2(3, 2, 18, 3, -1, 9) == (4, 3)

    # Q4: 2x + 5y = 1, x + 3y = 2 -> (-7, 3)
    assert solve_2x2(2, 5, 1, 1, 3, 2) == (-7, 3)

    # Q5: 3x + 4y = 4, 5x - 3y = 26 -> (4, -2)
    assert solve_2x2(3, 4, 4, 5, -3, 26) == (4, -2)

    # Q6: x/2 + y/3 = 4, x/4 - y/6 = 1 -> (6, 3)
    assert solve_2x2(Fraction(1, 2), Fraction(1, 3), 4, Fraction(1, 4), Fraction(-1, 6), 1) == (6, 3)

    # Q7: 2x - 3y = 7, 4x + ky = 10 ไม่มีคำตอบ -> 2/4 = -3/k -> k = -6 (และ 7/10 != 1/2)
    k7 = Fraction(-3) * Fraction(4, 2)
    assert k7 == -6 and Fraction(2, 4) == Fraction(-3, k7) and Fraction(2, 4) != Fraction(7, 10)

    # Q8: 3x + 2y = 5, ax + 6y = b มีคำตอบมากมายไม่จำกัด -> a = 9, b = 15 -> a + b = 24
    ratio8 = Fraction(6, 2)
    a8, b8 = 3 * ratio8, 5 * ratio8
    assert (a8, b8) == (9, 15) and a8 + b8 == 24

    # Q9: ax + by = 11 และ bx - ay = -3 ตัดกันที่ (3, 2) -> 3a + 2b = 11, -2a + 3b = -3 -> a = 3, b = 1 -> a + b = 4
    a9, b9 = solve_2x2(3, 2, 11, -2, 3, -3)
    assert (a9, b9) == (3, 1) and a9 + b9 == 4

    # Q10: 17x + 13y = 77, 13x + 17y = 73 -> (3, 2)
    assert solve_2x2(17, 13, 77, 13, 17, 73) == (3, 2)

    # --- Exercises Part 2 (Q11–Q20) ---
    # Q11: x + y = 48, x - y = 14 -> x = 31 (จำนวนที่มากกว่า), y = 17
    x11, y11 = solve_2x2(1, 1, 48, 1, -1, 14)
    assert (x11, y11) == (31, 17)

    # Q12: นกกระจอกเทศ (2 ขา) + กวาง (4 ขา) = 32 ตัว, ขารวม 94 ขา -> กวาง y = 15 ตัว
    x12, y12 = solve_2x2(1, 1, 32, 2, 4, 94)
    assert (x12, y12) == (17, 15)

    # Q13: บัตรผู้ใหญ่ 80 บาท, เด็ก 50 บาท, รวม 120 ใบ = 7,650 บาท -> ผู้ใหญ่ x = 55 ใบ
    x13, y13 = solve_2x2(1, 1, 120, 80, 50, 7650)
    assert (x13, y13) == (55, 65)

    # Q14: 4x + 3y = 255, 2x + 5y = 285 -> x = 30, y = 45 -> x + y = 75 บาท
    x14, y14 = solve_2x2(4, 3, 255, 2, 5, 285)
    assert (x14, y14) == (30, 45) and x14 + y14 == 75

    # Q15: เหรียญ 5 บาท (x) และเหรียญ 10 บาท (y) รวม 42 เหรียญ = 335 บาท -> y = 25, x = 17 -> มากกว่า 8 เหรียญ
    x15, y15 = solve_2x2(1, 1, 42, 5, 10, 335)
    assert (x15, y15) == (17, 25) and y15 - x15 == 8

    # Q16: แม่ (x) มากกว่าลูก (y) 24 ปี; อีก 6 ปี แม่ = 2 เท่าลูก -> x - y = 24, x - 2y = 6 -> y = 18 ปี
    x16, y16 = solve_2x2(1, -1, 24, 1, -2, 6)
    assert (x16, y16) == (42, 18) and (x16 + 6) == 2 * (y16 + 6)

    # Q17: เลขสองหลัก x + y = 11, (10x + y) - (10y + x) = 45 -> x - y = 5 -> x = 8, y = 3 -> 83
    x17, y17 = solve_2x2(1, 1, 11, 1, -1, 5)
    assert (x17, y17) == (8, 3) and 10 * x17 + y17 == 83 and (83 - 38) == 45

    # Q18: เรือตามน้ำ 48 กม. ใน 3 ชม. (16), ทวนน้ำ 40 กม. ใน 4 ชม. (10) -> เรือในน้ำนิ่ง x = 13 กม./ชม.
    x18, y18 = solve_2x2(1, 1, Fraction(48, 3), 1, -1, Fraction(40, 4))
    assert (x18, y18) == (13, 3)

    # Q19: สี่เหลี่ยมผืนผ้า รอบรูป 56 ซม. (x + y = 28), ยาว = 2(กว้าง) + 4 (x - 2y = 4) -> x = 20, y = 8 -> พื้นที่ 160 ตร.ซม.
    x19, y19 = solve_2x2(1, 1, 28, 1, -2, 4)
    assert (x19, y19) == (20, 8) and x19 * y19 == 160

    # Q20: น้ำเกลือ 10% (x) + 25% (y) = 300 มล. เข้มข้น 15% (เกลือ 45) -> y = 100 มล.
    x20, y20 = solve_2x2(1, 1, 300, Fraction(10, 100), Fraction(25, 100), Fraction(15, 100) * 300)
    assert (x20, y20) == (200, 100)


# ==============================================================================
# 2. INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE, ZERO OVERLAPPING LABELS)
# ==============================================================================
SVG_SYSTEM_3CASES = """
<svg viewBox="0 0 640 202" width="100%" style="max-height:192px; display:block; margin:4px auto 8px auto;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="axArr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#94A3B8"/>
    </marker>
  </defs>

  <!-- Panel 1: Intersecting (1 solution) -->
  <rect x="4" y="4" width="204" height="194" rx="12" fill="#F5FAFF" stroke="#BAE0FA" stroke-width="1.4"/>
  <rect x="26" y="14" width="160" height="22" rx="11" fill="#3B9EE3"/>
  <text x="106" y="29" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">1. ตัดกัน 1 จุด (1 คำตอบ)</text>

  <!-- Axes P1 -->
  <line x1="30" y1="126" x2="184" y2="126" stroke="#94A3B8" stroke-width="1.2" marker-end="url(#axArr)"/>
  <line x1="62" y1="146" x2="62" y2="48" stroke="#94A3B8" stroke-width="1.2" marker-end="url(#axArr)"/>
  <text x="184" y="138" text-anchor="end" font-size="9.5" fill="#64748B">X</text>
  <text x="53" y="54" text-anchor="end" font-size="9.5" fill="#64748B">Y</text>

  <!-- Lines P1: blue L1 & pink L2 intersecting at (116, 88) -->
  <line x1="42" y1="138" x2="174" y2="50" stroke="#3B9EE3" stroke-width="2.4" stroke-linecap="round"/>
  <line x1="50" y1="54" x2="176" y2="120" stroke="#E05A9A" stroke-width="2.4" stroke-linecap="round"/>
  <circle cx="116" cy="88" r="4.8" fill="#FFFFFF" stroke="#E05A9A" stroke-width="2.5"/>
  <rect x="122" y="64" width="54" height="18" rx="6" fill="#FFFFFF" stroke="#F9A8D4" stroke-width="1"/>
  <text x="149" y="76.5" text-anchor="middle" font-size="9.5" font-weight="700" fill="#BE3B78">จุดตัด (x,y)</text>

  <text x="106" y="166" text-anchor="middle" font-size="10.2" font-weight="700" fill="#1E40AF">ความชันต่างกัน</text>
  <text x="106" y="183" text-anchor="middle" font-size="10" fill="#475569">a₁/a₂ ≠ b₁/b₂</text>

  <!-- Panel 2: Parallel (0 solutions) -->
  <rect x="218" y="4" width="204" height="194" rx="12" fill="#FFF6FA" stroke="#F8BBD8" stroke-width="1.4"/>
  <rect x="236" y="14" width="168" height="22" rx="11" fill="#E05A9A"/>
  <text x="320" y="29" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">2. ขนานกัน (ไม่มีคำตอบ)</text>

  <!-- Axes P2 -->
  <line x1="244" y1="126" x2="398" y2="126" stroke="#94A3B8" stroke-width="1.2" marker-end="url(#axArr)"/>
  <line x1="276" y1="146" x2="276" y2="48" stroke="#94A3B8" stroke-width="1.2" marker-end="url(#axArr)"/>
  <text x="398" y="138" text-anchor="end" font-size="9.5" fill="#64748B">X</text>
  <text x="267" y="54" text-anchor="end" font-size="9.5" fill="#64748B">Y</text>

  <!-- Parallel Lines P2 -->
  <line x1="252" y1="112" x2="372" y2="52" stroke="#3B9EE3" stroke-width="2.4" stroke-linecap="round"/>
  <line x1="266" y1="138" x2="386" y2="78" stroke="#E05A9A" stroke-width="2.4" stroke-linecap="round"/>
  <text x="348" y="54" font-size="9.5" font-weight="700" fill="#256BA8">L₁</text>
  <text x="382" y="96" font-size="9.5" font-weight="700" fill="#BE3B78">L₂</text>

  <text x="320" y="166" text-anchor="middle" font-size="10.2" font-weight="700" fill="#BE3B78">ความชันเท่ากัน แต่ไม่ทับกัน</text>
  <text x="320" y="183" text-anchor="middle" font-size="10" fill="#475569">a₁/a₂ = b₁/b₂ ≠ c₁/c₂</text>

  <!-- Panel 3: Coincident (Infinite solutions) -->
  <rect x="432" y="4" width="204" height="194" rx="12" fill="#F5FAFF" stroke="#BAE0FA" stroke-width="1.4"/>
  <rect x="444" y="14" width="180" height="22" rx="11" fill="#38BDF8"/>
  <text x="534" y="29" text-anchor="middle" font-size="10.8" font-weight="700" fill="#FFFFFF">3. ทับกันสนิท (คำตอบอนันต์)</text>

  <!-- Axes P3 -->
  <line x1="458" y1="126" x2="612" y2="126" stroke="#94A3B8" stroke-width="1.2" marker-end="url(#axArr)"/>
  <line x1="490" y1="146" x2="490" y2="48" stroke="#94A3B8" stroke-width="1.2" marker-end="url(#axArr)"/>
  <text x="612" y="138" text-anchor="end" font-size="9.5" fill="#64748B">X</text>
  <text x="481" y="54" text-anchor="end" font-size="9.5" fill="#64748B">Y</text>

  <!-- Coincident Lines P3 (thick blue under dashed pink) -->
  <line x1="468" y1="132" x2="600" y2="56" stroke="#3B9EE3" stroke-width="4.6" stroke-linecap="round" opacity="0.65"/>
  <line x1="468" y1="132" x2="600" y2="56" stroke="#E05A9A" stroke-width="2.2" stroke-dasharray="7,5" stroke-linecap="round"/>
  <rect x="524" y="102" width="76" height="18" rx="6" fill="#FFFFFF" stroke="#BAE0FA" stroke-width="1"/>
  <text x="562" y="114.5" text-anchor="middle" font-size="9.2" font-weight="700" fill="#256BA8">L₁ ทับ L₂ ทุกจุด</text>

  <text x="534" y="166" text-anchor="middle" font-size="10.2" font-weight="700" fill="#1E40AF">เป็นสมการเดียวกัน (คูณค่าคงตัว)</text>
  <text x="534" y="183" text-anchor="middle" font-size="10" fill="#475569">a₁/a₂ = b₁/b₂ = c₁/c₂</text>
</svg>
"""

SVG_BOAT_AND_DIGITS = """
<svg viewBox="0 0 640 164" width="100%" style="max-height:156px; display:block; margin:4px auto 8px auto;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="bArrBlue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#3B9EE3"/>
    </marker>
    <marker id="bArrPink" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#E05A9A"/>
    </marker>
  </defs>

  <!-- Left Panel: Reversed 2-digit number -->
  <rect x="4" y="4" width="308" height="156" rx="12" fill="#FFF6FA" stroke="#F8BBD8" stroke-width="1.4"/>
  <rect x="18" y="14" width="152" height="22" rx="11" fill="#E05A9A"/>
  <text x="94" y="29" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">โจทย์เลขสองหลักกลับหลัก</text>

  <!-- Original number row -->
  <text x="20" y="64" font-size="10.5" font-weight="700" fill="#475569">จำนวนเดิม:</text>
  <rect x="86" y="46" width="34" height="28" rx="7" fill="#FCE7F3" stroke="#E05A9A" stroke-width="1.4"/>
  <text x="103" y="64" text-anchor="middle" font-size="12.5" font-weight="700" fill="#BE3B78">x</text>
  <rect x="126" y="46" width="34" height="28" rx="7" fill="#E0F2FE" stroke="#3B9EE3" stroke-width="1.4"/>
  <text x="143" y="64" text-anchor="middle" font-size="12.5" font-weight="700" fill="#256BA8">y</text>
  <text x="172" y="64" font-size="11.5" font-weight="700" fill="#1E293B">= 10x + y</text>

  <!-- Labels for place values -->
  <text x="103" y="86" text-anchor="middle" font-size="9" fill="#BE3B78">หลักสิบ</text>
  <text x="143" y="86" text-anchor="middle" font-size="9" fill="#256BA8">หลักหน่วย</text>

  <!-- Reversed number row -->
  <text x="20" y="114" font-size="10.5" font-weight="700" fill="#475569">กลับหลัก:</text>
  <rect x="86" y="96" width="34" height="28" rx="7" fill="#E0F2FE" stroke="#3B9EE3" stroke-width="1.4"/>
  <text x="103" y="114" text-anchor="middle" font-size="12.5" font-weight="700" fill="#256BA8">y</text>
  <rect x="126" y="96" width="34" height="28" rx="7" fill="#FCE7F3" stroke="#E05A9A" stroke-width="1.4"/>
  <text x="143" y="114" text-anchor="middle" font-size="12.5" font-weight="700" fill="#BE3B78">x</text>
  <text x="172" y="114" font-size="11.5" font-weight="700" fill="#1E293B">= 10y + x</text>

  <rect x="18" y="132" width="280" height="20" rx="6" fill="#FFFFFF" stroke="#F8BBD8" stroke-width="1"/>
  <text x="158" y="145.5" text-anchor="middle" font-size="9.8" font-weight="700" fill="#BE3B78">ผลต่างของเลขเดิมกับเลขกลับหลัก = 9(x − y) หรือ 9(y − x)</text>

  <!-- Right Panel: Boat downstream & upstream -->
  <rect x="328" y="4" width="308" height="156" rx="12" fill="#F5FAFF" stroke="#BAE0FA" stroke-width="1.4"/>
  <rect x="342" y="14" width="166" height="22" rx="11" fill="#3B9EE3"/>
  <text x="425" y="29" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">โจทย์พายเรือตามน้ำ–ทวนน้ำ</text>
  <text x="518" y="29" font-size="9.8" font-weight="700" fill="#256BA8">เรือ = x · น้ำ = y</text>

  <!-- Downstream -->
  <rect x="342" y="44" width="280" height="44" rx="8" fill="#FFFFFF" stroke="#BAE0FA" stroke-width="1.1"/>
  <text x="354" y="62" font-size="10.5" font-weight="700" fill="#256BA8">แล่นตามน้ำ</text>
  <line x1="428" y1="58" x2="490" y2="58" stroke="#3B9EE3" stroke-width="2.4" marker-end="url(#bArrBlue)"/>
  <line x1="428" y1="74" x2="468" y2="74" stroke="#38BDF8" stroke-width="2" stroke-dasharray="4,2" marker-end="url(#bArrBlue)"/>
  <text x="498" y="61" font-size="9.5" fill="#256BA8">เรือ (x)</text>
  <text x="476" y="77" font-size="9.5" fill="#0284C7">น้ำ (y)</text>
  <rect x="546" y="53" width="66" height="24" rx="7" fill="#E0F2FE"/>
  <text x="579" y="69" text-anchor="middle" font-size="11.5" font-weight="700" fill="#1E40AF">v = x + y</text>

  <!-- Upstream -->
  <rect x="342" y="96" width="280" height="44" rx="8" fill="#FFFFFF" stroke="#F8BBD8" stroke-width="1.1"/>
  <text x="354" y="114" font-size="10.5" font-weight="700" fill="#BE3B78">แล่นทวนน้ำ</text>
  <line x1="490" y1="110" x2="428" y2="110" stroke="#E05A9A" stroke-width="2.4" marker-end="url(#bArrPink)"/>
  <line x1="428" y1="126" x2="468" y2="126" stroke="#38BDF8" stroke-width="2" stroke-dasharray="4,2" marker-end="url(#bArrBlue)"/>
  <text x="498" y="113" font-size="9.5" fill="#BE3B78">เรือ (x)</text>
  <text x="476" y="129" font-size="9.5" fill="#0284C7">น้ำ (y)</text>
  <rect x="546" y="105" width="66" height="24" rx="7" fill="#FCE7F3"/>
  <text x="579" y="121" text-anchor="middle" font-size="11.5" font-weight="700" fill="#BE3B78">v = x − y</text>

  <text x="482" y="153" text-anchor="middle" font-size="9.8" font-weight="700" fill="#334155">ใช้สูตรพื้นฐาน: อัตราเร็ว (v) = ระยะทาง (s) ÷ เวลา (t)</text>
</svg>
"""


# ==============================================================================
# 3. CHAPTER SPEC (THEORY + 20 EXERCISES + DETAILED SOLUTIONS)
# ==============================================================================
SPEC = {
    "chapter_no": "09",
    "kicker": "คณิตศาสตร์ ม.ต้น · บทที่ 09",
    "title_main": "ระบบสมการเชิงเส้นสองตัวแปร",
    "title_accent": "(Systems of Linear Equations)",
    "subtitle": "สรุปครบตั้งแต่ความหมายและกราฟของระบบสมการทั้ง 3 ลักษณะ การแก้ระบบสมการด้วยวิธีแทนค่าและวิธีกำจัดตัวแปร จนถึงโจทย์ปัญหาประยุกต์ยอดนิยมระดับ ม.3 พร้อมแบบฝึกหัด 20 ข้อและเฉลยละเอียด",
    "parts": [
        # ======================================================================
        # PART 1: GRAPHS, SUBSTITUTION & ELIMINATION
        # ======================================================================
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "กราฟของระบบสมการ วิธีแทนค่า และวิธีกำจัดตัวแปร",
            "toc_desc": "ความหมายของคำตอบ กราฟเส้นตรง 3 ลักษณะ วิธีแทนค่า และวิธีกำจัดตัวแปร",
            "ex_per_page": 3,
            "theory_pages": [
                {
                    "title": "ความหมายและกราฟของระบบสมการเชิงเส้นสองตัวแปร",
                    "toc_title": "1.1 ความหมายและกราฟของระบบสมการ (3 ลักษณะคำตอบ)",
                    "toc_desc": "เส้นตรงตัดกัน 1 จุด ขนานกันไม่มีคำตอบ และทับกันมีคำตอบอนันต์",
                    "html": f"""
                      <div class="chapter-hero">
                        <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
                        <h2 class="ch-title">ความหมายและกราฟของระบบสมการเชิงเส้นสองตัวแปร</h2>
                        <p class="ch-lead">ระบบสมการเชิงเส้นสองตัวแปร คือ ชุดของสมการเส้นตรง 2 สมการที่มีตัวแปร {m("x")} และ {m("y")} ร่วมกัน คำตอบของระบบสมการคือคู่อันดับ {m("(x, y)")} ที่แทนลงไปแล้วทำให้ทั้งสองสมการเป็นจริงพร้อมกัน</p>
                      </div>

                      <div class="formula-hero">
                        <div class="fh-eq">{m("a₁x + b₁y = c₁")}<br>{m("a₂x + b₂y = c₂")}</div>
                        <div class="fh-meta">
                          <b>รูปมาตรฐานของระบบสมการเชิงเส้นสองตัวแปร</b> (โดย {m("a₁, b₁")} ไม่เป็นศูนย์พร้อมกัน และ {m("a₂, b₂")} ไม่เป็นศูนย์พร้อมกัน)<br>
                          เมื่อเขียนกราฟของทั้งสองสมการบนระนาบพิกัดฉากเดียวกัน จะได้เส้นตรง 2 เส้น และ<b>จุดตัดของเส้นตรงทั้งสอง</b>ก็คือคำตอบของระบบสมการ
                          <div class="fh-note">ความสัมพันธ์ของเส้นตรง 2 เส้นบนระนาบ มีได้ทั้งหมด 3 กรณีดังแผนภาพด้านล่าง</div>
                        </div>
                      </div>

                      {SVG_SYSTEM_3CASES}

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่าง 1.1 · ตรวจสอบจำนวนคำตอบและจุดตัดของระบบสมการ</div>
                        <p class="ex-q">(ก) ระบบสมการ {m("2x + y = 5")} และ {m("4x + 2y = 7")} มีกี่คำตอบ<br>
                        (ข) คู่อันดับ {m("(3, 2)")} เป็นคำตอบของระบบสมการ {m("x + y = 5")} และ {m("x − y = 1")} หรือไม่</p>
                        <div class="ex-sol">
                          • <b>ข้อ (ก):</b> เทียบอัตราส่วนสัมประสิทธิ์จะได้ {frac("2", "4")}{m(" = ")}{frac("1", "2")}{m(" ≠ ")}{frac("5", "7")} แสดงว่ากราฟเป็นเส้นตรงที่<b>ขนานกัน</b> จึง<b>ไม่มีคำตอบ</b><br>
                          • <b>ข้อ (ข):</b> แทน {m("x = 3, y = 2")} ลงในสมการแรก: {m("3 + 2 = 5")} (จริง) และสมการที่สอง: {m("3 − 2 = 1")} (จริง)<br>
                          &nbsp;&nbsp;เมื่อเป็นจริงทั้งสองสมการ สรุปว่า {m("(3, 2)")} เป็นคำตอบของระบบสมการนี้ (และกราฟตัดกันที่จุด {m("(3, 2)")})
                          <br><span class="ans-highlight">ตอบ (ก) ไม่มีคำตอบ &nbsp;|&nbsp; (ข) เป็นคำตอบ</span>
                        </div>
                      </div>

                      <div class="warn-strip">
                        <b>จุดที่ควรระวัง:</b> ก่อนนำสัมประสิทธิ์มาเทียบอัตราส่วน {frac("a₁", "a₂")}, {frac("b₁", "b₂")}, {frac("c₁", "c₂")} ต้องจัดรูปทั้งสองสมการให้ตัวแปร {m("x")}, {m("y")} และค่าคงตัวอยู่ฝั่งเดียวกัน (เช่น {m("ax + by = c")}) และเรียงลำดับ {m("x")} ก่อน {m("y")} เสมอ
                      </div>
                    """,
                },
                {
                    "title": "การแก้ระบบสมการด้วยวิธีแทนค่า และวิธีกำจัดตัวแปร",
                    "toc_title": "1.2 วิธีแทนค่า (Substitution) และวิธีกำจัดตัวแปร (Elimination)",
                    "toc_desc": "หลักการเลือกวิธีแก้สมการให้ไวและแม่นยำ พร้อมตัวอย่างทั้งสองวิธี",
                    "html": f"""
                      <div class="chapter-hero">
                        <div class="ch-tag">ส่วนที่ 1 · หน้า 2/2</div>
                        <h2 class="ch-title">วิธีแทนค่า และวิธีกำจัดตัวแปร</h2>
                        <p class="ch-lead">นอกจากการวาดกราฟ เราสามารถหาคำตอบที่แม่นยำ (แม้จะเป็นเศษส่วนหรือจำนวนลบ) ด้วยวิธีทางพีชคณิต 2 วิธีหลัก ได้แก่ วิธีแทนค่า และวิธีกำจัดตัวแปร</p>
                      </div>

                      <div class="two-col">
                        <div class="mini-rule">
                          <span class="mr-badge">วิธีที่ 1</span>
                          <div class="mr-title">วิธีแทนค่า (Substitution)</div>
                          <p><b>เหมาะเมื่อ:</b> มีตัวแปรใดตัวแปรหนึ่งที่สัมประสิทธิ์เป็น {m("1")} หรือ {m("−1")}<br>
                          <b>ขั้นตอน:</b> จัดรูปสมการหนึ่งให้อยู่ในรูป {m("y = ...")} หรือ {m("x = ...")} แล้วนำไปแทนในอีกสมการหนึ่งเพื่อลดเหลือตัวแปรเดียว</p>
                        </div>
                        <div class="mini-rule">
                          <span class="mr-badge">วิธีที่ 2</span>
                          <div class="mr-title">วิธีกำจัดตัวแปร (Elimination)</div>
                          <p><b>เหมาะเมื่อ:</b> สัมประสิทธิ์หน้าตัวแปรเท่ากัน หรือคูณให้เท่ากันได้ง่าย<br>
                          <b>ขั้นตอน:</b> ทำสัมประสิทธิ์หน้าตัวแปรที่อยากกำจัดให้เท่ากัน (หา ค.ร.น.) หากเครื่องหมาย<b>ต่างกัน</b>ให้จับ<b>บวก</b> หากเครื่องหมาย<b>เหมือนกัน</b>ให้จับ<b>ลบ</b></p>
                        </div>
                      </div>

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่าง 1.2 · แก้ระบบสมการด้วยวิธีแทนค่า</div>
                        <p class="ex-q">จงแก้ระบบสมการ {m("y = 2x − 1")} …(1) และ {m("3x + 2y = 12")} …(2)</p>
                        <div class="ex-sol">
                          • สมการ (1) จัดรูป {m("y")} ไว้เรียบร้อยแล้ว นำ {m("y = 2x − 1")} แทนลงในสมการ (2):<br>
                          &nbsp;&nbsp;{m("3x + 2(2x − 1) = 12")} → {m("3x + 4x − 2 = 12")} → {m("7x = 14")} → {m("x = 2")}<br>
                          • นำ {m("x = 2")} แทนกลับในสมการ (1): {m("y = 2(2) − 1 = 3")}<br>
                          • ตรวจคำตอบใน (2): {m("3(2) + 2(3) = 6 + 6 = 12")} (ถูกต้อง)
                          <br><span class="ans-highlight">ตอบ คำตอบของระบบสมการคือ (2, 3)</span>
                        </div>
                      </div>

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่าง 1.3 · แก้ระบบสมการด้วยวิธีกำจัดตัวแปร</div>
                        <p class="ex-q">จงแก้ระบบสมการ {m("2x + 3y = 16")} …(1) และ {m("3x − 2y = 11")} …(2)</p>
                        <div class="ex-sol">
                          • ต้องการกำจัด {m("y")} (หน้า {m("y")} เป็น {m("+3")} กับ {m("−2")} มี ค.ร.น. คือ {m("6")}):<br>
                          &nbsp;&nbsp;นำ (1) × 2 ได้ {m("4x + 6y = 32")} …(3) &nbsp;|&nbsp; นำ (2) × 3 ได้ {m("9x − 6y = 33")} …(4)<br>
                          • สัมประสิทธิ์หน้า {m("y")} เป็น {m("+6")} กับ {m("−6")} (เครื่องหมายต่างกัน) จับ (3) + (4):<br>
                          &nbsp;&nbsp;{m("(4x + 9x) + (6y − 6y) = 32 + 33")} → {m("13x = 65")} → {m("x = 5")}<br>
                          • นำ {m("x = 5")} แทนใน (1): {m("2(5) + 3y = 16")} → {m("3y = 6")} → {m("y = 2")}
                          <br><span class="ans-highlight">ตอบ คำตอบของระบบสมการคือ (5, 2)</span>
                        </div>
                      </div>

                      <div class="warn-strip">
                        <b>ข้อควรระวังเมื่อแก้สมการ:</b> (1) หากสมการมีเศษส่วน ให้คูณตลอดด้วย ค.ร.น. ของตัวส่วนก่อนทุกครั้งเพื่อให้เลขเป็นจำนวนเต็ม (2) เวลานำสมการมาลบกัน ต้องกระจายเครื่องหมายลบเข้าทุกพจน์ ระวังลบเจอลบกลายเป็นบวก
                      </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 1,
                    "tag": "วิธีกำจัดตัวแปรพื้นฐาน",
                    "body": f"จงหาคำตอบของระบบสมการ {m('x + y = 11')} และ {m('x − y = 3')}",
                    "short_ans": "(7, 4)",
                    "sol_html": (
                        "<p>ตั้งเป็นสมการ (1) x + y = 11 และ (2) x − y = 3<br>"
                        "นำ (1) + (2) เพื่อกำจัด y: 2x = 14 → x = 7<br>"
                        "แทน x = 7 ใน (1): 7 + y = 11 → y = 4 ดังนั้นคำตอบคือ <b>(7, 4)</b></p>"
                    ),
                },
                {
                    "num": 2,
                    "tag": "วิธีแทนค่าพื้นฐาน",
                    "body": f"จงหาคำตอบของระบบสมการ {m('y = 3x − 2')} และ {m('2x + y = 13')}",
                    "short_ans": "(3, 7)",
                    "sol_html": (
                        "<p>แทน y = 3x − 2 ลงในสมการที่สอง: 2x + (3x − 2) = 13 → 5x = 15 → x = 3<br>"
                        "แทน x = 3 ในสมการแรก: y = 3(3) − 2 = 7 ดังนั้นคำตอบคือ <b>(3, 7)</b></p>"
                    ),
                },
                {
                    "num": 3,
                    "tag": "กำจัดตัวแปรด้วยการลบ",
                    "body": f"จงหาคำตอบของระบบสมการ {m('3x + 2y = 18')} และ {m('3x − y = 9')}",
                    "short_ans": "(4, 3)",
                    "sol_html": (
                        "<p>สัมประสิทธิ์หน้า x เท่ากันคือ 3 จึงนำ (1) − (2): (3x + 2y) − (3x − y) = 18 − 9 → 3y = 9 → y = 3<br>"
                        "แทน y = 3 ใน (2): 3x − 3 = 9 → 3x = 12 → x = 4 คำตอบคือ <b>(4, 3)</b></p>"
                    ),
                },
                {
                    "num": 4,
                    "tag": "กำจัดตัวแปร (คูณหนึ่งสมการ)",
                    "body": f"จงหาคำตอบของระบบสมการ {m('2x + 5y = 1')} และ {m('x + 3y = 2')}",
                    "short_ans": "(−7, 3)",
                    "sol_html": (
                        "<p>นำสมการ (2) คูณ 2 ตลอดได้ 2x + 6y = 4 …(3) แล้วนำ (3) − (1): y = 4 − 1 = 3<br>"
                        "แทน y = 3 ใน (2): x + 3(3) = 2 → x = 2 − 9 = −7 คำตอบคือ <b>(−7, 3)</b></p>"
                    ),
                },
                {
                    "num": 5,
                    "tag": "กำจัดตัวแปร (คูณทั้งสองสมการ)",
                    "body": f"จงหาคำตอบของระบบสมการ {m('3x + 4y = 4')} และ {m('5x − 3y = 26')}",
                    "short_ans": "(4, −2)",
                    "sol_html": (
                        "<p>กำจัด y โดยนำ (1)×3 ได้ 9x + 12y = 12 …(3) และ (2)×4 ได้ 20x − 12y = 104 …(4)<br>"
                        "นำ (3) + (4): 29x = 116 → x = 4 แทนใน (1): 3(4) + 4y = 4 → 4y = −8 → y = −2 คำตอบคือ <b>(4, −2)</b></p>"
                    ),
                },
                {
                    "num": 6,
                    "tag": "ระบบสมการที่มีเศษส่วน",
                    "body": f"จงหาคำตอบของระบบสมการ {frac('x', '2')}{m(' + ')}{frac('y', '3')}{m(' = 4')} และ {frac('x', '4')}{m(' − ')}{frac('y', '6')}{m(' = 1')}",
                    "short_ans": "(6, 3)",
                    "sol_html": (
                        "<p>คูณสมการแรกด้วย 6 ได้ 3x + 2y = 24 …(1) และคูณสมการที่สองด้วย 12 ได้ 3x − 2y = 12 …(2)<br>"
                        "นำ (1) + (2): 6x = 36 → x = 6 แทนใน (1) ได้ 18 + 2y = 24 → y = 3 คำตอบคือ <b>(6, 3)</b></p>"
                    ),
                },
                {
                    "num": 7,
                    "tag": "กราฟขนานกัน (ไม่มีคำตอบ)",
                    "body": f"กำหนดให้ระบบสมการ {m('2x − 3y = 7')} และ {m('4x + ky = 10')} <b>ไม่มีคำตอบ</b> จงหาค่าของ {m('k')}",
                    "short_ans": "−6",
                    "sol_html": (
                        f"<p>ไม่มีคำตอบ (เส้นตรงขนานกัน) เมื่อ {frac('2', '4')} = {frac('−3', 'k')} ≠ {frac('7', '10')}<br>"
                        f"จาก {frac('1', '2')} = {frac('−3', 'k')} จะได้ k = −6 (และ {frac('7', '10')} ≠ {frac('1', '2')} จึงขนานกันจริง) ตอบ <b>−6</b></p>"
                    ),
                },
                {
                    "num": 8,
                    "tag": "กราฟทับกัน (คำตอบอนันต์)",
                    "body": f"กำหนดให้ระบบสมการ {m('3x + 2y = 5')} และ {m('ax + 6y = b')} มีคำตอบมากมายไม่จำกัด จงหาค่าของ {m('a + b')}",
                    "short_ans": "24",
                    "sol_html": (
                        f"<p>มีคำตอบมากมายไม่จำกัด (เส้นตรงทับกัน) เมื่อ {frac('a', '3')} = {frac('6', '2')} = {frac('b', '5')} = 3<br>"
                        "จะได้ a = 3 × 3 = 9 และ b = 5 × 3 = 15 ดังนั้น a + b = 9 + 15 = <b>24</b></p>"
                    ),
                },
                {
                    "num": 9,
                    "tag": "หาค่าคงตัวจากจุดตัดของกราฟ",
                    "body": f"ถ้ากราฟของสมการ {m('ax + by = 11')} และ {m('bx − ay = −3')} ตัดกันที่จุด {m('(3, 2)')} จงหาค่าของ {m('a + b')}",
                    "short_ans": "4",
                    "sol_html": (
                        "<p>แทนจุดตัด (3, 2) ลงในทั้งสองสมการ: (1) 3a + 2b = 11 และ (2) −2a + 3b = −3<br>"
                        "นำ (1)×3 ได้ 9a + 6b = 33 ลบด้วย (2)×2 คือ −4a + 6b = −6 → 13a = 39 → a = 3<br>"
                        "แทน a = 3 ใน (1) ได้ 9 + 2b = 11 → b = 1 ดังนั้น a + b = 3 + 1 = <b>4</b></p>"
                    ),
                },
                {
                    "num": 10,
                    "tag": "ระบบสมการสัมประสิทธิ์สลับที่",
                    "body": f"จงหาคำตอบของระบบสมการ {m('17x + 13y = 77')} และ {m('13x + 17y = 73')}",
                    "short_ans": "(3, 2)",
                    "sol_html": (
                        "<p>สัมประสิทธิ์สลับกัน (17 กับ 13) ให้จับสองสมการบวกกันและลบกันตรงๆ:<br>"
                        "• (1) + (2): 30x + 30y = 150 → x + y = 5 …(3) &nbsp;|&nbsp; (1) − (2): 4x − 4y = 4 → x − y = 1 …(4)<br>"
                        "นำ (3) + (4): 2x = 6 → x = 3 และแทนใน (3) ได้ y = 2 คำตอบคือ <b>(3, 2)</b></p>"
                    ),
                },
            ],
        },
        # ======================================================================
        # PART 2: WORD PROBLEMS
        # ======================================================================
        {
            "id": "p2",
            "badge": "ส่วนที่ 2",
            "title": "โจทย์ปัญหาระบบสมการเชิงเส้นสองตัวแปร",
            "toc_desc": "หลักการตั้งสมการ 4 ขั้น โจทย์ไก่–วัว ตั๋วเข้าชม ซื้อสินค้า เลขกลับหลัก และพายเรือ",
            "ex_per_page": 3,
            "theory_pages": [
                {
                    "title": "หลักการแก้โจทย์ปัญหา และโจทย์จำนวนสัตว์–สินค้า",
                    "toc_title": "2.1 หลักการแก้โจทย์ปัญหา 4 ขั้น (ไก่–วัว / ตั๋วเข้าชม / สินค้า)",
                    "toc_desc": "วิธีแปลงข้อความเป็นสองสมการ พร้อมตัวอย่างโจทย์จำนวนหัว–ขา และซื้อสินค้า",
                    "html": f"""
                      <div class="chapter-hero">
                        <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
                        <h2 class="ch-title">โจทย์ปัญหา: จำนวนสัตว์–ขา ตั๋วเข้าชม และซื้อสินค้า</h2>
                        <p class="ch-lead">หัวใจของโจทย์ปัญหาระบบสมการคือ การมองให้ออกว่าโจทย์ให้ <b>2 ปริมาณที่ไม่ทราบค่า</b> และให้ <b>2 เงื่อนไข</b> เพื่อนำมาสร้างเป็น 2 สมการ</p>
                      </div>

                      <div class="two-col">
                        <div class="mini-rule">
                          <span class="mr-badge">ขั้นที่ 1–2</span>
                          <div class="mr-title">กำหนดตัวแปรและสร้าง 2 สมการ</div>
                          <p>1. ให้ {m("x")} และ {m("y")} แทนสิ่งที่โจทย์ถาม (ระบุหน่วยให้ชัดเจน)<br>
                          2. อ่านเงื่อนไขทีละประโยค แล้วเขียนเป็นสมการ (1) และ (2) เช่น <b>สมการจำนวนชิ้น</b> และ <b>สมการมูลค่ารวม/ขารวม</b></p>
                        </div>
                        <div class="mini-rule">
                          <span class="mr-badge">ขั้นที่ 3–4</span>
                          <div class="mr-title">แก้สมการและตรวจคำตอบ</div>
                          <p>3. แก้ระบบสมการด้วยวิธีแทนค่าหรือกำจัดตัวแปร<br>
                          4. ตรวจดูว่าคำตอบสมเหตุสมผลหรือไม่ (เช่น จำนวนคนหรือสัตว์ต้องเป็นจำนวนเต็มบวก) และตอบให้ตรงสิ่งที่โจทย์ถาม</p>
                        </div>
                      </div>

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่าง 2.1 · โจทย์จำนวนหัวและขา (ไก่–วัว)</div>
                        <p class="ex-q">ฟาร์มแห่งหนึ่งเลี้ยงไก่และวัวรวมกันทั้งหมด <b>25 ตัว</b> เมื่อนับขารวมกันทั้งหมดได้ <b>70 ขา</b> ฟาร์มนี้มีไก่และวัวอย่างละกี่ตัว</p>
                        <div class="ex-sol">
                          • กำหนดให้มีไก่ {m("x")} ตัว (ตัวละ 2 ขา) และมีวัว {m("y")} ตัว (ตัวละ 4 ขา)<br>
                          • สมการจำนวนตัว: {m("x + y = 25")} …(1) &nbsp;|&nbsp; สมการจำนวนขา: {m("2x + 4y = 70")} …(2)<br>
                          • นำ (1) × 2 ได้ {m("2x + 2y = 50")} …(3) แล้วนำ (2) − (3): {m("2y = 20")} → {m("y = 10")}<br>
                          • แทน {m("y = 10")} ใน (1): {m("x + 10 = 25")} → {m("x = 15")} (ตรวจขา: {m("2(15) + 4(10) = 70")} ขา ถูกต้อง)
                          <br><span class="ans-highlight">ตอบ มีไก่ 15 ตัว และวัว 10 ตัว</span>
                        </div>
                      </div>

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่าง 2.2 · โจทย์ซื้อสินค้าสองชนิด</div>
                        <p class="ex-q">ซื้อปากกา <b>3 ด้าม</b> และสมุด <b>2 เล่ม</b> จ่ายเงิน <b>85 บาท</b> แต่ถ้าซื้อปากกา <b>5 ด้าม</b> และสมุด <b>4 เล่ม</b> จ่ายเงิน <b>155 บาท</b> ปากกาด้ามละกี่บาท และสมุดเล่มละกี่บาท</p>
                        <div class="ex-sol">
                          • ให้ราคาปากกาด้ามละ {m("x")} บาท และราคาสมุดเล่มละ {m("y")} บาท<br>
                          • ตั้งระบบสมการ: {m("3x + 2y = 85")} …(1) และ {m("5x + 4y = 155")} …(2)<br>
                          • นำ (1) × 2 เพื่อทำหน้า {m("y")} ให้เป็น 4: {m("6x + 4y = 170")} …(3)<br>
                          • นำ (3) − (2): {m("x = 170 − 155 = 15")} แทนใน (1): {m("3(15) + 2y = 85")} → {m("2y = 40")} → {m("y = 20")}
                          <br><span class="ans-highlight">ตอบ ปากกาด้ามละ 15 บาท และสมุดเล่มละ 20 บาท</span>
                        </div>
                      </div>

                      <div class="warn-strip">
                        <b>จุดที่มักพลาดในห้องสอบ:</b> โจทย์จำนวนตั๋วหรือเหรียญมักถามเฉพาะตัวแปรใดตัวแปรหนึ่ง หรือถามผลต่าง/ผลรวม เช่น “มีเหรียญ 10 บาทมากกว่าเหรียญ 5 บาทกี่เหรียญ” เมื่อหา {m("x, y")} ได้แล้ว อย่าลืมอ่านคำถามท้ายโจทย์ซ้ำอีกครั้งก่อนตอบ
                      </div>
                    """,
                },
                {
                    "title": "โจทย์เลขสองหลักกลับหลัก และโจทย์พายเรือตามน้ำ–ทวนน้ำ",
                    "toc_title": "2.2 โจทย์เลขสองหลักกลับหลัก และพายเรือตามน้ำ–ทวนน้ำ",
                    "toc_desc": "ค่าประจำหลัก 10x + y และอัตราเร็วตามน้ำ (x + y) กับทวนน้ำ (x − y)",
                    "html": f"""
                      <div class="chapter-hero">
                        <div class="ch-tag">ส่วนที่ 2 · หน้า 2/2</div>
                        <h2 class="ch-title">โจทย์เลขสองหลักกลับหลัก และพายเรือตามน้ำ–ทวนน้ำ</h2>
                        <p class="ch-lead">โจทย์สองแนวนี้พบได้บ่อยมากทั้งในการสอบปลายภาค ม.3 และข้อสอบเข้า ม.4 หากเข้าใจสูตรโครงสร้างตั้งต้นแล้วจะตั้งสมการได้ทันที</p>
                      </div>

                      {SVG_BOAT_AND_DIGITS}

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่าง 2.3 · โจทย์เลขสองหลักกลับหลัก</div>
                        <p class="ex-q">จำนวนสองหลักจำนวนหนึ่งมีผลบวกของเลขโดดทั้งสองหลักเท่ากับ <b>9</b> ถ้าสลับที่เลขโดดหลักสิบกับหลักหน่วย จะได้จำนวนใหม่ที่มากกว่าจำนวนเดิมอยู่ <b>27</b> จงหาจำนวนเดิม</p>
                        <div class="ex-sol">
                          • ให้เลขโดดหลักสิบคือ {m("x")} และหลักหน่วยคือ {m("y")} → จำนวนเดิมคือ {m("10x + y")} และจำนวนใหม่คือ {m("10y + x")}<br>
                          • เงื่อนไขที่ 1 (ผลบวกเลขโดด): {m("x + y = 9")} …(1)<br>
                          • เงื่อนไขที่ 2 (จำนวนใหม่ − จำนวนเดิม = 27): {m("(10y + x) − (10x + y) = 27")} → {m("9y − 9x = 27")} หาร 9 ได้ {m("y − x = 3")} …(2)<br>
                          • นำ (1) + (2): {m("2y = 12")} → {m("y = 6")} แทนใน (1) ได้ {m("x = 3")} ดังนั้นจำนวนเดิมคือ {m("10(3) + 6 = 36")}
                          <br><span class="ans-highlight">ตอบ จำนวนเดิมคือ 36 (ตรวจ: 63 − 36 = 27)</span>
                        </div>
                      </div>

                      <div class="example-box">
                        <div class="ex-label">ตัวอย่าง 2.4 · โจทย์พายเรือตามน้ำ–ทวนน้ำ</div>
                        <p class="ex-q">เรือลำหนึ่งแล่นตามน้ำระยะทาง <b>36 กิโลเมตร</b> ใช้เวลา <b>2 ชั่วโมง</b> และแล่นทวนน้ำระยะทาง <b>36 กิโลเมตร</b> ใช้เวลา <b>3 ชั่วโมง</b> จงหาอัตราเร็วของเรือในน้ำนิ่งและอัตราเร็วของกระแสน้ำ</p>
                        <div class="ex-sol">
                          • ให้เรือในน้ำนิ่งมีอัตราเร็ว {m("x")} กม./ชม. และกระแสน้ำมีอัตราเร็ว {m("y")} กม./ชม.<br>
                          • อัตราเร็วตามน้ำ: {m("x + y = ")}{frac("36", "2")}{m(" = 18")} …(1) &nbsp;|&nbsp; อัตราเร็วทวนน้ำ: {m("x − y = ")}{frac("36", "3")}{m(" = 12")} …(2)<br>
                          • นำ (1) + (2): {m("2x = 30")} → {m("x = 15")} แทนใน (1) ได้ {m("15 + y = 18")} → {m("y = 3")}
                          <br><span class="ans-highlight">ตอบ เรือในน้ำนิ่ง 15 กม./ชม. และกระแสน้ำ 3 กม./ชม.</span>
                        </div>
                      </div>

                      <div class="warn-strip">
                        <b>ข้อควรระวังเรื่องเลขสองหลัก:</b> อย่าเขียนจำนวนสองหลักว่า {m("xy")} เพราะในพีชคณิต {m("xy")} หมายถึง {m("x × y")} ต้องเขียนเป็น {m("10x + y")} เสมอ และสำหรับเรือทวนน้ำ อัตราเร็วเรือในน้ำนิ่งต้องมากกว่ากระแสน้ำ ({m("x > y")}) เสมอ
                      </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 11,
                    "tag": "ผลบวกและผลต่างของสองจำนวน",
                    "body": "จำนวนสองจำนวนมีผลบวกเท่ากับ <b>48</b> และมีผลต่างเท่ากับ <b>14</b> จงหาจำนวนที่มากกว่า",
                    "short_ans": "31",
                    "sol_html": (
                        "<p>ให้จำนวนมากคือ x และจำนวนน้อยคือ y จะได้ x + y = 48 …(1) และ x − y = 14 …(2)<br>"
                        "นำ (1) + (2): 2x = 62 → x = 31 (และ y = 17) ดังนั้นจำนวนที่มากกว่าคือ <b>31</b></p>"
                    ),
                },
                {
                    "num": 12,
                    "tag": "โจทย์จำนวนสัตว์และขา",
                    "body": "สวนสัตว์จำลองมีนกกระจอกเทศ (2 ขา) และกวาง (4 ขา) รวมกันทั้งหมด <b>32 ตัว</b> เมื่อนับขารวมกันทั้งหมดได้ <b>94 ขา</b> สวนสัตว์นี้มีกวางกี่ตัว",
                    "short_ans": "15 ตัว",
                    "sol_html": (
                        "<p>ให้นกกระจอกเทศมี x ตัว และกวางมี y ตัว จะได้ x + y = 32 …(1) และ 2x + 4y = 94 …(2)<br>"
                        "นำ (1)×2 ได้ 2x + 2y = 64 …(3) แล้วนำ (2) − (3): 2y = 30 → y = 15 ดังนั้นมีกวาง <b>15 ตัว</b></p>"
                    ),
                },
                {
                    "num": 13,
                    "tag": "โจทย์ตั๋วเข้าชมพิพิธภัณฑ์",
                    "body": "พิพิธภัณฑ์จำหน่ายบัตรผู้ใหญ่ใบละ <b>80 บาท</b> และบัตรเด็กใบละ <b>50 บาท</b> ในวันหนึ่งขายบัตรได้รวมกัน <b>120 ใบ</b> ได้รับเงินทั้งหมด <b>7,650 บาท</b> วันนั้นขายบัตรผู้ใหญ่ได้กี่ใบ",
                    "short_ans": "55 ใบ",
                    "sol_html": (
                        "<p>ให้ขายบัตรผู้ใหญ่ x ใบ และบัตรเด็ก y ใบ จะได้ x + y = 120 …(1) และ 80x + 50y = 7,650 …(2)<br>"
                        "นำ (1)×50 ได้ 50x + 50y = 6,000 …(3) แล้วนำ (2) − (3): 30x = 1,650 → x = 55 ใบ ตอบ <b>55 ใบ</b></p>"
                    ),
                },
                {
                    "num": 14,
                    "tag": "โจทย์ซื้อสินค้าสองชนิด",
                    "body": "ที่ร้านเบเกอรี่ มินซื้อขนมปัง <b>4 ชิ้น</b> และเค้ก <b>3 ชิ้น</b> จ่ายเงิน <b>255 บาท</b> ส่วนฟ้าซื้อขนมปัง <b>2 ชิ้น</b> และเค้ก <b>5 ชิ้น</b> จ่ายเงิน <b>285 บาท</b> ถ้าพลอยซื้อขนมปัง <b>1 ชิ้น</b> และเค้ก <b>1 ชิ้น</b> ต้องจ่ายเงินกี่บาท",
                    "short_ans": "75 บาท",
                    "sol_html": (
                        "<p>ให้ขนมปังชิ้นละ x บาท และเค้กชิ้นละ y บาท จะได้ 4x + 3y = 255 …(1) และ 2x + 5y = 285 …(2)<br>"
                        "นำ (2)×2 ได้ 4x + 10y = 570 …(3) แล้วนำ (3) − (1): 7y = 315 → y = 45<br>"
                        "แทน y = 45 ใน (1): 4x + 135 = 255 → x = 30 รวมอย่างละ 1 ชิ้น = 30 + 45 = <b>75 บาท</b></p>"
                    ),
                },
                {
                    "num": 15,
                    "tag": "โจทย์จำนวนเหรียญ",
                    "body": "ในกระปุกออมสินมีเหรียญ <b>5 บาท</b> และเหรียญ <b>10 บาท</b> รวมกันทั้งหมด <b>42 เหรียญ</b> คิดเป็นเงินรวม <b>335 บาท</b> มีเหรียญ 10 บาทมากกว่าเหรียญ 5 บาทอยู่กี่เหรียญ",
                    "short_ans": "8 เหรียญ",
                    "sol_html": (
                        "<p>ให้มีเหรียญ 5 บาท x เหรียญ และเหรียญ 10 บาท y เหรียญ จะได้ x + y = 42 …(1) และ 5x + 10y = 335 …(2)<br>"
                        "นำ (1)×5 ได้ 5x + 5y = 210 …(3) แล้วนำ (2) − (3): 5y = 125 → y = 25 และ x = 17<br>"
                        "ดังนั้นเหรียญ 10 บาทมากกว่าเหรียญ 5 บาทอยู่ 25 − 17 = <b>8 เหรียญ</b></p>"
                    ),
                },
                {
                    "num": 16,
                    "tag": "โจทย์อายุ (ปัจจุบันและอนาคต)",
                    "body": "ปัจจุบันแม่มีอายุมากกว่าลูก <b>24 ปี</b> อีก <b>6 ปีข้างหน้า</b> อายุของแม่จะเป็น <b>2 เท่า</b>ของอายุลูก ปัจจุบันลูกมีอายุกี่ปี",
                    "short_ans": "18 ปี",
                    "sol_html": (
                        "<p>ให้ปัจจุบันแม่อายุ x ปี และลูกอายุ y ปี จะได้ x − y = 24 …(1)<br>"
                        "อีก 6 ปีข้างหน้า: x + 6 = 2(y + 6) → x − 2y = 6 …(2)<br>"
                        "นำ (1) − (2): (−y) − (−2y) = 24 − 6 → y = 18 ดังนั้นปัจจุบันลูกอายุ <b>18 ปี</b></p>"
                    ),
                },
                {
                    "num": 17,
                    "tag": "โจทย์เลขสองหลักกลับหลัก",
                    "body": "จำนวนสองหลักจำนวนหนึ่งมีผลบวกของเลขโดดทั้งสองหลักเท่ากับ <b>11</b> ถ้าสลับที่เลขโดดหลักสิบกับหลักหน่วย จะได้จำนวนใหม่ที่น้อยกว่าจำนวนเดิมอยู่ <b>45</b> จงหาจำนวนเดิม",
                    "short_ans": "83",
                    "sol_html": (
                        "<p>ให้หลักสิบคือ x หลักหน่วยคือ y จะได้ x + y = 11 …(1)<br>"
                        "(10x + y) − (10y + x) = 45 → 9x − 9y = 45 → x − y = 5 …(2)<br>"
                        "นำ (1) + (2): 2x = 16 → x = 8 และ y = 3 ดังนั้นจำนวนเดิมคือ <b>83</b></p>"
                    ),
                },
                {
                    "num": 18,
                    "tag": "โจทย์พายเรือตามน้ำ–ทวนน้ำ",
                    "body": "เรือหางยาวแล่นตามน้ำระยะทาง <b>48 กิโลเมตร</b> ใช้เวลา <b>3 ชั่วโมง</b> และแล่นทวนน้ำระยะทาง <b>40 กิโลเมตร</b> ใช้เวลา <b>4 ชั่วโมง</b> จงหาอัตราเร็วของเรือในน้ำนิ่ง",
                    "short_ans": "13 กม./ชม.",
                    "sol_html": (
                        f"<p>ให้เรือในน้ำนิ่งเร็ว x กม./ชม. และกระแสน้ำเร็ว y กม./ชม.<br>"
                        f"ตามน้ำ: x + y = {frac('48', '3')} = 16 …(1) &nbsp;|&nbsp; ทวนน้ำ: x − y = {frac('40', '4')} = 10 …(2)<br>"
                        "นำ (1) + (2): 2x = 26 → x = 13 ดังนั้นอัตราเร็วของเรือในน้ำนิ่งคือ <b>13 กม./ชม.</b></p>"
                    ),
                },
                {
                    "num": 19,
                    "tag": "โจทย์เรขาคณิต (สี่เหลี่ยมผืนผ้า)",
                    "body": "รูปสี่เหลี่ยมผืนผ้ารูปหนึ่งมีความยาวรอบรูป <b>56 เซนติเมตร</b> ถ้าด้านยาวยาวกว่าสองเท่าของด้านกว้างอยู่ <b>4 เซนติเมตร</b> จงหาพื้นที่ของรูปสี่เหลี่ยมผืนผ้ารูปนี้",
                    "short_ans": "160 ตร.ซม.",
                    "sol_html": (
                        "<p>ให้ด้านยาว x ซม. กว้าง y ซม. จากรอบรูป: 2(x + y) = 56 → x + y = 28 …(1) และ x = 2y + 4 …(2)<br>"
                        "แทน (2) ใน (1): (2y + 4) + y = 28 → 3y = 24 → y = 8 และ x = 2(8) + 4 = 20 ซม.<br>"
                        "ดังนั้นพื้นที่ = 20 × 8 = <b>160 ตร.ซม.</b></p>"
                    ),
                },
                {
                    "num": 20,
                    "tag": "โจทย์ผสมสารละลาย (ประยุกต์)",
                    "body": "ห้องทดลองมีน้ำเกลือเข้มข้น <b>10%</b> และน้ำเกลือเข้มข้น <b>25%</b> หากต้องการนำมาผสมกันให้ได้น้ำเกลือเข้มข้น <b>15%</b> ปริมาณรวม <b>300 มิลลิลิตร</b> จะต้องใช้น้ำเกลือเข้มข้น 25% กี่มิลลิลิตร",
                    "short_ans": "100 มล.",
                    "sol_html": (
                        "<p>ให้ใช้น้ำเกลือ 10% จำนวน x มล. และ 25% จำนวน y มล. จะได้ x + y = 300 …(1)<br>"
                        "ปริมาณเกลือรวม: 0.10x + 0.25y = 0.15(300) = 45 → คูณ 100 ได้ 10x + 25y = 4,500 …(2)<br>"
                        "นำ (2) − 10×(1): 15y = 1,500 → y = 100 มล. ตอบ <b>100 มล.</b></p>"
                    ),
                },
            ],
        },
    ],
}


if __name__ == "__main__":
    verify_all_math()
    print("ALL 20 EXERCISES + WORKED EXAMPLES VERIFIED BY PYTHON ASSERT.")
    info = build_handout_pdf(SPEC, OUTPUT_PDF)
    print("BUILD COMPLETE:", info)
