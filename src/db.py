# src/db.py
from sqlalchemy import create_engine, text
import streamlit as st
import pandas as pd

def engine():
    # Haal de URL die app.py heeft klaargezet
    return create_engine(st.session_state["DB_URL"], pool_pre_ping=True)

def fetch_df(sql: str, **params) -> pd.DataFrame:
    with engine().begin() as conn:
        res = conn.execute(text(sql), params)
        return pd.DataFrame(res.mappings().all())

def execute(sql: str, **params) -> int:
    with engine().begin() as conn:
        res = conn.execute(text(sql), params)
        return res.rowcount
