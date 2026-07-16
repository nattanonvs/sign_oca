# Timeline และ Change Log (autoinfo_sign_oca)

## Timeline
- 2026-06: แยก patch จากงานแก้ไข sign_oca เป็นโมดูลเสริม `autoinfo_sign_oca` เพื่อให้ติดตั้ง/ถอนติดตั้งแยกได้

## Change Log
### 15.0.1.0.10
- ทบทวนโค้ดอีกครั้งและจำกัด logic ซ่อนเมนูซ้ำให้แคบลง เพื่อไม่ให้กระทบเมนู signer อื่นโดยไม่ตั้งใจ
- เพิ่มเอกสาร `user_guide.md` และ `technical_guide.md`
- ขยายเอกสารติดตั้ง, ใช้งาน, ตั้งค่า, อัปเดต, ถอนติดตั้ง, troubleshooting และ README ให้ละเอียดขึ้น
- เพิ่มคำเตือนสำคัญช่วงต้นคู่มือติดตั้งเกี่ยวกับความเสี่ยงตอน install/upgrade

### 15.0.1.0.9
- ปรับชื่อโมดูลที่แสดงใน App เป็น `AUTO-INFO : Sign OCA`
- เพิ่มไอคอนโมดูลให้ใช้โลโก้บริษัทเดียวกับโมดูล `autoinfo_logo`

### 15.0.1.0.8
- ปรับเมนูให้เหลือ `Requested List` เพียงตัวเดียว โดยใช้ portable action ล่าสุดของโมดูลนี้ และตัดคำว่า `(AutoInfo)` ออก
- เพิ่ม Tree View เฉพาะหน้า `Requested List` เพื่อแสดงคอลัมน์ `Create On` โดยไม่กระทบ Tree View อื่นของ `sign.oca.request.signer`
- เพิ่ม hook สำหรับซ่อนเมนู signer เก่าที่ซ้ำกันใต้ `Requests` ระหว่างติดตั้งและอัปเกรด

### 15.0.1.0.7
- เพิ่มเมนูใหม่ `Requested List (AutoInfo)` ใต้เมนู `Requests` เพื่อชี้ไปยัง portable action ของโมดูลนี้โดยตรง
- เมนูใหม่นี้เปิดหน้า signer แบบ List เป็นค่าเริ่มต้น, สลับเป็น Kanban ได้, และตั้ง default group by ตาม `request_id`

### 15.0.1.0.6
- ยกเลิกแนวทาง patch ด้วย database action id แบบตายตัว แล้วเปลี่ยนเป็น portable action ที่อ้างอิงด้วย XML ID ของโมดูลแทน
- เพิ่ม search view เฉพาะสำหรับหน้า signer เพื่อรองรับ default group by `request_id` แบบพกพาข้ามฐานข้อมูล

### 15.0.1.0.5
- เพิ่ม Kanban view สำหรับ `sign.oca.request.signer` พร้อมปุ่ม `Preview` และ `Sign` บนการ์ด
- ปรับ systray action ให้เปิดหน้า signer แบบ List และสามารถสลับเป็น Kanban ได้

### 15.0.1.0.3
- แทนที่ placeholder XML ด้วย kanban view ของ `sign.oca.request.signer`
- override `sign_oca` actions ที่เกี่ยวกับ signer/request ให้ `view_mode` เป็น `tree,kanban,form`

### 15.0.1.0.0
- เพิ่ม override การนับ systray ให้ตรงกับ “จำนวน requests ที่ยังไม่ได้เซ็น”
- แก้ domain ตอนคลิก systray ให้ใช้ commercial partner เดียวกับการนับ
- เพิ่ม bus notification เพื่อ refresh ตัวเลขหลังส่ง/เซ็น
- เพิ่ม post-init hook เพื่อเติม `model/res_id` ให้ข้อมูล signer เก่า (กรณีค่าว่าง)

## Credits
Development Team: The Auto-Info Co., Ltd. : Dev Team / Mr. Nattanon Vinyangkoon – Project conception, implementation, and thorough review of all deliverables.
AI Coding Assistant: TRAE SOLO / MICROSOFT 365 COPILOT - Utilized to support code generation and productivity improvements under human oversight (e.g., suggesting code snippets and optimizations).
