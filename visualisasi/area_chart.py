import streamlit as st
import pandas as pd
import numpy as np

st.title("Area Chart")
st.write("Kelompok: 9 - Visualisasi Data")
st.markdown("""
    - Taufik Hidayat (0110222093)
    - Nurhafifuddin (NIM)
    - Shilma (NIM)
""")

df = pd.DataFrame(
    np.random.randn(40, 4),
    columns=["C1", "C2", "C3", "C4"]
)

st.area_chart(df)