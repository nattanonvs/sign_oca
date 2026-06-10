# คู่มือการอัปเดตเวอร์ชัน (autoinfo_sign_oca)

## แนวคิด version
ใช้รูปแบบ version ของ Odoo addon: `15.0.x.y.z`

## ขั้นตอนอัปเดต
1) วางโค้ดเวอร์ชันใหม่ทับโฟลเดอร์เดิมที่ `/var/odoo/custom15_autoinfo/autoinfo_sign_oca`
2) restart Odoo service
3) เข้า Apps → ค้นหา `AutoInfo Sign OCA` → กด Upgrade
4) ทำ hard refresh (Ctrl+F5) ที่ browser เพื่อโหลด asset ใหม่

## ตรวจสอบหลังอัปเดต
- systray แสดงจำนวนถูกต้อง
- คลิกเข้า list แล้วเห็นรายการตรงกับจำนวน
- หลังส่ง/เซ็น ตัวเลข refresh ได้
