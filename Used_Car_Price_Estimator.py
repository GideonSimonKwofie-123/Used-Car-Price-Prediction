import streamlit as st

import landing
import ui

ui.configure()

if not st.session_state.get("entered", False):
    landing.render()
    st.stop()


def _leave():
    st.session_state["entered"] = False


PAGES = [
    st.Page("views/overview.py", title="Project Overview",
            icon=":material/dashboard:", url_path="overview", default=True),
    st.Page("views/data_market.py", title="Data & Market Analysis",
            icon=":material/database:", url_path="data-market"),
    st.Page("views/estimator.py", title="Price Prediction",
            icon=":material/directions_car:", url_path="price-prediction"),
    st.Page("views/regression.py", title="Multiple Regression",
            icon=":material/show_chart:", url_path="multiple-regression"),
    st.Page("views/ensemble.py", title="Ensemble Regressors",
            icon=":material/account_tree:", url_path="ensemble-regressors"),
    st.Page("views/evaluation.py", title="Model Evaluation",
            icon=":material/monitoring:", url_path="model-evaluation"),
    st.Page("views/methodology.py", title="Methodology & Information",
            icon=":material/menu_book:", url_path="methodology"),
]

try:
    navigation = st.navigation(PAGES, position="hidden")
    custom_menu = True
except Exception:
    navigation = st.navigation(PAGES)
    custom_menu = False

ui.html_block("""<style>
.st-key-home_btn button {background: rgba(255,255,255,0.08); border: 1px solid rgba(255,255,255,0.25); border-radius: 10px;}
.st-key-home_btn button:hover {background: rgba(45,196,206,0.18); border-color: #2DC4CE;}
</style>""")

with st.sidebar:
    if custom_menu:
        ui.sidebar_brand()
        ui.sidebar_label("Project navigation")
        for page in PAGES:
            st.page_link(page)
    with ui.keyed("home_btn"):
        st.button("← Welcome page", key="home_btn_inner", on_click=_leave)
    ui.sidebar_footer()

navigation.run()
