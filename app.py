
import streamlit as st
import pandas as pd
from utils import detect_anomalies, compute_replacement_recommendations, load_data_preview

st.set_page_config(page_title="AquaPulse MVP", layout="wide")
st.title("AquaPulse - Water Loss Detection MVP")

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])
if uploaded_file:
    df = load_data_preview(uploaded_file)
    st.subheader("Data Preview")
    st.dataframe(df.head())

    st.subheader("Anomaly Detection")
    df_anomalies = detect_anomalies(df)
    st.dataframe(df_anomalies)

    st.subheader("Meter Replacement Recommendations")
    df_replacement = compute_replacement_recommendations(df)
    st.dataframe(df_replacement)
