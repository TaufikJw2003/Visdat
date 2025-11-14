import streamlit as st

st.title("Area Chart")
st.write("Kelompok: 9 - Visualisasi Data")
st.markdown("""
    - Taufik Hidayat (0110222093)
    - Nurhafifuddin (NIM)
    - Shilma (NIM)
""")

col1, col2 = st.columns(2)

col1.write("Ini adalah kolom pertama")
col1.image.open("../praktikum1/assets/")
col2.write("Ini adalah kolom kedua")
col2.image("")