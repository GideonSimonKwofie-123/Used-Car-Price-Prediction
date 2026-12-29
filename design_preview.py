
import streamlit as st

# =====================================================
# USED CAR PREDICT - APPLICATION FOUNDATION
# =====================================================

st.set_page_config(
    page_title="UsedCarPredict | Intelligent Vehicle Valuation",
    page_icon="🚘",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- COLOUR THEME ----------------

NAVY = "#102D50"
GOLD = "#E6BD32"
BLUE = "#2462B4"
TEAL = "#39C6C8"
LIGHT = "#F3F5F8"

# ---------------- SESSION STATE ----------------

if "app_started" not in st.session_state:
    st.session_state.app_started = False

if "active_section" not in st.session_state:
    st.session_state.active_section = "Project Overview"

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F3F5F8;
    color: #102D50;
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

.brand {
    font-size: 27px;
    font-weight: 800;
    color: #102D50;
    letter-spacing: -1px;
}

.brand-sub {
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    color: #71849A;
}

.hero {
    background: linear-gradient(115deg, #102D50 0%, #1D4775 65%, #2462B4 100%);
    padding: 55px 48px;
    border-radius: 20px;
    color: white;
    min-height: 450px;
}

.hero-tag {
    color: #E6BD32;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 2.5px;
}

.hero-title {
    color: #FFFFFF;
    font-size: 49px;
    font-weight: 800;
    line-height: 1.15;
    letter-spacing: -2px;
    margin-top: 22px;
    margin-bottom: 15px;
}

.hero-subtitle {
    color: #E6BD32;
    font-size: 23px;
    font-weight: 600;
}

.hero-description {
    color: #E0E8F1;
    font-size: 16px;
    line-height: 1.9;
    margin-top: 20px;
}

.section-heading {
    color: #102D50;
    font-size: 27px;
    font-weight: 800;
}

.info-card {
    background: white;
    border: 1px solid #E2E8F0;
    padding: 23px;
    border-radius: 15px;
    min-height: 145px;
}

.info-title {
    color: #102D50;
    font-size: 17px;
    font-weight: 700;
}

.info-description {
    color: #718096;
    font-size: 13px;
    line-height: 1.7;
}

.sidebar-brand {
    color: white;
    font-size: 23px;
    font-weight: 800;
}

.sidebar-caption {
    color: #B9C9DA;
    font-size: 10px;
    letter-spacing: 2px;
}

[data-testid="stImage"] img {
    border-radius: 16px;
}

.stButton > button {
    background: #E6BD32;
    color: #102D50;
    border: none;
    border-radius: 9px;
    font-weight: 800;
    padding: 12px 20px;
}

.stButton > button:hover {
    background: #F2CF55;
    color: #102D50;
    border: none;
}

div[data-testid="stSidebar"] {
    background: #102D50;
}

div[data-testid="stSidebar"] * {
    color: white;
}

div[data-testid="stSidebar"] [data-testid="stRadio"] label {
    color: white;
}

hr {
    border-color: #DCE3EB;
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# SEVEN APPLICATION SECTIONS
# =====================================================

sections = [
    "Project Overview",
    "Data & Market Analysis",
    "Price Prediction",
    "Multiple Regression",
    "Ensemble Regressors",
    "Model Evaluation",
    "Methodology & Project Information"
]

section_descriptions = {
    "Project Overview":
        "Introduction, research objectives, problem statement and project scope.",

    "Data & Market Analysis":
        "Explore the datasets, vehicle characteristics, preprocessing and supported markets.",

    "Price Prediction":
        "Enter vehicle specifications and obtain an estimated used-car asking price.",

    "Multiple Regression":
        "Explore the Multiple Linear Regression approach and its predictive results.",

    "Ensemble Regressors":
        "Explore ensemble learning algorithms, including Random Forest, Extra Trees and Gradient Boosting.",

    "Model Evaluation":
        "Compare model performance using MAE, RMSE, R-squared and other evaluation tools.",

    "Methodology & Project Information":
        "Research workflow, system architecture, limitations and future improvements."
}


# =====================================================
# LANDING PAGE
# =====================================================

if not st.session_state.app_started:

    # Top navigation
    nav1, nav2, nav3 = st.columns([3, 1, 1])

    with nav1:
        st.markdown("""
        <div class="brand">🚘 UsedCarPredict</div>
        <div class="brand-sub">INTELLIGENT VEHICLE VALUATION</div>
        """, unsafe_allow_html=True)

    with nav2:
        st.write("")

    with nav3:
        st.write("")

    st.divider()

    # Hero section
    left, right = st.columns([1.05, 1], gap="large")

    with left:
        st.markdown("""
        <div class="hero">
            <div class="hero-tag">MACHINE LEARNING • AUTOMOTIVE ANALYTICS</div>

            <div class="hero-title">
                Predicting the value of your next car.
            </div>

            <div class="hero-subtitle">
                Intelligence. Accuracy. Innovation.
            </div>

            <div class="hero-description">
                Predictive Modeling of Used Car Prices Using
                Multiple Regression and Ensemble Regressors.

                <br><br>

                Explore data-driven vehicle valuation across
                multiple automotive markets.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.write("")

        if st.button("Launch Application  →", use_container_width=True):
            st.session_state.app_started = True
            st.rerun()

    with right:
        st.image(
            "https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?auto=format&fit=crop&w=1400&q=90",
            use_container_width=True
        )

        st.caption(
            "Smarter insights for the modern automotive market."
        )

    st.write("")
    st.divider()

    st.markdown(
        '<div class="section-heading">Explore the project</div>',
        unsafe_allow_html=True
    )

    st.write(
        "A machine-learning research project focused on "
        "understanding and predicting used-car prices."
    )

    c1, c2, c3 = st.columns(3)

    cards = [
        ("📊", "Data-driven analysis",
         "Investigating vehicle datasets and important pricing factors."),
        ("🤖", "Machine learning",
         "Applying multiple regression and ensemble algorithms."),
        ("📈", "Model evaluation",
         "Comparing predictive performance using statistical metrics.")
    ]

    for col, card in zip([c1, c2, c3], cards):
        with col:
            st.markdown(f"""
            <div class="info-card">
                <div style="font-size:27px">{card[0]}</div>
                <div class="info-title">{card[1]}</div>
                <div class="info-description">{card[2]}</div>
            </div>
            """, unsafe_allow_html=True)


# =====================================================
# MAIN APPLICATION DASHBOARD
# =====================================================

else:

    with st.sidebar:
        st.markdown(
            '<div class="sidebar-brand">🚘 UsedCarPredict</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="sidebar-caption">VEHICLE VALUATION SYSTEM</div>',
            unsafe_allow_html=True
        )

        st.divider()

        st.markdown("### APPLICATION MENU")

        selected_section = st.radio(
            "Navigate",
            sections,
            index=sections.index(st.session_state.active_section),
            label_visibility="collapsed"
        )

        st.session_state.active_section = selected_section

        st.divider()

        st.caption("RESEARCH PROJECT")
        st.caption("Multiple Regression & Ensemble Regressors")

        if st.button("← Back to Home", use_container_width=True):
            st.session_state.app_started = False
            st.rerun()

    # Dashboard header
    st.markdown(
        '<div class="brand">UsedCarPredict</div>',
        unsafe_allow_html=True
    )

    st.caption("INTELLIGENT VEHICLE VALUATION PLATFORM")

    st.divider()

    current_section = st.session_state.active_section

    st.markdown(
        f'<div class="section-heading">{current_section}</div>',
        unsafe_allow_html=True
    )

    st.write(section_descriptions[current_section])

    # Section placeholders
    st.info(
        "This section is being prepared. Its actual content, "
        "datasets, charts and model results will be connected "
        "in the next implementation stages."
    )

    if current_section == "Project Overview":
        st.subheader("Research project")

        st.markdown("""
        **Predictive Modeling of Used Car Prices Using
        Multiple Regression and Ensemble Regressors**

        This project investigates how machine-learning regression
        techniques can be applied to estimate used-car asking prices
        using vehicle characteristics and market data.
        """)

        st.subheader("Research focus")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("""
            <div class="info-card">
                <div class="info-title">Data analysis</div>
                <div class="info-description">
                    Dataset collection, cleaning and preparation.
                </div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("""
            <div class="info-card">
                <div class="info-title">Predictive modelling</div>
                <div class="info-description">
                    Multiple regression and ensemble algorithms.
                </div>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown("""
            <div class="info-card">
                <div class="info-title">Performance evaluation</div>
                <div class="info-description">
                    Measuring and comparing predictive performance.
                </div>
            </div>
            """, unsafe_allow_html=True)

    else:
        st.markdown(
            f"### {current_section}"
        )

        st.write(
            "The content and interactive features for this section "
            "will be implemented in its dedicated development stage."
        )

    st.divider()

    st.caption(
        "UsedCarPredict | Academic Machine Learning Research Project"
    )
