# คู่มือการอัปเดตเวอร์ชัน (AUTO-INFO : Sign OCA)

## หลักการ
โมดูลนี้มีทั้ง Python, XML, JS, QWeb และ hook ดังนั้นการอัปเดตต้องทำอย่างระวังและควรมี backup ก่อนทุกครั้ง

## ขั้นตอนอัปเดตที่แนะนำ
1. backup ฐานข้อมูล
2. backup โฟลเดอร์ `/var/odoo/custom15_autoinfo/autoinfo_sign_oca`
3. วางโค้ดเวอร์ชันใหม่ทับโฟลเดอร์เดิม
4. restart Odoo service
5. เข้า `Apps`
6. ค้นหา `AUTO-INFO : Sign OCA`
7. กด `Upgrade`
8. ทำ hard refresh ด้วย `Ctrl+F5`

## ขั้นตอนอัปเดตแบบ CLI
```bash
cd /var/odoo/odoo15
./odoo-bin -c /etc/odoo/odoo.conf -d YOUR_DB -u autoinfo_sign_oca --stop-after-init
```

## สิ่งที่เกิดขึ้นตอนอัปเดต
- โหลด XML views ใหม่
- โหลด JS/QWeb ใหม่
- sync เมนู Requested List ตามรูปแบบล่าสุด
- backfill ข้อมูล signer เก่าในกรณี `model/res_id` ว่าง

## ตรวจสอบหลังอัปเดต
- ชื่อ Apps เป็น `AUTO-INFO : Sign OCA`
- โลโก้ Apps เป็นโลโก้บริษัท
- หน้า `Requested List` มี `Create On`
- หน้า `Requested List` สลับ Kanban ได้
- systray นับจำนวนได้ถูกต้อง
- หลังส่งหรือเซ็นเอกสาร ตัวเลข refresh ได้

## ถ้าอัปเดตแล้วเมนูไม่เปลี่ยน
1. restart Odoo service
2. hard refresh browser
3. ตรวจสอบว่าอัปเกรดฐานถูกฐาน
4. ตรวจสอบ log ตอน upgrade ว่าไม่มี XML error หรือ Python traceback
