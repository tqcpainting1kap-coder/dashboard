import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Dashboard Contoh")

data = pd.DataFrame({
    "bulan": ["Jan", "Feb", "Mar", "Apr"],
    "nilai": [10, 20, 25, 18]
})

pilihan = st.selectbox("Pilih Bulan:", data["bulan"])

filtered = data[data["bulan"] == pilihan]

fig = px.bar(filtered, x="bulan", y="nilai")

st.plotly_chart(fig)
