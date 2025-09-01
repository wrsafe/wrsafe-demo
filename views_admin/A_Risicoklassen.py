# pages/A_🗂️_Risicoklassen.py
import streamlit as st
from src.db import fetch_df, execute

# Admin guard
if st.session_state.get("USER", {}).get("role") != "beheerder":
    st.error("Geen toegang (alleen voor beheerders).")
    st.stop()

st.title("⚙️ Beheer • Risicoklassen")

# simpele demo-tabel
execute("""
CREATE TABLE IF NOT EXISTS risk_classes (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  naam TEXT UNIQUE NOT NULL,
  toelichting TEXT
);
""")

with st.form("rc_form", clear_on_submit=True):
    naam = st.text_input("Risicoklasse (uniek)")
    toel = st.text_area("Toelichting", height=80)
    add = st.form_submit_button("Toevoegen")

if add:
    if not naam.strip():
        st.warning("Naam is verplicht.")
    else:
        try:
            execute("INSERT INTO risk_classes (naam, toelichting) VALUES (:n, :t)", n=naam.strip(), t=toel.strip())
            st.success("Toegevoegd.")
        except Exception as e:
            st.error(f"Kon niet toevoegen: {e}")

st.subheader("Lijst")
df = fetch_df("SELECT id, naam, toelichting FROM risk_classes ORDER BY id DESC")
st.dataframe(df, use_container_width=True, hide_index=True)

del_id = st.number_input("Verwijder ID", min_value=0, step=1)
if st.button("Verwijder"):
    if del_id > 0:
        rows = execute("DELETE FROM risk_classes WHERE id=:i", i=int(del_id))
        st.success(f"Verwijderd ({rows} rij).")
    else:
        st.info("Geef een geldige ID.")
