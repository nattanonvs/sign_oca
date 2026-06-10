# คู่มือการถอนการติดตั้ง (autoinfo_sign_oca)

## หลักการ
`autoinfo_sign_oca` ถูกออกแบบให้ถอนการติดตั้งได้โดยไม่กระทบความสามารถหลักของ `sign_oca`

## ขั้นตอนการถอนการติดตั้ง
1) เข้า Odoo → Apps
2) ค้นหา `AutoInfo Sign OCA`
3) กด Uninstall
4) แนะนำให้ทำ hard refresh ฝั่ง browser (Ctrl+F5) เพื่อเคลียร์ asset cache
5) แนะนำ restart Odoo service 1 ครั้งเพื่อให้ asset และ bus listener รีเฟรชครบ

## ผลที่คาดหวังหลังถอนการติดตั้ง
- `sign_oca` ยังใช้งานได้ปกติ
- ฟีเจอร์/พฤติกรรมที่เป็น patch จาก `autoinfo_sign_oca` จะหายไป (เช่น systray domain ที่ถูกปรับให้ตรงกับ commercial partner)

## หมายเหตุเรื่องข้อมูล
โมดูลนี้มีการ backfill ค่า `model/res_id` ให้ตาราง signer เฉพาะกรณีค่าว่าง (ทำครั้งเดียวตอนติดตั้ง) ซึ่งเป็นการ “เติมข้อมูล” ไม่ใช่การผูก dependency แบบต้องมีโมดูลนี้อยู่ตลอด
