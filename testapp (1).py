import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="Online food sales software",
    page_icon="🍱"
)

#กำหนดราคาอาหาร
prices = {
    "ชุดเล็ก":59,
    "ชุดกลาง":129,
    "ชุดใหญ่":199
}

#กำหนดรูปแบบอาหาร
country = {
    "อาหารไทย",
    "อาหารญี่ปุ่น",
    "อาหารเกาหลี"
}

#แสดงหัวข้อเว็บไซต์
st.title("🍱Online food sales software")
st.write("โปรแกรมขายอาหารออนไลน์")

st.divider()

#แสดงประเทศอาหาร
st.subheader("🌏 เลือกประเทศอาหาร")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("ประเทศไทย")
  st.write("อาหารไทย")

with col2:
  st.info("ประเทศญี่ปุ่น")
  st.write("อาหารญี่ปุ่น")

with col3:
  st.info("ประเทศเกาหลี")
  st.write("อาหารเกาหลี")

#แสดงขนาดอาหาร
st.subheader("เลือกขนาดอาหาร")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("ชุดเล็ก")
  st.write("59")

with col2:
  st.info("ชุดกลาง")
  st.write("129")

with col3:
  st.info("ชุดใหญ่")
  st.write("199")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มสั่งซื้อ")
name = st.text_input("ชื่อผู้ซื้อ")
country = st.selectbox(
    "เลือกประเทศอาหาร",
    ["ไทย","ญี่ปุ่น","เกาหลี"]
)

size = st.selectbox(
    "เลือกขนาดอาหาร",
    ["ชุดเล็ก","ชุดกลาง","ชุดใหญ่"]
)
quantity = st.number_input(
    "จำนวนตั๋ว",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคาตั๋ว
price = prices[size]
total = price * quantity

st.write("ราคาต่อตั๋ว: ",price,"บาท")
st.write("จำนวน: ",quantity,"จาน")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการสั่งซื้อ"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้ซื้อ")
  else:
    st.success("สั่งซื้อตั๋วเรียบร้อยแล้ว!")

    st.subheader("สรุปคำสั่งซื้อ")

    st.write("ชื่อผู้ซื้อ:",name)
    st.write("รูปแบบอาหาร:",country)
    st.write("ขนาดอาหาร:",size)
    st.write("จำนวน:",quantity,"จาน")
    st.write("ราคาต่อจาน:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("Online food sales software")
