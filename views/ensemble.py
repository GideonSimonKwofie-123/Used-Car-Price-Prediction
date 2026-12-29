import pandas as pd
import streamlit as st

import registry
import ui

ui.page_header("Ensemble Regressors",
               "Models that combine many small decision trees into one "
               "stronger predictor.")

ui.section_title("The algorithms")
algos = [
    ("Random Forest", "Trains many trees on random samples of the data "
     "and averages their predictions."),
    ("Extra Trees", "Like a random forest, but with randomly chosen split "
     "points. Faster, and often more stable."),
    ("Gradient Boosting", "Builds trees one after another, each correcting "
     "the errors of the trees before it."),
    ("CatBoost", "Boosting designed for categorical inputs such as brand "
     "and model, without one-hot encoding."),
    ("XGBoost", "A fast, regularised boosting library. Installed, and "
     "planned for the Morocco comparison."),
]
for start in range(0, len(algos), 3):
    cols = st.columns(3, gap="large")
    for col, (title, text) in zip(cols, algos[start:start + 3]):
        with col:
            ui.tile(title, text)

ui.section_title("Results")
name = ui.pick("Country", list(registry.COUNTRIES.keys()), "India",
               key="ens_country")
info = registry.COUNTRIES[name]
df = registry.load_results(info["code"])
ens = None if df is None else df[df["Type"] == "Ensemble"]

if ens is None or ens.empty:
    ui.empty_state(f"No ensemble results for {name} yet",
                   "Results appear here once ensemble models have been "
                   "trained for this country.")
else:
    best = ens.sort_values("MAE").iloc[0]
    k1, k2, k3 = st.columns(3, gap="medium")
    with k1:
        ui.stat_card("Lowest error", best["Model"])
    with k2:
        ui.stat_card("MAE", f"{best['MAE']:,.0f}", info["currency"])
    with k3:
        ui.stat_card("R-squared", f"{best['R2']:.3f}")

    ui.spacer(14)
    left, right = st.columns([1, 1.2], gap="large")
    with left:
        ui.card_title("Mean absolute error (lower is better)")
        ui.bar_h(ens, "Model", "MAE", "MAE", sort="x")
    with right:
        ui.card_title("All ensemble models")
        show = ens[["Model", "MAE", "RMSE", "R2", "Notes"]].copy()
        show["MAE"] = show["MAE"].map(lambda v: f"{v:,.0f}")
        show["RMSE"] = show["RMSE"].map(lambda v: f"{v:,.0f}")
        show["R2"] = show["R2"].map(lambda v: f"{v:.3f}")
        st.dataframe(show.rename(columns={"R2": "R-squared"}),
                     hide_index=True)

ui.note("Several of these results come from untuned first comparisons. "
        "Tuning usually changes the order, so read them as early indications.")
ui.footer()
