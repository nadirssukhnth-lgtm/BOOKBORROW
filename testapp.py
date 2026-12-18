
import streamlit as st
from datetime import date, timedelta

# ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="BOOKBORROW",
    page_icon="📚"
)

# กำหนดรายชื่อหนังสือ
books = [
    "การเขียนโปรแกรม Python",
    "พื้นฐานคอมพิวเตอร์",
    "เทคโนโลยีดิจิทัล",
    "การตลาดออนไลน์",
    "การออกแบบเว็บไซต์"
]

# เก็บข้อมูลการยืมหนังสือ
if "borrow_data" not in st.session_state:
    st.session_state.borrow_data = []

# หัวข้อเว็บไซต์
st.title("📚 BookBorrow")
st.write("โปรแกรมจัดการยืม-คืนหนังสือ")

st.divider()

# แบบฟอร์มยืมหนังสือ
st.subheader("📝 แบบฟอร์มยืมหนังสือ")

name = st.text_input("ชื่อผู้ยืม")

book = st.selectbox(
    "เลือกหนังสือ",
    books
)

borrow_date = st.date_input(
    "วันที่ยืม",
    value=date.today()
)

return_date = st.date_input(
    "วันที่กำหนดคืน",
    value=date.today() + timedelta(days=7)
)

# ปุ่มบันทึก
if st.button("บันทึกการยืมหนังสือ"):
    if name.strip() == "":
        st.error("กรุณากรอกชื่อผู้ยืม")

    elif return_date <= borrow_date:
        st.error("กรุณาตรวจสอบวันที่คืนหนังสือ")

    else:
        st.session_state.borrow_data.append({
            "name": name,
            "book": book,
            "borrow_date": borrow_date,
            "return_date": return_date,
            "status": "กำลังยืม"
        })

        st.success("บันทึกการยืมหนังสือเรียบร้อยแล้ว!")

st.divider()

# แสดงรายการยืมหนังสือ
st.subheader("📖 รายการยืม-คืนหนังสือ")

if len(st.session_state.borrow_data) > 0:

    for i, item in enumerate(st.session_state.borrow_data):

        st.write("ชื่อผู้ยืม:", item["name"])
        st.write("ชื่อหนังสือ:", item["book"])
        st.write("วันที่ยืม:", item["borrow_date"])
        st.write("กำหนดคืน:", item["return_date"])
        st.write("สถานะ:", item["status"])

        # ปุ่มคืนหนังสือ
        if item["status"] == "กำลังยืม":
            if st.button("คืนหนังสือ", key=f"return_{i}"):
                item["status"] = "คืนแล้ว"
                st.rerun()

        st.divider()

else:
    st.info("ยังไม่มีรายการยืมหนังสือ")

# ท้ายเว็บไซต์
st.caption("BookBorrow - โปรแกรมจัดการยืม-คืนหนังสือ")
