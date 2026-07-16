# Troubleshooting (AUTO-INFO : Sign OCA)

## 1) ค้นหา Apps ไม่เจอ
สาเหตุที่พบบ่อย:
- `addons_path` ยังไม่รวมโฟลเดอร์โมดูล
- ยังไม่ได้กด `Update Apps List`

วิธีแก้:
1. ตรวจสอบ `addons_path`
2. restart Odoo service
3. กด `Update Apps List`
4. ค้นหาชื่อ `AUTO-INFO : Sign OCA`

## 2) ตัวเลข systray ขึ้น แต่คลิกแล้วไม่พบรายการ
สาเหตุที่พบบ่อย:
- browser ยังโหลด JS/QWeb เก่า
- ข้อมูลผู้เซ็นอยู่ในรูปบริษัท/ผู้ติดต่อที่ซับซ้อน

วิธีแก้:
1. hard refresh ด้วย `Ctrl+F5`
2. restart Odoo service
3. ตรวจสอบว่า `autoinfo_sign_oca` อยู่สถานะ Installed

## 3) ตัวเลขไม่ refresh หลังส่งหรือเซ็น
สาเหตุที่พบบ่อย:
- `bus` ไม่พร้อม
- longpolling ไม่พร้อม

วิธีแก้:
1. ตรวจสอบโมดูล `bus`
2. ตรวจสอบ longpolling
3. restart Odoo service

## 4) หน้า Requested List ยังเห็นเมนูซ้ำ
สาเหตุที่พบบ่อย:
- browser cache เก่า
- โมดูลยังไม่ได้อัปเกรดจริง
- ฐานนั้นมีเมนู signer เพิ่มจากโมดูลอื่น

วิธีแก้:
1. hard refresh browser
2. upgrade `autoinfo_sign_oca`
3. ตรวจสอบ log ตอน upgrade
4. ถ้ามีโมดูลอื่นเพิ่มเมนู signer เอง ให้ทดสอบเงื่อนไขเมนูใน DB สำรองก่อน

## 5) หน้า Requested List ไม่มีคอลัมน์ Create On
สาเหตุที่พบบ่อย:
- action ยังอ้าง view เก่า
- XML ไม่ถูก reload

วิธีแก้:
1. upgrade โมดูล
2. restart Odoo service
3. hard refresh browser

## 6) ติดตั้งหรืออัปเกรดแล้วระบบเริ่มช้า
สาเหตุที่พบบ่อย:
- hook กำลัง backfill ข้อมูล signer เก่า
- ทำงานบนฐานที่มีข้อมูลจำนวนมาก

วิธีแก้:
1. รอให้คำสั่ง install/upgrade จบ
2. ตรวจสอบ log ว่าไม่มี traceback
3. เลือกทำช่วงผู้ใช้น้อยในครั้งถัดไป

## 7) เปิดเมนู Sign ได้ แต่เซ็น PDF แล้ว error
สาเหตุที่พบบ่อย:
- dependency ของ `sign_oca` ยังไม่ครบ

วิธีแก้:
1. ติดตั้ง Python library ที่ `sign_oca` ต้องใช้
2. restart Odoo service

## Credits
Development Team: The Auto-Info Co., Ltd. : Dev Team / Mr. Nattanon Vinyangkoon – Project conception, implementation, and thorough review of all deliverables.
AI Coding Assistant: TRAE SOLO / MICROSOFT 365 COPILOT - Utilized to support code generation and productivity improvements under human oversight (e.g., suggesting code snippets and optimizations).
