import streamlit as st
import graphviz as graphviz

st.title("Graphviz Chart")
st.write("Kelompok: 9 - Visualisasi Data")
st.markdown("""
    - Taufik Hidayat (0110222093)
    - Nurhafifuddin (NIM)
    - Shilma (NIM)
""")

st.graphviz_chart("""
    digraph {
        "Training Data" -> "ML Algortihm"
        "ML Algorithm" -> "Model"
        "Model" -> "Results Forecasting"
        "New Data" -> "Model"
    }
""")