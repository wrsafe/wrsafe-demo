# pages/2_📋_Overzicht.py
import streamlit as st
from src.db import fetch_df

st.title("📋 Overzicht")

df = fetch_df("SELECT id, omschrijving, datum, status, created_at FROM permits ORDER BY id DESC")
status_sel = st.multiselect("Filter op status", options=sorted(df["status"].unique()) if not df.empty else [])
if status_sel:
    df = df[df["status"].isin(status_sel)]

st.dataframe(df, use_container_width=True, hide_index=True)
