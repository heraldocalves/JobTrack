import streamlit as st

# ==========================================
# CONFIGURAÇÕES
# ==========================================

st.set_page_config(
    page_title="JobTrack",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# IDENTIDADE VISUAL
# ==========================================

st.markdown("""
<style>

/* ==========================================
   1. IDENTIDADE GLOBAL
========================================== */

:root {
    --bg-main: #F5F6F8;
    --bg-card: #FFFFFF;
    --bg-dark: #171717;

    --primary: #F28C28;
    --primary-hover: #D97716;

    --text-main: #202020;
    --text-secondary: #737373;

    --border: #E5E7EB;
}

/* Fundo */
.stApp {
    background-color: var(--bg-main);
}

/* Conteúdo principal */
[data-testid="stMain"] {
    background-color: var(--bg-main);
}

.block-container {
    max-width: 1500px;
    padding: 2.5rem 3rem 3rem 3rem;
}


/* ==========================================
   2. TIPOGRAFIA
========================================== */

/* Título principal */
[data-testid="stMain"] h1 {
    color: var(--text-main) !important;
    font-size: 32px !important;
    font-weight: 700 !important;
    letter-spacing: -0.8px;
}

/* ==========================================
   2. TIPOGRAFIA
========================================== */

/* Título principal */
[data-testid="stMain"] h1 {
    color: var(--text-main) !important;
    font-size: 32px !important;
    font-weight: 700 !important;
    letter-spacing: -0.8px;
}

/* Subtítulos */
[data-testid="stMain"] h2,
[data-testid="stMain"] h3,
[data-testid="stMain"] h4 {
    color: var(--text-main) !important;
    font-weight: 650 !important;
}

/* Parágrafos */
[data-testid="stMain"] p {
    color: #555555 !important;
}

/* Listas e itens */
[data-testid="stMain"] li,
[data-testid="stMain"] ul,
[data-testid="stMain"] ol {
    color: #555555 !important;
}

/* Textos secundários */
[data-testid="stMain"] label,
[data-testid="stMain"] small {
    color: #737373 !important;
}

/* Textos em destaque */
[data-testid="stMain"] strong,
[data-testid="stMain"] b {
    color: #202020 !important;
}

/* Textos */
[data-testid="stMain"] p,
[data-testid="stMain"] label {
    color: var(--text-secondary) !important;
}


/* ==========================================
   3. SIDEBAR
========================================== */

[data-testid="stSidebar"] {
    background-color: var(--bg-dark);
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 9px 12px;
    border-radius: 8px;
    font-size: 14px;
}

/* ==========================================
   4. CARDS
========================================== */

[data-testid="stMetric"] {
    background-color: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 22px;
    box-shadow: 0 2px 6px rgba(0, 0, 0, 0.03);
}

/* Nome do indicador */
[data-testid="stMetricLabel"] {
    color: var(--text-secondary) !important;
    font-size: 14px !important;
    font-weight: 500 !important;
}

/* Número */
[data-testid="stMetricValue"] {
    color: var(--text-main) !important;
    font-size: 30px !important;
    font-weight: 700 !important;
}

/* Primeiro indicador */
div[data-testid="stHorizontalBlock"] > div:first-child [data-testid="stMetric"] {
    background-color: var(--bg-dark);
    border: none;
}

/* Texto do primeiro indicador */
div[data-testid="stHorizontalBlock"] > div:first-child [data-testid="stMetricLabel"],
div[data-testid="stHorizontalBlock"] > div:first-child [data-testid="stMetricValue"] {
    color: #FFFFFF !important;
}


/* ==========================================
   5. CONTAINERS
========================================== */

[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 12px;
}


/* ==========================================
   6. BOTÕES
========================================== */

.stButton > button {
    background-color: var(--primary);
    color: #FFFFFF !important;
    border: none;
    border-radius: 8px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: var(--primary-hover);
    color: #FFFFFF !important;
}


/* ==========================================
   7. TABELAS
========================================== */

[data-testid="stDataFrame"] {
    background-color: #FFFFFF;
    border-radius: 10px;
}


/* ==========================================
   8. CABEÇALHO DO STREAMLIT
========================================== */

[data-testid="stHeader"] {
    background-color: transparent;
}


/* ==========================================
   9. DIVISORES
========================================== */

[data-testid="stMain"] hr {
    border-color: var(--border);
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("""
        <h1 style="
            color: #F28C28;
            font-size: 30px;
            margin-bottom: 0px;
        ">
            JobTrack
        </h1>

        <p style="
            color: #AAAAAA;
            font-size: 13px;
            margin-top: 0px;
        ">
            Gestão de oportunidades
        </p>

        <hr style="border-color: #444444;">
    """, unsafe_allow_html=True)

    st.markdown(
        "<p style='color:#999999; font-size:11px;'>MENU PRINCIPAL</p>",
        unsafe_allow_html=True
    )

    pagina = st.radio(
        "Navegação",
        [
            "📊  Visão geral",
            "🔎  Buscador de vagas",
            "💼  Banco de vagas",
            "📁  Candidaturas",
            "📄  Currículos"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown(
        "<p style='color:#AAAAAA;'>⚙️ Configurações</p>",
        unsafe_allow_html=True
    )


# ==========================================
# NAVEGAÇÃO
# ==========================================

if "Visão geral" in pagina:

    from interface.dashboard import exibir_dashboard

    exibir_dashboard()

elif "Buscador de vagas" in pagina:
    from interface.buscador import exibir_buscador
    exibir_buscador()

elif "Banco de vagas" in pagina:
    from interface.banco_vagas import exibir_banco_vagas
    exibir_banco_vagas()

elif "Candidaturas" in pagina:
    from interface.candidaturas import exibir_candidaturas
    exibir_candidaturas()
    
elif "Currículos" in pagina:
    from interface.curriculos import exibir_curriculos
    exibir_curriculos()