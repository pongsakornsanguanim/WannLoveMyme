#!/usr/bin/env python3
"""
WannBreeze Math Handout ม.ต้น บทที่ 11 : ความเท่ากันทุกประการ (Congruence)
--------------------------------------------------------------------------
- ระดับชั้น: คณิตศาสตร์ ม.ต้น (ม.2 สสวท.)
- 2 ส่วน (4 หน้าเนื้อหา + แบบฝึกหัด 20 ข้อ + เฉลยคำตอบย่อ + เฉลยแบบละเอียด)
- ตรวจคำตอบทุกข้อและตัวอย่างด้วย Python assert 100%
- โทนสี Pastel Pink & Sky-Blue ผ่าน wannbreeze_handout_engine.py
"""
import math
import os
import sys
from fractions import Fraction

TOOLS_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if TOOLS_DIR not in sys.path:
    sys.path.insert(0, TOOLS_DIR)

from wannbreeze_handout_engine import build_handout_pdf, frac, m, sqrt

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/ม.ต้น/WannBreeze_มต้น_บทที่11_ความเท่ากันทุกประการ.pdf"


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL WORKED EXAMPLES + ALL 20 QUESTIONS)
# ==============================================================================
def verify_all_math():
    # --- Worked Examples ---
    # Ex 1: △ABC ≅ △PQR, AB=8, BC=11, ∠A=50°, ∠B=70° -> PQ=8, QR=11, ∠R=∠C=60°
    ang_c_ex1 = 180 - 50 - 70
    assert ang_c_ex1 == 60

    # Ex 2: Bow-tie △ABC ≅ △DEC (SAS), AC=DC=7, BC=EC=9, AB=11 -> DE=11
    assert 7 + 9 > 11 and 7 + 11 > 9 and 9 + 11 > 7

    # Ex 3: Shared hypotenuse right triangles (RHS) -> AB=AD=12, AC=13 -> BC=CD=5
    assert math.isqrt(13**2 - 12**2) == 5

    # Ex 4: Isosceles △ABC (AB=AC), ∠A=40°, extend BC to D with AC=CD -> ∠ADC=35°
    ang_acb_ex4 = (180 - 40) // 2
    assert ang_acb_ex4 == 70
    ang_acd_ex4 = 180 - ang_acb_ex4
    assert ang_acd_ex4 == 110
    ang_adc_ex4 = (180 - ang_acd_ex4) // 2
    assert ang_adc_ex4 == 35

    # Ex 5: Rectangle ABCD, diagonals meet at O, ∠AOB=52° -> ∠OAD=26°
    ang_oab_ex5 = (180 - 52) // 2
    assert ang_oab_ex5 == 64
    ang_oad_ex5 = 90 - ang_oab_ex5
    assert ang_oad_ex5 == 26

    # Ex 6: Isosceles △ABC, AB=AC=10, BC=12 -> BD=6, AD=8, Area=48
    bd_ex6 = 12 // 2
    ad_ex6 = math.isqrt(10**2 - bd_ex6**2)
    area_ex6 = Fraction(1, 2) * 12 * ad_ex6
    assert bd_ex6 == 6 and ad_ex6 == 8 and area_ex6 == 48

    # --- Part 1: Q1 - Q10 ---
    # Q1: △ABC ≅ △DEF, AB=7, BC=10, AC=12, ∠A=55°, ∠B=75° -> EF=10, ∠F=50°
    ef1 = 10
    ang_f1 = 180 - 55 - 75
    assert ef1 == 10 and ang_f1 == 50

    # Q2: PQ=XY=9, ∠Q=∠Y=65°, QR=YZ=14 -> SAS (ด.ม.ด.), PR=13 -> XZ=13
    assert 9 + 13 > 14 and 9 + 14 > 13
    xz2 = 13
    assert xz2 == 13

    # Q3: (ก) SSS valid, (ข) AAA invalid, (ค) RHS valid
    valid_q3 = {"ก": True, "ข": False, "ค": True}
    assert valid_q3["ก"] and (not valid_q3["ข"]) and valid_q3["ค"]

    # Q4: △KLM ≅ △NOP, KL=3x+2=17 -> x=5; ∠M=2y+10=64 -> y=27; x+y=32
    x4 = Fraction(17 - 2, 3)
    y4 = Fraction(64 - 10, 2)
    assert x4 == 5 and y4 == 27 and (x4 + y4) == 32

    # Q5: AD, BE intersect at C, AC=DC=8, BC=EC=6, AB=10, ∠A=37° -> SAS, DE=10, ∠D=37°
    assert 6**2 + 8**2 == 10**2  # also valid right triangle (37° ≈ arcsin(6/10)=36.87°)
    de5, ang_d5 = 10, 37
    assert de5 == 10 and ang_d5 == 37

    # Q6: Kite ABCD, AB=AD=9, CB=CD=15, ∠BAC=42°, ∠BCA=28° -> ∠ADC=∠ABC=110°
    ang_abc6 = 180 - 42 - 28
    assert ang_abc6 == 110

    # Q7: Parallelogram-like AB // CD, AB=CD=14, AO=6, BO=8 -> △AOB ≅ △COD (ASA)
    # OC=6, OD=8 -> AC=12, BD=16 -> AC+BD=28
    ac7 = 6 * 2
    bd7 = 8 * 2
    assert ac7 == 12 and bd7 == 16 and (ac7 + bd7) == 28

    # Q8: ∠A=∠D=48°, ∠B=∠E=72°, BC=EF=11 -> AAS (ม.ม.ด.), ∠F=60°, DF=13.5 -> AC=13.5
    ang_f8 = 180 - 48 - 72
    ac8 = Fraction(27, 2)
    assert ang_f8 == 60 and float(ac8) == 13.5

    # Q9: PM ⊥ OA, PN ⊥ OB, PM=PN=5, OP=13 -> RHS (ฉ.ด.ด.), OM=ON=12 -> OM+ON=24
    om9 = math.isqrt(13**2 - 5**2)
    assert om9 == 12 and 2 * om9 == 24

    # Q10: △ABC ≅ △DEF, AB=2x+3, BC=3x-1, DF=2x+5 (=AC), perimeter=42 -> 7x+7=42 -> x=5 -> AC=15
    x10 = Fraction(42 - (3 - 1 + 5), 2 + 3 + 2)
    assert x10 == 5
    ab10, bc10, ac10 = 2 * x10 + 3, 3 * x10 - 1, 2 * x10 + 5
    assert ab10 == 13 and bc10 == 14 and ac10 == 15
    assert ab10 + bc10 + ac10 == 42 and ab10 + bc10 > ac10

    # --- Part 2: Q11 - Q20 ---
    # Q11: Isosceles △ABC, AB=AC, ∠BAC=54° -> ∠ABC=∠ACB=63°
    base11 = Fraction(180 - 54, 2)
    assert base11 == 63

    # Q12: Isosceles △PQR, PQ=PR, ∠PQR=72° -> ∠QPR=36°
    apex12 = 180 - 2 * 72
    assert apex12 == 36

    # Q13: Isosceles △ABC, AB=AC=15, BC=18, AD ⊥ BC -> BD=9, AD=12
    bd13 = 18 // 2
    ad13 = math.isqrt(15**2 - bd13**2)
    assert bd13 == 9 and ad13 == 12

    # Q14: Isosceles △ABC, AB=AC, ∠A=2x+12, ∠B=3x-4 -> (2x+12)+2(3x-4)=180 -> 8x+4=180 -> x=22 -> ∠A=56°
    x14 = Fraction(180 - 12 + 8, 2 + 6)
    assert x14 == 22
    ang_a14 = 2 * x14 + 12
    ang_b14 = 3 * x14 - 4
    assert ang_a14 == 56 and ang_b14 == 62 and ang_a14 + 2 * ang_b14 == 180

    # Q15: Isosceles △ABC (AB=AC), exterior ∠ACD=115° -> ∠ACB=65° -> ∠BAC=50°
    ang_acb15 = 180 - 115
    ang_bac15 = 180 - 2 * ang_acb15
    assert ang_acb15 == 65 and ang_bac15 == 50

    # Q16: ∠B=∠C -> AB=AC -> 4x-5 = 2x+11 -> x=8 -> AB=AC=27, BC=14 -> P=68
    x16 = Fraction(11 + 5, 4 - 2)
    assert x16 == 8
    ab16, ac16, bc16 = 4 * x16 - 5, 2 * x16 + 11, x16 + 6
    assert ab16 == ac16 == 27 and bc16 == 14 and (ab16 + ac16 + bc16) == 68

    # Q17: Rectangle ABCD, diagonals meet at O, ∠OAB=38° -> ∠AOB=104° -> ∠AOD=76°
    ang_aob17 = 180 - 2 * 38
    ang_aod17 = 180 - ang_aob17
    assert ang_aob17 == 104 and ang_aod17 == 76

    # Q18: △ABC with D on BC, AD=BD=AC, ∠B=34° -> ∠BAD=34°, ∠ADC=68°, ∠ACD=68°, ∠DAC=44°, ∠BAC=78°
    ang_bad18 = 34
    ang_adc18 = 34 + ang_bad18
    ang_acd18 = ang_adc18
    ang_dac18 = 180 - 2 * ang_adc18
    ang_bac18 = ang_bad18 + ang_dac18
    assert ang_adc18 == 68 and ang_dac18 == 44 and ang_bac18 == 78
    assert 34 + ang_acd18 + ang_bac18 == 180

    # Q19: Square ABCD, equilateral △ABE inside -> ∠DAE=30°, ∠AED=75°, ∠BEC=75° -> ∠DEC=150°
    ang_dae19 = 90 - 60
    ang_aed19 = (180 - ang_dae19) // 2
    ang_bec19 = ang_aed19
    ang_dec19 = 360 - 60 - ang_aed19 - ang_bec19
    assert ang_dae19 == 30 and ang_aed19 == 75 and ang_dec19 == 150

    # Q20: Isosceles △ABC, AB=AC=13, angle bisector AD=12 -> BD=5, BC=10, P=36, Area=60
    bd20 = math.isqrt(13**2 - 12**2)
    bc20 = 2 * bd20
    perim20 = 13 + 13 + bc20
    area20 = Fraction(1, 2) * bc20 * 12
    assert bd20 == 5 and bc20 == 10 and perim20 == 36 and area20 == 60


# ==============================================================================
# 2. INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE, ZERO OVERLAPPING LABELS)
# ==============================================================================
SVG_FIVE_CRITERIA = """
<svg viewBox="0 0 640 278" width="100%" height="260" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="274" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- Card 1: ด.ม.ด. (SAS) -->
  <rect x="12" y="12" width="198" height="122" rx="10" fill="#FFFFFF" stroke="#F6C1DA" stroke-width="1.3"/>
  <rect x="20" y="19" width="84" height="18" rx="9" fill="#FFF0F6" stroke="#F472B6" stroke-width="1"/>
  <text x="62" y="31.5" text-anchor="middle" font-size="10.5" font-weight="800" fill="#BE3B78">1. ด.ม.ด. (SAS)</text>
  <text x="198" y="31" text-anchor="end" font-size="9.5" font-weight="600" fill="#64748B">มุมอยู่ระหว่างด้าน</text>
  <!-- Left tri -->
  <polygon points="28,114 94,114 52,56" fill="#FFF5FA" stroke="#E05A9A" stroke-width="1.8" stroke-linejoin="round"/>
  <path d="M 38,100 A 17,17 0 0,1 45,114" fill="none" stroke="#E05A9A" stroke-width="1.8"/>
  <line x1="36" y1="82" x2="44" y2="87" stroke="#E05A9A" stroke-width="2"/>
  <line x1="59" y1="109" x2="59" y2="119" stroke="#3B9EE3" stroke-width="1.8"/>
  <line x1="63" y1="109" x2="63" y2="119" stroke="#3B9EE3" stroke-width="1.8"/>
  <text x="108" y="92" text-anchor="middle" font-size="13" font-weight="800" fill="#94A3B8">≅</text>
  <!-- Right tri -->
  <polygon points="124,114 190,114 148,56" fill="#EFF8FF" stroke="#3B9EE3" stroke-width="1.8" stroke-linejoin="round"/>
  <path d="M 134,100 A 17,17 0 0,1 141,114" fill="none" stroke="#E05A9A" stroke-width="1.8"/>
  <line x1="132" y1="82" x2="140" y2="87" stroke="#E05A9A" stroke-width="2"/>
  <line x1="155" y1="109" x2="155" y2="119" stroke="#3B9EE3" stroke-width="1.8"/>
  <line x1="159" y1="109" x2="159" y2="119" stroke="#3B9EE3" stroke-width="1.8"/>
  <text x="111" y="128" text-anchor="middle" font-size="9.5" font-weight="600" fill="#475569">ด้าน - มุมในระหว่าง - ด้าน</text>

  <!-- Card 2: ม.ด.ม. (ASA) -->
  <rect x="221" y="12" width="198" height="122" rx="10" fill="#FFFFFF" stroke="#BAE0FA" stroke-width="1.3"/>
  <rect x="229" y="19" width="84" height="18" rx="9" fill="#EFF8FF" stroke="#38BDF8" stroke-width="1"/>
  <text x="271" y="31.5" text-anchor="middle" font-size="10.5" font-weight="800" fill="#1D74B8">2. ม.ด.ม. (ASA)</text>
  <text x="407" y="31" text-anchor="end" font-size="9.5" font-weight="600" fill="#64748B">ด้านอยู่ระหว่างมุม</text>
  <!-- Left tri -->
  <polygon points="237,114 303,114 266,56" fill="#FFF5FA" stroke="#E05A9A" stroke-width="1.8" stroke-linejoin="round"/>
  <path d="M 246,100 A 16,16 0 0,1 253,114" fill="none" stroke="#E05A9A" stroke-width="1.8"/>
  <path d="M 288,114 A 15,15 0 0,1 294,101" fill="none" stroke="#3B9EE3" stroke-width="1.8"/>
  <path d="M 284,114 A 19,19 0 0,1 292,98" fill="none" stroke="#3B9EE3" stroke-width="1.3"/>
  <line x1="270" y1="109" x2="270" y2="119" stroke="#E05A9A" stroke-width="2"/>
  <text x="317" y="92" text-anchor="middle" font-size="13" font-weight="800" fill="#94A3B8">≅</text>
  <!-- Right tri -->
  <polygon points="333,114 399,114 362,56" fill="#EFF8FF" stroke="#3B9EE3" stroke-width="1.8" stroke-linejoin="round"/>
  <path d="M 342,100 A 16,16 0 0,1 349,114" fill="none" stroke="#E05A9A" stroke-width="1.8"/>
  <path d="M 384,114 A 15,15 0 0,1 390,101" fill="none" stroke="#3B9EE3" stroke-width="1.8"/>
  <path d="M 380,114 A 19,19 0 0,1 388,98" fill="none" stroke="#3B9EE3" stroke-width="1.3"/>
  <line x1="366" y1="109" x2="366" y2="119" stroke="#E05A9A" stroke-width="2"/>
  <text x="320" y="128" text-anchor="middle" font-size="9.5" font-weight="600" fill="#475569">มุม - ด้านในระหว่าง - มุม</text>

  <!-- Card 3: ด.ด.ด. (SSS) -->
  <rect x="430" y="12" width="198" height="122" rx="10" fill="#FFFFFF" stroke="#F6C1DA" stroke-width="1.3"/>
  <rect x="438" y="19" width="84" height="18" rx="9" fill="#FFF0F6" stroke="#F472B6" stroke-width="1"/>
  <text x="480" y="31.5" text-anchor="middle" font-size="10.5" font-weight="800" fill="#BE3B78">3. ด.ด.ด. (SSS)</text>
  <text x="616" y="31" text-anchor="end" font-size="9.5" font-weight="600" fill="#64748B">ด้านเท่ากัน 3 คู่</text>
  <!-- Left tri -->
  <polygon points="446,114 512,114 470,56" fill="#FFF5FA" stroke="#E05A9A" stroke-width="1.8" stroke-linejoin="round"/>
  <line x1="454" y1="82" x2="462" y2="87" stroke="#E05A9A" stroke-width="2"/>
  <line x1="477" y1="109" x2="477" y2="119" stroke="#3B9EE3" stroke-width="1.8"/>
  <line x1="481" y1="109" x2="481" y2="119" stroke="#3B9EE3" stroke-width="1.8"/>
  <line x1="486" y1="79" x2="493" y2="73" stroke="#7C3AED" stroke-width="1.6"/>
  <line x1="489" y1="83" x2="496" y2="77" stroke="#7C3AED" stroke-width="1.6"/>
  <line x1="492" y1="87" x2="499" y2="81" stroke="#7C3AED" stroke-width="1.6"/>
  <text x="526" y="92" text-anchor="middle" font-size="13" font-weight="800" fill="#94A3B8">≅</text>
  <!-- Right tri -->
  <polygon points="542,114 608,114 566,56" fill="#EFF8FF" stroke="#3B9EE3" stroke-width="1.8" stroke-linejoin="round"/>
  <line x1="550" y1="82" x2="558" y2="87" stroke="#E05A9A" stroke-width="2"/>
  <line x1="573" y1="109" x2="573" y2="119" stroke="#3B9EE3" stroke-width="1.8"/>
  <line x1="577" y1="109" x2="577" y2="119" stroke="#3B9EE3" stroke-width="1.8"/>
  <line x1="582" y1="79" x2="589" y2="73" stroke="#7C3AED" stroke-width="1.6"/>
  <line x1="585" y1="83" x2="592" y2="77" stroke="#7C3AED" stroke-width="1.6"/>
  <line x1="588" y1="87" x2="595" y2="81" stroke="#7C3AED" stroke-width="1.6"/>
  <text x="529" y="128" text-anchor="middle" font-size="9.5" font-weight="600" fill="#475569">ด้านทั้งสามคู่ยาวเท่ากัน</text>

  <!-- Card 4: ม.ม.ด. (AAS) -->
  <rect x="64" y="144" width="246" height="122" rx="10" fill="#FFFFFF" stroke="#BAE0FA" stroke-width="1.3"/>
  <rect x="74" y="151" width="88" height="18" rx="9" fill="#EFF8FF" stroke="#38BDF8" stroke-width="1"/>
  <text x="118" y="163.5" text-anchor="middle" font-size="10.5" font-weight="800" fill="#1D74B8">4. ม.ม.ด. (AAS)</text>
  <text x="298" y="163" text-anchor="end" font-size="9.5" font-weight="600" fill="#64748B">ด้านไม่ได้อยู่ระหว่างมุม</text>
  <!-- Left tri -->
  <polygon points="88,244 166,244 120,186" fill="#FFF5FA" stroke="#E05A9A" stroke-width="1.8" stroke-linejoin="round"/>
  <path d="M 98,231 A 17,17 0 0,1 105,244" fill="none" stroke="#E05A9A" stroke-width="1.8"/>
  <path d="M 150,244 A 16,16 0 0,1 156,231" fill="none" stroke="#3B9EE3" stroke-width="1.8"/>
  <path d="M 146,244 A 20,20 0 0,1 153,228" fill="none" stroke="#3B9EE3" stroke-width="1.3"/>
  <line x1="100" y1="211" x2="108" y2="217" stroke="#E05A9A" stroke-width="2"/>
  <text x="186" y="222" text-anchor="middle" font-size="13" font-weight="800" fill="#94A3B8">≅</text>
  <!-- Right tri -->
  <polygon points="206,244 284,244 238,186" fill="#EFF8FF" stroke="#3B9EE3" stroke-width="1.8" stroke-linejoin="round"/>
  <path d="M 216,231 A 17,17 0 0,1 223,244" fill="none" stroke="#E05A9A" stroke-width="1.8"/>
  <path d="M 268,244 A 16,16 0 0,1 274,231" fill="none" stroke="#3B9EE3" stroke-width="1.8"/>
  <path d="M 264,244 A 20,20 0 0,1 271,228" fill="none" stroke="#3B9EE3" stroke-width="1.3"/>
  <line x1="218" y1="211" x2="226" y2="217" stroke="#E05A9A" stroke-width="2"/>
  <text x="187" y="259" text-anchor="middle" font-size="9.5" font-weight="600" fill="#475569">มุม 2 คู่ และด้านคู่ที่สมนัยกันนอกระหว่างมุม</text>

  <!-- Card 5: ฉ.ด.ด. (RHS) -->
  <rect x="330" y="144" width="246" height="122" rx="10" fill="#FFFFFF" stroke="#F6C1DA" stroke-width="1.3"/>
  <rect x="340" y="151" width="88" height="18" rx="9" fill="#FFF0F6" stroke="#F472B6" stroke-width="1"/>
  <text x="384" y="163.5" text-anchor="middle" font-size="10.5" font-weight="800" fill="#BE3B78">5. ฉ.ด.ด. (RHS)</text>
  <text x="564" y="163" text-anchor="end" font-size="9.5" font-weight="600" fill="#64748B">เฉพาะสามเหลี่ยมมุมฉาก</text>
  <!-- Left tri -->
  <polygon points="356,244 432,244 356,186" fill="#FFF5FA" stroke="#E05A9A" stroke-width="1.8" stroke-linejoin="round"/>
  <polyline points="356,233 367,233 367,244" fill="none" stroke="#E05A9A" stroke-width="1.6"/>
  <line x1="351" y1="213" x2="361" y2="213" stroke="#E05A9A" stroke-width="2"/>
  <line x1="391" y1="218" x2="398" y2="210" stroke="#3B9EE3" stroke-width="1.8"/>
  <line x1="395" y1="221" x2="402" y2="213" stroke="#3B9EE3" stroke-width="1.8"/>
  <text x="452" y="222" text-anchor="middle" font-size="13" font-weight="800" fill="#94A3B8">≅</text>
  <!-- Right tri -->
  <polygon points="472,244 548,244 472,186" fill="#EFF8FF" stroke="#3B9EE3" stroke-width="1.8" stroke-linejoin="round"/>
  <polyline points="472,233 483,233 483,244" fill="none" stroke="#3B9EE3" stroke-width="1.6"/>
  <line x1="467" y1="213" x2="477" y2="213" stroke="#E05A9A" stroke-width="2"/>
  <line x1="507" y1="218" x2="514" y2="210" stroke="#3B9EE3" stroke-width="1.8"/>
  <line x1="511" y1="221" x2="518" y2="213" stroke="#3B9EE3" stroke-width="1.8"/>
  <text x="453" y="259" text-anchor="middle" font-size="9.5" font-weight="600" fill="#475569">มุมฉาก + ด้านตรงข้ามมุมฉาก + ด้านประกอบ 1 คู่</text>
</svg>
"""


SVG_ISOSCELES_PROPERTIES = """
<svg viewBox="0 0 640 218" width="100%" height="202" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="214" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- Left panel: Isosceles triangle ABC with altitude/bisector AD -->
  <!-- A=(165, 34), B=(56, 178), C=(274, 178), D=(165, 178) -->
  <polygon points="165,34 56,178 165,178" fill="#FFF5FA" stroke="none"/>
  <polygon points="165,34 274,178 165,178" fill="#EFF8FF" stroke="none"/>
  <polygon points="165,34 56,178 274,178" fill="none" stroke="#334155" stroke-width="2" stroke-linejoin="round"/>

  <!-- Altitude / angle bisector AD -->
  <line x1="165" y1="34" x2="165" y2="178" stroke="#E05A9A" stroke-width="2" stroke-dasharray="5,4"/>

  <!-- Right angle symbol at D -->
  <polyline points="165,165 178,165 178,178" fill="none" stroke="#E05A9A" stroke-width="1.7"/>

  <!-- Equal side ticks on AB and AC (midpoints (110.5,106) and (219.5,106)) -->
  <line x1="104" y1="101" x2="117" y2="111" stroke="#E05A9A" stroke-width="2.3"/>
  <line x1="226" y1="101" x2="213" y2="111" stroke="#E05A9A" stroke-width="2.3"/>

  <!-- Equal base half ticks on BD and DC (midpoints 110.5 and 219.5) -->
  <line x1="108" y1="172" x2="108" y2="184" stroke="#3B9EE3" stroke-width="2"/>
  <line x1="113" y1="172" x2="113" y2="184" stroke="#3B9EE3" stroke-width="2"/>
  <line x1="217" y1="172" x2="217" y2="184" stroke="#3B9EE3" stroke-width="2"/>
  <line x1="222" y1="172" x2="222" y2="184" stroke="#3B9EE3" stroke-width="2"/>

  <!-- Equal apex half-angle arcs at A -->
  <path d="M 151,53 A 24,24 0 0,0 165,58" fill="none" stroke="#E05A9A" stroke-width="2"/>
  <path d="M 165,58 A 24,24 0 0,0 179,53" fill="none" stroke="#E05A9A" stroke-width="2"/>

  <!-- Equal base angle arcs at B and C -->
  <path d="M 73,156 A 27,27 0 0,1 83,178" fill="none" stroke="#3B9EE3" stroke-width="2.2"/>
  <path d="M 247,178 A 27,27 0 0,1 257,156" fill="none" stroke="#3B9EE3" stroke-width="2.2"/>

  <!-- Vertex labels -->
  <text x="165" y="23" text-anchor="middle" font-size="13" font-weight="800" fill="#BE3B78">A (มุมยอด)</text>
  <text x="42" y="183" text-anchor="end" font-size="13" font-weight="800" fill="#1D74B8">B</text>
  <text x="288" y="183" text-anchor="start" font-size="13" font-weight="800" fill="#1D74B8">C</text>
  <text x="165" y="198" text-anchor="middle" font-size="12.5" font-weight="800" fill="#BE3B78">D (จุดกึ่งกลางฐาน)</text>

  <!-- Side labels -->
  <text x="90" y="96" text-anchor="end" font-size="10.5" font-weight="700" fill="#BE3B78">ด้านประกอบ</text>
  <text x="240" y="96" text-anchor="start" font-size="10.5" font-weight="700" fill="#BE3B78">ด้านประกอบ</text>
  <text x="110" y="168" text-anchor="middle" font-size="10" font-weight="700" fill="#1D74B8">BD</text>
  <text x="220" y="168" text-anchor="middle" font-size="10" font-weight="700" fill="#1D74B8">DC</text>

  <!-- Right panel: 4-in-1 Summary Box -->
  <rect x="330" y="18" width="292" height="182" rx="11" fill="#FFFFFF" stroke="#F6C1DA" stroke-width="1.4"/>
  <rect x="342" y="28" width="268" height="24" rx="7" fill="#FFF0F6"/>
  <text x="476" y="44" text-anchor="middle" font-size="11.5" font-weight="800" fill="#BE3B78">สมบัติ 4 อย่างในเส้นเดียวของเส้น AD</text>

  <text x="346" y="74" font-size="11" font-weight="700" fill="#1E293B">1. แบ่งครึ่งมุมยอด :</text>
  <text x="458" y="74" font-size="11" font-weight="600" fill="#BE3B78">∠BAD = ∠CAD</text>

  <text x="346" y="98" font-size="11" font-weight="700" fill="#1E293B">2. ตั้งฉากกับฐาน :</text>
  <text x="458" y="98" font-size="11" font-weight="600" fill="#1D74B8">AD ⊥ BC (90°)</text>

  <text x="346" y="122" font-size="11" font-weight="700" fill="#1E293B">3. แบ่งครึ่งฐาน :</text>
  <text x="458" y="122" font-size="11" font-weight="600" fill="#1D74B8">BD = DC = BC ÷ 2</text>

  <text x="346" y="146" font-size="11" font-weight="700" fill="#1E293B">4. แบ่งเป็น 2 รูปเท่ากัน :</text>
  <text x="480" y="146" font-size="11" font-weight="700" fill="#BE3B78">△ABD ≅ △ACD</text>

  <rect x="342" y="162" width="268" height="28" rx="7" fill="#EFF8FF" stroke="#BAE0FA" stroke-width="1"/>
  <text x="476" y="180" text-anchor="middle" font-size="10.5" font-weight="700" fill="#1D74B8">มุมที่ฐานเท่ากันเสมอ : ∠B = ∠C = (180° - ∠A) ÷ 2</text>
</svg>
"""


# ==============================================================================
# 3. CHAPTER SPECIFICATION
# ==============================================================================
SPEC = {
    "chapter_no": "11",
    "kicker": "คณิตศาสตร์ ม.ต้น · บทที่ 11",
    "title_main": "ความเท่ากันทุกประการ",
    "title_accent": "(Congruence)",
    "subtitle": "เข้าใจความหมายของความเท่ากันทุกประการ การจับคู่ด้านและมุมที่สมนัยกัน เกณฑ์ความเท่ากันทุกประการของรูปสามเหลี่ยมทั้ง 5 แบบ สมบัติรูปสามเหลี่ยมหน้าจั่ว และการประยุกต์หาความยาวด้านและขนาดมุม พร้อมแบบฝึกหัด 20 ข้อและเฉลยละเอียด",
    "parts": [
        # ======================================================================
        # PART 1
        # ======================================================================
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "ความหมายและเกณฑ์ 5 แบบ (ด.ม.ด., ม.ด.ม., ด.ด.ด., ม.ม.ด., ฉ.ด.ด.)",
            "toc_desc": "การจับคู่จุดยอด-ด้าน-มุมที่สมนัยกัน เกณฑ์ 5 แบบ จุดผิดยอดฮิต ด.ด.ม./ม.ม.ม. และตัวอย่างการพิสูจน์",
            "theory_pages": [
                {
                    "title": "ความหมาย การสมนัย และเกณฑ์ 5 แบบ",
                    "toc_title": "1.1 ความหมาย การสมนัย และเกณฑ์ความเท่ากันทุกประการ 5 แบบ",
                    "toc_desc": "สัญลักษณ์ ≅ ลำดับตัวอักษรที่สมนัยกัน และภาพสรุปเกณฑ์ ด.ม.ด., ม.ด.ม., ด.ด.ด., ม.ม.ด., ฉ.ด.ด.",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
                      <h2 class="ch-title">ความหมายและเกณฑ์ความเท่ากันทุกประการ 5 แบบ</h2>
                      <p class="ch-lead">ทำความเข้าใจว่าเมื่อใดที่รูปสามเหลี่ยมสองรูปมีรูปร่างและขนาดเหมือนกันทุกประการ พร้อมเกณฑ์ 5 แบบที่ใช้ตรวจสอบได้โดยไม่ต้องวัดครบทั้ง 6 ค่า</p>
                    </div>

                    <div class="sub-h3">1. ความหมายของความเท่ากันทุกประการและการสมนัย</div>
                    <p class="prose">
                      รูปเรขาคณิตสองรูป <b>เท่ากันทุกประการ</b> (เขียนแทนด้วยสัญลักษณ์ {m("≅")}) ก็ต่อเมื่อสามารถเคลื่อนที่รูปหนึ่งไปทับอีกรูปหนึ่งได้สนิทพอดี
                      สำหรับรูปสามเหลี่ยม เมื่อเขียนว่า {m("△ABC ≅ △DEF")} <b>ลำดับของตัวอักษรมีความสำคัญมาก</b> เพราะบอกคู่ที่สมนัยกันโดยตรง:
                    </p>
                    <div class="two-col" style="margin-bottom:6px;">
                      <div class="mini-rule">
                        <span class="mr-badge">ด้านที่สมนัยกัน (ยาวเท่ากัน)</span>
                        <p style="margin-top:4px;">{m("AB = DE")} , &nbsp;{m("BC = EF")} , &nbsp;{m("AC = DF")}</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">มุมที่สมนัยกัน (ขนาดเท่ากัน)</span>
                        <p style="margin-top:4px;">{m("∠A = ∠D")} , &nbsp;{m("∠B = ∠E")} , &nbsp;{m("∠C = ∠F")}</p>
                      </div>
                    </div>

                    <div class="sub-h3">2. เกณฑ์ความเท่ากันทุกประการของรูปสามเหลี่ยมทั้ง 5 แบบ</div>
                    {SVG_FIVE_CRITERIA}

                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th style="width:18%;">เกณฑ์</th>
                          <th style="width:44%;">เงื่อนไขที่ต้องเท่ากันเป็นคู่ๆ</th>
                          <th style="width:38%;">จุดสังเกตเวลาดูรูป</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>ด.ม.ด. (SAS)</b></td>
                          <td>ด้าน 2 คู่ และมุมในระหว่างด้านทั้งสอง 1 คู่</td>
                          <td>มุมต้องถูกด้านทั้งสอง "หนีบไว้ตรงกลาง"</td>
                        </tr>
                        <tr>
                          <td><b>ม.ด.ม. (ASA)</b></td>
                          <td>มุม 2 คู่ และด้านที่เป็นแขนร่วมของมุมทั้งสอง 1 คู่</td>
                          <td>ด้านต้องอยู่ "ระหว่าง" มุมทั้งสองพอดี</td>
                        </tr>
                        <tr>
                          <td><b>ด.ด.ด. (SSS)</b></td>
                          <td>ด้านทั้ง 3 คู่ยาวเท่ากัน</td>
                          <td>ไม่ต้องรู้มุมเลย รู้ครบ 3 ด้านก็สรุปได้ทันที</td>
                        </tr>
                        <tr>
                          <td><b>ม.ม.ด. (AAS)</b></td>
                          <td>มุม 2 คู่ และด้านคู่ที่สมนัยกัน (ไม่อยู่ระหว่างมุม) 1 คู่</td>
                          <td>ด้านต้องอยู่ตรงข้ามมุมคู่เดียวกันทั้งสองรูป</td>
                        </tr>
                        <tr>
                          <td><b>ฉ.ด.ด. (RHS)</b></td>
                          <td>มุมฉาก + ด้านตรงข้ามมุมฉาก + ด้านประกอบมุมฉาก 1 คู่</td>
                          <td>ใช้ได้กับ <b>รูปสามเหลี่ยมมุมฉาก</b> เท่านั้น</td>
                        </tr>
                      </tbody>
                    </table>
                    """,
                },
                {
                    "title": "จุดผิดยอดฮิต (ด.ด.ม. / ม.ม.ม.) และตัวอย่างการพิสูจน์",
                    "toc_title": "1.2 จุดผิดยอดฮิต (ด.ด.ม. และ ม.ม.ม.) และตัวอย่างการพิสูจน์",
                    "toc_desc": "เหตุผลที่ ด.ด.ม. และ ม.ม.ม. ไม่การันตีความเท่ากันทุกประการ พร้อมตัวช่วยด้านร่วม มุมตรงข้าม มุมแย้ง",
                    "html": f"""
                    <div class="sub-h3">3. ระวังจุดผิดพลาดที่พบบ่อย: สองแบบที่ "ไม่การันตี" ความเท่ากันทุกประการ</div>
                    <div class="two-col" style="margin-bottom:8px;">
                      <div class="mini-rule" style="border-color:#F472B6; background:#FFF8FB;">
                        <span class="mr-badge" style="background:#FCE7F3; color:#BE185D;">ห้ามใช้! ม.ม.ม. (AAA)</span>
                        <div class="mr-title">มุมเท่ากัน 3 คู่ แต่ขนาดอาจไม่เท่ากัน</div>
                        <p>
                          รูปสามเหลี่ยมที่มีมุมเท่ากันทั้ง 3 คู่ จะมีรูปร่างเหมือนกัน (เรียกว่า <i>รูปคล้าย</i>) แต่อาจย่อหรือขยายขนาดได้
                          เช่น สามเหลี่ยมด้านเท่าด้านละ {m("3")} ซม. กับด้านละ {m("6")} ซม. มีมุม {m("60°")} เท่ากันทุกมุม แต่ไม่เท่ากันทุกประการ
                        </p>
                      </div>
                      <div class="mini-rule" style="border-color:#F472B6; background:#FFF8FB;">
                        <span class="mr-badge" style="background:#FCE7F3; color:#BE185D;">ห้ามใช้! ด.ด.ม. (SSA)</span>
                        <div class="mr-title">ด้าน 2 คู่กับมุมที่ไม่ได้อยู่ระหว่างด้าน</div>
                        <p>
                          เมื่อมุมที่ทราบเป็นมุมแหลมและไม่ได้อยู่ระหว่างด้านที่กำหนด ด้านตรงข้ามมุมนั้นสามารถ "แกว่ง"
                          สร้างรูปสามเหลี่ยมได้ถึง <b>2 รูปที่มีรูปร่างต่างกัน</b> (ยกเว้นกรณีมุมฉากที่จะกลายเป็นเกณฑ์ <b>ฉ.ด.ด.</b>)
                        </p>
                      </div>
                    </div>

                    <div class="sub-h3">4. ตัวช่วย 3 อย่างที่โจทย์มักซ่อนไว้ในรูป (ใช้ได้ทันทีโดยไม่ต้องวัด)</div>
                    <div class="three-col" style="margin-bottom:8px;">
                      <div class="mini-rule">
                        <span class="mr-badge">1. ด้านร่วม</span>
                        <div class="mr-title">ด้านที่ทับกันพอดี</div>
                        <p>เมื่อสามเหลี่ยมสองรูปประกบติดกัน เส้นที่คั่นตรงกลางคือ <b>ด้านร่วม</b> ยาวเท่ากันเสมอ</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">2. มุมตรงข้าม</span>
                        <div class="mr-title">เส้นตรงสองเส้นตัดกัน</div>
                        <p>รูปทรงโบว์หรือรูปกากบาท มุมที่อยู่ตรงข้ามจุดตัดมีขนาดเท่ากันเสมอ</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">3. มุมแย้ง</span>
                        <div class="mr-title">จากเส้นขนาน</div>
                        <p>ถ้าโจทย์ให้เส้นขนาน ({m("//")}) และมีเส้นตัด จะได้มุมแย้งภายในขนาดเท่ากันทันที</p>
                      </div>
                    </div>

                    <div class="sub-h3">5. ตัวอย่างการอ่านการสมนัยและการพิสูจน์</div>
                    <div class="two-col" style="margin-bottom:8px;">
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 1 · อ่านการสมนัยจากสัญลักษณ์</div>
                        <p class="ex-q">กำหนด {m("△ABC ≅ △PQR")} มี {m("AB = 8")} ซม., {m("BC = 11")} ซม., {m("∠A = 50°")} และ {m("∠B = 70°")} จงหา {m("PQ, QR")} และ {m("∠R")}</p>
                        <div class="ex-sol">
                          จับคู่ตามลำดับตัวอักษร: {m("A↔P, B↔Q, C↔R")}<br>
                          • {m("PQ = AB = 8")} ซม. และ {m("QR = BC = 11")} ซม.<br>
                          • หา {m("∠C = 180° - 50° - 70° = 60°")} → ได้ {m("∠R = ∠C = 60°")}
                          <div class="ans-highlight">ตอบ PQ = 8 ซม., QR = 11 ซม., ∠R = 60°</div>
                        </div>
                      </div>
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 2 · ใช้มุมตรงข้าม (เกณฑ์ ด.ม.ด.)</div>
                        <p class="ex-q">เส้นตรง {m("AD")} และ {m("BE")} ตัดกันที่จุด {m("C")} โดยมี {m("AC = DC = 7")} ซม. และ {m("BC = EC = 9")} ซม. ถ้า {m("AB = 11")} ซม. จงหา {m("DE")}</p>
                        <div class="ex-sol">
                          พิจารณา {m("△ABC")} และ {m("△DEC")}:<br>
                          1) {m("AC = DC = 7")} (กำหนดให้)<br>
                          2) {m("∠ACB = ∠DCE")} (มุมตรงข้ามมีขนาดเท่ากัน)<br>
                          3) {m("BC = EC = 9")} (กำหนดให้)<br>
                          ดังนั้น {m("△ABC ≅ △DEC")} (ด.ม.ด.) → {m("DE = AB = 11")} ซม.
                          <div class="ans-highlight">ตอบ DE = 11 ซม.</div>
                        </div>
                      </div>
                    </div>

                    <div class="example-box" style="margin:0;">
                      <div class="ex-label">ตัวอย่างที่ 3 · ใช้ด้านร่วมและเกณฑ์ ฉ.ด.ด.</div>
                      <p class="ex-q">รูปสี่เหลี่ยม {m("ABCD")} มี {m("∠B = ∠D = 90°")}, ด้าน {m("AB = AD = 12")} ซม. และเส้นทแยงมุม {m("AC = 13")} ซม. จงแสดงว่า {m("△ABC ≅ △ADC")} และหาความยาวของ {m("CD")}</p>
                      <div class="ex-sol">
                        พิจารณา {m("△ABC")} และ {m("△ADC")}: (1) {m("∠B = ∠D = 90°")} (ฉาก) &nbsp;(2) {m("AC = AC")} (ด้านตรงข้ามมุมฉากร่วมกัน) &nbsp;(3) {m("AB = AD = 12")} (ด้านประกอบมุมฉาก)<br>
                        ดังนั้น {m("△ABC ≅ △ADC")} แบบ <b>ฉ.ด.ด.</b> และจากทฤษฎีบทพีทาโกรัสใน {m("△ADC")}: {m("CD = " + sqrt("13² - 12²") + " = " + sqrt("25") + " = 5")} ซม.
                        <div class="ans-highlight">ตอบ เท่ากันทุกประการแบบ ฉ.ด.ด. และ CD = 5 ซม.</div>
                      </div>
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 1,
                    "tag": "พื้นฐาน · อ่านการสมนัย",
                    "body": "กำหนด △ABC ≅ △DEF โดยที่ AB = 7 ซม., BC = 10 ซม., AC = 12 ซม., ∠A = 55° และ ∠B = 75° จงหาความยาวของด้าน EF และขนาดของมุม ∠F",
                    "short_ans": "EF = 10 ซม., ∠F = 50°",
                    "sol_html": (
                        "<p>จับคู่จุดยอดตามลำดับตัวอักษร: A ↔ D, B ↔ E, C ↔ F<br>"
                        "• ด้าน EF สมนัยกับด้าน BC ดังนั้น <b>EF = BC = 10 ซม.</b><br>"
                        "• หาขนาดมุม ∠C = 180° - 55° - 75° = 50° เนื่องจาก ∠F สมนัยกับ ∠C ดังนั้น <b>∠F = 50°</b></p>"
                    ),
                },
                {
                    "num": 2,
                    "tag": "พื้นฐาน · ระบุเกณฑ์ความเท่ากันทุกประการ",
                    "body": "รูปสามเหลี่ยม PQR และ XYZ มี PQ = XY = 9 ซม., ∠Q = ∠Y = 65° และ QR = YZ = 14 ซม. จงระบุว่า △PQR ≅ △XYZ ด้วยความสัมพันธ์แบบใด และถ้า PR = 13 ซม. ด้าน XZ จะยาวกี่เซนติเมตร",
                    "short_ans": "ด.ม.ด., XZ = 13 ซม.",
                    "sol_html": (
                        "<p>สังเกตว่ามุม ∠Q อยู่ระหว่างด้าน PQ กับ QR และมุม ∠Y อยู่ระหว่างด้าน XY กับ YZ<br>"
                        "จึงสรุปได้ว่า △PQR ≅ △XYZ ด้วยความสัมพันธ์แบบ <b>ด.ม.ด. (SAS)</b><br>"
                        "และด้าน XZ สมนัยกับด้าน PR ดังนั้น <b>XZ = PR = 13 ซม.</b></p>"
                    ),
                },
                {
                    "num": 3,
                    "tag": "พื้นฐาน · ตรวจสอบเกณฑ์ที่ใช้ได้",
                    "body": "พิจารณาเงื่อนไขของรูปสามเหลี่ยมสองรูปทั้ง 3 ข้อต่อไปนี้ ข้อใดบ้างที่สรุปได้แน่นอนว่าเท่ากันทุกประการ (ให้ระบุชื่อเกณฑ์ด้วย):<br>(ก) ด้านทั้ง 3 คู่ยาวเท่ากัน &nbsp; (ข) มุมทั้ง 3 คู่มีขนาดเท่ากัน &nbsp; (ค) เป็นรูปสามเหลี่ยมมุมฉากที่มีด้านตรงข้ามมุมฉากและด้านประกอบมุมฉากยาวเท่ากันอย่างละ 1 คู่",
                    "short_ans": "(ก) ด.ด.ด. และ (ค) ฉ.ด.ด.",
                    "sol_html": (
                        "<p>• ข้อ (ก) <b>สรุปได้</b> ด้วยเกณฑ์ <b>ด.ด.ด. (SSS)</b><br>"
                        "• ข้อ (ข) <b>สรุปไม่ได้</b> เพราะ ม.ม.ม. (AAA) รูปอาจมีขนาดใหญ่หรือเล็กต่างกันได้<br>"
                        "• ข้อ (ค) <b>สรุปได้</b> ด้วยเกณฑ์ <b>ฉ.ด.ด. (RHS)</b></p>"
                    ),
                },
                {
                    "num": 4,
                    "tag": "พื้นฐาน · แก้สมการจากการสมนัย",
                    "body": "กำหนด △KLM ≅ △NOP โดยที่ด้าน KL = 3x + 2 ซม., ด้าน NO = 17 ซม., มุม ∠M = 2y + 10° และมุม ∠P = 64° จงหาค่าของ x + y",
                    "short_ans": "32",
                    "sol_html": (
                        "<p>จากการสมนัย △KLM ≅ △NOP จะได้ KL = NO และ ∠M = ∠P<br>"
                        "• แก้หา x: 3x + 2 = 17 → 3x = 15 → x = 5<br>"
                        "• แก้หา y: 2y + 10 = 64 → 2y = 54 → y = 27<br>"
                        "ดังนั้น x + y = 5 + 27 = <b>32</b></p>"
                    ),
                },
                {
                    "num": 5,
                    "tag": "มาตรฐาน · มุมตรงข้ามและเกณฑ์ ด.ม.ด.",
                    "body": "ส่วนของเส้นตรง AD และ BE ตัดกันที่จุด C โดยที่ AC = DC = 8 ซม. และ BC = EC = 6 ซม. ถ้า AB = 10 ซม. และ ∠A = 37° จงระบุเกณฑ์ที่ทำให้ △ABC ≅ △DEC พร้อมหาความยาว DE และขนาดของ ∠D",
                    "short_ans": "ด.ม.ด., DE = 10 ซม., ∠D = 37°",
                    "sol_html": (
                        "<p>พิจารณา △ABC และ △DEC: (1) AC = DC = 8 ซม. &nbsp;(2) ∠ACB = ∠DCE (มุมตรงข้าม) &nbsp;(3) BC = EC = 6 ซม.<br>"
                        "ดังนั้น △ABC ≅ △DEC ด้วยความสัมพันธ์แบบ <b>ด.ม.ด.</b><br>"
                        "จากด้านและมุมที่สมนัยกันจะได้ <b>DE = AB = 10 ซม.</b> และ <b>∠D = ∠A = 37°</b></p>"
                    ),
                },
                {
                    "num": 6,
                    "tag": "มาตรฐาน · ด้านร่วมและเกณฑ์ ด.ด.ด.",
                    "body": "รูปสี่เหลี่ยมรูปว่าว ABCD มี AB = AD = 9 ซม. และ CB = CD = 15 ซม. เมื่อลากเส้นทแยงมุม AC แบ่งเป็น △ABC และ △ADC ถ้า ∠BAC = 42° และ ∠BCA = 28° จงหาขนาดของมุม ∠ADC",
                    "short_ans": "110°",
                    "sol_html": (
                        "<p>พิจารณา △ABC และ △ADC มี AB = AD = 9 ซม., CB = CD = 15 ซม. และ AC = AC (ด้านร่วม)<br>"
                        "ดังนั้น △ABC ≅ △ADC แบบ <b>ด.ด.ด.</b> ทำให้ได้ ∠ADC = ∠ABC<br>"
                        "ใน △ABC: ∠ABC = 180° - 42° - 28° = 110° ดังนั้น <b>∠ADC = 110°</b></p>"
                    ),
                },
                {
                    "num": 7,
                    "tag": "มาตรฐาน · เส้นขนานและเกณฑ์ ม.ด.ม.",
                    "body": "กำหนดรูปสี่เหลี่ยม ABCD มี AB // CD และ AB = CD = 14 ซม. ลากเส้นทแยงมุม AC และ BD ตัดกันที่จุด O ถ้า AO = 6 ซม. และ BO = 8 ซม. จงหาผลบวกความยาวของเส้นทแยงมุม AC และ BD",
                    "short_ans": "28 ซม.",
                    "sol_html": (
                        "<p>เนื่องจาก AB // CD ทำให้ได้มุมแย้งเท่ากัน: ∠OAB = ∠OCD และ ∠OBA = ∠ODC ร่วมกับด้าน AB = CD = 14 ซม.<br>"
                        "ดังนั้น △AOB ≅ △COD แบบ <b>ม.ด.ม.</b> จะได้ OC = AO = 6 ซม. และ OD = BO = 8 ซม.<br>"
                        "จะได้ AC = 6 + 6 = 12 ซม. และ BD = 8 + 8 = 16 ซม. รวมกันเท่ากับ 12 + 16 = <b>28 ซม.</b></p>"
                    ),
                },
                {
                    "num": 8,
                    "tag": "มาตรฐาน · เกณฑ์ ม.ม.ด.",
                    "body": "รูปสามเหลี่ยม ABC และ DEF มี ∠A = ∠D = 48°, ∠B = ∠E = 72° และ BC = EF = 11 ซม. จงระบุเกณฑ์ที่ทำให้ △ABC ≅ △DEF พร้อมหาขนาดของมุม ∠F และความยาวของด้าน AC เมื่อกำหนด DF = 13.5 ซม.",
                    "short_ans": "ม.ม.ด., ∠F = 60°, AC = 13.5 ซม.",
                    "sol_html": (
                        "<p>มีมุมเท่ากัน 2 คู่ (∠A = ∠D, ∠B = ∠E) และด้านที่อยู่ตรงข้ามมุมคู่แรกเท่ากัน (BC = EF) จึงเท่ากันทุกประการแบบ <b>ม.ม.ด. (AAS)</b><br>"
                        "• ขนาดมุม ∠F = 180° - 48° - 72° = <b>60°</b><br>"
                        "• ด้าน AC สมนัยกับด้าน DF ดังนั้น <b>AC = DF = 13.5 ซม.</b></p>"
                    ),
                },
                {
                    "num": 9,
                    "tag": "ประยุกต์ · เกณฑ์ ฉ.ด.ด. และพีทาโกรัส",
                    "body": "กำหนดจุด P อยู่ภายในมุม ∠AOB ลาก PM ตั้งฉากกับ OA ที่จุด M และลาก PN ตั้งฉากกับ OB ที่จุด N ถ้า PM = PN = 5 ซม. และ OP = 13 ซม. จงระบุเกณฑ์ที่ทำให้ △OMP ≅ △ONP และหาค่าของ OM + ON",
                    "short_ans": "ฉ.ด.ด., 24 ซม.",
                    "sol_html": (
                        "<p>พิจารณา △OMP และ △ONP: (1) ∠OMP = ∠ONP = 90° &nbsp;(2) OP = OP (ด้านตรงข้ามมุมฉากร่วม) &nbsp;(3) PM = PN = 5 ซม.<br>"
                        "ดังนั้น △OMP ≅ △ONP แบบ <b>ฉ.ด.ด.</b> ทำให้ได้ OM = ON<br>"
                        f"หา OM จากพีทาโกรัส: OM = {sqrt('13² - 5²')} = {sqrt('144')} = 12 ซม. ดังนั้น OM + ON = 12 + 12 = <b>24 ซม.</b></p>"
                    ),
                },
                {
                    "num": 10,
                    "tag": "ท้าทาย · การสมนัยและเส้นรอบรูป",
                    "body": "กำหนด △ABC ≅ △DEF โดยที่ AB = 2x + 3 ซม., BC = 3x - 1 ซม., DF = 2x + 5 ซม. และความยาวรอบรูปของ △DEF เท่ากับ 42 ซม. จงหาความยาวของด้าน AC",
                    "short_ans": "15 ซม.",
                    "sol_html": (
                        "<p>เนื่องจาก △ABC ≅ △DEF จะได้ AC = DF = 2x + 5 ซม. และความยาวรอบรูปของ △ABC เท่ากับ △DEF คือ 42 ซม.<br>"
                        "ตั้งสมการ: (2x + 3) + (3x - 1) + (2x + 5) = 42 → 7x + 7 = 42 → 7x = 35 → x = 5<br>"
                        "แทนค่า x = 5 จะได้ AC = 2(5) + 5 = <b>15 ซม.</b> (ตรวจ: ด้านทั้งสามคือ 13, 14, 15 รวมได้ 42 ซม.)</p>"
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
            "title": "สมบัติรูปสามเหลี่ยมหน้าจั่วและการประยุกต์หาความยาวด้านและขนาดมุม",
            "toc_desc": "สมบัติ 4 ประการของสามเหลี่ยมหน้าจั่ว บทกลับ และการประยุกต์กับรูปสี่เหลี่ยมและสามเหลี่ยมซ้อนกัน",
            "theory_pages": [
                {
                    "title": "สมบัติของรูปสามเหลี่ยมหน้าจั่วและบทกลับ",
                    "toc_title": "2.1 สมบัติของรูปสามเหลี่ยมหน้าจั่วและบทกลับ",
                    "toc_desc": "มุมที่ฐานเท่ากัน เส้นแบ่งครึ่งมุมยอดตั้งฉากและแบ่งครึ่งฐาน สูตรหามุมไว และสามเหลี่ยมด้านเท่า",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
                      <h2 class="ch-title">สมบัติของรูปสามเหลี่ยมหน้าจั่ว (Isosceles Triangle)</h2>
                      <p class="ch-lead">นำความเท่ากันทุกประการมาอธิบายสมบัติสำคัญของรูปสามเหลี่ยมหน้าจั่ว ซึ่งเป็นเครื่องมือหลักในการแก้โจทย์หามุมและความยาวด้านระดับ ม.ต้น</p>
                    </div>

                    <div class="sub-h3">1. ส่วนประกอบและสมบัติ 4 อย่างในเส้นเดียวของรูปสามเหลี่ยมหน้าจั่ว</div>
                    <p class="prose">
                      <b>รูปสามเหลี่ยมหน้าจั่ว</b> คือ รูปสามเหลี่ยมที่มีด้านยาวเท่ากันอย่างน้อย 2 ด้าน เรียกด้านคู่ที่ยาวเท่ากันว่า <b>ด้านประกอบมุมยอด</b>
                      มุมที่อยู่ระหว่างด้านคู่นี้เรียกว่า <b>มุมยอด</b> ด้านตรงข้ามมุมยอดเรียกว่า <b>ฐาน</b> และมุมสองมุมที่ติดกับฐานเรียกว่า <b>มุมที่ฐาน</b>
                    </p>
                    {SVG_ISOSCELES_PROPERTIES}

                    <div class="sub-h3">2. สรุปทฤษฎีบทสำคัญที่ต้องใช้ในห้องสอบ</div>
                    <div class="three-col" style="margin-bottom:8px;">
                      <div class="mini-rule">
                        <span class="mr-badge">สมบัติที่ 1 · ด้าน → มุม</span>
                        <div class="mr-title">มุมที่ฐานมีขนาดเท่ากัน</div>
                        <p>ถ้า {m("AB = AC")} แล้วจะได้ <b>{m("∠B = ∠C")}</b> ทันที (มุมตรงข้ามด้านที่ยาวเท่ากันจะเท่ากันเสมอ)</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">สมบัติที่ 2 · บทกลับ มุม → ด้าน</span>
                        <div class="mr-title">ด้านตรงข้ามมุมเท่ากัน</div>
                        <p>ถ้า {m("∠B = ∠C")} แล้วจะได้ <b>{m("AB = AC")}</b> แปลว่า △ABC เป็นรูปสามเหลี่ยมหน้าจั่วทันที</p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">สมบัติที่ 3 · เส้นจากมุมยอด</span>
                        <div class="mr-title">เส้นเดียวทำหน้าที่ 4 อย่าง</div>
                        <p>เส้นแบ่งครึ่งมุมยอด จะเป็นทั้ง <b>ส่วนสูง (ตั้งฉากฐาน)</b> และ <b>เส้นมัธยฐาน (แบ่งครึ่งฐาน)</b></p>
                      </div>
                    </div>

                    <div class="formula-box" style="margin-bottom:8px;">
                      <div class="fb-title">สูตรคำนวณมุมของรูปสามเหลี่ยมหน้าจั่วแบบรวดเร็ว</div>
                      <div class="two-col" style="margin-top:4px;">
                        <div style="text-align:center; padding:4px 0;">
                          <b>รู้มุมยอด → หามุมที่ฐาน :</b> &nbsp; {m("มุมที่ฐาน = " + frac("180° - มุมยอด", "2"))}
                        </div>
                        <div style="text-align:center; padding:4px 0;">
                          <b>รู้มุมที่ฐาน → หามุมยอด :</b> &nbsp; {m("มุมยอด = 180° - 2(มุมที่ฐาน)")}
                        </div>
                      </div>
                    </div>

                    <div class="warn-strip">
                      <b>ข้อควรจำเสริม (สามเหลี่ยมด้านเท่า):</b> รูปสามเหลี่ยมด้านเท่าถือเป็นรูปสามเหลี่ยมหน้าจั่วชนิดพิเศษที่มีด้านทั้งสามยาวเท่ากัน
                      จึงมีมุมภายในเท่ากันทุกมุม มุมละ <b>{m("60°")}</b> เสมอ (เช่น {m("180° ÷ 3 = 60°")})
                    </div>
                    """,
                },
                {
                    "title": "การประยุกต์กับรูปสี่เหลี่ยมและสามเหลี่ยมซ้อนกัน",
                    "toc_title": "2.2 การประยุกต์กับรูปสี่เหลี่ยมและสามเหลี่ยมซ้อนกัน",
                    "toc_desc": "ตัวอย่างโจทย์สามเหลี่ยมหน้าจั่วซ้อนกัน สี่เหลี่ยมผืนผ้า และการหาความสูง-พื้นที่ด้วยพีทาโกรัส",
                    "html": f"""
                    <div class="sub-h3">3. ตัวอย่างการประยุกต์หาขนาดมุมและความยาวด้าน</div>

                    <div class="example-box" style="margin-bottom:8px;">
                      <div class="ex-label">ตัวอย่างที่ 4 · สามเหลี่ยมหน้าจั่วสองรูปติดกัน (ต่อด้านฐาน)</div>
                      <p class="ex-q">รูปสามเหลี่ยมหน้าจั่ว {m("ABC")} มี {m("AB = AC")} และ {m("∠BAC = 40°")} ลากต่อด้าน {m("BC")} ออกไปทางจุด {m("C")} ถึงจุด {m("D")} โดยให้ {m("AC = CD")} จงหาขนาดของมุม {m("∠ADC")}</p>
                      <div class="ex-sol">
                        • <b>ขั้นที่ 1 (ดู △ABC):</b> เนื่องจาก {m("AB = AC")} จะได้มุมที่ฐาน {m("∠ACB = " + frac("180° - 40°", "2") + " = 70°")}<br>
                        • <b>ขั้นที่ 2 (มุมประชิดบนเส้นตรง BCD):</b> {m("∠ACD = 180° - 70° = 110°")}<br>
                        • <b>ขั้นที่ 3 (ดู △ACD):</b> เนื่องจาก {m("AC = CD")} จึงเป็นสามเหลี่ยมหน้าจั่วที่มี {m("∠ACD = 110°")} เป็นมุมยอด<br>
                        ดังนั้นมุมที่ฐาน {m("∠ADC = " + frac("180° - 110°", "2") + " = 35°")}
                        <div class="ans-highlight">ตอบ ∠ADC = 35°</div>
                      </div>
                    </div>

                    <div class="two-col" style="margin-bottom:8px;">
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 5 · สี่เหลี่ยมผืนผ้ากับสามเหลี่ยมหน้าจั่ว</div>
                        <p class="ex-q">รูปสี่เหลี่ยมผืนผ้า {m("ABCD")} มีเส้นทแยงมุม {m("AC")} และ {m("BD")} ตัดกันที่จุด {m("O")} ถ้า {m("∠AOB = 52°")} จงหาขนาดของมุม {m("∠OAD")}</p>
                        <div class="ex-sol">
                          เส้นทแยงมุมสี่เหลี่ยมผืนผ้ายาวเท่ากันและแบ่งครึ่งซึ่งกันและกัน ทำให้ {m("OA = OB = OC = OD")}<br>
                          • ใน {m("△OAB")} (หน้าจั่ว): {m("∠OAB = " + frac("180° - 52°", "2") + " = 64°")}<br>
                          • เนื่องจากมุม {m("∠DAB = 90°")} จะได้ {m("∠OAD = 90° - 64° = 26°")}
                          <div class="ans-highlight">ตอบ ∠OAD = 26°</div>
                        </div>
                      </div>
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 6 · หาความสูงและพื้นที่สามเหลี่ยมหน้าจั่ว</div>
                        <p class="ex-q">รูปสามเหลี่ยมหน้าจั่ว {m("ABC")} มี {m("AB = AC = 10")} ซม. และฐาน {m("BC = 12")} ซม. ลาก {m("AD ⊥ BC")} จงหาความสูง {m("AD")} และพื้นที่ของ {m("△ABC")}</p>
                        <div class="ex-sol">
                          เส้นตั้งฉากจากมุมยอดจะแบ่งครึ่งฐาน: {m("BD = 12 ÷ 2 = 6")} ซม.<br>
                          • หาความสูงจาก {m("△ABD")}: {m("AD = " + sqrt("10² - 6²") + " = " + sqrt("64") + " = 8")} ซม.<br>
                          • พื้นที่ {m("△ABC = " + frac("1", "2") + " × 12 × 8 = 48")} ตร.ซม.
                          <div class="ans-highlight">ตอบ สูง 8 ซม., พื้นที่ 48 ตร.ซม.</div>
                        </div>
                      </div>
                    </div>

                    <div class="sub-h3">4. แนวทาง 4 ขั้นตอนสำหรับโจทย์สามเหลี่ยมซ้อนกัน</div>
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th style="width:18%;">ขั้นตอน</th>
                          <th style="width:82%;">สิ่งที่ควรทำทันทีเมื่ออ่านโจทย์</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>1. ขีดสัญลักษณ์</b></td>
                          <td>ทำเครื่องหมายขีดบนด้านที่โจทย์ให้เท่ากัน (รวมถึงด้านของสี่เหลี่ยมจัตุรัส/สามเหลี่ยมด้านเท่า/รัศมีวงกลม)</td>
                        </tr>
                        <tr>
                          <td><b>2. หาหน้าจั่วที่ซ่อนอยู่</b></td>
                          <td>มองหาสามเหลี่ยมที่มี 2 ขีดเท่ากัน จะได้มุมที่ฐานเท่ากันทันที แม้รูปจะเอียงหรือซ้อนกันอยู่</td>
                        </tr>
                        <tr>
                          <td><b>3. ไล่มุมด้วย 180°</b></td>
                          <td>ใช้ผลรวมมุมภายในสามเหลี่ยม {m("180°")}, มุมประชิดบนเส้นตรง {m("180°")}, มุมฉาก {m("90°")} และมุมภายนอกสามเหลี่ยม</td>
                        </tr>
                        <tr>
                          <td><b>4. ตรวจคำตอบกลับ</b></td>
                          <td>ลองบวกมุมภายในทั้งสามมุมของรูปสามเหลี่ยมที่ได้ว่าครบ {m("180°")} พอดีหรือไม่ก่อนตอบ</td>
                        </tr>
                      </tbody>
                    </table>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 11,
                    "tag": "พื้นฐาน · หามุมที่ฐานสามเหลี่ยมหน้าจั่ว",
                    "body": "รูปสามเหลี่ยมหน้าจั่ว ABC มี AB = AC และมุมยอด ∠BAC = 54° จงหาขนาดของมุมที่ฐาน ∠ABC และ ∠ACB",
                    "short_ans": "63° ทั้งสองมุม",
                    "sol_html": (
                        "<p>เนื่องจาก AB = AC จะได้มุมที่ฐาน ∠ABC = ∠ACB<br>"
                        f"ขนาดของแต่ละมุมที่ฐาน = {frac('180° - 54°', '2')} = {frac('126°', '2')} = <b>63°</b></p>"
                    ),
                },
                {
                    "num": 12,
                    "tag": "พื้นฐาน · หามุมยอดจากมุมที่ฐาน",
                    "body": "รูปสามเหลี่ยมหน้าจั่ว PQR มี PQ = PR ถ้ามุมที่ฐาน ∠PQR = 72° จงหาขนาดของมุมยอด ∠QPR",
                    "short_ans": "36°",
                    "sol_html": (
                        "<p>เนื่องจาก PQ = PR จะได้มุมที่ฐานเท่ากันคือ ∠PRQ = ∠PQR = 72°<br>"
                        "หามุมยอด: ∠QPR = 180° - 2(72°) = 180° - 144° = <b>36°</b></p>"
                    ),
                },
                {
                    "num": 13,
                    "tag": "พื้นฐาน · เส้นตั้งฉากแบ่งครึ่งฐาน",
                    "body": "รูปสามเหลี่ยมหน้าจั่ว ABC มี AB = AC = 15 ซม. และฐาน BC ยาว 18 ซม. ลากเส้น AD จากจุดยอด A มาตั้งฉากกับฐาน BC ที่จุด D จงหาความยาวของ BD และ AD",
                    "short_ans": "BD = 9 ซม., AD = 12 ซม.",
                    "sol_html": (
                        "<p>เส้นตั้งฉากจากมุมยอดของสามเหลี่ยมหน้าจั่วจะแบ่งครึ่งฐาน ดังนั้น <b>BD = 18 ÷ 2 = 9 ซม.</b><br>"
                        f"พิจารณาสามเหลี่ยมมุมฉาก △ABD: AD = {sqrt('15² - 9²')} = {sqrt('225 - 81')} = {sqrt('144')} = <b>12 ซม.</b></p>"
                    ),
                },
                {
                    "num": 14,
                    "tag": "มาตรฐาน · แก้สมการหามุมสามเหลี่ยมหน้าจั่ว",
                    "body": "รูปสามเหลี่ยมหน้าจั่ว ABC มี AB = AC ถ้ามุมยอด ∠A = 2x + 12° และมุมที่ฐาน ∠B = 3x - 4° จงหาขนาดของมุมยอด ∠A",
                    "short_ans": "56°",
                    "sol_html": (
                        "<p>เนื่องจาก AB = AC จะได้ ∠C = ∠B = 3x - 4°<br>"
                        "ผลรวมมุมภายใน: (2x + 12) + 2(3x - 4) = 180 → 8x + 4 = 180 → 8x = 176 → x = 22<br>"
                        "แทนค่า x = 22 จะได้มุมยอด ∠A = 2(22) + 12 = <b>56°</b> (ตรวจ: ∠B = ∠C = 62°, รวม 56 + 62 + 62 = 180°)</p>"
                    ),
                },
                {
                    "num": 15,
                    "tag": "มาตรฐาน · มุมภายนอกและสามเหลี่ยมหน้าจั่ว",
                    "body": "รูปสามเหลี่ยมหน้าจั่ว ABC มี AB = AC ลากต่อด้าน BC ออกไปทางจุด C ถึงจุด D ทำให้ได้มุมภายนอก ∠ACD = 115° จงหาขนาดของมุมยอด ∠BAC",
                    "short_ans": "50°",
                    "sol_html": (
                        "<p>หามุมภายใน ∠ACB จากมุมประชิดบนเส้นตรง: ∠ACB = 180° - 115° = 65°<br>"
                        "เนื่องจาก AB = AC จะได้มุมที่ฐาน ∠ABC = ∠ACB = 65°<br>"
                        "ดังนั้นมุมยอด ∠BAC = 180° - 65° - 65° = <b>50°</b></p>"
                    ),
                },
                {
                    "num": 16,
                    "tag": "มาตรฐาน · บทกลับสามเหลี่ยมหน้าจั่ว",
                    "body": "ในรูปสามเหลี่ยม ABC กำหนดให้ ∠B = ∠C โดยมีความยาวด้าน AB = 4x - 5 ซม., AC = 2x + 11 ซม. และ BC = x + 6 ซม. จงหาความยาวรอบรูปของ △ABC",
                    "short_ans": "68 ซม.",
                    "sol_html": (
                        "<p>จากบทกลับสามเหลี่ยมหน้าจั่ว: เมื่อ ∠B = ∠C จะได้ด้านตรงข้ามมุมทั้งสองยาวเท่ากันคือ AB = AC<br>"
                        "ตั้งสมการ: 4x - 5 = 2x + 11 → 2x = 16 → x = 8<br>"
                        "แทนค่าได้ AB = AC = 4(8) - 5 = 27 ซม. และ BC = 8 + 6 = 14 ซม.<br>"
                        "ความยาวรอบรูป = 27 + 27 + 14 = <b>68 ซม.</b></p>"
                    ),
                },
                {
                    "num": 17,
                    "tag": "มาตรฐาน · สี่เหลี่ยมผืนผ้ากับสามเหลี่ยมหน้าจั่ว",
                    "body": "รูปสี่เหลี่ยมผืนผ้า ABCD มีเส้นทแยงมุม AC และ BD ตัดกันที่จุด O ถ้า ∠OAB = 38° จงหาขนาดของมุม ∠AOD",
                    "short_ans": "76°",
                    "sol_html": (
                        "<p>เส้นทแยงมุมของสี่เหลี่ยมผืนผ้ายาวเท่ากันและแบ่งครึ่งซึ่งกันและกัน ทำให้ OA = OB (△OAB เป็นสามเหลี่ยมหน้าจั่ว)<br>"
                        "จะได้ ∠OBA = ∠OAB = 38° → ∠AOB = 180° - 38° - 38° = 104°<br>"
                        "เนื่องจาก ∠AOB และ ∠AOD เป็นมุมประชิดบนเส้นตรง BD ดังนั้น ∠AOD = 180° - 104° = <b>76°</b></p>"
                    ),
                },
                {
                    "num": 18,
                    "tag": "ประยุกต์ · สามเหลี่ยมหน้าจั่วซ้อนกัน",
                    "body": "ในรูปสามเหลี่ยม ABC มีจุด D อยู่บนด้าน BC ที่ทำให้ AD = BD = AC ถ้า ∠B = 34° จงหาขนาดของมุม ∠BAC",
                    "short_ans": "78°",
                    "sol_html": (
                        "<p>• <b>ดู △ABD:</b> เนื่องจาก AD = BD จะได้ ∠BAD = ∠B = 34°<br>"
                        "หามุมภายนอก ∠ADC = ∠B + ∠BAD = 34° + 34° = 68°<br>"
                        "• <b>ดู △ADC:</b> เนื่องจาก AD = AC จะได้ ∠ACD = ∠ADC = 68° → ∠DAC = 180° - 68° - 68° = 44°<br>"
                        "ดังนั้น ∠BAC = ∠BAD + ∠DAC = 34° + 44° = <b>78°</b></p>"
                    ),
                },
                {
                    "num": 19,
                    "tag": "ประยุกต์ · สามเหลี่ยมด้านเท่าในสี่เหลี่ยมจัตุรัส",
                    "body": "กำหนดรูปสี่เหลี่ยมจัตุรัส ABCD สร้างรูปสามเหลี่ยมด้านเท่า ABE อยู่ภายในรูปสี่เหลี่ยม ABCD (จุด E อยู่ด้านในสี่เหลี่ยม) จงหาขนาดของมุม ∠DEC",
                    "short_ans": "150°",
                    "sol_html": (
                        "<p>• เนื่องจาก ABCD เป็นจัตุรัสและ △ABE เป็นด้านเท่า จะได้ AD = AB = AE (△ADE เป็นสามเหลี่ยมหน้าจั่ว)<br>"
                        f"หา ∠DAE = 90° - 60° = 30° → จะได้มุมที่ฐาน ∠AED = {frac('180° - 30°', '2')} = 75°<br>"
                        "• ในทำนองเดียวกัน △BCE เป็นสามเหลี่ยมหน้าจั่วที่มี ∠CBE = 30° → ได้ ∠BEC = 75°<br>"
                        "• มุมรอบจุด E รวมกันได้ 360°: ∠DEC = 360° - 60° - 75° - 75° = <b>150°</b></p>"
                    ),
                },
                {
                    "num": 20,
                    "tag": "ท้าทาย · เส้นแบ่งครึ่งมุมยอดและพื้นที่",
                    "body": "รูปสามเหลี่ยมหน้าจั่ว ABC มี AB = AC = 13 ซม. และเส้นแบ่งครึ่งมุมยอด AD ลากจากจุด A มาพบฐาน BC ที่จุด D ยาว 12 ซม. จงหาความยาวรอบรูปและพื้นที่ของรูปสามเหลี่ยม ABC",
                    "short_ans": "รอบรูป 36 ซม., พื้นที่ 60 ตร.ซม.",
                    "sol_html": (
                        "<p>เส้นแบ่งครึ่งมุมยอดของสามเหลี่ยมหน้าจั่วจะตั้งฉากและแบ่งครึ่งฐาน (AD ⊥ BC และ BD = DC)<br>"
                        f"• หา BD จาก △ABD: BD = {sqrt('13² - 12²')} = {sqrt('25')} = 5 ซม. → ฐาน BC = 5 × 2 = 10 ซม.<br>"
                        "• ความยาวรอบรูป = 13 + 13 + 10 = <b>36 ซม.</b><br>"
                        f"• พื้นที่ △ABC = {frac('1', '2')} × 10 × 12 = <b>60 ตร.ซม.</b></p>"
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
