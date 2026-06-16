import pandas as pd
from sqlalchemy import create_engine
import streamlit as st
from streamlit_option_menu import option_menu

# =========================
# CONFIG PAGE
# =========================
st.set_page_config(
    page_title="LEONI Smart System",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================
# SESSION
# =========================
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# =========================
# DB CONNECTION
# =========================
engine = create_engine(
    "mysql+mysqlconnector://root:ton_mot_de_passe@localhost:3306/pfe_db"
)

df = pd.read_sql("SELECT * FROM prediction_machine", engine)

# =========================
# GLOBAL CSS — DARK INDUSTRIAL THEME
# =========================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;600&display=swap');

/* ─── ROOT TOKENS ────────────────────────────────── */
:root {
    --bg-base:      #0A1628;
    --bg-card:      #162035;
    --bg-card-alt:  #1C2A42;
    --accent-blue:  #1E6FD9;
    --accent-amber: #F59E0B;
    --accent-green: #10B981;
    --accent-red:   #EF4444;
    --text-primary: #F0F4FF;
    --text-muted:   #8A9BB8;
    --border:       #243352;
    --glow:         rgba(30,111,217,0.25);
}

/* ─── BASE ───────────────────────────────────────── */
.stApp {
    background-color: var(--bg-base) !important;
    font-family: 'Inter', sans-serif;
    color: var(--text-primary);
}

.block-container {
    padding: 1.5rem 2.5rem !important;
    max-width: 1400px !important;
}

/* ─── HIDE STREAMLIT DEFAULTS ────────────────────── */
#MainMenu, footer, header { visibility: hidden; }
.css-18e3th9 { padding-top: 0 !important; }

/* ─── SCROLLBAR ──────────────────────────────────── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: var(--bg-base); }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 3px; }

/* ─── TOP HEADER BAND ────────────────────────────── */
.leoni-header {
    background: linear-gradient(135deg, #0A1628 0%, #162035 50%, #0A1628 100%);
    border-bottom: 2px solid var(--accent-blue);
    padding: 18px 32px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin: -1.5rem -2.5rem 1.5rem -2.5rem;
    position: relative;
    overflow: hidden;
}

.leoni-header::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    background: repeating-linear-gradient(
        90deg,
        transparent,
        transparent 60px,
        rgba(30,111,217,0.04) 60px,
        rgba(30,111,217,0.04) 61px
    );
    pointer-events: none;
}

.leoni-logo-text {
    font-size: 1.6rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    color: var(--text-primary);
}

.leoni-logo-text span {
    color: var(--accent-blue);
}

.leoni-tagline {
    font-size: 0.72rem;
    color: var(--text-muted);
    letter-spacing: 0.25em;
    text-transform: uppercase;
    margin-top: 2px;
}

.header-right {
    display: flex;
    align-items: center;
    gap: 20px;
}

.status-badge {
    background: rgba(16,185,129,0.15);
    border: 1px solid var(--accent-green);
    color: var(--accent-green);
    padding: 4px 14px;
    border-radius: 20px;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.08em;
}

.status-badge.warning {
    background: rgba(245,158,11,0.15);
    border-color: var(--accent-amber);
    color: var(--accent-amber);
}

/* ─── CABLE SVG DIVIDER ──────────────────────────── */
.cable-divider {
    width: 100%;
    margin: 1rem 0;
    opacity: 0.4;
}

/* ─── NAV MENU OVERRIDES ─────────────────────────── */
nav[data-testid="stHorizontalBlock"] { background: transparent; }

div[data-testid="stHorizontalBlock"] > div {
    background: transparent !important;
}

/* option_menu container */
.nav-container {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 6px;
    margin-bottom: 1.5rem;
}

/* ─── KPI CARD ───────────────────────────────────── */
.kpi-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 22px 24px;
    position: relative;
    overflow: hidden;
    transition: transform 0.2s, box-shadow 0.2s;
}

.kpi-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 32px var(--glow);
}

.kpi-card::after {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    border-radius: 14px 14px 0 0;
}

.kpi-card.blue::after  { background: var(--accent-blue); }
.kpi-card.amber::after { background: var(--accent-amber); }
.kpi-card.green::after { background: var(--accent-green); }
.kpi-card.red::after   { background: var(--accent-red); }

.kpi-icon {
    font-size: 2rem;
    margin-bottom: 10px;
    display: block;
}

.kpi-value {
    font-size: 2.1rem;
    font-weight: 700;
    color: var(--text-primary);
    font-family: 'JetBrains Mono', monospace;
    line-height: 1;
}

.kpi-label {
    font-size: 0.78rem;
    color: var(--text-muted);
    text-transform: uppercase;
    letter-spacing: 0.12em;
    margin-top: 6px;
}

.kpi-delta {
    font-size: 0.82rem;
    font-weight: 600;
    margin-top: 8px;
}

.kpi-delta.up   { color: var(--accent-green); }
.kpi-delta.down { color: var(--accent-red); }
.kpi-delta.warn { color: var(--accent-amber); }

/* ─── SECTION TITLE ──────────────────────────────── */
.section-title {
    font-size: 1.05rem;
    font-weight: 600;
    color: var(--text-primary);
    letter-spacing: 0.06em;
    text-transform: uppercase;
    margin: 1.6rem 0 1rem 0;
    display: flex;
    align-items: center;
    gap: 10px;
}

.section-title::after {
    content: '';
    flex: 1;
    height: 1px;
    background: var(--border);
    margin-left: 8px;
}

/* ─── DATA TABLE ─────────────────────────────────── */
.dataframe-wrapper {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 12px;
    overflow: hidden;
    padding: 0;
}

div[data-testid="stDataFrame"] {
    background: var(--bg-card) !important;
    border-radius: 12px !important;
    border: 1px solid var(--border) !important;
}

div[data-testid="stDataFrame"] table {
    background: transparent !important;
}

div[data-testid="stDataFrame"] th {
    background: var(--bg-card-alt) !important;
    color: var(--text-muted) !important;
    font-size: 0.75rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.1em !important;
    border-bottom: 1px solid var(--border) !important;
    font-family: 'Inter', sans-serif !important;
    padding: 12px 16px !important;
}

div[data-testid="stDataFrame"] td {
    color: var(--text-primary) !important;
    font-size: 0.88rem !important;
    font-family: 'JetBrains Mono', monospace !important;
    padding: 10px 16px !important;
    border-bottom: 1px solid rgba(36,51,82,0.5) !important;
}

/* ─── ALERT CARD ─────────────────────────────────── */
.alert-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-left: 4px solid var(--accent-red);
    border-radius: 0 12px 12px 0;
    padding: 16px 20px;
    margin-bottom: 10px;
    display: flex;
    align-items: flex-start;
    gap: 16px;
    transition: background 0.2s;
}

.alert-card:hover { background: var(--bg-card-alt); }

.alert-card.warn {
    border-left-color: var(--accent-amber);
}

.alert-icon { font-size: 1.4rem; margin-top: 2px; }

.alert-machine {
    font-size: 0.95rem;
    font-weight: 600;
    color: var(--text-primary);
    font-family: 'JetBrains Mono', monospace;
}

.alert-meta {
    font-size: 0.8rem;
    color: var(--text-muted);
    margin-top: 4px;
    display: flex;
    gap: 16px;
}

.alert-badge {
    background: rgba(239,68,68,0.15);
    border: 1px solid var(--accent-red);
    color: var(--accent-red);
    padding: 2px 10px;
    border-radius: 4px;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    margin-left: auto;
    align-self: center;
    white-space: nowrap;
}

/* ─── SELECT BOX ─────────────────────────────────── */
div[data-testid="stSelectbox"] > div > div {
    background: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text-primary) !important;
}

/* ─── INPUTS ─────────────────────────────────────── */
input[type="text"], input[type="password"] {
    background: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    color: var(--text-primary) !important;
    font-family: 'Inter', sans-serif !important;
}

/* ─── BUTTON ─────────────────────────────────────── */
.stButton > button {
    background: var(--accent-blue) !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    letter-spacing: 0.05em !important;
    padding: 10px 28px !important;
    transition: opacity 0.2s, transform 0.15s !important;
}

.stButton > button:hover {
    opacity: 0.88 !important;
    transform: translateY(-1px) !important;
}

/* ─── INFO / ERROR BOXES ─────────────────────────── */
div[data-testid="stInfo"] {
    background: rgba(30,111,217,0.12) !important;
    border: 1px solid var(--accent-blue) !important;
    border-radius: 10px !important;
    color: var(--text-primary) !important;
}

div[data-testid="stAlert"] {
    background: rgba(239,68,68,0.12) !important;
    border: 1px solid var(--accent-red) !important;
    border-radius: 10px !important;
    color: var(--text-primary) !important;
}

/* ─── METRIC OVERRIDE ────────────────────────────── */
div[data-testid="stMetric"] {
    background: var(--bg-card) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    padding: 18px 22px !important;
}

div[data-testid="stMetricLabel"] {
    color: var(--text-muted) !important;
    font-size: 0.78rem !important;
    text-transform: uppercase !important;
    letter-spacing: 0.1em !important;
}

div[data-testid="stMetricValue"] {
    color: var(--text-primary) !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-weight: 700 !important;
}

/* ─── HORIZONTAL RULE ────────────────────────────── */
hr { border-color: var(--border) !important; opacity: 0.5 !important; }

/* ─── MARKDOWN TEXT ──────────────────────────────── */
p, li { color: var(--text-muted) !important; }
h1, h2, h3, h4 { color: var(--text-primary) !important; font-family: 'Inter', sans-serif !important; }

/* ─── LOGIN PAGE ─────────────────────────────────── */
.login-wrap {
    max-width: 420px;
    margin: 6vh auto;
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 18px;
    padding: 42px 40px;
    box-shadow: 0 20px 60px rgba(0,0,0,0.5);
}

.login-logo {
    text-align: center;
    margin-bottom: 30px;
}

.login-logo-title {
    font-size: 2rem;
    font-weight: 700;
    letter-spacing: 0.14em;
    color: var(--text-primary);
}

.login-logo-title span { color: var(--accent-blue); }

.login-subtitle {
    font-size: 0.75rem;
    color: var(--text-muted);
    letter-spacing: 0.2em;
    text-transform: uppercase;
    margin-top: 4px;
}

/* ─── MACHINE CARD ───────────────────────────────── */
.machine-header {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 20px 24px;
    display: flex;
    align-items: center;
    gap: 18px;
    margin-bottom: 1.2rem;
}

.machine-id {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.4rem;
    font-weight: 700;
    color: var(--accent-blue);
}

.machine-meta {
    font-size: 0.8rem;
    color: var(--text-muted);
    margin-top: 3px;
}

/* ─── PROGRESS BAR ───────────────────────────────── */
.risk-bar-wrap {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 18px 22px;
    margin-bottom: 10px;
}

.risk-bar-label {
    font-size: 0.82rem;
    color: var(--text-muted);
    margin-bottom: 8px;
    display: flex;
    justify-content: space-between;
}

.risk-bar-track {
    background: var(--bg-base);
    border-radius: 4px;
    height: 8px;
    overflow: hidden;
}

.risk-bar-fill {
    height: 100%;
    border-radius: 4px;
    transition: width 0.6s ease;
}

.risk-bar-fill.high   { background: var(--accent-red);   }
.risk-bar-fill.medium { background: var(--accent-amber);  }
.risk-bar-fill.low    { background: var(--accent-green);  }

</style>
""", unsafe_allow_html=True)


# ─── SVG ASSETS ────────────────────────────────────────────────────────────
CABLE_SVG = """
<svg class="cable-divider" viewBox="0 0 1200 20" xmlns="http://www.w3.org/2000/svg">
  <path d="M0,10 Q150,2 300,10 Q450,18 600,10 Q750,2 900,10 Q1050,18 1200,10"
        stroke="#1E6FD9" stroke-width="1.5" fill="none" opacity="0.6"/>
  <path d="M0,10 Q150,18 300,10 Q450,2 600,10 Q750,18 900,10 Q1050,2 1200,10"
        stroke="#F59E0B" stroke-width="0.8" fill="none" opacity="0.3"/>
  <circle cx="300"  cy="10" r="3" fill="#1E6FD9" opacity="0.8"/>
  <circle cx="600"  cy="10" r="3" fill="#1E6FD9" opacity="0.8"/>
  <circle cx="900"  cy="10" r="3" fill="#1E6FD9" opacity="0.8"/>
</svg>
"""

HEADER_SVG_BG = """
<svg width="260" height="54" viewBox="0 0 260 54" xmlns="http://www.w3.org/2000/svg">
  <!-- Wire harness icon -->
  <line x1="10" y1="27" x2="60" y2="27" stroke="#1E6FD9" stroke-width="3" stroke-linecap="round"/>
  <line x1="60" y1="27" x2="80" y2="14" stroke="#1E6FD9" stroke-width="2" stroke-linecap="round"/>
  <line x1="60" y1="27" x2="80" y2="27" stroke="#F59E0B" stroke-width="2" stroke-linecap="round"/>
  <line x1="60" y1="27" x2="80" y2="40" stroke="#10B981" stroke-width="2" stroke-linecap="round"/>
  <circle cx="60" cy="27" r="5" fill="#162035" stroke="#1E6FD9" stroke-width="2"/>
  <circle cx="80" cy="14" r="4" fill="#1E6FD9"/>
  <circle cx="80" cy="27" r="4" fill="#F59E0B"/>
  <circle cx="80" cy="40" r="4" fill="#10B981"/>
  <!-- connector plug -->
  <rect x="4" y="22" width="10" height="10" rx="2" fill="#1E6FD9" opacity="0.8"/>
</svg>
"""


# ─── HELPER: render KPI card ────────────────────────────────────────────────
def kpi(icon, value, label, delta=None, delta_type="up", color="blue"):
    delta_html = ""
    if delta:
        arrows = {"up": "▲", "down": "▼", "warn": "⚠"}
        delta_html = f'<div class="kpi-delta {delta_type}">{arrows.get(delta_type,"")}&nbsp;{delta}</div>'
    st.markdown(f"""
    <div class="kpi-card {color}">
        <span class="kpi-icon">{icon}</span>
        <div class="kpi-value">{value}</div>
        <div class="kpi-label">{label}</div>
        {delta_html}
    </div>
    """, unsafe_allow_html=True)


# ─── HELPER: section title ──────────────────────────────────────────────────
def section(title):
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)


# ─── HELPER: global header ──────────────────────────────────────────────────
def render_header(name="", role=""):
    right_html = ""
    if name:
        right_html = f"""
        <div class="header-right">
            <span class="status-badge">● SYSTEM ONLINE</span>
            <div style="text-align:right;">
                <div style="font-size:0.85rem;font-weight:600;color:#F0F4FF;">{name}</div>
                <div style="font-size:0.72rem;color:#8A9BB8;letter-spacing:0.1em;">{role.upper()}</div>
            </div>
        </div>
        """
    st.markdown(f"""
    <div class="leoni-header">
        <div style="display:flex;align-items:center;gap:18px;">
            {HEADER_SVG_BG}
            <div>
                <div class="leoni-logo-text">LEO<span>NI</span></div>
                <div class="leoni-tagline">Smart Industrial AI Platform</div>
            </div>
        </div>
        {right_html}
    </div>
    """, unsafe_allow_html=True)


# ─── RISK BADGE ─────────────────────────────────────────────────────────────
def risk_badge(level):
    colors = {"High": "#EF4444", "Medium": "#F59E0B", "Low": "#10B981"}
    c = colors.get(level, "#8A9BB8")
    return f'<span style="background:rgba(0,0,0,0.3);border:1px solid {c};color:{c};padding:2px 10px;border-radius:4px;font-size:0.75rem;font-weight:700;">{level.upper()}</span>'


# =========================
# LOGIN
# =========================
if not st.session_state.logged_in:

    render_header()

    st.markdown("""
    <div class="login-wrap">
        <div class="login-logo">
            <div class="login-logo-title">LEO<span>NI</span></div>
            <div class="login-subtitle">Automotive Wire Harness · Industrial AI</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Use columns to center inputs
    _, col, _ = st.columns([1, 1.6, 1])
    with col:
        st.markdown('<div style="background:var(--bg-card, #162035);border:1px solid #243352;border-radius:14px;padding:32px 28px;">', unsafe_allow_html=True)
        st.markdown("#### 🔐 Connexion")
        email = st.text_input("Email professionnel", placeholder="nom@leoni.com")
        password = st.text_input("Mot de passe", type="password", placeholder="••••••••")

        if st.button("Se connecter →", use_container_width=True):
            user = pd.read_sql(
                "SELECT * FROM users WHERE email=%s AND password=%s",
                engine,
                params=(email, password)
            )
            if len(user) > 0:
                st.session_state.logged_in = True
                st.session_state.name = user.iloc[0]["nom"]
                st.session_state.role = user.iloc[0]["role"]
                st.rerun()
            else:
                st.error("Email ou mot de passe incorrect.")
        st.markdown('</div>', unsafe_allow_html=True)

    st.stop()


# =========================
# HEADER (authenticated)
# =========================
render_header(st.session_state.name, st.session_state.role)

# =========================
# NAV MENU
# =========================
st.markdown('<div class="nav-container">', unsafe_allow_html=True)
selected = option_menu(
    menu_title=None,
    options=["Accueil", "Tableau de Bord", "Prédictions", "Machines", "Analytiques"],
    icons=["house-fill", "speedometer2", "cpu-fill", "gear-fill", "bar-chart-fill"],
    orientation="horizontal",
    styles={
        "container": {
            "padding": "4px 6px",
            "background-color": "transparent",
        },
        "icon": {"color": "#8A9BB8", "font-size": "15px"},
        "nav-link": {
            "font-size": "0.85rem",
            "font-weight": "500",
            "color": "#8A9BB8",
            "border-radius": "8px",
            "padding": "8px 18px",
            "letter-spacing": "0.04em",
        },
        "nav-link-selected": {
            "background-color": "#1E6FD9",
            "color": "#ffffff",
            "font-weight": "600",
        },
    }
)
st.markdown('</div>', unsafe_allow_html=True)


# =========================
# HOME
# =========================
if selected == "Accueil":

    section("Vue d'ensemble — Production en temps réel")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        kpi("⚡", "41 896", "Arrêts Totaux", "+12% ce mois", "up", "blue")
    with col2:
        kpi("⚠️", "18", "Machines Critiques", "Requiert attention", "warn", "amber")
    with col3:
        kpi("🔮", "126", "Prédictions Actives", "+8 nouvelles", "up", "green")
    with col4:
        kpi("🏭", str(df["Machine"].nunique()), "Machines Surveillées", delta=None, color="blue")

    st.markdown(CABLE_SVG, unsafe_allow_html=True)

    col_a, col_b = st.columns([1.6, 1])

    with col_a:
        section("📡 Répartition des risques par machine")
        counts = df["Machine"].value_counts().head(8)
        risk_counts = df[df["Risk_Level"] == "High"]["Machine"].value_counts()
        chart_df = pd.DataFrame({
            "Arrêts totaux": counts,
            "Risque élevé": risk_counts.reindex(counts.index, fill_value=0)
        })
        st.bar_chart(chart_df, color=["#1E6FD9", "#EF4444"])

    with col_b:
        section("🔴 Alertes Prioritaires")
        top_alerts = df[df["Risk_Level"] == "High"].head(5)
        for _, row in top_alerts.iterrows():
            st.markdown(f"""
            <div class="alert-card">
                <span class="alert-icon">⚠️</span>
                <div style="flex:1;">
                    <div class="alert-machine">{row['Machine']}</div>
                    <div class="alert-meta">
                        <span>Code: {row['Predicted_Stop_Code']}</span>
                        <span>📅 {row['Predicted_Date']}</span>
                    </div>
                </div>
                <span class="alert-badge">HIGH</span>
            </div>
            """, unsafe_allow_html=True)

    st.markdown(CABLE_SVG, unsafe_allow_html=True)
    st.info("🏭  LEONI Automotive — Plateforme de maintenance prédictive basée sur l'IA. Données actualisées en temps réel.")


# =========================
# DASHBOARD
# =========================
elif selected == "Tableau de Bord":

    section("📊 Tableau de Bord Opérationnel")

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        kpi("🔁", "41 896", "Arrêts Enregistrés", "+12%", "up", "blue")
    with col2:
        kpi("🟢", str(len(df[df["Risk_Level"] == "Low"])), "Risque Faible", color="green")
    with col3:
        kpi("🟠", str(len(df[df["Risk_Level"] == "Medium"])), "Risque Moyen", color="amber")
    with col4:
        kpi("🔴", str(len(df[df["Risk_Level"] == "High"])), "Risque Élevé", color="blue")

    st.markdown(CABLE_SVG, unsafe_allow_html=True)

    col_left, col_right = st.columns(2)

    with col_left:
        section("📈 Évolution des Prédictions")
        if "Predicted_Date" in df.columns:
            timeline = df.groupby("Predicted_Date").size().reset_index(name="count")
            timeline = timeline.sort_values("Predicted_Date")
            st.line_chart(timeline.set_index("Predicted_Date")["count"], color="#1E6FD9")

    with col_right:
        section("🏷️ Répartition Niveau de Risque")
        risk_dist = df["Risk_Level"].value_counts()
        for level in ["High", "Medium", "Low"]:
            count = risk_dist.get(level, 0)
            pct = round(count / len(df) * 100) if len(df) > 0 else 0
            css_class = {"High": "high", "Medium": "medium", "Low": "low"}.get(level, "low")
            st.markdown(f"""
            <div class="risk-bar-wrap">
                <div class="risk-bar-label">
                    <span>{level}</span>
                    <span style="font-family:'JetBrains Mono',monospace;color:#F0F4FF;font-weight:600;">{count} — {pct}%</span>
                </div>
                <div class="risk-bar-track">
                    <div class="risk-bar-fill {css_class}" style="width:{pct}%;"></div>
                </div>
            </div>
            """, unsafe_allow_html=True)


# =========================
# PREDICTIONS
# =========================
elif selected == "Prédictions":

    section("🔮 Table des Prédictions IA")

    col_f1, col_f2, col_f3 = st.columns([2, 2, 1])
    with col_f1:
        risk_filter = st.selectbox("Filtrer par Risque", ["Tous", "High", "Medium", "Low"])
    with col_f2:
        machine_filter = st.selectbox("Filtrer par Machine", ["Toutes"] + list(df["Machine"].unique()))
    with col_f3:
        st.markdown("<br>", unsafe_allow_html=True)
        st.metric("Total", len(df))

    filtered = df.copy()
    if risk_filter != "Tous":
        filtered = filtered[filtered["Risk_Level"] == risk_filter]
    if machine_filter != "Toutes":
        filtered = filtered[filtered["Machine"] == machine_filter]

    # Style Risk_Level column
    def highlight_risk(val):
        colors = {
            "High":   "color:#EF4444;font-weight:700;",
            "Medium": "color:#F59E0B;font-weight:700;",
            "Low":    "color:#10B981;font-weight:700;",
        }
        return colors.get(val, "")

    display_df = filtered[["Machine", "Predicted_Stop_Code", "Predicted_Date", "Risk_Level"]].copy()
    display_df.columns = ["Machine", "Code Arrêt Prédit", "Date Prédite", "Niveau de Risque"]

    st.dataframe(
        display_df.style.map(highlight_risk, subset=["Niveau de Risque"]),
        use_container_width=True,
        height=480
    )

    st.caption(f"🔢 {len(filtered)} prédictions affichées sur {len(df)} au total")


# =========================
# MACHINES
# =========================
elif selected == "Machines":

    section("⚙️ Analyse des Machines")

    machine = st.selectbox("Sélectionner une Machine", df["Machine"].unique())
    machine_df = df[df["Machine"] == machine]

    # Machine header card
    total  = len(machine_df)
    highs  = len(machine_df[machine_df["Risk_Level"] == "High"])
    last_d = machine_df["Predicted_Date"].max() if "Predicted_Date" in machine_df.columns else "—"

    st.markdown(f"""
    <div class="machine-header">
        <div style="font-size:2.4rem;">⚙️</div>
        <div>
            <div class="machine-id">{machine}</div>
            <div class="machine-meta">
                Dernière prédiction : {last_d} &nbsp;|&nbsp; {total} prédictions &nbsp;|&nbsp;
                <span style="color:#EF4444;font-weight:600;">{highs} HIGH RISK</span>
            </div>
        </div>
        <div style="margin-left:auto;display:flex;gap:12px;">
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1: kpi("📋", str(total),  "Prédictions", color="blue")
    with col2: kpi("🔴", str(highs),  "Risques Élevés", color="amber")
    with col3:
        codes = machine_df["Predicted_Stop_Code"].nunique() if "Predicted_Stop_Code" in machine_df.columns else "—"
        kpi("🔧", str(codes), "Codes Distincts", color="green")

    st.markdown(CABLE_SVG, unsafe_allow_html=True)

    section("📂 Données Détaillées")
    st.dataframe(
        machine_df.style.map(
            lambda v: "color:#EF4444;font-weight:700;" if v == "High"
                      else ("color:#F59E0B;font-weight:700;" if v == "Medium"
                      else ("color:#10B981;font-weight:700;" if v == "Low" else "")),
            subset=["Risk_Level"]
        ),
        use_container_width=True,
        height=400
    )


# =========================
# ANALYTICS
# =========================
elif selected == "Analytiques":

    section("📈 Analytiques & Alertes Intelligentes")

    high_risk = df[df["Risk_Level"] == "High"]
    medium_risk = df[df["Risk_Level"] == "Medium"]

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        kpi("📊", str(len(df)), "Total Prédictions", color="blue")
    with col2:
        kpi("🔴", str(len(high_risk)), "Risque Élevé", color="blue")
    with col3:
        kpi("🟠", str(len(medium_risk)), "Risque Moyen", color="amber")
    with col4:
        kpi("🏭", str(df["Machine"].nunique()), "Machines", color="green")

    st.markdown(CABLE_SVG, unsafe_allow_html=True)

    col_chart, col_top = st.columns([1.4, 1])

    with col_chart:
        section("🏭 Top 10 Machines par Volume d'Arrêts")
        st.bar_chart(df["Machine"].value_counts().head(10), color="#1E6FD9")

    with col_top:
        section("📋 Top Codes d'Arrêt")
        if "Predicted_Stop_Code" in df.columns:
            top_codes = df["Predicted_Stop_Code"].value_counts().head(6).reset_index()
            top_codes.columns = ["Code", "Occurrences"]
            st.dataframe(top_codes, use_container_width=True, hide_index=True)

    st.markdown(CABLE_SVG, unsafe_allow_html=True)
    section("🚨 Alertes Machines — Risque Élevé")

    if len(high_risk) == 0:
        st.success("✅ Aucune alerte critique en ce moment.")
    else:
        for i, (_, row) in enumerate(high_risk.iterrows()):
            card_class = "alert-card" if i % 2 == 0 else "alert-card warn"
            st.markdown(f"""
            <div class="{card_class}">
                <span class="alert-icon">🚨</span>
                <div style="flex:1;">
                    <div class="alert-machine">{row['Machine']}</div>
                    <div class="alert-meta">
                        <span>Code arrêt : <b style="color:#F0F4FF;">{row['Predicted_Stop_Code']}</b></span>
                        <span>📅 {row['Predicted_Date']}</span>
                    </div>
                </div>
                <span class="alert-badge">HIGH RISK</span>
            </div>
            """, unsafe_allow_html=True)
