import streamlit as st
import pandas as pd
import numpy as np

st.title("Map")
st.write("Kelompok: 9 - Visualisasi Data")
st.markdown("""
    - Taufik Hidayat (0110222093)
    - Nurhafifuddin (NIM)
    - Shilma (NIM)
""")

df = pd.DataFrame(
    np.random.randn(50, 2)/[10,10] + [15.4589, 75.0078],
    columns=["latitude", "longitude"]
)

st.map(df)