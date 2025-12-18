// ฟังก์ชันสำหรับอัปเดตตัวเลขในป้ายแจ้งเตือน
function updateNotificationCount(newCount) {
    const badge = document.getElementById('notification-badge');

    if (newCount > 0) {
        badge.textContent = newCount;
        badge.style.display = 'flex'; // แสดงป้ายแจ้งเตือน
    } else {
        badge.textContent = '';
        badge.style.display = 'none'; // ซ่อนป้ายแจ้งเตือนถ้าตัวเลขเป็น 0
    }
}

// ตัวอย่างการใช้งาน:
// updateNotificationCount(10); // เปลี่ยนเป็น 10
// updateNotificationCount(0);  // ซ่อนป้ายแจ้งเตือน

// สำหรับโค้ด HTML/CSS ข้างต้น เราตั้งค่าเริ่มต้นเป็น 7 ไว้แล้ว
// แต่ถ้าอยากให้ JS กำหนดค่าเริ่มต้น:
updateNotificationCount(7);