# Summary และ Value (AUTO-INFO : Sign OCA)

## ภาพรวม
โมดูลนี้เป็นโมดูลเสริมสำหรับ Odoo 15 ที่ใช้ปรับปรุง `sign_oca` โดยไม่ต้องแก้โค้ดต้นฉบับของโมดูลหลัก

## คุณค่าทางธุรกิจ
- ลด ticket support เรื่องจำนวน systray ไม่ตรงกับรายการจริง
- ช่วยให้ผู้ใช้เชื่อถือ flow การเซ็นเอกสารมากขึ้น
- ทำ rollback และ deploy ง่าย เพราะแยกเป็นโมดูลเสริม
- ลดความเสี่ยงเวลาอัปเดต `sign_oca` ในอนาคต

## สิ่งที่โมดูลนี้เพิ่มให้
- นับจำนวนเอกสารที่ยังไม่เซ็นได้ตรงจริง
- คลิก systray แล้วเปิดรายการได้ตรงกับจำนวน
- refresh จำนวนแบบ realtime หลังส่งหรือเซ็น
- เพิ่มหน้า `Requested List` แบบใหม่
- หน้า `Requested List` รองรับ List และ Kanban
- หน้า `Requested List` มี `Create On`
- Kanban มีปุ่ม `Preview` และ `Sign`
- เปลี่ยนชื่อ Apps เป็น `AUTO-INFO : Sign OCA`
- ใช้โลโก้บริษัทในหน้า Apps

## ข้อจำกัด
- ต้องติดตั้ง `sign_oca` ก่อน
- ถ้า longpolling ไม่พร้อม ตัวเลขอาจไม่ refresh ทันที
- ถ้าระบบมีโมดูลอื่นแก้เมนู signer ใต้ `Requests` ต้องทดสอบร่วมก่อน

## ความเสี่ยงที่ควรทราบ
- ตอน install/upgrade จะมี hook ปรับข้อมูล signer เก่า
- บนฐานใหญ่ การอัปเดตอาจใช้เวลามากกว่าปกติ
- ควร backup ก่อนทุกครั้ง

## Credits
Development Team: The Auto-Info Co., Ltd. : Dev Team / Mr. Nattanon Vinyangkoon – Project conception, implementation, and thorough review of all deliverables.
AI Coding Assistant: TRAE SOLO / MICROSOFT 365 COPILOT - Utilized to support code generation and productivity improvements under human oversight (e.g., suggesting code snippets and optimizations).
