# คู่มือทางเทคนิค (AUTO-INFO : Sign OCA)

## เป้าหมาย
เอกสารนี้อธิบายโครงสร้างโค้ด, จุดที่โมดูล patch ระบบ, ความเสี่ยง, และแนวทางตรวจสอบสำหรับทีมพัฒนาและทีมดูแลเซิร์ฟเวอร์

## ขอบเขตของโมดูล
- โมดูลนี้เป็น extension ของ `sign_oca`
- ไม่แก้ไฟล์ต้นฉบับของ `sign_oca`
- ใช้วิธี override model, JS patch, XML view, menu sync, และ hook

## โครงสร้างไฟล์หลัก
- `__manifest__.py` : ชื่อโมดูล, เวอร์ชัน, dependency, icon, assets, data
- `hooks.py` : post-init hook และ sync เมนู Requested List
- `models/res_users.py` : override logic นับ systray
- `models/sign_oca_request.py` : bus refresh, preview action, register hook
- `models/label_fixes.py` : field/label patch สำหรับ template และ request
- `views/sign_oca_kanban_views.xml` : search view, tree view, kanban view, action, menu
- `static/src/js/systray_patch.js` : patch พฤติกรรม systray
- `tests/*.py` : regression tests

## พฤติกรรมหลักของระบบ
### 1) Systray Count
- นับเฉพาะ `request_id.state = sent`
- นับเฉพาะ signer ที่ `signed_on = False`
- ใช้ `commercial_partner_id` เพื่อแก้เคสบริษัทและผู้ติดต่อ
- กลุ่มผลลัพธ์ตาม `model`

### 2) Requested List
- ใช้ action ของโมดูลนี้เอง
- เปิดแบบ List ก่อน
- สลับเป็น Kanban และ Form ได้
- default group by ตาม `request_id`
- Tree view เฉพาะหน้านี้มี `Create On`

### 3) Kanban
- ใช้ kanban view ของ signer
- แสดง `Preview` และ `Sign`
- `Preview` เปิดเอกสารผ่าน `action_preview_safe`

### 4) Bus Refresh
- หลังส่ง request หรือเซ็นเอกสาร จะส่ง event ไปที่ channel `sign.oca`
- frontend ใช้ event นี้ในการ refresh จำนวน systray

## Hook ที่สำคัญ
### post_init_hook
- เติมค่า `model` ใน signer เก่าที่ว่าง
- เติมค่า `res_id` ใน signer เก่าที่ว่าง
- sync เมนู Requested List

### _register_hook
- เรียก `sync_requested_list_menu()` ซ้ำตอน registry โหลด เพื่อช่วยกรณี upgrade

## ความเสี่ยงทางเทคนิค
### 1) Database Update ตอนติดตั้ง/อัปเกรด
- hook มีคำสั่ง SQL update กับข้อมูล signer เก่า
- บนฐานใหญ่ อาจใช้เวลานานกว่าปกติ

### 2) Menu Sync
- ตอนนี้จำกัดการซ่อนเมนูซ้ำให้แคบลงแล้ว
- จะซ่อนเฉพาะเมนู signer legacy ที่ชื่ออยู่ในกลุ่มเป้าหมายและอยู่ใต้ `Requests`
- ถ้ามีโมดูลอื่นสร้างเมนู signer ใหม่ด้วยชื่อเดียวกัน ควรทดสอบก่อน

### 3) Frontend Cache
- JS/QWeb เปลี่ยนแล้ว browser อาจค้าง asset เดิม
- ต้อง hard refresh หลัง upgrade

## แนวทางทดสอบ
### ทดสอบเชิงโค้ด
- compileall ของโมดูล
- clean install บน DB ทดสอบ
- ตรวจ action/menu/view ผ่าน Odoo shell หรือ test

### ทดสอบเชิงพฤติกรรม
- เปิด systray แล้วตรวจจำนวน
- คลิก systray แล้วตรวจว่ารายการตรง
- เปิด `Requested List` แล้วตรวจ `Create On`
- สลับ List/Kanban
- กด `Preview`
- กด `Sign` ในเคสที่อนุญาต

## ข้อเสนอแนะสำหรับ production
- ทำ install/upgrade ในช่วงผู้ใช้น้อย
- backup DB ก่อนทุกครั้ง
- เก็บ log ตอน install/upgrade
- ทดสอบบน DB สำรองก่อน deploy จริง
