#!/usr/bin/env python3
"""
WannBreeze Showcase Sample v5: ความน่าจะเป็น (Zero-Drift 38px GoodNotes Edition)
- Incorporates all fixes from `Visual Anti-AI Forensics Critic` + `Thai Tutor Copy Humanizer`:
  * 22.5px Playpen Sans Thai (`calt` contextual glyph alternates) locked onto 38px ruled lines (~26 lines/page)
  * ZERO cumulative baseline drift: every title (`title_slot`), equation (`math_line`), diagram (`diag_slot`),
    and regular row (`line` / `indent`) occupies an exact integer multiple of 38px!
  * Round-cap GoodNotes highlighter strokes, hand-sketched marker/ink SVG diagrams (no rigid CSS circles),
    asymmetric sticker placement, natural `WannBreeze ♥` signature right next to the title like `P waan ♥`.
  * ZERO `<b>...</b>` rule-based bolding in exercises; trap words underlined/highlighted naturally like a real tutor.
  * Varied Thai tutor phrasing across all 12 exercises & solutions; all math verified by Python `assert`.
"""
import sys
from fractions import Fraction
from itertools import product

sys.path.insert(0, "/Users/pongsakron/Documents/WannBreeze/tools")
from wannbreeze_notebook_engine import (
    build_notebook_pdf, sticker_img,
    hl, wavy, note, arrow_l, arrow_r, arrow_down_r, heart_num,
    frac, fbox, dbl, heart, cnum,
    line, indent, title_slot, math_line, diag_slot, gap,
)

# ==============================================================================
# 1. PYTHON MATH VERIFICATION
# ==============================================================================
assert Fraction(3, 6) == Fraction(1, 2)
assert Fraction(1, 4) == Fraction(25, 100)
assert Fraction(26, 52) == Fraction(1, 2)
assert Fraction(12, 52) == Fraction(3, 13)

dice1 = list(range(1, 7))
dice2 = list(product(range(1, 7), repeat=2))
coins2 = list(product("HT", repeat=2))
coins3 = list(product("HT", repeat=3))

assert Fraction(3, 10) == Fraction(3, 3 + 2 + 5)
assert Fraction(sum(1 for x in dice1 if x > 4), 6) == Fraction(1, 3)
assert Fraction(sum(1 for a, b in coins2 if a != b), 4) == Fraction(1, 2)
assert Fraction(sum(1 for c in coins3 if c.count("H") >= 2), 8) == Fraction(1, 2)
assert Fraction(13, 52) == Fraction(1, 4)
assert Fraction(12, 52) == Fraction(3, 13)
assert Fraction(sum(1 for a, b in dice2 if a + b == 7), 36) == Fraction(1, 6)
assert Fraction(sum(1 for a, b in dice2 if a == b), 36) == Fraction(1, 6)
assert Fraction(sum(1 for a, b in dice2 if a + b in {2, 3, 5}), 36) == Fraction(7, 36)
assert Fraction(sum(1 for x in range(1, 16) if x % 3 == 0), 15) == Fraction(1, 3)
assert Fraction(4 + 3, 12) == Fraction(7, 12)
assert Fraction(3 + 2, 8) == Fraction(5, 8)

print("ALL 12 PROBLEMS + EXAMPLES VERIFIED BY PYTHON ASSERT!")

# ==============================================================================
# 2. HAND-DRAWN GOODNOTES MARKER DIAGRAMS (Exact multiples of LH = 38px!)
#    - 2-line diagrams: height = 76px (Line 1 at y=29.6, Line 2 at y=67.6)
#    - 4-line diagrams: height = 152px (Lines at 29.6, 67.6, 105.6, 143.6)
# ==============================================================================
SVG_3_BALLS = """
<svg viewBox="0 0 420 76" width="420" height="76" xmlns="http://www.w3.org/2000/svg">
  <!-- Soft borderless marker blobs like prob1_p02.png + text sitting right on Line 2 (y=67)! -->
  <path d="M40,6 C53,5 62,14 61,27 C60,39 50,47 38,46 C25,45 18,36 19,24 C20,13 29,6 40,6 Z" fill="#F59EC0" opacity="0.88"/>
  <text x="40" y="67" text-anchor="middle" font-family="Itim, sans-serif" font-size="19" fill="#8C4363">ชมพู 1</text>

  <path d="M132,7 C145,5 154,15 153,27 C152,39 142,47 130,46 C117,45 110,35 111,24 C112,13 121,7 132,7 Z" fill="#A9DDFB" opacity="0.9"/>
  <text x="132" y="67" text-anchor="middle" font-family="Itim, sans-serif" font-size="19" fill="#3B6F92">ฟ้า 1</text>

  <path d="M226,6 C239,6 248,15 247,27 C246,39 236,47 224,46 C211,45 204,36 205,24 C206,13 215,6 226,6 Z" fill="#FEEE9E" opacity="0.92"/>
  <text x="226" y="67" text-anchor="middle" font-family="Itim, sans-serif" font-size="19" fill="#846D22">เหลือง 1</text>
</svg>
"""

SVG_4_CANDIES = """
<svg viewBox="0 0 580 76" width="580" height="76" xmlns="http://www.w3.org/2000/svg">
  <!-- Soft pastel marker blobs + hand-drawn '^' caret & 25% sitting on Line 2 (y=67), just like prob1_p04.png! -->
  <path d="M36,5 C47,4 55,12 54,23 C53,33 44,40 34,39 C23,38 17,30 18,20 C19,10 27,5 36,5 Z" fill="#FDD5A4" opacity="0.9"/>
  <path d="M32,48 L36,42 L40,48" fill="none" stroke="#8C5F2B" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="36" y="67" text-anchor="middle" font-family="Itim, sans-serif" font-size="18.5" fill="#9E5A24">25%</text>

  <path d="M98,6 C109,4 117,13 116,23 C115,33 106,40 96,39 C85,38 79,30 80,20 C81,10 89,6 98,6 Z" fill="#DFD1FC" opacity="0.9"/>
  <path d="M94,48 L98,42 L102,48" fill="none" stroke="#6E559E" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="98" y="67" text-anchor="middle" font-family="Itim, sans-serif" font-size="18.5" fill="#6E559E">25%</text>

  <path d="M160,5 C171,5 179,13 178,23 C177,33 168,40 158,39 C147,38 141,30 142,20 C143,10 151,5 160,5 Z" fill="#DFD1FC" opacity="0.9"/>
  <path d="M156,48 L160,42 L164,48" fill="none" stroke="#6E559E" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="160" y="67" text-anchor="middle" font-family="Itim, sans-serif" font-size="18.5" fill="#6E559E">25%</text>

  <path d="M222,6 C233,5 241,13 240,23 C239,33 230,40 220,39 C209,38 203,30 204,20 C205,10 213,6 222,6 Z" fill="#DFD1FC" opacity="0.9"/>
  <path d="M218,48 L222,42 L226,48" fill="none" stroke="#6E559E" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="222" y="67" text-anchor="middle" font-family="Itim, sans-serif" font-size="18.5" fill="#6E559E">25%</text>

  <!-- Right-side notes sitting dead-on Line 1 (y=29) and Line 2 (y=67)! -->
  <text x="272" y="29" font-family="Itim, sans-serif" font-size="19.5" fill="#C96A96">แบ่งเท่ากัน 4 เม็ด (ส้ม 1, องุ่น 3)</text>
  <text x="272" y="67" font-family="Itim, sans-serif" font-size="19.5" fill="#4F8FBC">คิดเป็น 100 ÷ 4 = เม็ดละ 25%</text>
</svg>
"""

SVG_COIN_TREE = """
<svg viewBox="0 0 540 152" width="540" height="152" xmlns="http://www.w3.org/2000/svg">
  <!-- 4-line tree diagram (152px): outcomes sit right on Lines 1..4 (y = 29, 67, 105, 143)! -->
  <path d="M36,27 C47,26 55,34 54,46 C53,57 44,64 34,63 C24,62 17,54 18,43 C19,33 27,27 36,27 Z" fill="#FAD9EA"/>
  <text x="36" y="52" text-anchor="middle" font-family="Itim, sans-serif" font-size="21" fill="#7D3B5B">H</text>
  <path d="M58,41 Q90,31 122,23" fill="none" stroke="#66545B" stroke-width="2" stroke-linecap="round"/>
  <path d="M58,50 Q90,57 122,62" fill="none" stroke="#66545B" stroke-width="2" stroke-linecap="round"/>

  <!-- Outcome 1 on Line 1 (y=29) -->
  <path d="M142,8 C151,7 157,13 156,22 C155,30 148,36 140,35 C132,34 127,28 128,20 C129,12 135,8 142,8 Z" fill="#FAD9EA"/>
  <text x="142" y="28" text-anchor="middle" font-family="Itim, sans-serif" font-size="19.5" fill="#7D3B5B">H</text>
  <path d="M214,35 C214,35 178,25 178,13 C178,6 188,3 198,7 C206,10 211,13 214,16 C217,13 222,10 230,7 C240,3 250,6 250,13 C250,25 214,35 214,35 Z" fill="rgba(250,214,233,0.48)" stroke="#DF7BA7" stroke-width="1.8"/>
  <text x="214" y="25" text-anchor="middle" font-family="Itim, sans-serif" font-size="19" fill="#8E3F64">(H, H)</text>
  <text x="268" y="28" font-family="Itim, sans-serif" font-size="18.5" fill="#C96A96">① ✓</text>

  <!-- Outcome 2 on Line 2 (y=67) -->
  <path d="M142,46 C151,45 157,51 156,60 C155,68 148,74 140,73 C132,72 127,66 128,58 C129,50 135,46 142,46 Z" fill="#D5EFFD"/>
  <text x="142" y="66" text-anchor="middle" font-family="Itim, sans-serif" font-size="19.5" fill="#2D6A94">T</text>
  <text x="214" y="66" text-anchor="middle" font-family="Itim, sans-serif" font-size="19.5" fill="#8A7680">(H, T)</text>
  <text x="268" y="66" font-family="Itim, sans-serif" font-size="18.5" fill="#4F8FBC">②</text>

  <!-- Lower branch T -->
  <path d="M36,103 C47,102 55,110 54,122 C53,133 44,140 34,139 C24,138 17,130 18,119 C19,109 27,103 36,103 Z" fill="#D5EFFD"/>
  <text x="36" y="128" text-anchor="middle" font-family="Itim, sans-serif" font-size="21" fill="#2D6A94">T</text>
  <path d="M58,117 Q90,107 122,99" fill="none" stroke="#66545B" stroke-width="2" stroke-linecap="round"/>
  <path d="M58,126 Q90,133 122,138" fill="none" stroke="#66545B" stroke-width="2" stroke-linecap="round"/>

  <!-- Outcome 3 on Line 3 (y=105) -->
  <path d="M142,84 C151,83 157,89 156,98 C155,106 148,112 140,111 C132,110 127,104 128,96 C129,88 135,84 142,84 Z" fill="#FAD9EA"/>
  <text x="142" y="104" text-anchor="middle" font-family="Itim, sans-serif" font-size="19.5" fill="#7D3B5B">H</text>
  <text x="214" y="104" text-anchor="middle" font-family="Itim, sans-serif" font-size="19.5" fill="#8A7680">(T, H)</text>
  <text x="268" y="104" font-family="Itim, sans-serif" font-size="18.5" fill="#4F8FBC">③</text>

  <!-- Outcome 4 on Line 4 (y=143) -->
  <path d="M142,122 C151,121 157,127 156,136 C155,144 148,150 140,149 C132,148 127,142 128,134 C129,126 135,122 142,122 Z" fill="#D5EFFD"/>
  <text x="142" y="142" text-anchor="middle" font-family="Itim, sans-serif" font-size="19.5" fill="#2D6A94">T</text>
  <text x="214" y="142" text-anchor="middle" font-family="Itim, sans-serif" font-size="19.5" fill="#8A7680">(T, T)</text>
  <text x="268" y="142" text-anchor="middle" font-family="Itim, sans-serif" font-size="18.5" fill="#4F8FBC">④</text>

  <!-- Hand-drawn curly brace -->
  <path d="M304,14 Q317,15 317,32 L317,63 Q317,78 331,78 Q317,78 317,93 L317,126 Q317,143 304,143" fill="none" stroke="#C59AB6" stroke-width="2" stroke-linecap="round"/>
  <rect x="339" y="88" width="84" height="22" rx="9" fill="#FADCEB" opacity="0.72"/>
  <text x="381" y="104" text-anchor="middle" font-family="Itim, sans-serif" font-size="20.5" fill="#9E4570">มี 4 แบบ</text>
</svg>
"""

SVG_CARD_DECK = """
<svg viewBox="0 0 620 152" width="620" height="152" xmlns="http://www.w3.org/2000/svg">
  <!-- 4-line card deck sketch (152px) with comfortable bottom clearance above the next text row -->
  <path d="M6,5 Q310,2 614,5 Q617,72 613,139 Q308,143 7,138 Q3,72 8,5" fill="#FFFAFC" stroke="#E8A9C6" stroke-width="2.2" stroke-linecap="round"/>
  <text x="245" y="26" text-anchor="middle" font-family="Itim, sans-serif" font-size="19" fill="#8E3F64">สำรับไพ่ 52 ใบ  (มี 4 ดอก  ดอกละ 13 ใบ)</text>

  <!-- Soft hand-circled highlight around J Q K instead of rigid CSS dashed box -->
  <path d="M476,33 C512,28 578,29 597,38 C607,44 608,125 595,132 C575,139 508,138 477,131 C466,125 466,41 476,33 Z" fill="#FADCEB" fill-opacity="0.48" stroke="#DF8AB4" stroke-width="1.8" stroke-linecap="round"/>
  <text x="536" y="25" text-anchor="middle" font-family="Itim, sans-serif" font-size="17.5" fill="#B85280">ไพ่หน้าคน 12 ใบ</text>

  <g font-family="Itim, sans-serif" font-size="18.5">
    <text x="22" y="57" fill="#3D3434">♠ โพดำ</text>
    <text x="150" y="57" fill="#4A383E" letter-spacing="2.5">A 2 3 4 5 6 7 8 9 10</text>
    <text x="494" y="57" fill="#3D3434" letter-spacing="5">J Q K</text>

    <text x="22" y="82" fill="#C94A6A">♥ โพแดง</text>
    <text x="150" y="82" fill="#B84B68" letter-spacing="2.5">A 2 3 4 5 6 7 8 9 10</text>
    <text x="494" y="82" fill="#C94A6A" letter-spacing="5">J Q K</text>

    <text x="22" y="107" fill="#C94A6A">♦ ข้าวหลามตัด</text>
    <text x="150" y="107" fill="#B84B68" letter-spacing="2.5">A 2 3 4 5 6 7 8 9 10</text>
    <text x="494" y="107" fill="#C94A6A" letter-spacing="5">J Q K</text>

    <text x="22" y="131" fill="#3D3434">♣ ดอกจิก</text>
    <text x="150" y="131" fill="#4A383E" letter-spacing="2.5">A 2 3 4 5 6 7 8 9 10</text>
    <text x="494" y="131" fill="#3D3434" letter-spacing="5">J Q K</text>
  </g>
</svg>
"""

# ==============================================================================
# 3. THEORY PAGES (4 Authentic 26-Line GoodNotes Pages — ZERO Drift!)
# ==============================================================================
THEORY_PAGES = [
    {
        "toc_title": "ความน่าจะเป็นคืออะไร + 4 คำต้องรู้",
        "html": (
            title_slot(
                f'<div class="title-flex">'
                f'{sticker_img("bunny", 84, -4, "margin-bottom:-8px;")}'
                f'<span class="brush-title"><span class="mk mk-pink">ความน่าจะเป็น</span></span>'
                f'<span class="gpen gpen-pink" style="margin-left:14px;">WannBreeze {heart("pink")}</span>'
                f'</div>',
                2
            )
            + gap(1)
            + line(f'{heart("pink")} เรามีถุง {hl("1 ใบ", "blue")} ข้างในมีบอล {hl("3 ลูก", "blue")}')
            + diag_slot(SVG_3_BALLS, 2, "padding-left:10px;")
            + line(f'ex. หลับตาหยิบมา 1 ลูก รู้มั้ยว่าได้สีอะไร? {hl("ไม่รู้! เลยใช้ความน่าจะเป็น", "pink")}')
            + line(f'มาวัดว่าแต่ละเหตุการณ์มีโอกาสเกิด {hl(wavy("มาก หรือ น้อย", "blue"), "blue")} แค่ไหน')
            + indent(f'{hl("โอกาสได้สีชมพู", "pink")} &nbsp; {hl("โอกาสได้สีฟ้า", "blue")} &nbsp; {hl("โอกาสได้สีเหลือง", "yellow")}')
            + gap(1)
            + line(f'“มี {hl("4 คำ", "yellow")}” ที่ควรจำก่อนทำโจทย์')
            + line(f'1) {hl("การทดลองสุ่ม", "mint")} คือ การทดลองที่ไม่รู้ผลล่วงหน้า {note("เช่น โยนเหรียญ ทอยเต๋า", "pink")}')
            + indent(f'ex. โยนเหรียญ 1 เหรียญ ผลที่ออกได้คือ {heart("pink")}{note("หัว (H)", "pink")} กับ {heart("blue")}{note("ก้อย (T)", "blue")}')
            + line(f'2) {hl("แซมเปิลสเปซ", "blue")} ({hl("S", "blue")}) คือ ผลทั้งหมดที่เกิดขึ้นได้ {note("“ของทั้งหมดที่มี”", "blue")}')
            + indent(f'ex. โยนเหรียญ 1 ครั้ง &nbsp; {hl("S = { H, T }", "pink")} &nbsp; {arrow_l("blue")} {note("เกิดได้ 2 แบบ", "blue")}')
            + line(f'3) {hl("เหตุการณ์ (Event)", "lav")} ({hl("E", "lav")}) คือ สิ่งที่โจทย์ถาม {note("“สิ่งที่เราอยากได้”", "pink")}')
            + indent(f'ex. อยากให้เหรียญออกหัว &nbsp; {hl("E = { H }", "pink")} &nbsp; {arrow_l("pink")} {note("มีแค่ 1 แบบ", "pink")}')
            + line(f'4) {hl("จำนวนสมาชิก", "yellow")} คือนับว่ามีกี่แบบ &nbsp; {note("n(S) = จ.ทั้งหมด , n(E) = จ.ที่สนใจ", "pink")}')
        ),
    },
    {
        "toc_title": "สูตร P(E) + ตัวอย่างทอยลูกเต๋า",
        "html": (
            line(f'ex. 1 ทอยลูกเต๋า {hl("1 ลูก", "pink")} 1 ครั้ง หาความน่าจะเป็นที่ได้แต้ม {hl("เลขคู่", "blue")}')
            + line(f'{dbl("วิธีทำ")} &nbsp; เขียนก่อนว่าลูกเต๋ามีกี่หน้า {note("(มี 6 หน้า)", "pink")}')
            + indent(f'S = {{ 1, 2, 3, 4, 5, 6 }} &nbsp; จะได้ {hl("n(S) = 6", "pink")} {arrow_l("pink")} {note("จ.ทั้งหมด (6 หน้า)", "pink")}')
            + indent(f'โจทย์อยากได้ {hl("เลขคู่", "blue")} จาก 1, {heart_num("2")}, 3, {heart_num("4")}, 5, {heart_num("6")} &nbsp; ได้ E = {{ 2, 4, 6 }}')
            + indent(f'{arrow_down_r("pink")} {note("นับได้ 3 ตัว  จะได้  n(E) = 3", "pink")}')
            + gap(1)
            + math_line(
                'จับเข้าสูตร ' + hl("ความน่าจะเป็น", "yellow") + ' &nbsp; '
                + fbox('P(E) = ' + frac("n(E)", "n(S)"), "pink")
                + ' &nbsp;&nbsp; ' + sticker_img("cupcake", 64, 4, "margin-top:-14px; margin-bottom:-22px;"),
                2
            )
            + math_line(
                'แทนค่า &nbsp;&nbsp; P(E) = ' + frac("3", "6")
                + f' &nbsp; {arrow_l("pink")} {note("บน = 3 ตัวที่สนใจ , ล่าง = ทั้งหมด 6 หน้า", "pink")}',
                2,
                indented=True
            )
            + math_line(f'{dbl("ตอบ")} &nbsp;&nbsp;&nbsp; {frac("1", "2")} <span class="end-mark">#</span>', 2, indented=True)
            + math_line(
                'ทริคจำ ' + fbox('P(E) = ' + frac("n(E)", "n(S)"), "blue")
                + ' &nbsp; เอา ' + hl("“สิ่งที่อยากได้”", "pink") + ' หาร ' + hl("“ของทั้งหมด”", "blue"),
                2
            )
            + gap(1)
            + line(f'* {hl("ค่า P(E) อยู่ระหว่าง 0 ถึง 1 เสมอ", "mint")} &nbsp; {note("(ติดลบไม่ได้ เกิน 1 ไม่ได้น้า)", "pink")}')
            + indent(f'{heart("pink")} {hl("0", "pink")} &nbsp; คือ ไม่มีทางเกิดขึ้นเลย')
            + indent(f'{heart("blue")} {hl("0.5", "blue")} คือ อาจจะเกิดหรือไม่เกิดก็ได้ (ครึ่งๆ)')
            + indent(f'{heart("pink")} {hl("1", "yellow")} &nbsp; คือ เกิดขึ้นแน่นอน 100%')
        ),
    },
    {
        "toc_title": "โจทย์หยิบลูกอม + โยนเหรียญ 2 อัน",
        "html": (
            line(f'ex. 2 {hl("กล่องลูกอม", "yellow")} ในกล่องทึบมี {hl("รสส้ม 1 เม็ด", "peach")} กับ {hl("รสองุ่น 3 เม็ด", "lav")}')
            + line('ถ้าหลับตาหยิบมา 1 เม็ด โอกาสได้รสส้มเท่าไหร่?')
            + line(f'{dbl("วิธีทำ")} &nbsp; ทั้งหมด n(S) = 1 + 3 = {hl("4 เม็ด", "blue")} , อยากได้รสส้ม n(E) = {hl("1 เม็ด", "peach")}')
            + diag_slot(SVG_4_CANDIES, 2, "padding-left:8px;")
            + math_line(
                f'เข้าสูตร &nbsp; P(E) = {frac("n(E)", "n(S)")} = {frac("1", "4")} &nbsp;&nbsp;&nbsp; '
                + dbl("ตอบ") + ' &nbsp; ' + fbox(frac("1", "4") + " หรือ 0.25", "pink") + ' <span class="end-mark">#</span>',
                2,
                indented=True
            )
            + gap(1)
            + title_slot(
                f'<div class="title-flex" style="justify-content:space-between;">'
                f'<span>ex. 3 {hl("โยนเหรียญ 2 อัน", "mint")} โอกาสออก {hl("หัวทั้งคู่ (H, H)", "pink")} เท่าไร?</span>'
                f'{sticker_img("puppy", 70, 4, "margin-bottom:-8px;")}</div>',
                2
            )
            + line(f'{dbl("วิธีทำ")} &nbsp; แตกกิ่งจับคู่หา S ก่อน จะได้เห็นครบทุกแบบ')
            + diag_slot(SVG_COIN_TREE, 4, "padding-left:8px;")
            + math_line(
                f'ทั้งหมด 4 แบบ , ออก (H, H) แค่ 1 แบบ &nbsp; {arrow_r("blue")} &nbsp; '
                f'{dbl("ตอบ")} &nbsp; {frac("1", "4")} {note("(หรือ 0.25)", "blue")} <span class="end-mark">#</span>',
                2,
                indented=True
            )
        ),
    },
    {
        "toc_title": "ไพ่ 1 สำรับ (52 ใบ) + ทริคเสริม",
        "html": (
            title_slot(
                f'<div class="title-flex" style="justify-content:space-between;">'
                f'<span>ex. 4 {hl("โครงสร้างไพ่ 1 สำรับ 52 ใบ", "blue")} &nbsp; {note("* ออกสอบบ่อยมาก!", "pink")}</span>'
                f'{sticker_img("ribbon", 68, -4, "margin-bottom:-6px;")}</div>',
                2
            )
            + diag_slot(SVG_CARD_DECK, 4)
            + line(f'{heart("pink")} ทั้งสำรับมี {hl("52 ใบ", "yellow")} แบ่งเป็น สีดำ 26 ใบ , สีแดง 26 ใบ')
            + line(f'{heart("blue")} ไพ่หน้าคน มีแค่ {hl("J, Q, K", "mint")} {hl("ยกเว้น A น้า", "pink")} {note("(ดอกละ 3 × 4 ดอก = 12 ใบ)", "blue")}')
            + gap(1)
            + line(f'โจทย์ : หยิบไพ่ 1 ใบ หา &nbsp; 1) โอกาสได้ {hl("สีแดง", "pink")} &nbsp; 2) โอกาสได้ {hl("ไพ่หน้าคน", "lav")}')
            + math_line(
                f'{dbl("วิธีทำ")} &nbsp; 1) สีแดงมี 13 + 13 = {hl("26 ใบ", "pink")} &nbsp; ได้ P(แดง) = {frac("26", "52")} = {frac("1", "2")} {note("(0.5)", "blue")}',
                2
            )
            + math_line(
                f'2) หน้าคนมี {hl("12 ใบ", "lav")} &nbsp; ได้ P(หน้าคน) = {frac("12", "52")} = {frac("3", "13")} <span class="end-mark">#</span>',
                2,
                indented=True
            )
            + gap(1)
            + math_line(
                f'* ทริคเสริม : ถ้าถาม {hl("“ไม่เกิด”", "pink")} ให้เอา '
                + fbox("1 − P(เกิด)", "pink")
                + f' &nbsp; {note("และ = คูณ , หรือ = บวก", "blue")}',
                2
            )
        ),
    },
]

# ==============================================================================
# 4. 12 NATURAL EXERCISES (Humanized Thai tutor voice, ZERO `<b>` rule-bolding!)
# ==============================================================================
QUESTIONS = [
    {
        "num": 1,
        "body": "ในถุงมีลูกบอลสีชมพู 3 ลูก สีฟ้า 2 ลูก และสีเหลือง 5 ลูก สุ่มหยิบมา 1 ลูก โอกาสที่จะได้สีชมพูเป็นเท่าไร",
        "short_ans": frac("3", "10") + " &nbsp;(0.3)",
        "sol_html": (
            indent(f'{dbl("วิธีทำ")} นับบอลรวมก่อน n(S) = 3 + 2 + 5 = 10 ลูก {arrow_l("blue")} {note("ของทั้งหมด", "blue")}')
            + indent('โจทย์ถามสีชมพู มี n(E) = 3 ลูก')
            + math_line(f'จะได้ P(ชมพู) = {frac("3", "10")} &nbsp;&nbsp; {dbl("ตอบ")} &nbsp; {frac("3", "10")} {note("(หรือ 0.3)", "blue")} <span class="end-mark">#</span>', 2, indented=True)
        ),
    },
    {
        "num": 2,
        "body": f'ทอยลูกเต๋า 1 ลูก 1 ครั้ง จงหาความน่าจะเป็นที่จะขึ้นแต้ม {hl(wavy("มากกว่า 4", "pink"), "yellow")}',
        "short_ans": frac("1", "3"),
        "sol_html": (
            indent(f'{dbl("วิธีทำ")} ลูกเต๋า 1 ลูกมี S = {{1, 2, 3, 4, 5, 6}} &nbsp; ได้ n(S) = 6')
            + indent(f'“มากกว่า 4” มีแค่ {{5, 6}} ได้ n(E) = 2 &nbsp; {note("(ระวัง! ไม่รวม 4 น้า)", "pink")}')
            + math_line(f'เข้าสูตร P(E) = {frac("2", "6")} ตัดทอนได้ {frac("1", "3")} <span class="end-mark">#</span>', 2, indented=True)
        ),
    },
    {
        "num": 3,
        "body": f'โยนเหรียญ 2 เหรียญพร้อมกัน 1 ครั้ง โอกาสที่จะออก {hl("หน้าต่างกัน", "pink")} (หัวอันนึง ก้อยอันนึง) เท่าไหร่',
        "short_ans": frac("1", "2") + " &nbsp;(0.5)",
        "sol_html": (
            indent(f'{dbl("วิธีทำ")} จับคู่ทั้งหมด S = {{(H,H), (H,T), (T,H), (T,T)}} มี 4 แบบ')
            + indent('ออกหน้าต่างกันมี 2 แบบ คือ (H,T) กับ (T,H)')
            + math_line(f'ดังนั้น P(E) = {frac("2", "4")} = {frac("1", "2")} <span class="end-mark">#</span>', 2, indented=True)
        ),
    },
    {
        "num": 4,
        "body": f'ถ้าโยนเหรียญ 3 เหรียญพร้อมกัน 1 ครั้ง จงหาความน่าจะเป็นที่จะออกหัว {hl(wavy("อย่างน้อย 2 เหรียญ", "blue"), "blue")}',
        "short_ans": frac("1", "2") + " &nbsp;(0.5)",
        "sol_html": (
            indent(f'{dbl("วิธีทำ")} โยน 3 เหรียญมีทั้งหมด n(S) = 2 × 2 × 2 = 8 แบบ')
            + indent(f'หัวอย่างน้อย 2 เหรียญ: HHH, HHT, HTH, THH &nbsp; {note("(มี 4 แบบ)", "pink")}')
            + math_line(f'จะได้ P(E) = {frac("4", "8")} = {frac("1", "2")} {note("(0.5)", "blue")} <span class="end-mark">#</span>', 2, indented=True)
        ),
    },
    {
        "num": 5,
        "body": f'สุ่มหยิบไพ่ 1 ใบจากสำรับ 52 ใบ ความน่าจะเป็นที่จะได้ไพ่ดอกโพแดง {note("(♥)", "pink")} เท่ากับเท่าไร',
        "short_ans": frac("1", "4") + " &nbsp;(0.25)",
        "sol_html": (
            indent(f'{dbl("วิธีทำ")} ไพ่ทั้งสำรับมี n(S) = 52 ใบ')
            + indent('ไพ่ดอกโพแดงมี 1 ชุด คือ n(E) = 13 ใบ')
            + math_line(f'P(โพแดง) = {frac("13", "52")} = {frac("1", "4")} &nbsp; {note("(เอา 13 ตัดบน-ล่าง)", "pink")} <span class="end-mark">#</span>', 2, indented=True)
        ),
    },
    {
        "num": 6,
        "body": f'หยิบไพ่ 1 ใบจากสำรับ 52 ใบ โอกาสที่จะได้ {hl("ไพ่หน้าคน", "lav")} เป็นเท่าไร',
        "short_ans": frac("3", "13"),
        "sol_html": (
            indent(f'{dbl("วิธีทำ")} ไพ่หน้าคนมีดอกละ 3 ใบ (J, Q, K ไม่รวม A น้า)')
            + indent('มี 4 ดอก จะได้ n(E) = 3 × 4 = 12 ใบ จากทั้งหมด 52 ใบ')
            + math_line(f'{dbl("ตอบ")} &nbsp; P(หน้าคน) = {frac("12", "52")} = {frac("3", "13")} &nbsp; {note("(เอาแม่ 4 ตัด)", "blue")} <span class="end-mark">#</span>', 2, indented=True)
        ),
    },
    {
        "num": 7,
        "body": f'ทอยลูกเต๋า 2 ลูกพร้อมกัน 1 ครั้ง โอกาสที่แต้มบนหน้าลูกเต๋า {hl("รวมกันได้ 7", "yellow")} เป็นเท่าไร',
        "short_ans": frac("1", "6"),
        "sol_html": (
            indent(f'{dbl("วิธีทำ")} ลูกเต๋า 2 ลูก มีทั้งหมด n(S) = 6 × 6 = 36 แบบ')
            + indent(f'รวมได้ 7 มี (1,6), (2,5), (3,4), (4,3), (5,2), (6,1) {arrow_r("blue")} {note("6 คู่", "blue")}')
            + math_line(f'แทนค่า P(E) = {frac("6", "36")} = {frac("1", "6")} <span class="end-mark">#</span>', 2, indented=True)
        ),
    },
    {
        "num": 8,
        "body": f'ในการทอดลูกเต๋า 2 ลูกพร้อมกัน 1 ครั้ง ความน่าจะเป็นที่จะออก {wavy("แต้มเบิ้ล", "blue")} (เลขเดียวกันทั้งคู่) มีค่าเท่าไร',
        "short_ans": frac("1", "6"),
        "sol_html": (
            indent(f'{dbl("วิธีทำ")} แต้มเบิ้ลมี (1,1), (2,2), (3,3), (4,4), (5,5), (6,6)')
            + indent('นับได้ n(E) = 6 คู่ จากทั้งหมด n(S) = 36 แบบ')
            + math_line(f'{dbl("ตอบ")} &nbsp; {frac("6", "36")} = {frac("1", "6")} <span class="end-mark">#</span>', 2, indented=True)
        ),
    },
    {
        "num": 9,
        "body": f'โยนลูกเต๋า 2 ลูกพร้อมกัน 1 ครั้ง จงหาความน่าจะเป็นที่ผลบวกแต้มเป็น {hl(wavy("จำนวนเฉพาะไม่เกิน 6", "pink"), "mint")}',
        "short_ans": frac("7", "36"),
        "sol_html": (
            indent(f'{dbl("วิธีทำ")} จ.เฉพาะไม่เกิน 6 มีแค่ 2, 3, 5 &nbsp; {note("(1 ไม่ใช่ จ.เฉพาะนะ)", "pink")}')
            + indent('บวกได้ 2: (1,1) , ได้ 3: (1,2),(2,1) , ได้ 5: (1,4),(2,3),(3,2),(4,1)')
            + math_line(f'รวม n(E) = 1 + 2 + 4 = 7 คู่ (จาก 36 แบบ) &nbsp; {dbl("ตอบ")} &nbsp; {frac("7", "36")} <span class="end-mark">#</span>', 2, indented=True)
        ),
    },
    {
        "num": 10,
        "body": f'มีบัตรตัวเลข 1 ถึง 15 อยู่ในกล่อง สุ่มหยิบขึ้นมา 1 ใบ โอกาสได้เลขที่ {hl("3 หารลงตัว", "blue")} เป็นเท่าไร',
        "short_ans": frac("1", "3"),
        "sol_html": (
            indent(f'{dbl("วิธีทำ")} บัตรมีทั้งหมด n(S) = 15 ใบ')
            + indent('ท่องแม่ 3 ไม่เกิน 15 ได้ {3, 6, 9, 12, 15} &nbsp; มี n(E) = 5 ใบ')
            + math_line(f'ดังนั้น P(E) = {frac("5", "15")} = {frac("1", "3")} <span class="end-mark">#</span>', 2, indented=True)
        ),
    },
    {
        "num": 11,
        "body": f'โหลลูกอมมีรสมิ้นต์ 4 เม็ด รสส้ม 5 เม็ด และสตรอว์เบอร์รี 3 เม็ด สุ่มหยิบมา 1 เม็ด จงหาความน่าจะเป็นที่จะ {hl(wavy("ไม่ได้รสส้ม", "pink"), "pink")}',
        "short_ans": frac("7", "12"),
        "sol_html": (
            indent(f'{dbl("วิธีทำ")} รวมลูกอมทั้งหมด n(S) = 4 + 5 + 3 = 12 เม็ด')
            + indent('ไม่เอารสส้ม ก็เหลือมิ้นต์กับสตรอว์เบอร์รี = 4 + 3 = 7 เม็ด')
            + math_line(f'{dbl("ตอบ")} &nbsp; {frac("7", "12")} &nbsp; {note("(หรือใช้ทริค 1 − 5/12 ก็ได้เท่ากันน้า)", "blue")} <span class="end-mark">#</span>', 2, indented=True)
        ),
    },
    {
        "num": 12,
        "body": "หมุนวงล้อที่แบ่งเป็น 8 ช่องเท่ากัน (ชมพู 3 ช่อง, ฟ้า 2 ช่อง, เหลือง 2 ช่อง, เขียว 1 ช่อง) โอกาสที่เข็มจะหยุดช่องสีชมพูหรือสีฟ้าเป็นเท่าไร",
        "short_ans": frac("5", "8"),
        "sol_html": (
            indent(f'{dbl("วิธีทำ")} วงล้อมีทั้งหมด n(S) = 8 ช่อง')
            + indent('ตกช่องชมพู หรือ ฟ้า จับบวกกันเลย n(E) = 3 + 2 = 5 ช่อง')
            + math_line(f'{dbl("ตอบ")} &nbsp; {frac("5", "8")} <span class="end-mark">#</span>', 2, indented=True)
        ),
    },
]

SPEC = {
    "title": "ความน่าจะเป็น",
    "subtitle": "ชีทสรุป + ตัวอย่าง + แบบฝึกหัดพร้อมเฉลย",
    "level_label": "คณิตศาสตร์",
    "theory_pages": THEORY_PAGES,
    "questions": QUESTIONS,
    "ex_per_page": 2,
    "sol_per_page": 2,
}

if __name__ == "__main__":
    out_pdf = "/Users/pongsakron/Documents/WannBreeze/WannBreeze_ความน่าจะเป็น_สไตล์สมุดโน้ต.pdf"
    build_notebook_pdf(SPEC, out_pdf)
