import cv2
import os

# 1. ตั้งค่าโฟลเดอร์ปลายทางตามที่พี่ต้องการ
output_dir = r"C:\Users\G528714\Pictures\TestAI"

# สร้างโฟลเดอร์ให้อัตโนมัติถ้ายังไม่มีในเครื่อง
if not os.path.exists(output_dir):
    os.makedirs(output_dir)
    print(f"สร้างโฟลเดอร์ {output_dir} เรียบร้อยแล้ว")

# 2. ค้นหาหมายเลขไฟล์ล่าสุดในโฟลเดอร์ เพื่อให้มันรันเลขต่อจากเดิมได้ (ปิดคอมเปิดใหม่เลขก็ไม่ซ้ำ)
existing_files = [f for f in os.listdir(output_dir) if f.startswith("img_") and f.endswith(".jpg")]
img_counter = 1
if existing_files:
    # หาตัวเลขที่มากที่สุดในโฟลเดอร์ตอนนี้
    numbers = [int(f.split("_")[1].split(".")[0]) for f in existing_files]
    img_counter = max(numbers) + 1

# 3. เปิดกล้องเว็บแคม (เลข 0 คือกล้องหลักของคอม/โน้ตบุ๊ก)
cam = cv2.Library = cv2.VideoCapture(0)

# ตั้งค่าความคมชัดของกล้อง (ถ้ากล้องพี่รองรับ)
cam.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cam.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

print("=== ระบบกล้องออโต้พร้อมทำงาน ===")
print("👉 กดปุ่ม [ SPACEBAR ] (เว้นวรรค) = ถ่ายรูปเซฟออโต้")
print("👉 กดปุ่ม [ ESC ] (มุมซ้ายบน) = ปิดโปรแกรมกล้อง")
print("--------------------------------")

while True:
    ret, frame = cam.read()
    if not ret:
        print("ข้อผิดพลาด: ไม่สามารถเปิดหรือดึงภาพจากกล้องได้")
        break
        
    # แสดงหน้าต่างกล้องสดให้พี่เห็นหน้างาน
    cv2.imshow("AI Camera Capture - Press Space to Save", frame)

    # รอรับการกดปุ่มจากคีย์บอร์ด
    k = cv2.waitKey(1)
    
    if k % 256 == 27:
        # กดปุ่ม ESC เพื่อปิดโปรแกรม
        print("ปิดโปรแกรมกล้องเรียบร้อยครับพี่...")
        break
    elif k % 256 == 32:
        # กดปุ่ม Spacebar เพื่อกดถ่ายรูปและเซฟออโต้
        img_name = f"img_{img_counter}.jpg"
        full_path = os.path.join(output_dir, img_name)
        
        # สั่งเซฟรูปภาพลงไปในไดเรกทอรีเป้าหมาย
        cv2.imwrite(full_path, frame)
        print(f"📸 แชะ! เซฟรูปสำเร็จ -> {full_path}")
        
        img_counter += 1

# เคลียร์ระบบเมื่อปิดโปรแกรม
cam.release()
cv2.destroyAllWindows()
