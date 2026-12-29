import streamlit as st

import registry
import ui

live = [n for n, i in registry.COUNTRIES.items() if i["status"] == "Live"]
r2_values = []
for name in live:
    sel = registry.selected_result(registry.COUNTRIES[name]["code"])
    if sel is not None:
        r2_values.append(float(sel["R2"]))
best_r2 = f"{max(r2_values):.3f}" if r2_values else "n/a"
pending = len(registry.COUNTRIES) - len(live)

ui.hero(
    "Machine learning project · " + ui.GROUP_NAME,
    ui.APP_NAME,
    "Predictive modeling of used-car prices using multiple regression and "
    "ensemble regressors, trained on real listings from several countries.",
    stats=[
        (str(len(live)), "countries with a live model"),
        ("901,785", "listings in the live models"),
        (best_r2, "highest R-squared achieved"),
        (str(len(registry.COUNTRIES)), "countries covered"),
    ],
)

with ui.keyed("cta"):
    st.page_link("views/estimator.py", label="Open the price estimator",
                 icon=":material/directions_car:")

ui.section_title("Countries")
names = list(registry.COUNTRIES.keys())
for start in range(0, len(names), 2):
    cols = st.columns(2, gap="large")
    for col, name in zip(cols, names[start:start + 2]):
        info = registry.COUNTRIES[name]
        rows = [("Data", info["records"]), ("Model", info["final_model"])]
        sel = registry.selected_result(info["code"])
        if sel is not None:
            rows.append(("R-squared", f"{sel['R2']:.3f}"))
        with col:
            ui.info_card(name, rows, badge=info["status"])

ui.section_title("What this project does")
c1, c2, c3 = st.columns(3, gap="large")
with c1:
    ui.tile("Predict", "Choose a country and describe a car to get an "
            "estimated price in that country's currency, with a likely range.")
with c2:
    ui.tile("Compare", "Multiple regression baselines and ensemble "
            "regressors are trained on the same data and compared fairly.")
with c3:
    ui.tile("Evaluate", "Every model is judged on held-out test data using "
            "MAE, RMSE and R-squared, with error breakdowns.")

ui.section_title("How it works")
ui.flow([
    ("Collect", "Public listings per country"),
    ("Clean", "Remove duplicates and impossible values"),
    ("Engineer", "Standardise features and encode categories"),
    ("Train", "Regression and ensemble models"),
    ("Evaluate", "Held-out test metrics"),
    ("Deploy", "Interactive estimator in this app"),
])

ui.footer()
