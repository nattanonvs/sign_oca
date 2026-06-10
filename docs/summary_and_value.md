# Summary และ Value (autoinfo_sign_oca)

## คุณค่าของโมดูล (เชิงการใช้งานและธุรกิจ)
- ลดปัญหา systray แสดงจำนวนไม่สอดคล้องกับรายการจริง ทำให้ผู้ใช้สับสนและเพิ่มภาระ support
- เพิ่มความน่าเชื่อถือของ flow การเซ็นเอกสาร (เห็นรายการตรงกับจำนวน และ refresh ได้หลังทำ action)
- แยกเป็นโมดูลเสริมเพื่อให้ deploy/rollback ได้เร็ว ลดความเสี่ยงกระทบโมดูลหลัก

## ปัญหาที่ถูกแก้ไขแล้ว
- systray นับจำนวน “งานที่ยังไม่ได้เซ็น” ได้ตรงตามจริง
- คลิกเข้า systray แล้วเห็นรายการ (แก้ domain ให้ใช้ commercial partner)
- refresh หลังส่ง/เซ็น (ผ่าน bus notification)
- รองรับข้อมูล signer เก่าที่ `model/res_id` ว่างด้วย post-init hook

## ข้อจำกัด/สิ่งที่ควรทราบ
- โมดูลนี้เป็น patch ของ `sign_oca` ดังนั้นต้องติดตั้ง `sign_oca` ก่อน
- การ refresh แบบ realtime ต้องมีโมดูล `bus` และระบบ longpolling พร้อมใช้งาน
- ไม่ได้แก้ปัญหา external dependency ของ `sign_oca` (เช่น PyPDF2/reportlab) ต้องติดตั้งที่ server เอง

## Credits
Development Team: The Auto-Info Co., Ltd. : Dev Team / Mr. Nattanon Vinyangkoon – Project conception, implementation, and thorough review of all deliverables.
AI Coding Assistant: TRAE SOLO / MICROSOFT 365 COPILOT - Utilized to support code generation and productivity improvements under human oversight (e.g., suggesting code snippets and optimizations).
