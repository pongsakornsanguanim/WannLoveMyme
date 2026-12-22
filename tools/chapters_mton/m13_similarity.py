#!/usr/bin/env python3
"""
WannBreeze Math Handout ม.ต้น บทที่ 13 : ความคล้าย (Similarity)
---------------------------------------------------------------------------------
- ระดับชั้น: คณิตศาสตร์ ม.ต้น (ม.3 สสวท.)
- 2 ส่วน (4 หน้าเนื้อหา + แบบฝึกหัด 20 ข้อ + เฉลยคำตอบย่อ + เฉลยแบบละเอียด)
- ตรวจคำตอบทุกข้อและตัวอย่างด้วย Python assert (Fraction) 100%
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

OUTPUT_PDF = "/Users/pongsakron/Documents/WannBreeze/handouts/ม.ต้น/WannBreeze_มต้น_บทที่13_ความคล้าย.pdf"


# ==============================================================================
# 1. PROGRAMMATIC MATH VERIFICATION (ALL WORKED EXAMPLES + ALL 20 QUESTIONS)
# ==============================================================================
def verify_all_math():
    # --- Worked Examples ---
    # Ex 1(1): (6,8,10) vs (9,12,15) -> ratio 2/3
    assert Fraction(6, 9) == Fraction(8, 12) == Fraction(10, 15) == Fraction(2, 3)
    # Ex 1(2): (4,6) vs (6,9) with included angle 50 deg -> ratio 2/3
    assert Fraction(4, 6) == Fraction(6, 9) == Fraction(2, 3)

    # Ex 2 (Nested): AD=6, DB=3 -> AB=9, DE=8 -> BC = 8 * 9 / 6 = 12
    bc_ex2 = Fraction(8 * (6 + 3), 6)
    assert bc_ex2 == 12

    # Ex 3 (Butterfly): OA=5, OC=15, AB=6 -> CD = 6 * 15 / 5 = 18
    cd_ex3 = Fraction(6 * 15, 5)
    assert cd_ex3 == 18

    # Ex 4 (Shadow): pole 1.5 m, shadow 2 m; lamp shadow 12 m -> h = 9 m
    h_ex4 = Fraction(3, 2) * Fraction(12, 2)
    assert h_ex4 == 9

    # Ex 5 (Area ratio): AB=6, DE=9 -> k=2/3, Area(ABC)=20 -> Area(DEF)=45
    k_ex5 = Fraction(6, 9)
    area_def_ex5 = Fraction(20) / (k_ex5 ** 2)
    assert k_ex5 == Fraction(2, 3) and area_def_ex5 == 45

    # Ex 6 (Nested area): AD:DB = 2:3 -> AD:AB = 2:5, Area(ADE)=16 -> Area(ABC)=100, Area(DBCE)=84
    k_ex6 = Fraction(2, 2 + 3)
    area_abc_ex6 = Fraction(16) / (k_ex6 ** 2)
    assert area_abc_ex6 == 100 and (area_abc_ex6 - 16) == 84

    # --- Part 1: Q1 - Q10 ---
    # Q1: rect ABCD ~ PQRS, AB=8, BC=12, PQ=10 -> QR = 15
    qr1 = Fraction(12 * 10, 8)
    assert qr1 == 15

    # Q2: (5,7,9) vs (15,21,27) -> SSS, ratio 1/3
    assert Fraction(5, 15) == Fraction(7, 21) == Fraction(9, 27) == Fraction(1, 3)

    # Q3: ABC ~ PQR, AB=9, BC=12, AC=15, PQ=6 -> k=2/3, P(PQR)=24
    k3 = Fraction(6, 9)
    p3 = (9 + 12 + 15) * k3
    assert k3 == Fraction(2, 3) and p3 == 24

    # Q4: Nested AD=8, DB=4, AE=10 -> EC = 5
    ac4 = Fraction(10 * (8 + 4), 8)
    ec4 = ac4 - 10
    assert ac4 == 15 and ec4 == 5

    # Q5: Nested PS=9, SQ=6, ST=12 -> QR = 20
    qr5 = Fraction(12 * (9 + 6), 9)
    assert qr5 == 20

    # Q6: Butterfly AB || DC, OA=6, OC=9, OD=12, AB=8 -> OB=8, CD=12
    k6 = Fraction(6, 9)
    ob6 = 12 * k6
    cd6 = Fraction(8) / k6
    assert k6 == Fraction(2, 3) and ob6 == 8 and cd6 == 12

    # Q7: Nested AD=x, DB=6, AE=x+2, EC=9 -> x/6 = (x+2)/9 -> 9x = 6x + 12 -> x = 4
    x7 = Fraction(12, 3)
    assert x7 == 4 and Fraction(x7, 6) == Fraction(x7 + 2, 9)

    # Q8: Flipped nested: ∠ADE = ∠ABC, AD=6, AE=8, AB=18 -> AD/AB = AE/AC -> AC = 24
    ac8 = Fraction(8 * 18, 6)
    assert ac8 == 24

    # Q9: Right triangle altitude to hypotenuse: AD=4, DC=9 -> BD^2 = 36 -> BD = 6
    bd9_sq = 4 * 9
    assert bd9_sq == 36 and math.isqrt(bd9_sq) == 6

    # Q10: Trapezoid AB=10, DC=25, AC=21 -> AO:OC = 2:5 -> AO=6, OC=15
    r10 = Fraction(10, 25)
    assert r10 == Fraction(2, 5)
    ao10 = Fraction(2, 7) * 21
    oc10 = Fraction(5, 7) * 21
    assert ao10 == 6 and oc10 == 15 and ao10 + oc10 == 21

    # --- Part 2: Q11 - Q20 ---
    # Q11: Tree shadow 15 m, pole 2 m shadow 2.5 m -> h = 12 m
    h11 = Fraction(2) * Fraction(15, Fraction(5, 2))
    assert h11 == 12

    # Q12: Boy 1.6 m stands 6 m from lamp, shadow 2 m -> total shadow 8 m -> h = 6.4 m
    h12 = Fraction(16, 10) * Fraction(6 + 2, 2)
    assert h12 == Fraction(32, 5)  # 6.4

    # Q13: Mirror: building 18 m from mirror, girl 2.4 m, eye 1.5 m -> H = 11.25 m
    h13 = Fraction(15, 10) * Fraction(18, Fraction(24, 10))
    assert h13 == Fraction(45, 4)  # 11.25

    # Q14: River width: BC=24, CD=8, DE=11 -> AB = 33 m
    ab14 = Fraction(11 * 24, 8)
    assert ab14 == 33

    # Q15: Ratio 3:5, small P=27, small Area=36 -> large P=45, large Area=100
    p15 = Fraction(27) * Fraction(5, 3)
    a15 = Fraction(36) * (Fraction(5, 3) ** 2)
    assert p15 == 45 and a15 == 100

    # Q16: Pentagon areas 24 and 54 -> ratio 4/9 -> side ratio 2/3; small side 8 -> large side 12
    ar16 = Fraction(24, 54)
    assert ar16 == Fraction(4, 9)
    k16 = Fraction(2, 3)
    assert k16 ** 2 == ar16
    side16 = Fraction(8) / k16
    assert side16 == 12

    # Q17: Map scale 1:500 (1 cm = 5 m) -> 1 cm^2 = 25 m^2 -> 16 cm^2 = 400 m^2
    scale_m = Fraction(500, 100)
    area17 = 16 * (scale_m ** 2)
    assert scale_m == 5 and area17 == 400

    # Q18: AD=6, DB=4 -> AD/AB = 3/5, Area(ABC)=75 -> Area(ADE)=27, Area(DBCE)=48
    k18 = Fraction(6, 6 + 4)
    a_ade18 = 75 * (k18 ** 2)
    a_dbce18 = 75 - a_ade18
    assert k18 == Fraction(3, 5) and a_ade18 == 27 and a_dbce18 == 48

    # Q19: Trapezoid AB=4, DC=10, Area(OAB)=12 -> Area(OCD)=75
    k19 = Fraction(4, 10)
    a_ocd19 = Fraction(12) / (k19 ** 2)
    assert k19 == Fraction(2, 5) and a_ocd19 == 75

    # Q20: Crossed ropes between poles 6 m and 12 m -> 1/h = 1/6 + 1/12 = 1/4 -> h = 4 m
    inv_h20 = Fraction(1, 6) + Fraction(1, 12)
    h20 = Fraction(1) / inv_h20
    assert h20 == 4


# ==============================================================================
# 2. INLINE SVG DIAGRAMS (PASTEL PINK & SKY-BLUE, ZERO OVERLAPPING LABELS)
# ==============================================================================
SVG_SIMILAR_PATTERNS = """
<svg viewBox="0 0 640 206" width="100%" height="196" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="202" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- LEFT PANEL: Nested Similar Triangles (DE || BC) -->
  <text x="160" y="22" text-anchor="middle" font-size="12" font-weight="800" fill="#BE3B78">แบบที่ 1 : สามเหลี่ยมซ้อนกัน (DE // BC)</text>

  <!-- Big triangle ABC: A=(160, 42), B=(64, 162), C=(256, 162) -->
  <!-- Small triangle ADE: D=(112, 102), E=(208, 102) -->
  <polygon points="160,42 64,162 256,162" fill="#F0F8FF" stroke="#3B9EE3" stroke-width="2.2"/>
  <polygon points="160,42 112,102 208,102" fill="#FFF0F6" fill-opacity="0.92" stroke="#E05A9A" stroke-width="2.2"/>

  <!-- Parallel arrow marks on DE and BC -->
  <polyline points="156,98 164,102 156,106" fill="none" stroke="#BE3B78" stroke-width="1.8"/>
  <polyline points="156,158 164,162 156,166" fill="none" stroke="#1D6FA5" stroke-width="1.8"/>

  <!-- Angle arcs at A (shared), D & B (equal), E & C (equal) -->
  <path d="M 150,55 A 16,16 0 0,0 170,55" fill="none" stroke="#64748B" stroke-width="1.6"/>
  <path d="M 122,90 A 15,15 0 0,1 127,102" fill="none" stroke="#E05A9A" stroke-width="1.8"/>
  <path d="M 74,150 A 15,15 0 0,1 79,162" fill="none" stroke="#E05A9A" stroke-width="1.8"/>
  <path d="M 193,102 A 15,15 0 0,1 198,90" fill="none" stroke="#3B9EE3" stroke-width="1.8"/>
  <path d="M 241,162 A 15,15 0 0,1 246,150" fill="none" stroke="#3B9EE3" stroke-width="1.8"/>

  <!-- Vertices -->
  <circle cx="160" cy="42" r="3.2" fill="#334155"/>
  <circle cx="112" cy="102" r="3.2" fill="#BE3B78"/>
  <circle cx="208" cy="102" r="3.2" fill="#BE3B78"/>
  <circle cx="64" cy="162" r="3.2" fill="#1D6FA5"/>
  <circle cx="256" cy="162" r="3.2" fill="#1D6FA5"/>

  <!-- Vertex Labels -->
  <text x="160" y="36" text-anchor="middle" font-size="11.5" font-weight="800" fill="#334155">A</text>
  <text x="99" y="106" text-anchor="end" font-size="11.5" font-weight="800" fill="#BE3B78">D</text>
  <text x="221" y="106" text-anchor="start" font-size="11.5" font-weight="800" fill="#BE3B78">E</text>
  <text x="53" y="166" text-anchor="end" font-size="11.5" font-weight="800" fill="#1D6FA5">B</text>
  <text x="267" y="166" text-anchor="start" font-size="11.5" font-weight="800" fill="#1D6FA5">C</text>

  <!-- Formula caption left -->
  <rect x="34" y="174" width="252" height="22" rx="6" fill="#FFFFFF" stroke="#F7C2DA" stroke-width="1.1"/>
  <text x="160" y="189" text-anchor="middle" font-size="10.8" font-weight="700" fill="#334155">△ADE ~ △ABC  →  AD/AB = AE/AC = DE/BC</text>

  <!-- Divider -->
  <line x1="320" y1="16" x2="320" y2="194" stroke="#E2E8F0" stroke-width="1.4" stroke-dasharray="4,4"/>

  <!-- RIGHT PANEL: Butterfly / Hourglass Similar Triangles (AB || DC) -->
  <text x="480" y="22" text-anchor="middle" font-size="12" font-weight="800" fill="#1D6FA5">แบบที่ 2 : แบบผีเสื้อ / นาฬิกาทราย (AB // DC)</text>

  <!-- Top triangle OAB: O=(480, 96), A=(420, 48), B=(540, 48) -->
  <!-- Bottom triangle OCD: O=(480, 96), C=(564, 162), D=(396, 162) -->
  <polygon points="480,96 420,48 540,48" fill="#FFF0F6" stroke="#E05A9A" stroke-width="2.2"/>
  <polygon points="480,96 564,162 396,162" fill="#F0F8FF" stroke="#3B9EE3" stroke-width="2.2"/>

  <!-- Parallel arrow marks on AB and DC -->
  <polyline points="476,44 484,48 476,52" fill="none" stroke="#BE3B78" stroke-width="1.8"/>
  <polyline points="476,158 484,162 476,166" fill="none" stroke="#1D6FA5" stroke-width="1.8"/>

  <!-- Angle arcs: vertical at O, alternate interior A=C (pink), B=D (blue) -->
  <path d="M 468,86 A 15,15 0 0,1 492,86" fill="none" stroke="#64748B" stroke-width="1.6"/>
  <path d="M 468,106 A 15,15 0 0,0 492,106" fill="none" stroke="#64748B" stroke-width="1.6"/>
  <path d="M 435,48 A 15,15 0 0,1 431,57" fill="none" stroke="#E05A9A" stroke-width="1.8"/>
  <path d="M 549,162 A 15,15 0 0,1 553,153" fill="none" stroke="#E05A9A" stroke-width="1.8"/>
  <path d="M 529,57 A 15,15 0 0,1 525,48" fill="none" stroke="#3B9EE3" stroke-width="1.8"/>
  <path d="M 407,153 A 15,15 0 0,1 411,162" fill="none" stroke="#3B9EE3" stroke-width="1.8"/>

  <!-- Vertices -->
  <circle cx="480" cy="96" r="3.4" fill="#334155"/>
  <circle cx="420" cy="48" r="3.2" fill="#BE3B78"/>
  <circle cx="540" cy="48" r="3.2" fill="#BE3B78"/>
  <circle cx="396" cy="162" r="3.2" fill="#1D6FA5"/>
  <circle cx="564" cy="162" r="3.2" fill="#1D6FA5"/>

  <!-- Vertex Labels -->
  <text x="408" y="52" text-anchor="end" font-size="11.5" font-weight="800" fill="#BE3B78">A</text>
  <text x="552" y="52" text-anchor="start" font-size="11.5" font-weight="800" fill="#BE3B78">B</text>
  <text x="498" y="100" text-anchor="start" font-size="11.5" font-weight="800" fill="#334155">O</text>
  <text x="384" y="166" text-anchor="end" font-size="11.5" font-weight="800" fill="#1D6FA5">D</text>
  <text x="576" y="166" text-anchor="start" font-size="11.5" font-weight="800" fill="#1D6FA5">C</text>

  <!-- Formula caption right -->
  <rect x="352" y="174" width="256" height="22" rx="6" fill="#FFFFFF" stroke="#BAE0FA" stroke-width="1.1"/>
  <text x="480" y="189" text-anchor="middle" font-size="10.8" font-weight="700" fill="#334155">△OAB ~ △OCD  →  OA/OC = OB/OD = AB/DC</text>
</svg>
"""

SVG_SHADOW_APP = """
<svg viewBox="0 0 640 184" width="100%" height="174" xmlns="http://www.w3.org/2000/svg" style="display:block; margin:4px auto 6px auto;">
  <rect x="2" y="2" width="636" height="180" rx="12" fill="#FAFBFD" stroke="#DCE7F5" stroke-width="1.2"/>

  <!-- Sun icon top-left (plenty of clearance above lamppost top at y=56) -->
  <circle cx="44" cy="26" r="11" fill="#FDE68A" stroke="#F59E0B" stroke-width="1.5"/>
  <text x="64" y="30" font-size="10.5" font-weight="700" fill="#B45309">แสงแดดขนานกัน (เวลาเดียวกัน)</text>

  <!-- Ground line -->
  <line x1="28" y1="146" x2="612" y2="146" stroke="#64748B" stroke-width="2"/>

  <!-- LEFT TRIANGLE: Lamppost (x=114, top y=56, shadow end x=294, ground y=146) -> slope = 90/180 = 0.5 -->
  <polygon points="114,56 114,146 294,146" fill="#FFF0F6" fill-opacity="0.72"/>
  <!-- Lamppost vertical -->
  <line x1="114" y1="56" x2="114" y2="146" stroke="#BE3B78" stroke-width="3.6"/>
  <circle cx="114" cy="56" r="4.8" fill="#F472B6" stroke="#BE3B78" stroke-width="1.5"/>
  <!-- Sun ray 1 -->
  <line x1="114" y1="56" x2="294" y2="146" stroke="#E05A9A" stroke-width="2" stroke-dasharray="6,4"/>
  <!-- Right angle mark -->
  <polyline points="114,134 126,134 126,146" fill="none" stroke="#BE3B78" stroke-width="1.6"/>
  <!-- Shadow highlight -->
  <line x1="114" y1="146" x2="294" y2="146" stroke="#E05A9A" stroke-width="3.2"/>
  <!-- Angle arc at shadow tip -->
  <path d="M 266,146 A 28,28 0 0,1 269,133" fill="none" stroke="#BE3B78" stroke-width="1.8"/>

  <!-- Labels Left -->
  <text x="104" y="100" text-anchor="end" font-size="11.5" font-weight="800" fill="#BE3B78">เสาไฟ</text>
  <text x="104" y="115" text-anchor="end" font-size="11.5" font-weight="800" fill="#BE3B78">สูง h ม.</text>
  <text x="204" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="#BE3B78">เงาเสาไฟ = 12 เมตร</text>

  <!-- RIGHT TRIANGLE: Reference pole (x=438, top y=96, shadow end x=538, ground y=146) -> slope = 50/100 = 0.5 -->
  <polygon points="438,96 438,146 538,146" fill="#F0F8FF" fill-opacity="0.88"/>
  <!-- Pole vertical -->
  <line x1="438" y1="96" x2="438" y2="146" stroke="#1D6FA5" stroke-width="3.4"/>
  <circle cx="438" cy="96" r="3.5" fill="#38BDF8" stroke="#1D6FA5" stroke-width="1.4"/>
  <!-- Sun ray 2 (parallel to ray 1) -->
  <line x1="438" y1="96" x2="538" y2="146" stroke="#3B9EE3" stroke-width="2" stroke-dasharray="6,4"/>
  <!-- Right angle mark -->
  <polyline points="438,136 448,136 448,146" fill="none" stroke="#1D6FA5" stroke-width="1.6"/>
  <!-- Shadow highlight -->
  <line x1="438" y1="146" x2="538" y2="146" stroke="#3B9EE3" stroke-width="3.2"/>
  <!-- Angle arc at shadow tip -->
  <path d="M 510,146 A 28,28 0 0,1 513,133" fill="none" stroke="#1D6FA5" stroke-width="1.8"/>

  <!-- Labels Right -->
  <text x="428" y="118" text-anchor="end" font-size="11" font-weight="800" fill="#1D6FA5">ไม้หลัก</text>
  <text x="428" y="132" text-anchor="end" font-size="11" font-weight="800" fill="#1D6FA5">1.5 ม.</text>
  <text x="488" y="164" text-anchor="middle" font-size="11" font-weight="700" fill="#1D6FA5">เงาไม้หลัก = 2 เมตร</text>

  <!-- Ratio badge top-right -->
  <rect x="406" y="20" width="212" height="44" rx="8" fill="#FFFFFF" stroke="#BAE0FA" stroke-width="1.2"/>
  <text x="512" y="38" text-anchor="middle" font-size="10.8" font-weight="800" fill="#1D6FA5">สามเหลี่ยมมุมฉากทั้งสองคล้ายกัน (ม.ม.ม.)</text>
  <text x="512" y="55" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">h / 1.5  =  12 / 2   →   h = 9 เมตร</text>
</svg>
"""


# ==============================================================================
# 3. CHAPTER SPECIFICATION
# ==============================================================================
SPEC = {
    "chapter_no": "13",
    "kicker": "คณิตศาสตร์ ม.ต้น · บทที่ 13",
    "title_main": "ความคล้าย",
    "title_accent": "(Similarity)",
    "subtitle": "เข้าใจสมบัติของรูปเรขาคณิตที่คล้ายกัน เกณฑ์การตรวจสอบสามเหลี่ยมคล้าย (ม.ม.ม., ด.ด.ด., ด.ม.ด.) การจับคู่ด้านสมนัยในแบบซ้อนกันและแบบผีเสื้อ พร้อมการประยุกต์วัดความสูงจากเงา ความกว้างแม่น้ำ และอัตราส่วนพื้นที่รูปคล้าย k²",
    "parts": [
        # ======================================================================
        # PART 1
        # ======================================================================
        {
            "id": "p1",
            "badge": "ส่วนที่ 1",
            "title": "สมบัติรูปคล้าย เกณฑ์สามเหลี่ยมคล้าย และการตั้งอัตราส่วนด้านสมนัย",
            "toc_desc": "เงื่อนไขรูปคล้าย เกณฑ์ ม.ม.ม. / ด.ด.ด. / ด.ม.ด. แบบซ้อนกัน แบบผีเสื้อ และวิธีจับคู่ด้านสมนัย",
            "theory_pages": [
                {
                    "title": "สมบัติของรูปคล้าย และเกณฑ์ตรวจสอบรูปสามเหลี่ยมคล้าย",
                    "toc_title": "1.1 สมบัติของรูปคล้าย และเกณฑ์สามเหลี่ยมคล้าย",
                    "toc_desc": "ความหมายของสัญลักษณ์ ~ เงื่อนไขมุมและด้าน และเกณฑ์ ม.ม.ม., ด.ด.ด., ด.ม.ด.",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 1 · หน้า 1/2</div>
                      <h2 class="ch-title">สมบัติของรูปคล้าย และเกณฑ์สามเหลี่ยมคล้าย</h2>
                      <p class="ch-lead">รูปที่คล้ายกันคือรูปที่มีรูปร่างเหมือนกันทุกประการ แต่อาจมีขนาดเล็กหรือใหญ่ต่างกัน เหมือนการย่อหรือขยายภาพตามสัดส่วนจริง</p>
                    </div>

                    <div class="sub-h3">1. สมบัติของรูปหลายเหลี่ยมที่คล้ายกัน (สัญลักษณ์ {m("~")})</div>
                    <p class="prose">
                      รูปหลายเหลี่ยมสองรูปที่มีจำนวนด้านเท่ากันจะ <b>คล้ายกัน</b> ก็ต่อเมื่อเป็นไปตามเงื่อนไขครบทั้ง <b>2 ข้อ</b> ต่อไปนี้:
                      (1) <b>ขนาดของมุมคู่ที่สมนัยกันเท่ากันเป็นคู่ๆ ทุกคู่</b> และ
                      (2) <b>อัตราส่วนของความยาวด้านคู่ที่สมนัยกันทุกคู่เท่ากัน</b> (เรียกค่าคงตัวนี้ว่า <b>อัตราส่วนความคล้าย</b> {m("k")})
                    </p>

                    <div class="sub-h3">2. เกณฑ์การตรวจสอบรูปสามเหลี่ยมคล้าย 3 แบบ</div>
                    <p class="prose">
                      สำหรับ <b>รูปสามเหลี่ยม</b> มีความพิเศษกว่ารูปหลายเหลี่ยมอื่น เพราะไม่จำเป็นต้องตรวจครบทั้งมุมและด้านทุกคู่ เพียงตรวจสอบให้เข้าเงื่อนไขใดเงื่อนไขหนึ่งใน 3 เกณฑ์นี้ ก็สรุปได้ทันทีว่าสามเหลี่ยมสองรูปคล้ายกัน
                    </p>
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th style="width:19%;">เกณฑ์</th>
                          <th style="width:45%;">เงื่อนไขที่ต้องตรวจสอบ</th>
                          <th style="width:36%;">ข้อสังเกตที่ใช้บ่อยในข้อสอบ</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td><b>ม.ม.ม. (AA)</b></td>
                          <td>มุมคู่ที่สมนัยกันมีขนาดเท่ากันอย่างน้อย <b>2 คู่</b> (คู่ที่ 3 จะเท่ากันเองเพราะผลรวมมุมภายในเป็น 180°)</td>
                          <td><b>พบบ่อยที่สุด</b> เช่น มีเส้นขนาน (มุมแย้ง/มุมสมนัย), มุมร่วม, มุมตรงข้าม หรือมุมฉาก</td>
                        </tr>
                        <tr>
                          <td><b>ด.ด.ด. (SSS)</b></td>
                          <td>อัตราส่วนความยาวด้านคู่ที่สมนัยกันทั้ง <b>3 คู่</b> เท่ากันหมด ({m(frac("a₁", "a₂") + " = " + frac("b₁", "b₂") + " = " + frac("c₁", "c₂"))})</td>
                          <td>เรียงความยาวด้านแต่ละรูปจาก <b>สั้น → กลาง → ยาว</b> ก่อนนำมาจับคู่หารกัน</td>
                        </tr>
                        <tr>
                          <td><b>ด.ม.ด. (SAS)</b></td>
                          <td>อัตราส่วนด้านสมนัย <b>2 คู่</b> เท่ากัน และ <b>มุมในระหว่างด้านทั้งสอง</b> มีขนาดเท่ากัน</td>
                          <td>มุมที่เท่ากันต้องอยู่ <b>คั่นกลาง</b> ระหว่างด้านสองคู่ที่นำมาตั้งอัตราส่วนเท่านั้น</td>
                        </tr>
                      </tbody>
                    </table>

                    <div class="example-box">
                      <div class="ex-label">ตัวอย่างที่ 1 · ตรวจสอบความคล้ายของรูปสามเหลี่ยม</div>
                      <p class="ex-q">จงตรวจสอบว่ารูปสามเหลี่ยมในแต่ละข้อคล้ายกันหรือไม่ พร้อมระบุเกณฑ์ที่ใช้<br>
                      (1) △ABC มีด้านยาว 6, 8, 10 ซม. และ △DEF มีด้านยาว 9, 12, 15 ซม.<br>
                      (2) △PQR มี PQ = 4 ซม., PR = 6 ซม., ∠P = 50° และ △XYZ มี XY = 6 ซม., XZ = 9 ซม., ∠X = 50°</p>
                      <div class="ex-sol">
                        • <b>(1)</b> เรียงด้านจากสั้นไปยาวแล้วเทียบอัตราส่วน: {m(frac("6", "9") + " = " + frac("8", "12") + " = " + frac("10", "15") + " = " + frac("2", "3"))} เท่ากันทั้ง 3 คู่ → <b>คล้ายกันแบบ ด.ด.ด.</b><br>
                        • <b>(2)</b> เทียบด้านประกอบมุม 50°: {m(frac("PQ", "XY") + " = " + frac("4", "6") + " = " + frac("2", "3"))} และ {m(frac("PR", "XZ") + " = " + frac("6", "9") + " = " + frac("2", "3"))} โดยมี ∠P = ∠X = 50° คั่นกลาง → <b>คล้ายกันแบบ ด.ม.ด.</b>
                      </div>
                    </div>

                    <div class="warn-strip">
                      <b>ข้อควรระวังเรื่องลำดับตัวอักษร:</b> เมื่อเขียนว่า {m("△ABC ~ △DEF")} ลำดับจุดยอดมีความหมายตายตัวคือ <b>∠A = ∠D, ∠B = ∠E, ∠C = ∠F</b>
                      ดังนั้นด้านสมนัยจะจับคู่ตามตำแหน่งได้ทันทีเป็น {m(frac("AB", "DE") + " = " + frac("BC", "EF") + " = " + frac("AC", "DF"))}
                    </div>
                    """,
                },
                {
                    "title": "รูปแบบสามเหลี่ยมคล้ายยอดนิยม และการตั้งอัตราส่วนด้านสมนัย",
                    "toc_title": "1.2 รูปแบบสามเหลี่ยมคล้ายและการตั้งอัตราส่วนด้านสมนัย",
                    "toc_desc": "ภาพสามเหลี่ยมซ้อนกันและแบบผีเสื้อ วิธีจับคู่ด้านสมนัยตามมุมเท่ากัน และตัวอย่างคำนวณ",
                    "html": f"""
                    <div class="sub-h3">3. รูปแบบสามเหลี่ยมคล้ายที่ออกสอบบ่อยที่สุด 2 แบบ</div>
                    <p class="prose">
                      ในข้อสอบ ม.ต้น มักให้เส้นขนานมาสร้างรูปสามเหลี่ยมคล้าย 2 รูปแบบหลักคือ <b>แบบซ้อนกัน</b> และ <b>แบบผีเสื้อ (นาฬิกาทราย)</b>
                      ซึ่งสามารถพิสูจน์ว่าคล้ายกันได้ทันทีด้วยเกณฑ์ <b>ม.ม.ม.</b>
                    </p>
                    {SVG_SIMILAR_PATTERNS}

                    <div class="sub-h3">4. วิธีจับคู่ด้านสมนัยไม่ให้สลับคู่ ("มองข้ามมุมที่เท่ากัน")</div>
                    <p class="prose">
                      เมื่อรูปสามเหลี่ยมถูกหมุนหรือพลิกด้าน ให้ทำเครื่องหมายมุมที่เท่ากันให้ครบทั้ง 3 คู่ก่อน
                      จากนั้นจำหลักง่ายๆ ว่า <b>ด้านที่อยู่ตรงข้ามมุมเดียวกัน คือด้านสมนัยกัน</b> แล้วตั้งเศษส่วนโดยให้ด้านของ <b>รูปเดียวกันอยู่แถวเดียวกัน</b> เสมอ (เช่น แถวบนเป็นรูปเล็กทั้งหมด แถวล่างเป็นรูปใหญ่ทั้งหมด)
                    </p>

                    <div class="two-col">
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 2 · แบบซ้อนกัน</div>
                        <p class="ex-q">ใน △ABC มี DE // BC โดย AD = 6 ซม., DB = 3 ซม. และ DE = 8 ซม. จงหาความยาวของ BC</p>
                        <div class="ex-sol">
                          หาด้านเต็มของรูปใหญ่ก่อน: {m("AB = AD + DB = 6 + 3 = 9")} ซม.<br>
                          จาก △ADE ~ △ABC ตั้งอัตราส่วน:<br>
                          {m(frac("AD", "AB") + " = " + frac("DE", "BC"))} → {m(frac("6", "9") + " = " + frac("8", "BC"))}<br>
                          {m("6 · BC = 72")} → <b>BC = 12 ซม.</b>
                        </div>
                      </div>
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 3 · แบบผีเสื้อ</div>
                        <p class="ex-q">กำหนด AB // DC โดย AC และ BD ตัดกันที่จุด O ถ้า OA = 5 ซม., OC = 15 ซม. และ AB = 6 ซม. จงหาความยาวของ DC</p>
                        <div class="ex-sol">
                          มุมแย้ง ∠A = ∠C, ∠B = ∠D และมุมตรงข้าม ∠O เท่ากัน<br>
                          ได้ △OAB ~ △OCD ตั้งอัตราส่วน:<br>
                          {m(frac("OA", "OC") + " = " + frac("AB", "DC"))} → {m(frac("5", "15") + " = " + frac("6", "DC"))}<br>
                          {m(frac("1", "3") + " = " + frac("6", "DC"))} → <b>DC = 18 ซม.</b>
                        </div>
                      </div>
                    </div>

                    <div class="tip-card" style="margin-top:8px;">
                      <div class="tip-title">จุดพลาดที่ต้องระวังในสามเหลี่ยมซ้อนกัน</div>
                      <p>
                        • เมื่อต้องการหาความยาว <b>ด้านฐานคู่ขนาน (DE หรือ BC)</b> ต้องเทียบกับ <b>ด้านเต็ม (AD / AB)</b> เสมอ ห้ามใช้ท่อนล่าง {m("DB")} แทน {m("AB")} เพราะ {m("DB")} ไม่ใช่ด้านของรูปสามเหลี่ยม<br>
                        • แต่ถ้าโจทย์ถามเฉพาะความยาวบน <b>ด้านข้างทั้งสองฝั่ง</b> (ไม่เกี่ยวกับฐาน DE, BC) สามารถใช้สัดส่วนท่อนต่อท่อน {m(frac("AD", "DB") + " = " + frac("AE", "EC"))} ได้อย่างรวดเร็ว
                      </p>
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 1,
                    "tag": "พื้นฐาน · สมบัติรูปคล้าย",
                    "body": "รูปสี่เหลี่ยมผืนผ้า ABCD คล้ายกับรูปสี่เหลี่ยมผืนผ้า PQRS โดย AB = 8 ซม. และ BC = 12 ซม. ถ้าด้าน PQ ยาว 10 ซม. จงหาความยาวของด้าน QR",
                    "short_ans": "15 ซม.",
                    "sol_html": (
                        "<p>เนื่องจากสี่เหลี่ยม ABCD ~ PQRS จะได้ AB/PQ = BC/QR<br>"
                        "แทนค่า: 8/10 = 12/QR → 8 · QR = 120 → QR = <b>15 เซนติเมตร</b></p>"
                    ),
                },
                {
                    "num": 2,
                    "tag": "พื้นฐาน · เกณฑ์สามเหลี่ยมคล้าย",
                    "body": "รูปสามเหลี่ยม ABC มีความยาวด้าน 5 ซม., 7 ซม. และ 9 ซม. ส่วนรูปสามเหลี่ยม DEF มีความยาวด้าน 15 ซม., 21 ซม. และ 27 ซม. รูปสามเหลี่ยมทั้งสองคล้ายกันหรือไม่ เพราะเหตุใด และมีอัตราส่วนความคล้าย (รูปเล็กต่อรูปใหญ่) เท่าใด",
                    "short_ans": "คล้ายกัน (ด.ด.ด.), อัตราส่วน 1 : 3",
                    "sol_html": (
                        "<p>เรียงความยาวด้านจากสั้นไปยาวแล้วเทียบอัตราส่วนทั้ง 3 คู่: 5/15 = 7/21 = 9/27 = 1/3<br>"
                        "อัตราส่วนด้านคู่ที่สมนัยกันทั้งสามคู่เท่ากัน จึง <b>คล้ายกันตามเกณฑ์ ด.ด.ด.</b> อัตราส่วนความคล้ายเท่ากับ <b>1 : 3</b></p>"
                    ),
                },
                {
                    "num": 3,
                    "tag": "พื้นฐาน · ลำดับจุดยอดสมนัย",
                    "body": "กำหนดให้ △ABC ~ △PQR โดย AB = 9 ซม., BC = 12 ซม., AC = 15 ซม. และ PQ = 6 ซม. จงหาความยาวรอบรูปของ △PQR",
                    "short_ans": "24 ซม.",
                    "sol_html": (
                        "<p>อัตราส่วนความคล้ายจาก △PQR ต่อ △ABC คือ PQ/AB = 6/9 = 2/3<br>"
                        "จะได้ QR = 12 × (2/3) = 8 ซม. และ PR = 15 × (2/3) = 10 ซม.<br>"
                        "ดังนั้นความยาวรอบรูปของ △PQR = 6 + 8 + 10 = <b>24 เซนติเมตร</b></p>"
                    ),
                },
                {
                    "num": 4,
                    "tag": "พื้นฐาน · แบบซ้อนกัน (ด้านข้าง)",
                    "body": "ในรูปสามเหลี่ยม ABC จุด D อยู่บนด้าน AB และจุด E อยู่บนด้าน AC โดย DE // BC ถ้า AD = 8 ซม., DB = 4 ซม. และ AE = 10 ซม. จงหาความยาวของด้าน EC",
                    "short_ans": "5 ซม.",
                    "sol_html": (
                        "<p>จาก DE // BC ได้ △ADE ~ △ABC โดยด้านเต็ม AB = 8 + 4 = 12 ซม.<br>"
                        "ตั้งอัตราส่วน: AD/AB = AE/AC → 8/12 = 10/AC → AC = 15 ซม.<br>"
                        "ดังนั้น EC = AC - AE = 15 - 10 = <b>5 เซนติเมตร</b> (หรือใช้ท่อนต่อท่อน 8/4 = 10/EC → EC = 5 ซม.)</p>"
                    ),
                },
                {
                    "num": 5,
                    "tag": "มาตรฐาน · แบบซ้อนกัน (ฐานคู่ขนาน)",
                    "body": "ในรูปสามเหลี่ยม PQR จุด S อยู่บนด้าน PQ และจุด T อยู่บนด้าน PR โดย ST // QR ถ้า PS = 9 ซม., SQ = 6 ซม. และ ST = 12 ซม. จงหาความยาวของด้าน QR",
                    "short_ans": "20 ซม.",
                    "sol_html": (
                        "<p>หาความยาวด้านเต็ม PQ = PS + SQ = 9 + 6 = 15 ซม.<br>"
                        "จาก △PST ~ △PQR ตั้งอัตราส่วน: PS/PQ = ST/QR → 9/15 = 12/QR<br>"
                        "ทอนเศษส่วน 3/5 = 12/QR → 3 · QR = 60 → QR = <b>20 เซนติเมตร</b></p>"
                    ),
                },
                {
                    "num": 6,
                    "tag": "มาตรฐาน · แบบผีเสื้อ / นาฬิกาทราย",
                    "body": "กำหนดส่วนของเส้นตรง AB ขนานกับ DC โดย AC และ BD ตัดกันที่จุด O ถ้า OA = 6 ซม., OC = 9 ซม., OD = 12 ซม. และ AB = 8 ซม. จงหาความยาวของ OB และ DC",
                    "short_ans": "OB = 8 ซม., DC = 12 ซม.",
                    "sol_html": (
                        "<p>จาก AB // DC ได้ △OAB ~ △OCD (ม.ม.ม.) มีอัตราส่วนความคล้าย OA/OC = 6/9 = 2/3<br>"
                        "• หา OB: OB/12 = 2/3 → OB = <b>8 เซนติเมตร</b><br>"
                        "• หา DC: 8/DC = 2/3 → DC = <b>12 เซนติเมตร</b></p>"
                    ),
                },
                {
                    "num": 7,
                    "tag": "มาตรฐาน · สามเหลี่ยมซ้อนกันติดตัวแปร",
                    "body": "ในรูปสามเหลี่ยม ABC มี DE // BC โดย AD = x ซม., DB = 6 ซม., AE = x + 2 ซม. และ EC = 9 ซม. จงหาค่าของ x",
                    "short_ans": "x = 4",
                    "sol_html": (
                        "<p>เนื่องจาก DE // BC อัตราส่วนท่อนด้านข้างเท่ากัน: AD/DB = AE/EC<br>"
                        "แทนค่า: x/6 = (x + 2)/9 → คูณไขว้ได้ 9x = 6(x + 2) → 9x = 6x + 12<br>"
                        "แก้สมการ: 3x = 12 → <b>x = 4</b> (ตรวจ: 4/6 = 6/9 = 2/3)</p>"
                    ),
                },
                {
                    "num": 8,
                    "tag": "มาตรฐาน · มุมเท่ากันแบบพลิกด้าน",
                    "body": "ในรูปสามเหลี่ยม ABC จุด D อยู่บนด้าน AC และจุด E อยู่บนด้าน AB โดยกำหนดให้ ∠ADE = ∠ABC ถ้า AD = 6 ซม., AE = 8 ซม. และ AB = 18 ซม. จงหาความยาวของด้าน AC",
                    "short_ans": "24 ซม.",
                    "sol_html": (
                        "<p>พิจารณา △ADE และ △ABC: มี ∠A ร่วม และ ∠ADE = ∠ABC จึงคล้ายกันแบบ ม.ม.ม. (△ADE ~ △ABC โดย D สมนัยกับ B และ E สมนัยกับ C)<br>"
                        "ตั้งอัตราส่วนด้านสมนัย: AD/AB = AE/AC → 6/18 = 8/AC → 1/3 = 8/AC → AC = <b>24 เซนติเมตร</b></p>"
                    ),
                },
                {
                    "num": 9,
                    "tag": "ประยุกต์ · สามเหลี่ยมมุมฉากซ้อนกัน",
                    "body": "รูปสามเหลี่ยมมุมฉาก ABC มีมุม B เป็นมุมฉาก ลากส่วนของเส้นตรง BD ตั้งฉากกับด้าน AC ที่จุด D ถ้า AD = 4 ซม. และ DC = 9 ซม. จงหาความยาวของ BD",
                    "short_ans": "6 ซม.",
                    "sol_html": (
                        "<p>ให้ ∠A = α จะได้ ∠ABD = 90° - α และเนื่องจาก ∠ABC = 90° จึงได้ ∠DBC = α และ ∠C = 90° - α<br>"
                        "ดังนั้น <b>△ADB ~ △BDC</b> (ม.ม.ม.) ตั้งอัตราส่วน: AD/BD = BD/DC → 4/BD = BD/9 → BD² = 36 → BD = <b>6 เซนติเมตร</b></p>"
                    ),
                },
                {
                    "num": 10,
                    "tag": "ท้าทาย · เส้นทแยงมุมในสี่เหลี่ยมคางหมู",
                    "body": "สี่เหลี่ยมคางหมู ABCD มี AB // DC โดย AB = 10 ซม. และ DC = 25 ซม. เส้นทแยงมุม AC และ BD ตัดกันที่จุด O ถ้าความยาวของเส้นทแยงมุม AC เท่ากับ 21 ซม. จงหาความยาวของ AO และ OC",
                    "short_ans": "AO = 6 ซม., OC = 15 ซม.",
                    "sol_html": (
                        "<p>จาก AB // DC ได้ △OAB ~ △OCD (แบบผีเสื้อ) ทำให้ AO/OC = AB/DC = 10/25 = 2/5<br>"
                        "แบ่งความยาว AC = 21 ซม. เป็น 2 + 5 = 7 ส่วนเท่าๆ กัน (ส่วนละ 3 ซม.)<br>"
                        "จะได้ AO = 2 × 3 = <b>6 เซนติเมตร</b> และ OC = 5 × 3 = <b>15 เซนติเมตร</b></p>"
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
            "title": "การประยุกต์ความคล้าย และอัตราส่วนพื้นที่รูปคล้าย (k²)",
            "toc_desc": "วัดความสูงจากเงาแดด กระจกเงา ความกว้างแม่น้ำ และสูตรอัตราส่วนความยาวรอบรูป k กับพื้นที่ k²",
            "theory_pages": [
                {
                    "title": "การประยุกต์ความคล้ายในการวัดความสูงและระยะทาง",
                    "toc_title": "2.1 การประยุกต์ความคล้ายวัดความสูงและระยะทาง",
                    "toc_desc": "โจทย์เงาแดดเวลาเดียวกัน กระจกเงาสะท้อนยอดตึก และการวัดความกว้างแม่น้ำ",
                    "html": f"""
                    <div class="chapter-hero">
                      <div class="ch-tag">ส่วนที่ 2 · หน้า 1/2</div>
                      <h2 class="ch-title">การประยุกต์ความคล้ายวัดความสูงและระยะทาง</h2>
                      <p class="ch-lead">เมื่อวัตถุสูงเกินกว่าจะใช้ตลับเมตรวัดตรงๆ เช่น เสาไฟ ต้นไม้ อาคาร หรือความกว้างแม่น้ำ เราสามารถสร้างรูปสามเหลี่ยมคล้ายเพื่อคำนวณระยะทางอ้อมได้อย่างแม่นยำ</p>
                    </div>

                    <div class="sub-h3">1. ตัวอย่างการวัดความสูงจากเงาแดดในเวลาเดียวกัน</div>
                    <p class="prose">
                      ในเวลาเดียวกัน แสงอาทิตย์จะส่องลงมาขนานกัน ทำให้มุมตกกระทบกับพื้นดินมีขนาดเท่ากัน
                      เมื่อวัตถุทั้งสองตั้งฉากกับพื้นดิน จึงเกิดเป็น <b>รูปสามเหลี่ยมมุมฉากที่คล้ายกัน (เกณฑ์ ม.ม.ม.)</b> ทันที
                    </p>
                    {SVG_SHADOW_APP}

                    <div class="sub-h3">2. สถานการณ์ประยุกต์ 3 รูปแบบที่ออกสอบบ่อย</div>
                    <div class="three-col">
                      <div class="mini-rule">
                        <span class="mr-badge">แบบที่ 1 · เงาแดด</span>
                        <div class="mr-title">แสงแดดขนานกัน</div>
                        <p>
                          {m(frac("สูงวัตถุ", "สูงไม้หลัก") + " = " + frac("เงาวัตถุ", "เงาไม้หลัก"))}<br>
                          (กรณีคนยืนในเงาเสาไฟ ให้ใช้เงาเสาไฟเป็นระยะรวมจากโคนเสาถึงปลายเงา)
                        </p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">แบบที่ 2 · กระจกเงา</span>
                        <div class="mr-title">มุมตกกระทบ = มุมสะท้อน</div>
                        <p>
                          {m(frac("สูงตึก", "สูงระดับตา") + " = " + frac("ระยะตึกถึงกระจก", "ระยะคนถึงกระจก"))}<br>
                          เกิดสามเหลี่ยมมุมฉากคล้ายกัน 2 รูปที่มีจุดยอดร่วมที่กระจก
                        </p>
                      </div>
                      <div class="mini-rule">
                        <span class="mr-badge">แบบที่ 3 · แม่น้ำ</span>
                        <div class="mr-title">เล็งแนวเส้นตรงข้ามฝั่ง</div>
                        <p>
                          ปักหลักบนฝั่งให้เกิดสามเหลี่ยมคล้ายแบบผีเสื้อหรือแบบซ้อนกัน แล้วตั้งสัดส่วนหาความกว้างแม่น้ำ
                        </p>
                      </div>
                    </div>

                    <div class="example-box" style="margin-top:8px;">
                      <div class="ex-label">ตัวอย่างที่ 4 · วัดความสูงเสาไฟจากเงา</div>
                      <p class="ex-q">ในเวลาเดียวกัน เสาไฟริมถนนทอดเงาบนพื้นราบยาว 12 เมตร ขณะที่ไม้หลักสูง 1.5 เมตร ซึ่งปักตั้งฉากกับพื้นทอดเงายาว 2 เมตร เสาไฟต้นนี้สูงกี่เมตร</p>
                      <div class="ex-sol">
                        ให้เสาไฟสูง {m("h")} เมตร เนื่องจากเกิดรูปสามเหลี่ยมมุมฉากที่คล้ายกัน ตั้งอัตราส่วนความสูงต่อความยาวเงา:<br>
                        {m(frac("h", "1.5") + " = " + frac("12", "2"))} → {m(frac("h", "1.5") + " = 6")} → {m("h = 6 × 1.5 = 9")}
                        <div class="ans-highlight">ตอบ 9 เมตร</div>
                      </div>
                    </div>
                    """,
                },
                {
                    "title": "อัตราส่วนความยาวรอบรูปและอัตราส่วนพื้นที่ของรูปคล้าย (k²)",
                    "toc_title": "2.2 อัตราส่วนความยาวรอบรูป (k) และพื้นที่รูปคล้าย (k²)",
                    "toc_desc": "ความสัมพันธ์ 1 มิติเทียบกับ 2 มิติ การหาพื้นที่สามเหลี่ยมซ้อนกันและรูปสี่เหลี่ยมคางหมู",
                    "html": f"""
                    <div class="sub-h3">3. ความสัมพันธ์ของความยาวรอบรูปและพื้นที่รูปคล้าย</div>
                    <p class="prose">
                      เมื่อรูปเรขาคณิตสองรูปคล้ายกัน โดยมีอัตราส่วนความยาวด้านคู่ที่สมนัยกันเท่ากับ <b>{m("k")}</b> (หรือ {m("a : b")})
                      ความยาวทุกชนิดที่เป็น <b>1 มิติ</b> จะมีอัตราส่วนเท่ากับ {m("k")} เท่าเดิม แต่ <b>พื้นที่</b> ซึ่งเป็น <b>2 มิติ</b> (กว้าง × ยาว) จะขยายตัวเป็นกำลังสองคือ <b>{m("k²")}</b>
                    </p>
                    <table class="clean-table">
                      <thead>
                        <tr>
                          <th style="width:32%;">ปริมาณที่เปรียบเทียบ</th>
                          <th style="width:26%;">อัตราส่วน (รูปที่ 1 : รูปที่ 2)</th>
                          <th style="width:42%;">ตัวอย่างเมื่ออัตราส่วนด้านเป็น 2 : 3</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr>
                          <td>ความยาวด้านสมนัย / ความสูง</td>
                          <td><b>{m("a : b")}</b> &nbsp;(หรือ {m("k")})</td>
                          <td>2 : 3</td>
                        </tr>
                        <tr>
                          <td><b>ความยาวรอบรูป</b> (Perimeter)</td>
                          <td><b>{m("a : b")}</b> &nbsp;(หรือ {m("k")})</td>
                          <td>2 : 3 (รอบรูปเป็น 1 มิติ จึงใช้อัตราส่วนเดิม)</td>
                        </tr>
                        <tr>
                          <td><b>พื้นที่</b> (Area)</td>
                          <td><b>{m("a² : b²")}</b> &nbsp;(หรือ {m("k²")})</td>
                          <td><b>4 : 9</b> (ยกกำลังสองทั้งสองข้าง: 2² : 3²)</td>
                        </tr>
                      </tbody>
                    </table>

                    <div class="two-col" style="margin-top:8px;">
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 5 · หาพื้นที่จากด้านสมนัย</div>
                        <p class="ex-q">กำหนด △ABC ~ △DEF โดยมีด้านสมนัย AB = 6 ซม. และ DE = 9 ซม. ถ้าพื้นที่ △ABC = 20 ตร.ซม. จงหาพื้นที่ △DEF</p>
                        <div class="ex-sol">
                          อัตราส่วนด้าน: {m(frac("AB", "DE") + " = " + frac("6", "9") + " = " + frac("2", "3"))}<br>
                          อัตราส่วนพื้นที่: {m(frac("พื้นที่ △ABC", "พื้นที่ △DEF") + " = (" + frac("2", "3") + ")² = " + frac("4", "9"))}<br>
                          แทนค่า: {m(frac("20", "พื้นที่ △DEF") + " = " + frac("4", "9"))}<br>
                          จะได้พื้นที่ △DEF = {m(frac("20 × 9", "4"))} = <b>45 ตร.ซม.</b>
                        </div>
                      </div>
                      <div class="example-box" style="margin:0;">
                        <div class="ex-label">ตัวอย่างที่ 6 · พื้นที่คางหมูในรูปซ้อนกัน</div>
                        <p class="ex-q">ใน △ABC มี DE // BC โดย AD : DB = 2 : 3 ถ้าพื้นที่ △ADE = 16 ตร.ซม. จงหาพื้นที่สี่เหลี่ยมคางหมู DBCE</p>
                        <div class="ex-sol">
                          ด้านเต็ม: {m("AD : AB = 2 : (2 + 3) = 2 : 5")}<br>
                          อัตราส่วนพื้นที่: {m(frac("พื้นที่ △ADE", "พื้นที่ △ABC") + " = (" + frac("2", "5") + ")² = " + frac("4", "25"))}<br>
                          พื้นที่ △ABC = {m("16 × " + frac("25", "4") + " = 100")} ตร.ซม.<br>
                          พื้นที่ DBCE = 100 - 16 = <b>84 ตร.ซม.</b>
                        </div>
                      </div>
                    </div>

                    <div class="warn-strip" style="margin-top:10px;">
                      <b>ข้อควรระวังก่อนตอบเรื่องพื้นที่:</b>
                      (1) โจทย์ให้พื้นที่มาแล้วถามหาด้าน ต้อง <b>ถอดรากที่สอง</b> ของอัตราส่วนพื้นที่ก่อน ({m("k = " + sqrt("อัตราส่วนพื้นที่"))})
                      (2) โจทย์มาตราส่วนแผนที่ เช่น 1 : 500 (1 ซม. = 5 ม.) เมื่อคิดเป็น <b>พื้นที่</b> จะได้ 1 ตร.ซม. = 5² = 25 ตร.ม.
                    </div>
                    """,
                },
            ],
            "questions": [
                {
                    "num": 11,
                    "tag": "พื้นฐาน · วัดความสูงต้นไม้จากเงา",
                    "body": "ในเวลาเดียวกัน ต้นไม้ต้นหนึ่งทอดเงาบนพื้นราบยาว 15 เมตร ส่วนเสาหลักสูง 2 เมตร ซึ่งปักตั้งฉากกับพื้นทอดเงายาว 2.5 เมตร ต้นไม้ต้นนี้สูงกี่เมตร",
                    "short_ans": "12 เมตร",
                    "sol_html": (
                        "<p>ให้ต้นไม้สูง h เมตร ตั้งอัตราส่วนจากสามเหลี่ยมมุมฉากคล้ายกัน: h/2 = 15/2.5<br>"
                        "เนื่องจาก 15/2.5 = 6 จะได้ h = 2 × 6 = <b>12 เมตร</b></p>"
                    ),
                },
                {
                    "num": 12,
                    "tag": "พื้นฐาน · ยืนในเงาเสาไฟ",
                    "body": "เด็กชายต้นสูง 1.6 เมตร ยืนห่างจากโคนเสาไฟ 6 เมตร ปรากฏว่าเงาของต้นทอดยาวไปข้างหน้า 2 เมตร โดยมีปลายเงาตรงกับปลายเงาของเสาไฟพอดี เสาไฟต้นนี้สูงกี่เมตร",
                    "short_ans": "6.4 เมตร",
                    "sol_html": (
                        "<p>ความยาวเงาทั้งหมดของเสาไฟ = 6 + 2 = 8 เมตร<br>"
                        "จากสามเหลี่ยมคล้ายแบบซ้อนกัน: h/1.6 = 8/2 = 4 → h = 1.6 × 4 = <b>6.4 เมตร</b></p>"
                    ),
                },
                {
                    "num": 13,
                    "tag": "มาตรฐาน · วัดความสูงตึกด้วยกระจกเงา",
                    "body": "นิดาวางกระจกเงาหงายไว้บนพื้นราบห่างจากตัวอาคารเรียน 18 เมตร แล้วเดินถอยห่างจากกระจกไปอีก 2.4 เมตร จนมองเห็นยอดอาคารเรียนพอดีในกระจก ถ้าระดับสายตาของนิดาสูงจากพื้น 1.5 เมตร อาคารเรียนนี้สูงกี่เมตร",
                    "short_ans": "11.25 เมตร",
                    "sol_html": (
                        "<p>มุมตกกระทบเท่ากับมุมสะท้อน เกิดสามเหลี่ยมมุมฉากคล้ายกัน: H/1.5 = 18/2.4<br>"
                        "ทอนอัตราส่วน: 18/2.4 = 180/24 = 15/2 = 7.5 → H = 1.5 × 7.5 = <b>11.25 เมตร</b></p>"
                    ),
                },
                {
                    "num": 14,
                    "tag": "มาตรฐาน · วัดความกว้างแม่น้ำ",
                    "body": "ทีมสำรวจต้องการหาความกว้างของแม่น้ำ (AB) จึงปักหลักที่จุด B, C, D และ E บนฝั่งเดียวกัน โดยกำหนดให้ AB ⊥ BC, DE ⊥ BC และจุด A, C, E อยู่ในแนวเส้นตรงเดียวกัน วัดได้ BC = 24 เมตร, CD = 8 เมตร และ DE = 11 เมตร แม่น้ำนี้กว้างกี่เมตร",
                    "short_ans": "33 เมตร",
                    "sol_html": (
                        "<p>พิจารณา △ABC และ △EDC: มีมุมฉากที่ B และ D และมุมตรงข้าม ∠ACB = ∠ECD จึงได้ △ABC ~ △EDC (ม.ม.ม.)<br>"
                        "ตั้งอัตราส่วน: AB/DE = BC/CD → AB/11 = 24/8 = 3 → AB = <b>33 เมตร</b></p>"
                    ),
                },
                {
                    "num": 15,
                    "tag": "พื้นฐาน · อัตราส่วนรอบรูปและพื้นที่",
                    "body": "รูปสามเหลี่ยมคล้ายสองรูปมีอัตราส่วนความยาวด้านสมนัยเท่ากับ 3 : 5 ถ้าสามเหลี่ยมรูปเล็กมีความยาวรอบรูป 27 ซม. และมีพื้นที่ 36 ตร.ซม. จงหาความยาวรอบรูปและพื้นที่ของสามเหลี่ยมรูปใหญ่",
                    "short_ans": "รอบรูป 45 ซม., พื้นที่ 100 ตร.ซม.",
                    "sol_html": (
                        "<p>• <b>ความยาวรอบรูป (อัตราส่วน k = 3 : 5):</b> รอบรูปใหญ่ = 27 × (5/3) = <b>45 เซนติเมตร</b><br>"
                        "• <b>พื้นที่ (อัตราส่วน k² = 9 : 25):</b> พื้นที่ใหญ่ = 36 × (25/9) = <b>100 ตารางเซนติเมตร</b></p>"
                    ),
                },
                {
                    "num": 16,
                    "tag": "มาตรฐาน · หาด้านสมนัยจากอัตราส่วนพื้นที่",
                    "body": "รูปห้าเหลี่ยมสองรูปคล้ายกัน โดยมีพื้นที่เท่ากับ 24 ตร.ซม. และ 54 ตร.ซม. ตามลำดับ ถ้าด้านหนึ่งของรูปเล็กยาว 8 ซม. ด้านที่สมนัยกันของรูปใหญ่จะยาวกี่เซนติเมตร",
                    "short_ans": "12 ซม.",
                    "sol_html": (
                        "<p>อัตราส่วนพื้นที่อย่างต่ำ: 24/54 = 4/9 = (2/3)² → ถอดรากที่สองได้อัตราส่วนด้าน k = 2/3<br>"
                        "ตั้งสมการ: 8/ด้านใหญ่ = 2/3 → ด้านใหญ่ = 8 × (3/2) = <b>12 เซนติเมตร</b></p>"
                    ),
                },
                {
                    "num": 17,
                    "tag": "มาตรฐาน · พื้นที่จากมาตราส่วนแผนที่",
                    "body": "แผนที่ฉบับหนึ่งใช้มาตราส่วน 1 : 500 ถ้าสนามหญ้ารูปสี่เหลี่ยมบนแผนที่มีพื้นที่ 16 ตารางเซนติเมตร สนามหญ้าจริงจะมีพื้นที่กี่ตารางเมตร",
                    "short_ans": "400 ตร.ม.",
                    "sol_html": (
                        "<p>แปลงมาตราส่วนความยาวก่อน: 1 ซม. บนแผนที่ แทนความยาวจริง 500 ซม. = <b>5 เมตร</b><br>"
                        "ดังนั้นในเชิงพื้นที่ (2 มิติ): 1 ตร.ซม. บนแผนที่ แทนพื้นที่จริง 5² = <b>25 ตารางเมตร</b><br>"
                        "สนามหญ้าบนแผนที่ 16 ตร.ซม. จึงมีพื้นที่จริง = 16 × 25 = <b>400 ตารางเมตร</b></p>"
                    ),
                },
                {
                    "num": 18,
                    "tag": "ประยุกต์ · พื้นที่สามเหลี่ยมซ้อนกันและคางหมู",
                    "body": "ในรูปสามเหลี่ยม ABC มี DE // BC โดย AD = 6 ซม. และ DB = 4 ซม. ถ้าพื้นที่ของ △ABC เท่ากับ 75 ตารางเซนติเมตร จงหาพื้นที่ของ △ADE และพื้นที่ของรูปสี่เหลี่ยมคางหมู DBCE",
                    "short_ans": "△ADE = 27 ตร.ซม., DBCE = 48 ตร.ซม.",
                    "sol_html": (
                        "<p>ด้านเต็ม AB = 6 + 4 = 10 ซม. ได้อัตราส่วนด้าน AD/AB = 6/10 = 3/5<br>"
                        "อัตราส่วนพื้นที่ △ADE ต่อ △ABC = (3/5)² = 9/25 → พื้นที่ △ADE = 75 × (9/25) = <b>27 ตร.ซม.</b><br>"
                        "ดังนั้นพื้นที่สี่เหลี่ยมคางหมู DBCE = 75 - 27 = <b>48 ตารางเซนติเมตร</b></p>"
                    ),
                },
                {
                    "num": 19,
                    "tag": "ประยุกต์ · พื้นที่แบบผีเสื้อในคางหมู",
                    "body": "สี่เหลี่ยมคางหมู ABCD มี AB // DC โดย AB = 4 ซม. และ DC = 10 ซม. เส้นทแยงมุม AC และ BD ตัดกันที่จุด O ถ้าพื้นที่ของ △OAB เท่ากับ 12 ตารางเซนติเมตร จงหาพื้นที่ของ △OCD",
                    "short_ans": "75 ตร.ซม.",
                    "sol_html": (
                        "<p>จาก AB // DC ได้ △OAB ~ △OCD โดยมีอัตราส่วนด้านสมนัย AB/DC = 4/10 = 2/5<br>"
                        "อัตราส่วนพื้นที่ = (2/5)² = 4/25 → 12 / พื้นที่ △OCD = 4/25 → พื้นที่ △OCD = 12 × (25/4) = <b>75 ตร.ซม.</b></p>"
                    ),
                },
                {
                    "num": 20,
                    "tag": "ท้าทาย · จุดตัดเชือกโยงระหว่างเสาสองต้น",
                    "body": "เสาธงสองต้นตั้งตรงบนพื้นราบ ต้นซ้ายสูง 6 เมตร และต้นขวาสูง 12 เมตร ขึงเชือกตรงจากยอดเสาต้นซ้ายไปยังโคนเสาต้นขวา และขึงอีกเส้นจากยอดเสาต้นขวาไปยังโคนเสาต้นซ้าย เชือกทั้งสองเส้นตัดกันที่จุด P จงหาว่าจุด P อยู่สูงจากพื้นกี่เมตร",
                    "short_ans": "4 เมตร",
                    "sol_html": (
                        "<p>ให้จุด P สูง h เมตร ระยะห่างโคนเสา d เมตร แบ่งใต้จุด P เป็นช่วงซ้าย x และช่วงขวา y (x + y = d)<br>"
                        "• จากสามเหลี่ยมคล้ายซ้อนกันสองฝั่ง: h/6 = y/d และ h/12 = x/d<br>"
                        "นำสองสมการบวกกัน: h/6 + h/12 = (x + y)/d = 1 → (2h + h)/12 = 1 → 3h/12 = 1 → h = <b>4 เมตร</b></p>"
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
