# Troubleshooting (autoinfo_sign_oca)

## 1) ตัวเลข systray ขึ้น แต่คลิกแล้วไม่พบรายการ
สาเหตุที่พบบ่อย:
- browser ยังโหลด JS/QWeb เก่า (cache)
- partner ของผู้เซ็นเป็น “บริษัท” แต่ domain ใช้ partner ของ contact

วิธีแก้:
1) hard refresh (Ctrl+F5)
2) ตรวจสอบว่า `autoinfo_sign_oca` ติดตั้งแล้ว
3) restart Odoo service

## 2) ตัวเลขไม่ refresh หลังส่ง/เซ็น
สาเหตุที่พบบ่อย:
- โมดูล `bus` ไม่ได้ติดตั้ง หรือ longpolling ไม่พร้อม

วิธีแก้:
1) ติดตั้ง/อัปเกรดโมดูล `bus`
2) ตรวจสอบ longpolling port ตาม config
3) restart Odoo service

## 3) เปิดเมนู Sign ได้ แต่เซ็น PDF แล้ว error
สาเหตุ:
- server ยังไม่ได้ติดตั้ง Python libraries ของ `sign_oca` (เช่น PyPDF2/reportlab)

วิธีแก้:
- ติดตั้ง library ให้ครบใน environment ของ Odoo แล้ว restart service

## 4) หลังติดตั้งแล้วมีข้อมูลเก่ายังเป็น Undefined
สาเหตุ:
- ข้อมูล signer เก่าเคยถูกสร้างไว้ก่อนมีการเก็บค่า `model/res_id` หรือค่าว่างใน DB

วิธีแก้:
- upgrade `autoinfo_sign_oca` อีกครั้ง (เพื่อให้ hook ทำงาน)
- ตรวจสอบ log ตอน upgrade ว่าไม่มี error SQL

## Credits
Development Team: The Auto-Info Co., Ltd. : Dev Team / Mr. Nattanon Vinyangkoon – Project conception, implementation, and thorough review of all deliverables.
AI Coding Assistant: TRAE SOLO / MICROSOFT 365 COPILOT - Utilized to support code generation and productivity improvements under human oversight (e.g., suggesting code snippets and optimizations).

