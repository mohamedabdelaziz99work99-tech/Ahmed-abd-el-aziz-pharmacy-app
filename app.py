import streamlit as st
import pandas as pd

st.set_page_config(page_title="مدير نواقص الأدوية", layout="wide")

st.markdown("""
<style>
.main { direction: rtl; text-align: right; }
</style>
""", unsafe_allow_html=True)

st.title("💊 لوحة نواقص الأدوية")

if "waitlist" not in st.session_state:
    st.session_state.waitlist = []

with st.sidebar:
    st.header("طلب جديد")
    name = st.text_input("اسم العميل")
    phone = st.text_input("رقم الموبايل")
    med = st.text_input("اسم الدواء")

    if st.button("إضافة"):
        if name and phone and med:
            st.session_state.waitlist.append({
                "الاسم": name,
                "الموبايل": phone,
                "الدواء": med
            })
            st.success("تمت الإضافة")

st.subheader("📋 قائمة الانتظار")

if st.session_state.waitlist:
    df = pd.DataFrame(st.session_state.waitlist)
    st.dataframe(df, use_container_width=True)
else:
    st.info("لا يوجد طلبات حالياً")
