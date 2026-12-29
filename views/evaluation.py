import streamlit as st

import registry
import ui

ui.page_header("Model Evaluation",
               "How each model performed on held-out test data the models "
               "never saw during training.")
ui.note("MAE and RMSE are in each country's own currency, so they cannot "
        "be compared across countries. R-squared can be compared.")

name = ui.pick("Country", list(registry.COUNTRIES.keys()), "United States",
               key="eval_country")
info = registry.COUNTRIES[name]
code = info["code"]
results = registry.load_results(code)

if results is None:
    ui.empty_state("No evaluation results yet",
                   f"{name} has no model results to report at this stage.")
else:
    best = results.sort_values("MAE").iloc[0]
    k1, k2, k3, k4 = st.columns(4, gap="medium")
    with k1:
        ui.stat_card("Lowest error", best["Model"], best["Type"])
    with k2:
        ui.stat_card("MAE", f"{best['MAE']:,.0f}", info["currency"])
    with k3:
        ui.stat_card("RMSE", f"{best['RMSE']:,.0f}", info["currency"])
    with k4:
        ui.stat_card("R-squared", f"{best['R2']:.3f}", "higher is better")

    ui.section_title("Model comparison")
    left, right = st.columns(2, gap="large")
    with left:
        ui.card_title("Mean absolute error (lower is better)")
        ui.bar_h(results, "Model", "MAE", "MAE", sort="x")
    with right:
        ui.card_title("R-squared (higher is better)")
        ui.bar_h(results, "Model", "R2", "R-squared", color=ui.GOLD,
                 sort="-x", fmt=".3f")

    show = results.copy()
    show["MAE"] = show["MAE"].map(lambda v: f"{v:,.0f}")
    show["RMSE"] = show["RMSE"].map(lambda v: f"{v:,.0f}")
    show["R2"] = show["R2"].map(lambda v: f"{v:.3f}")
    st.dataframe(show.rename(columns={"R2": "R-squared"}), hide_index=True)

    accuracy = registry.load_table(code, "accuracy")
    if accuracy is not None:
        ui.section_title("How close are the estimates?")
        cols = st.columns(len(accuracy), gap="medium")
        for col, (_, row) in zip(cols, accuracy.iterrows()):
            with col:
                ui.stat_card(row["Metric"], row["Value"])

    by_price = registry.load_table(code, "error_by_price_band")
    by_mileage = registry.load_table(code, "error_by_mileage_band")
    if by_price is not None or by_mileage is not None:
        ui.section_title("Where the model is more or less accurate")
        left, right = st.columns(2, gap="large")
        with left:
            if by_price is not None:
                ui.card_title("Median % error by price band")
                ui.bar_v(by_price, "Band", "Median % error", "% error",
                         order=list(by_price["Band"]), fmt=".1f")
        with right:
            if by_mileage is not None:
                ui.card_title("Median % error by mileage band")
                ui.bar_v(by_mileage, "Band", "Median % error", "% error",
                         color=ui.GOLD, order=list(by_mileage["Band"]),
                         fmt=".1f")

    importance = registry.load_table(code, "feature_importance")
    if importance is not None:
        ui.section_title("Which inputs matter most")
        ui.card_title(importance["Method"].iloc[0])
        ui.bar_h(importance, "Feature", "Importance", "Importance",
                 sort="-x", fmt=".3f")

with st.expander("What do these metrics mean?"):
    st.markdown(
        "- **MAE** (mean absolute error): the average size of a prediction "
        "error, in the country's currency.\n"
        "- **RMSE**: like MAE, but it penalises large errors more.\n"
        "- **R-squared**: the share of the variation in prices that the "
        "model explains. 1.0 is perfect, and 0 is no better than always "
        "guessing the average.\n"
        "- **Within 10% or 20%**: the share of test cars whose estimate "
        "was that close to the listed price.")

ui.footer()
