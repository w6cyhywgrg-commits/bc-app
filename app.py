import streamlit as st

st.set_page_config(page_title="BC Material Optimizer")

st.title("🧫 BC Material Optimizer")
st.write("포도당 농도와 글리세린 농도에 따른 박테리아 셀룰로오스 물성을 예측합니다.")

glucose = st.slider("포도당 농도 (%)", 0.5, 8.0, 4.0, 0.5)
glycerin = st.slider("글리세린 농도 (%)", 0, 20, 10)

st.write("### 입력값")
st.write(f"포도당 농도: {glucose}%")
st.write(f"글리세린 농도: {glycerin}%")

if st.button("예측하기"):
    strength = glucose * 5 - glycerin * 0.3
    elongation = glycerin * 0.7 + glucose * 0.5
    flexibility = glycerin * 0.5 + glucose

Streamlit    st.success("예측 완료!")

    st.metric("예상 인장강도", f"{strength:.1f}")
    st.metric("예상 신도", f"{elongation:.1f}%")
    st.metric("예상 유연성", f"{flexibility:.1f}")