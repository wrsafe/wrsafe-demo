# app.py
import streamlit as st
import yaml
from pathlib import Path
import shutil, tempfile

# >>> v0.4.x API
from streamlit_authenticator import Authenticate

st.set_page_config(page_title="WRSafe Demo", page_icon="🛡️", layout="wide")

# -------- AUTH uit secrets inladen (robust) ----------
def load_auth_cfg():
    # 1) voorkeursplek: [auth].yaml
    raw = st.secrets.get("auth", {}).get("yaml")
    # 2) fallback: top-level 'auth_yaml'
    if not raw:
        raw = st.secrets.get("auth_yaml")
    if not raw:
        st.error(
            "Authenticatie-config ontbreekt.\n\n"
            "- Zet je YAML in `.streamlit/secrets.toml` als:\n"
            "  [auth]\n  yaml = \"\"\"\n  ...users/cookie...\n  \"\"\"\n"
            "  (of als top-level `auth_yaml = \"\"\" ... \"\"\"`)\n"
        )
        st.stop()
    return yaml.safe_load(raw)

cfg = load_auth_cfg()

# -------- Authenticator (v0.4.x) ----------
authenticator = Authenticate(
    credentials=cfg["credentials"],
    cookie_name=cfg["cookie"]["name"],
    key=cfg["cookie"]["key"],
    cookie_expiry_days=cfg["cookie"].get("expiry_days", 7),
    auto_hash=True,  # plain 'password' in secrets wordt automatisch gehasht
)

# -------- Login UI ----------
authenticator.login(
    location="main",
    fields={"Form name": "Inloggen"},
    key="Login",
)

auth_status = st.session_state.get("authentication_status")
username    = st.session_state.get("username")
name        = st.session_state.get("name")

if auth_status is False:
    st.error("Ongeldige inlog. Probeer opnieuw.")
    st.stop()
elif auth_status is None:
    st.info("Log in met je testaccount.")
    st.stop()
# => True

# -------- Rol bepalen ----------
role = (cfg["credentials"]["usernames"][username].get("role") or "").lower()

# -------- DB URL + demo seed-kopie ----------
db_url = st.secrets["connections"]["wrsafe_db"]["url"]

if st.secrets.get("demo", {}).get("ephemeral_copy"):
    seed = Path("data/wrsafe_demo_seed.db")
    tmp = Path(tempfile.gettempdir()) / f"wrsafe_{username}.db"
    if seed.exists() and not tmp.exists():
        shutil.copy(seed, tmp)
    if tmp.exists():
        db_url = f"sqlite:///{tmp}"

st.session_state["DB_URL"] = db_url
st.session_state["USER"] = {"username": username, "name": name, "role": role}

# -------- Header + logout ----------
left, right = st.columns([3, 1])
with left:
    st.caption(f"Aangemeld als **{name}** (rol: {role})")
with right:
    authenticator.logout(
        button_name="Uitloggen",
        location="main",
        key="logout_btn",
    )

# -------- Navigatie (expliciet: geen auto-pages) ----------
home    = st.Page("views/1_Nieuwe_Vergunning.py",       title="Nieuwe vergunning",         icon="📝")
overview= st.Page("views/2_Overzicht.py",               title="Overzicht",                 icon="📋")
execu   = st.Page("views/3_Beoordeling_&_Uitvoering.py",title="Beoordeling & Uitvoering",  icon="✅")

menu = {"Workflow": [home, overview, execu]}

if role == "beheerder":
    admin_a = st.Page("views_admin/A_Risicoklassen.py", title="Beheer • Risicoklassen",    icon="⚙️")
    menu["Beheer (alleen admin)"] = [admin_a]

pg = st.navigation(menu)
pg.run()
