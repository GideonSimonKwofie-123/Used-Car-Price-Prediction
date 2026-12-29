import json
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st
from catboost import CatBoostRegressor, Pool

st.set_page_config(page_title="Used Car Price Estimator", page_icon="🚗",
                   layout="centered")

MODELS_DIR = Path(__file__).parent / "models" / "countries"

# Countries shown in the selector. Only those with a trained model are active.
COUNTRIES = {
    "Ghana": None,
    "India": None,
    "United States": "usa",
    "Germany": None,
    "Canada": None,
}

# What users see -> the value the model was trained on
TRANSMISSIONS = {
    "Automatic": "Automatic",
    "CVT": "CVT",
    "Manual": "Manual",
    "Dual-clutch automatic": "Dual-Clutch Automatic",
    "Automated manual": "Automated Manual",
    "Single-speed (most electric cars)": "Single-Speed",
    "Not sure": "Missing",
}
FUELS = ["Gasoline", "Diesel", "Hybrid", "Plug-In Hybrid", "Electric",
         "Flex Fuel", "Not sure"]
DRIVETRAINS = ["Front-wheel Drive", "Rear-wheel Drive", "All-wheel Drive",
               "Four-wheel Drive", "Not sure"]
YES_NO = {"Not sure": "Unknown", "Yes": "Yes", "No": "No"}
NO_ENGINE_FUELS = ["Electric"]


@st.cache_resource
def load_country(folder):
    base = MODELS_DIR / folder
    meta_path = base / f"{folder}_app_inputs.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    model = CatBoostRegressor()
    model.load_model(str(base / f"{folder}_catboost.cbm"))
    return meta, model


def predict(meta, model, inputs):
    row = pd.DataFrame([inputs])[meta["feature_cols"]]
    pool = Pool(row, cat_features=meta["cat_cols"])
    return float(np.expm1(model.predict(pool)[0]))


st.title("🚗 Used Car Price Estimator")
st.caption("Predictive Modeling of Used Car Prices Using Multiple Regression and Ensemble Regressors")
st.write("Select a country, describe the vehicle, and get an estimated "
         "listing price in that country's currency.")

country = st.selectbox("Country", list(COUNTRIES.keys()), index=2)
folder = COUNTRIES[country]

if folder is None:
    st.info(f"{country} is not available yet. Its model is still being "
            "built, and it will appear here once its data has been "
            "collected, cleaned and tested.")
    st.stop()

meta, model = load_country(folder)
currency = meta["currency"]

st.subheader("Vehicle details")

maker = st.selectbox("Manufacturer", sorted(meta["models_by_maker"].keys()))
model_name = st.selectbox("Model and trim (type to search)",
                          meta["models_by_maker"][maker])

col1, col2 = st.columns(2)
with col1:
    default_year = min(max(2018, meta["year_min"]), meta["year_max"])
    year = st.number_input("Model year", min_value=meta["year_min"],
                           max_value=meta["year_max"], value=default_year,
                           step=1)
with col2:
    mileage = st.number_input("Mileage (miles)", min_value=0,
                              max_value=meta["mileage_max"], value=60000,
                              step=1000)

col3, col4 = st.columns(2)
with col3:
    fuel_label = st.selectbox("Fuel type", FUELS)
with col4:
    trans_label = st.selectbox("Transmission", list(TRANSMISSIONS.keys()))

drive_label = st.selectbox("Drivetrain", DRIVETRAINS)

if fuel_label in NO_ENGINE_FUELS:
    engine_value = 0.0
    st.caption("Electric vehicles have no combustion engine, so engine "
               "size is not needed.")
else:
    unknown_engine = st.checkbox("I don't know the engine size")
    if unknown_engine:
        engine_value = np.nan
    else:
        engine_value = st.number_input("Engine size (litres)",
                                       min_value=0.6,
                                       max_value=float(meta["engine_max"]),
                                       value=2.0, step=0.1)

with st.expander("Optional: vehicle history"):
    acc_label = st.selectbox("Accident or damage reported?",
                             list(YES_NO.keys()))
    owner_label = st.selectbox("One owner only?", list(YES_NO.keys()))
    personal_label = st.selectbox("Personal use only?", list(YES_NO.keys()))


if st.button("Estimate price", type="primary"):
    inputs = {
        "manufacturer": maker,
        "model": model_name,
        "transmission_category": TRANSMISSIONS[trans_label],
        "drivetrain": "Unknown" if drive_label == "Not sure" else drive_label,
        "fuel_type": "Unknown" if fuel_label == "Not sure" else fuel_label,
        "accidents_or_damage": YES_NO[acc_label],
        "one_owner": YES_NO[owner_label],
        "personal_use_only": YES_NO[personal_label],
        "year": int(year),
        "mileage": float(mileage),
        "engine_litres": engine_value,
    }

    price = round(predict(meta, model, inputs), -2)
    low, high = price * 0.80, price * 1.20

    st.subheader("Estimated listing price")
    st.metric(label=f"{country} ({currency})",
              value=f"{currency} {price:,.0f}")
    st.write(f"Likely range: **{currency} {low:,.0f} to {high:,.0f}**")
    st.caption("In testing, about 91% of estimates were within 20% of the "
               "actual listing price.")

    cautions = []
    if price < meta["less_reliable_below"]:
        cautions.append("Estimates for cars priced under "
                        f"{currency} {meta['less_reliable_below']:,} are "
                        "less reliable, because small dollar errors are "
                        "large percentages.")
    if price > meta["less_reliable_above"]:
        cautions.append("Estimates for cars priced above "
                        f"{currency} {meta['less_reliable_above']:,} are "
                        "less reliable, because there are few comparable "
                        "listings.")
    if mileage < 1000:
        cautions.append("Near-new cars are harder to price, because trim "
                        "packages and dealer markups are not in the data.")
    for message in cautions:
        st.warning(message)

st.divider()
st.caption(
    f"Model trained on {country} online listings. Results are estimated "
    "asking prices, not guaranteed sale prices. "
    f"Typical test error: about {currency} {meta['test_mae_usd']:,} "
    f"(R-squared {meta['test_r2']})."
)
