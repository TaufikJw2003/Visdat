import streamlit as st
import pandas as pd # untuk mengelola data dalam bentuk tabel (dataframe)
import numpy as np # untuk membuat data numeruk acak
import altair as alt


st.title("Praktikum 1 Visualisasi Data")

st.subheader("Bagian 1: Teks Element")

st.markdown("""
Kelompok 31
- AHMAD YASIN - 0110222094
- MUHAMMAD LUTFI ALFIAN - 0110222078
- FARHAN IJAYANSYAH - 0110222089

""")

# DataFrame : struktur data berbentuk tabel (baris dan kolom) yang disediakan oleh library pandas
st.subheader("DataFrame")

df = pd.DataFrame(
    np.random.randn(30,10),
    columns=('col_no %d' % i for i in range (10))
)

# menampilkan dataframe
st.dataframe(df)

# Highlight Nilai Minimum
st.subheader("Highligt Minimum value di DataFrame")

# highlight nilai terkecil disetiap kolom dataframe
# axis=0 bekerja per kolom
st.dataframe(df.style.highlight_min(axis=0))

# Tabel Statis
st.subheader("Tabel Statis")

df = pd.DataFrame(
    np.random.randn(30,10),
    columns=('col_no %d' % i for i in range (10))
)  

# menampilkan tabel statis
st.table(df)

# Metrics: Komponen tampilan angka penting
st.subheader("Metrics")
# Menampilkan metrik tunggal (nilai utama + perubahan nilai)

# Metrics tunggal
st.metric(label="Temperature", value="31 C", delta="1.2 C") # kenaikan 1.2 C

#definisikan variabel metrics
col1, col2, col3 = st.columns(3)

# Matrics sesuai delta_color
# delta_color digunakan untuk memberi warna sesuai arah perubahann:
# - "normal" (default): naik -> hijau, turun -> merah
# - "inverse" : kebalikannya (naik -> merah)
# - "off": tidak menampilkan warna perubahan

#definisikan variabel metrics