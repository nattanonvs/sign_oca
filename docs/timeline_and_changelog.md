# Timeline และ Change Log (autoinfo_sign_oca)

## Timeline
- 2026-06: แยก patch จากงานแก้ไข sign_oca เป็นโมดูลเสริม `autoinfo_sign_oca` เพื่อให้ติดตั้ง/ถอนติดตั้งแยกได้

## Change Log
### 15.0.1.0.0
- เพิ่ม override การนับ systray ให้ตรงกับ “จำนวน requests ที่ยังไม่ได้เซ็น”
- แก้ domain ตอนคลิก systray ให้ใช้ commercial partner เดียวกับการนับ
- เพิ่ม bus notification เพื่อ refresh ตัวเลขหลังส่ง/เซ็น
- เพิ่ม post-init hook เพื่อเติม `model/res_id` ให้ข้อมูล signer เก่า (กรณีค่าว่าง)

## Credits
Development Team: The Auto-Info Co., Ltd. : Dev Team / Mr. Nattanon Vinyangkoon – Project conception, implementation, and thorough review of all deliverables.
AI Coding Assistant: TRAE SOLO / MICROSOFT 365 COPILOT - Utilized to support code generation and productivity improvements under human oversight (e.g., suggesting code snippets and optimizations).
