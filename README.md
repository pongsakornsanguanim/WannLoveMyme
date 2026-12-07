# LINE Bot สำหรับติวเตอร์ (ลงคอร์สเรียน & ซื้อชีทเรียนอัตโนมัติ)

ระบบ LINE Official Account Bot สำหรับติวเตอร์ พัฒนาด้วย **Node.js + TypeScript + Express + SQLite** รองรับการทำงานหลักดังนี้:

1. **ข้อความแนะนำตัวและรายละเอียดต่างๆ** — ต้อนรับอัตโนมัติเมื่อลูกค้าแอดไลน์ (Follow) หรือพิมพ์ทักทาย
2. **Rich Menu แถบเมนูด้านล่าง** — แบ่ง 2 เมนูชัดเจน: **ลงคอร์สเรียน** และ **ซื้อชีทเรียน**
3. **ระบบลงคอร์สเรียน** — เลือกบทที่ติวเตอร์รับสอน แล้วส่ง Flex Card พร้อมปุ่มกดลิงก์ไลน์ส่วนตัวของติวเตอร์
4. **ระบบซื้อชีทเรียน + ตรวจสลิปอัตโนมัติ** — เลือกบทชีทเรียน -> สร้าง QR Code PromptPay พร้อมยอดเงิน -> ลูกค้าส่งสลิป -> ระบบตรวจสลิป (SlipOK / EasySlip / Mock) และกันสลิปซ้ำด้วย SQLite -> ส่งลิงก์ Google Drive ให้อัตโนมัติทันที

---

## โครงสร้างโปรเจกต์

- `data/catalog.json` — ข้อมูลแนะนำตัวติวเตอร์ รายชื่อบทคอร์สเรียน รายชื่อบทชีทเรียน ราคา และลิงก์ Google Drive
- `assets/richmenu.png` — ภาพ Rich Menu แถบเมนูด้านล่าง (2500×843 px)
- `src/config/env.ts` — โหลดและตรวจสอบค่าจาก `.env`
- `src/config/catalog.ts` — โหลดข้อมูลจาก `data/catalog.json`
- `src/db/database.ts` — ฐานข้อมูล SQLite (`orders`, `used_slips`, `course_inquiries`)
- `src/services/promptpay.ts` — สร้าง PromptPay EMVCo QR Code ตามยอดเงิน และลงนาม URL รูป QR
- `src/services/slipVerifier.ts` — ระบบตรวจสลิปรองรับ `mock`, `slipok`, `easyslip`
- `src/line/messages.ts` — Flex Messages ทั้งหมด (ต้อนรับ, คอร์ส, ติดต่อติวเตอร์, ชีท, ชำระเงิน, ส่งลิงก์ไดรฟ์)
- `src/line/handler.ts` — จัดการ Event จาก LINE Webhook
- `src/scripts/setupRichMenu.ts` — สคริปต์อัปโหลด Rich Menu ขึ้น LINE OA

---

## การตั้งค่าและเริ่มต้นใช้งาน

### 1. ติดตั้ง Dependencies
```bash
npm install
```

### 2. สร้างไฟล์ `.env`
คัดลอกไฟล์ตัวอย่างแล้วกรอกค่าของติวเตอร์:
```bash
cp .env.example .env
```
ค่าสำคัญที่ต้องแก้:
- `LINE_CHANNEL_ACCESS_TOKEN` และ `LINE_CHANNEL_SECRET` (จาก LINE Developers Console)
- `PUBLIC_BASE_URL` — URL HTTPS ของเซิร์ฟเวอร์ (เช่น `https://your-bot.onrender.com` หรือ URL จาก ngrok ตอนทดสอบ) *จำเป็นเพื่อให้ LINE แสดงรูป PromptPay QR Code*
- `TUTOR_NAME`, `TUTOR_LINE_ID`, `TUTOR_LINE_URL` — ข้อมูลไลน์ส่วนตัวติวเตอร์
- `PROMPTPAY_ID`, `PROMPTPAY_ACCOUNT_NAME` — เบอร์พร้อมเพย์ หรือเลขบัตรประชาชน 13 หลัก
- `SLIP_PROVIDER`:
  - `mock` — โหมดทดสอบ (ส่งรูปอะไรมาก็ถือว่าผ่าน แต่ยังกันการใช้รูปเดิมซ้ำให้ทดสอบได้)
  - `slipok` — ใช้ SlipOK API (กรอก `SLIPOK_BRANCH_ID`, `SLIPOK_API_KEY`)
  - `easyslip` — ใช้ EasySlip API (กรอก `EASYSLIP_API_KEY`)

### 3. แก้ไขบทเรียนและลิงก์ Google Drive
เปิดไฟล์ `data/catalog.json` แล้วแก้ไข:
- `tutor` — ข้อความแนะนำตัวและจุดเด่น
- `courses` — บทที่รับสอน
- `sheets` — บทชีทเรียน, ราคา (`price`), และลิงก์ `driveUrl`

### 4. ติดตั้ง Rich Menu แถบด้านล่าง
```bash
npm run setup:richmenu
```

### 5. รันเซิร์ฟเวอร์และทดสอบ
รันโหมดพัฒนา:
```bash
npm run dev
```
หรือ Build เพื่อรัน Production:
```bash
npm run build
npm start
```
จากนั้นนำ URL `https://<your-domain>/webhook` ไปใส่ใน **Webhook URL** ของ LINE Developers Console และเปิดใช้งาน **Use webhook**

### 6. รัน Test และ Typecheck
```bash
npm run typecheck
npm test
```
