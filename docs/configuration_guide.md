# คู่มือการตั้งค่า (AUTO-INFO : Sign OCA)

## ภาพรวม
โมดูลนี้ไม่มีหน้า Settings ของตัวเอง แต่ขึ้นกับการตั้งค่าระบบ Odoo, addons path, browser assets, bus และ longpolling

## ค่าที่เกี่ยวข้อง
### 1) Addons Path
- ต้องมีโฟลเดอร์ `/var/odoo/custom15_autoinfo` อยู่ใน `addons_path`
- โฟลเดอร์โมดูลต้องชื่อ `autoinfo_sign_oca`

### 2) Dependency Modules
- ต้องมี `sign_oca`
- ต้องมี `mail`
- ต้องมี `bus`

### 3) Longpolling / Realtime
- ถ้าต้องการให้ตัวเลข systray refresh เอง ต้องให้ longpolling พร้อมใช้งาน
- ถ้า longpolling ไม่พร้อม ระบบยังใช้โมดูลได้ แต่ตัวเลขอาจไม่เด้งทันที

### 4) Browser Assets
- เมื่ออัปเดต JS/QWeb ต้อง restart service
- จากนั้นให้ hard refresh ด้วย `Ctrl+F5`

### 5) เมนู Requested List
- โมดูลนี้จะสร้าง `Requested List` แบบใหม่ของตัวเอง
- จะซ่อนเมนู legacy เป้าหมายเฉพาะใต้ `Requests`
- ถ้ามีโมดูลอื่นเพิ่มเมนู signer ของตัวเอง ควรทดสอบก่อนทุกครั้ง

## Best Practice
- ทดสอบบน DB สำรองก่อนขึ้นจริง
- Backup DB ก่อน install/upgrade
- อย่าทำ install/upgrade ตอนผู้ใช้กำลังใช้งานจำนวนมาก
- หลังอัปเดตให้ตรวจหน้า `Requested List` ทั้ง List และ Kanban
