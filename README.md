# AUTO-INFO : Sign OCA

โมดูลเสริมสำหรับ Odoo 15 เพื่อปรับปรุงการทำงานของ `sign_oca` โดยไม่แก้โค้ดต้นฉบับของโมดูลหลัก

## ติดตั้งบน Linux
- วางโมดูลไว้ที่ `/var/odoo/custom15_autoinfo/autoinfo_sign_oca`

## ความสามารถหลัก
- แก้จำนวน systray ให้ตรงกับรายการจริง
- เปิดรายการจาก systray ได้ตรงข้อมูลมากขึ้น
- refresh จำนวนหลังส่งหรือเซ็นผ่าน bus notification
- เพิ่มหน้า `Requested List` แบบใหม่
- หน้า `Requested List` เปิดแบบ List ก่อน, สลับ Kanban ได้
- เพิ่มคอลัมน์ `Create On` เฉพาะหน้า `Requested List`
- ใช้ชื่อ Apps เป็น `AUTO-INFO : Sign OCA`
- ใช้โลโก้บริษัทของ Auto-Info ในหน้า Apps

## Dependencies
- `sign_oca`
- `mail`
- `bus`

## เอกสาร
- `docs/installation_guide.md`
- `docs/user_guide.md`
- `docs/usage_guide.md`
- `docs/technical_guide.md`
- `docs/configuration_guide.md`
- `docs/update_guide.md`
- `docs/uninstallation_guide.md`
- `docs/troubleshooting.md`
- `docs/timeline_and_changelog.md`
- `docs/summary_and_value.md`

## หมายเหตุสำคัญ
- ก่อน install หรือ upgrade ควร backup ฐานข้อมูลก่อนทุกครั้ง
- ควรติดตั้งหรืออัปเดตในช่วงที่มีผู้ใช้น้อย
- หลังอัปเดตให้ restart service และ hard refresh browser

## Credits
Development Team: The Auto-Info Co., Ltd. : Dev Team / Mr. Nattanon Vinyangkoon – Project conception, implementation, and thorough review of all deliverables.
AI Coding Assistant: TRAE SOLO / MICROSOFT 365 COPILOT - Utilized to support code generation and productivity improvements under human oversight (e.g., suggesting code snippets and optimizations).
