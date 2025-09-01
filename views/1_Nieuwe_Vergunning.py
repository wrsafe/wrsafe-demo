# pages/1_🎫_Nieuwe_Vergunning.py
import streamlit as st
from src.db import execute

st.title("📝 Nieuwe vergunning")

# Zorg dat er een simpele tabel is (voor demo)
execute("""
CREATE TABLE IF NOT EXISTS permits (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  omschrijving TEXT,
  datum TEXT,
  status TEXT DEFAULT 'Aangevraagd',
  created_at TEXT DEFAULT (datetime('now'))
);
""")

with st.form("nv_form", clear_on_submit=True):
    omschrijving = st.text_input("Omschrijving")
    datum = st.date_input("Datum")
    submitted = st.form_submit_button("Opslaan")

if submitted:
    if not omschrijving:
        st.warning("Vul een omschrijving in.")
    else:
        execute("INSERT INTO permits (omschrijving, datum) VALUES (:o, :d)",
                o=omschrijving, d=str(datum))
        st.success("Vergunning opgeslagen.")
