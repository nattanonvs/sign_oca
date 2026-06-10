# คู่มือการตั้งค่า (autoinfo_sign_oca)

## ภาพรวม
โมดูลนี้เป็นโมดูล patch และไม่มีหน้าตั้งค่า (settings) เพิ่มในระบบโดยตรง

## Parameter/Setting ที่เกี่ยวข้อง (ทางอ้อม)
### 1) Addons Path
- ต้องมี path ของ `autoinfo_sign_oca` อยู่ใน `addons_path` ของ `odoo.conf`
- ตัวอย่างมาตรฐานบน Linux:
  - `/var/odoo/custom15_autoinfo`

### 2) Bus / Longpolling
เพื่อให้ systray refresh ได้ realtime ต้องมี:
- โมดูล `bus` ติดตั้งแล้ว
- longpolling port เปิดใช้งานตามค่าของระบบ

### 3) Cache/Assets
หลัง upgrade โมดูล แนะนำ:
- restart Odoo service
- hard refresh (Ctrl+F5) ที่ browser

## Best Practices
- ติดตั้ง `sign_oca` ให้ทำงานได้ปกติก่อน แล้วค่อยติดตั้ง `autoinfo_sign_oca`
- ใช้ DB ทดสอบก่อนนำขึ้น production
