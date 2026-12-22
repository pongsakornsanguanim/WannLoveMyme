#!/usr/bin/env python3
"""
Tone polish for WannBreeze handout sources.
Removes AI-sounding meta phrases and over-excited punctuation from visible copy,
while leaving math (factorials like 5!, (n-r)!) and Python code (!=) untouched.
Run:  python3 tools/tone_polish.py   (then python3 tools/rebuild_all.py)
"""
import glob
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
FILES = sorted(glob.glob(os.path.join(ROOT, "chapters", "*.py"))) + [os.path.join(ROOT, "wannbreeze_handout_engine.py")]

# Specific rewrites first (longest / most specific first)
PHRASES = [
    ("ปูพื้นฐานบทแรกของคณิต ม.ปลาย ให้แน่นเปรี๊ยะด้วยภาษามนุษย์ ตั้งแต่แยก ∈ กับ ⊂ แบบไม่เคยพลาด ",
     "ปูพื้นฐานบทแรกของคณิต ม.ปลาย ตั้งแต่การแยก ∈ กับ ⊂ "),
    ("สรุปแนวคิดแบบไม่ท่องจำ อธิบายด้วยภาษาที่อ่านแล้วร้องอ๋อ", "สรุปแนวคิดสำคัญ เน้นความเข้าใจมากกว่าการท่องจำ"),
    ("จะเช็กข้อไหนก็ง่ายเหมือนปอกกล้วย", "แล้วค่อยเช็กทีละข้อ"),
    ("ให้ชัดแบบภาษามนุษย์ จะได้ไม่โดนข้อสอบหลอกง่ายๆ", "ให้ชัดก่อน จะได้ไม่พลาดเวลาเจอโจทย์หลอก"),
    ("อธิบายด้วยภาษามนุษย์ พร้อมภาพประกอบสีชมพู–ฟ้าพาสเทล และ", "พร้อม"),
    ("อธิบายด้วยภาษามนุษย์ พร้อมคีย์ลัดจำไวและ", "พร้อมวิธีจำและ"),
    ("ด้วยภาษามนุษย์และแผนภาพสีพาสเทล", "พร้อมแผนภาพ"),
    ("ด้วยภาษามนุษย์เห็นภาพชัด พร้อม", "พร้อม"),
    ("สรุปครบจบในเล่มเดียวด้วยภาษามนุษย์", "สรุปครบในเล่มเดียว"),
    ("แบบภาษามนุษย์ พร้อม", "พร้อม"),
    ("ทริคจำภาษามนุษย์ไม่ให้สูตรตีกันในห้องสอบ", "วิธีจำไม่ให้สูตรสับสนในห้องสอบ"),
    ("ทริคจำภาษามนุษย์คือ", "วิธีจำคือ"),
    ("พูดภาษามนุษย์ก็คือ", "พูดง่าย ๆ ก็คือ"),
    ("ความเข้าใจแบบภาษามนุษย์", "ความหมาย"),
    ("ไอเดียภาษามนุษย์:", "แนวคิด:"),
    ("วิธีคิดภาษามนุษย์:", "วิธีคิด:"),
    ("จำภาษามนุษย์ง่าย ๆ :", "จำง่าย ๆ :"),
    ("อ่านแบบภาษามนุษย์:", "อ่านง่าย ๆ:"),
    ("ภาษามนุษย์ (ทริคจำง่าย!)", "วิธีจำ"),
    ("ภาษามนุษย์จำง่าย", "วิธีจำ"),
    ("ค่าสัมบูรณ์ (Modulus) แบบภาษามนุษย์:", "ค่าสัมบูรณ์ (Modulus):"),
    ("แปลเป็นภาษามนุษย์ (ใช้ตอนไหน?)", "ใช้ตอนไหน"),
    ("<b>ภาษามนุษย์:</b>", "<b>ความหมาย:</b>"),
    ("เนื้อหาภาษามนุษย์", "เนื้อหา"),
    ("ด้วยภาษามนุษย์ ", ""),
    ("ปูพื้นฐานให้แน่นเปรี๊ยะ", "ปูพื้นฐานให้แน่น"),
    ("✨ ", ""),
    ("(ทริคเทพ!)", ""),
    ("ทริคเทพ", "ทริค"),
    ("สมบัติเทพ", "สมบัติสำคัญ"),
    ("เครื่องมือเทพ", "เครื่องมือ"),
    ("ให้เป็นเทพ", "ให้คล่อง"),
    ("สีชมพู–ฟ้าพาสเทล", ""),
    ("สีชมพู-ฟ้าพาสเทล", ""),
    ("สุดๆ", "มาก"),
]

THAI = "\u0E00-\u0E7F"


def polish_line(line):
    # Never touch the guard lines that list forbidden words
    if "forbidden" in line or "for bad in" in line or "not in spec_str" in line:
        return line
    for a, b in PHRASES:
        line = line.replace(a, b)
    # Any leftover meta phrase
    line = line.replace("ภาษามนุษย์", "")
    # Casual filler that reads machine-written when overused
    line = re.sub(r"เป๊ะ\s?ๆ?", "", line)
    # Exclamation marks right after Thai text / closing tags / Thai+quote (not factorials, not !=)
    line = re.sub(rf"(?<=[{THAI}])!+", "", line)
    line = re.sub(rf"(?<=[{THAI}]</b>)!+", "", line)
    line = re.sub(rf"(?<=[{THAI}]\")!+", "", line)
    line = re.sub(rf"(?<=[{THAI}]”)!+", "", line)
    line = re.sub(rf"(?<=[{THAI}]\))!+", "", line)
    line = re.sub(rf"(?<=[{THAI}] )!+", "", line)
    line = re.sub(r"!+(?=</b>[" + THAI + "])", "", line) if re.search(rf"[{THAI}]!</b>", line) else line
    # Thai prose doesn't use em-dash separators
    line = re.sub(rf"(?<=[{THAI}A-Za-z0-9)\]>]) — (?=[{THAI}<A-Za-z0-9(])", " ", line)
    return line


def main():
    total_changed = 0
    for path in FILES:
        with open(path, encoding="utf-8") as f:
            src = f.read()
        new = "\n".join(polish_line(l) for l in src.split("\n"))
        if new != src:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new)
            total_changed += 1
            print("polished:", os.path.basename(path))
    print("files changed:", total_changed)


if __name__ == "__main__":
    main()
