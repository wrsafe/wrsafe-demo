import os, streamlit as st
from wrsafe.db import get_session, DEMO

st.set_page_config(page_title="WRSafe Werkvergunning (Demo)", page_icon="✅", layout="wide")

st.title("WRSafe Werkvergunning")
st.caption("Demo / Leesmodus – klik door de tabs links om het proces te bekijken.")

if DEMO:
    st.info("🔒 Deze publicatie staat in **demo-modus**: opslaan/wijzigen is uitgeschakeld.")

with get_session() as s:
    # laat desnoods een paar statistieken/overzichten zien uit je demo.db
    st.subheader("Snelkoppelingen")
    c1, c2, c3, c4 = st.columns(4)
    c1.page_link("pages/1_🎫_Nieuwe_Vergunning.py", label="🎫 Nieuwe vergunning")
    c2.page_link("pages/3_🔁_Beoordeling_&_Uitvoering.py", label="🔁 Beoordeling & Uitvoering")
    c3.page_link("pages/2_📋_Overzicht.py", label="📋 Overzicht")
    c4.page_link("pages/4_📄_Rapportage.py", label="📄 Rapportage")

st.divider()
st.subheader("Feedback")
st.write("Geef je opmerkingen door via onderstaand formulier:")
st.link_button("📝 Open feedbackformulier", "https://forms.office.com/…")  # vervang door jouw Form
