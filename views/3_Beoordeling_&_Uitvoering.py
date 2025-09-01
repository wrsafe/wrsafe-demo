# pages/3_🔁_Beoordeling_&_Uitvoering.py
import streamlit as st
from src.db import fetch_df, execute

st.title("✅ Beoordeling & Uitvoering")

df = fetch_df("SELECT id, omschrijving, status FROM permits ORDER BY id DESC")
if df.empty:
    st.info("Nog geen vergunningen.")
    st.stop()

row = st.selectbox("Kies vergunning", df.itertuples(index=False), format_func=lambda r: f"#{r.id} – {r.omschrijving} ({r.status})")
new_status = st.selectbox("Nieuwe status", ["Aangevraagd", "Goedgekeurd", "In uitvoering", "Afgerond", "Geweigerd"])
if st.button("Status bijwerken"):
    execute("UPDATE permits SET status=:s WHERE id=:i", s=new_status, i=row.id)
    st.success(f"Status van #{row.id} → {new_status}")