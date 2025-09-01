# pages/B_🗂️_Maatregelen.py
import streamlit as st
if st.session_state.get("USER", {}).get("role") != "beheerder":
    st.error("Geen toegang (alleen voor beheerders).")
    st.stop()

st.title("⚙️ Beheer • Maatregelen")
st.write("Hier komt straks CRUD voor maatregelenen.")
