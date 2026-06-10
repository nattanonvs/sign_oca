# คู่มือการติดตั้ง (autoinfo_sign_oca)

## เป้าหมาย
ติดตั้งโมดูล `autoinfo_sign_oca` เพื่อเพิ่มความเสถียรและปรับปรุงการทำงานของ `sign_oca` โดยไม่แก้ไขโมดูลหลัก

## Path มาตรฐานบน Linux
- ตำแหน่งติดตั้งโมดูล: `/var/odoo/custom15_autoinfo/autoinfo_sign_oca`
- ตำแหน่งเก็บ backup: `/var/odoo/custom15_autoinfo/backup`

## ข้อกำหนด
- Odoo 15
- ต้องติดตั้งโมดูล `sign_oca` ก่อน
- แนะนำให้ติดตั้งโมดูล `bus` และ `mail` (โมดูลนี้ระบุ dependency ไว้แล้ว)

## ขั้นตอนการติดตั้ง
1) วางโฟลเดอร์ `autoinfo_sign_oca` ไว้ใน addons path ของ Odoo (ตัวอย่าง path มาตรฐานด้านบน)
2) ตรวจสอบ `odoo.conf` ให้ `addons_path` รวม `/var/odoo/custom15_autoinfo`
3) restart Odoo service
4) เข้า Odoo ด้วยสิทธิ์ผู้ดูแลระบบ → Apps
5) Update Apps List
6) ค้นหา `AutoInfo Sign OCA` → Install

## การตรวจสอบหลังติดตั้ง
- เปิดเมนู Sign ของ `sign_oca` ได้ปกติ
- ไอคอน systray ของ sign แสดงจำนวนรายการที่ “รอให้ผู้ใช้เซ็น” ได้
- คลิก systray แล้วเปิด list ได้และเห็นรายการตรงกับจำนวน
