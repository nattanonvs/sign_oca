# คู่มือการติดตั้ง (AUTO-INFO : Sign OCA)

<div style="color:#c62828; border:2px solid #c62828; padding:12px; margin:12px 0;">
<strong>คำเตือนสำคัญ:</strong><br/>
1. ตอนติดตั้งหรืออัปเกรด โมดูลนี้จะรัน hook เพื่อเติมข้อมูลเก่าในตารางผู้เซ็น (`sign_oca_request_signer`) และปรับเมนู Requested List ให้เป็นรูปแบบล่าสุดของโมดูลนี้<br/>
2. ถ้าทำบนฐานจริงช่วงที่มีผู้ใช้ใช้งานอยู่ อาจทำให้ระบบเริ่มช้า, มีการ lock ตารางชั่วคราว, หรือผู้ใช้เจอหน้าไม่อัปเดตทันทีหลังติดตั้ง<br/>
3. ห้ามติดตั้งหรืออัปเกรดบนระบบจริงโดยไม่ backup ฐานข้อมูลก่อน และควรทำในช่วงที่มีผู้ใช้น้อยหรือช่วงปิดระบบชั่วคราว
</div>

## เป้าหมาย
ติดตั้งโมดูล `autoinfo_sign_oca` เพื่อเพิ่มความเสถียรของ `sign_oca`, ปรับจำนวน systray ให้ตรงกับข้อมูลจริง, เพิ่มหน้า `Requested List` แบบใหม่, และแยก patch ออกจากโมดูลหลักเพื่อให้ติดตั้งและถอนติดตั้งได้ปลอดภัยขึ้น

## Path มาตรฐานบน Linux
- โฟลเดอร์โมดูล: `/var/odoo/custom15_autoinfo/autoinfo_sign_oca`
- โฟลเดอร์ backup แนะนำ: `/var/odoo/custom15_autoinfo/backup`
- ไฟล์ config ที่ใช้บ่อย: `/etc/odoo/odoo.conf` หรือไฟล์ config ของระบบจริง

## สิ่งที่ต้องมี
- Odoo 15
- ติดตั้งโมดูล `sign_oca` แล้ว
- มีโมดูล `mail` และ `bus` พร้อมใช้งาน
- ผู้ติดตั้งต้องมีสิทธิ์ผู้ดูแลระบบ Odoo
- ควรมีสิทธิ์ restart service และ backup database

## สิ่งที่โมดูลนี้ทำ
- แก้ systray ให้แสดงจำนวนเอกสารที่รอเซ็นตรงกับรายการจริง
- ใช้ `commercial_partner_id` เพื่อแก้เคสบริษัท/ผู้ติดต่อ
- ส่ง bus notification เพื่อ refresh จำนวนหลังส่งหรือเซ็น
- เพิ่มหน้า `Requested List` แบบล่าสุด
- หน้า `Requested List` เปิดแบบ List ก่อน, สลับ Kanban ได้, และมี `Create On` เฉพาะหน้านี้
- ซ่อนเมนู signer เก่าที่ซ้ำกันเฉพาะกรณีเป็นเมนู legacy เป้าหมาย

## ขั้นตอนก่อนติดตั้ง
1. สำรองฐานข้อมูลและไฟล์โมดูลเดิม
2. ตรวจสอบว่า `addons_path` มี `/var/odoo/custom15_autoinfo`
3. ตรวจสอบว่าโฟลเดอร์โมดูลชื่อเป็น `autoinfo_sign_oca`
4. ตรวจสอบว่าไม่มีไฟล์เก่าค้างจากเวอร์ชันอื่นในโฟลเดอร์นี้
5. วางโค้ดเวอร์ชันล่าสุดลงใน `/var/odoo/custom15_autoinfo/autoinfo_sign_oca`

## ขั้นตอนการติดตั้ง
1. restart Odoo service
2. เข้า Odoo ด้วยสิทธิ์ผู้ดูแลระบบ
3. เปิดเมนู `Apps`
4. กด `Update Apps List`
5. ค้นหาชื่อ `AUTO-INFO : Sign OCA`
6. กด `Install`
7. รอจนระบบติดตั้งเสร็จ
8. ทำ hard refresh ที่ browser ด้วย `Ctrl+F5`

## ขั้นตอนติดตั้งแบบ CLI
ใช้เมื่อหน้า Apps ช้า, ต้องการ log ชัด, หรือใช้ระบบ production

```bash
cd /var/odoo/odoo15
./odoo-bin -c /etc/odoo/odoo.conf -d YOUR_DB -i autoinfo_sign_oca --stop-after-init
```

## การตรวจสอบหลังติดตั้ง
- Apps แสดงชื่อ `AUTO-INFO : Sign OCA`
- Apps แสดงโลโก้บริษัทของ Auto-Info
- เมนู `Sign > Requests > Requested List` เหลือใช้งานตัวหลักตามโมดูลนี้
- หน้า `Requested List` เปิดแบบ List เป็นค่าเริ่มต้น
- หน้า `Requested List` มีคอลัมน์ `Create On`
- หน้า `Requested List` สลับเป็น Kanban ได้
- Kanban มีปุ่ม `Preview` และ `Sign`
- systray แสดงจำนวนเอกสารรอเซ็นได้ตรงกับรายการจริง

## ถ้าหลังติดตั้งยังไม่เห็นผล
1. restart Odoo service อีกรอบ
2. hard refresh browser
3. ตรวจสอบว่าโมดูล `autoinfo_sign_oca` อยู่สถานะ Installed
4. ตรวจสอบ log ว่าไม่มี error ตอนโหลด XML และ hook
5. ดูแนวทางเพิ่มใน `docs/troubleshooting.md`

## หมายเหตุพิเศษ
- ถ้าฐานข้อมูลนั้นยังไม่ได้ติดตั้ง `autoinfo_sign_oca` มาก่อน การสั่ง `-u autoinfo_sign_oca` จะยังไม่พอ ต้อง `Install` ก่อน
- ถ้ามีเมนู `Requested List` เก่าค้างจากข้อมูลเดิม โมดูลนี้จะพยายามซ่อนเฉพาะเมนู legacy เป้าหมาย
- ถ้าระบบมีการปรับแต่งเมนู `sign.oca.request.signer` จากโมดูลอื่น ควรทดสอบบน DB สำรองก่อนทุกครั้ง
