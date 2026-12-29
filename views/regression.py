import pandas as pd
import streamlit as st

import registry
import ui

ui.page_header("Multiple Regression",
               "Linear models that estimate a price as a weighted sum of "
               "vehicle features.")

left, right = st.columns([1.25, 1], gap="large")
with left:
    ui.section_title("How it works")
    st.markdown(
        "**Multiple linear regression** gives every input (age, mileage, "
        "engine size and so on) one coefficient, then adds the weighted "
        "inputs together to form the price estimate. The coefficients are "
        "chosen to make the estimates as close as possible to the real "
        "prices in the training data.")
    st.code("log(price) = b0 + b1 x age + b2 x mileage + b3 x engine size "
            "+ ... + category effects", language="text")
    st.markdown(
        "**Ridge regression** is the same model with a penalty that "
        "shrinks very large coefficients, which keeps the model stable "
        "when inputs overlap.")
with right:
    ui.info_card("Strengths and limits", [
        ("Strength", "Simple, fast and easy to explain"),
        ("Strength", "A useful baseline for judging other models"),
        ("Limit", "Assumes smooth, additive relationships"),
        ("Limit", "Misses interactions between inputs"),
        ("Limit", "Can predict negative prices on raw-price targets"),
    ])

rows, gaps, missing = [], [], []
for name, info in registry.COUNTRIES.items():
    df = registry.load_results(info["code"])
    if df is None:
        continue
    reg = df[df["Type"] == "Multiple regression"]
    ens = df[df["Type"] == "Ensemble"]
    if reg.empty:
        missing.append(name)
        continue
    for _, r in reg.iterrows():
        rows.append({"Country": name, "Model": r["Model"],
                     "MAE": f"{r['MAE']:,.0f}", "RMSE": f"{r['RMSE']:,.0f}",
                     "R-squared": f"{r['R2']:.3f}", "Notes": r["Notes"]})
    if not ens.empty:
        cut = (1 - ens["MAE"].min() / reg["MAE"].min()) * 100
        gaps.append((name, cut, reg["R2"].max(), ens["R2"].max()))

ui.section_title("Results by country")
if rows:
    st.dataframe(pd.DataFrame(rows), hide_index=True)
else:
    ui.empty_state("No regression results yet",
                   "Results appear here once a regression model has been "
                   "trained and saved for a country.")
if missing:
    ui.note("Multiple regression has not been run yet for: "
            + ", ".join(missing) + ".")

if gaps:
    ui.section_title("Regression versus ensembles")
    cols = st.columns(len(gaps), gap="medium")
    for col, (name, cut, r2_reg, r2_ens) in zip(cols, gaps):
        with col:
            ui.stat_card(name, f"{cut:.0f}% lower error",
                         f"R-squared {r2_reg:.3f} to {r2_ens:.3f} with the "
                         "best ensemble")
    ui.note("Error is the mean absolute error (MAE) of the best ensemble "
            "compared with the best regression model for the same country.")

ui.footer()
