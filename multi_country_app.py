import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st
from catboost import CatBoostRegressor, Pool

st.set_page_config(page_title="Used Car Price Estimator", page_icon="🚗",
                   layout="centered")

BASE_DIR = Path(__file__).parent
USA_DIR = BASE_DIR / "models" / "countries" / "usa"
INDIA_MODEL_PATH = BASE_DIR / "models" / "final_gradient_boosting.joblib"
INDIA_DATA_PATH = (BASE_DIR / "datasets" / "processed"
                   / "car_details_v3_final.csv")

COUNTRY_OPTIONS = ["Ghana", "India", "United States", "Germany", "Canada"]

# USA: what users see -> the value the model was trained on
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
def load_usa():
    meta_path = USA_DIR / "usa_app_inputs.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    model = CatBoostRegressor()
    model.load_model(str(USA_DIR / "usa_catboost.cbm"))
    return meta, model


@st.cache_resource
def load_india_model():
    return joblib.load(INDIA_MODEL_PATH)


@st.cache_data
def load_india_data():
    return pd.read_csv(INDIA_DATA_PATH)


def predict_usa(meta, model, inputs):
    row = pd.DataFrame([inputs])[meta["feature_cols"]]
    pool = Pool(row, cat_features=meta["cat_cols"])
    return float(np.expm1(model.predict(pool)[0]))


def render_usa():
    meta, model = load_usa()
    currency = meta["currency"]

    st.info("This model was trained using cars.com listings "
            "from the United States (collected April 2023). "
            "Predictions are estimates of asking prices in US "
            "dollars (USD).")

    st.subheader("Vehicle details")

    makers = sorted(meta["models_by_maker"].keys())
    maker = st.selectbox("Manufacturer", makers)
    model_name = st.selectbox("Model and trim (type to search)",
                              meta["models_by_maker"][maker])

    col1, col2 = st.columns(2)
    with col1:
        default_year = min(max(2018, meta["year_min"]), meta["year_max"])
        year = st.number_input("Model year", min_value=meta["year_min"],
                               max_value=meta["year_max"],
                               value=default_year, step=1)
    with col2:
        mileage = st.number_input("Mileage (miles)", min_value=0,
                                  max_value=meta["mileage_max"],
                                  value=60000, step=1000)

    col3, col4 = st.columns(2)
    with col3:
        fuel_label = st.selectbox("Fuel type", FUELS)
    with col4:
        trans_label = st.selectbox("Transmission",
                                   list(TRANSMISSIONS.keys()))

    drive_label = st.selectbox("Drivetrain", DRIVETRAINS)

    if fuel_label in NO_ENGINE_FUELS:
        engine_value = 0.0
        st.caption("Electric vehicles have no combustion engine, so "
                   "engine size is not needed.")
    else:
        unknown_engine = st.checkbox("I don't know the engine size")
        if unknown_engine:
            engine_value = np.nan
        else:
            engine_value = st.number_input(
                "Engine size (litres)", min_value=0.6,
                max_value=float(meta["engine_max"]), value=2.0, step=0.1)

    with st.expander("Optional: vehicle history"):
        acc_label = st.selectbox("Accident or damage reported?",
                                 list(YES_NO.keys()))
        owner_label = st.selectbox("One owner only?",
                                   list(YES_NO.keys()))
        personal_label = st.selectbox("Personal use only?",
                                      list(YES_NO.keys()))

    if st.button("Estimate price", type="primary"):
        drive_value = "Unknown" if drive_label == "Not sure" else drive_label
        fuel_value = "Unknown" if fuel_label == "Not sure" else fuel_label
        inputs = {
            "manufacturer": maker,
            "model": model_name,
            "transmission_category": TRANSMISSIONS[trans_label],
            "drivetrain": drive_value,
            "fuel_type": fuel_value,
            "accidents_or_damage": YES_NO[acc_label],
            "one_owner": YES_NO[owner_label],
            "personal_use_only": YES_NO[personal_label],
            "year": int(year),
            "mileage": float(mileage),
            "engine_litres": engine_value,
        }

        price = round(predict_usa(meta, model, inputs), -2)
        low, high = price * 0.80, price * 1.20

        st.subheader("Estimated listing price")
        st.metric(label=f"United States ({currency})",
                  value=f"{currency} {price:,.0f}")
        st.write(f"Likely range: **{currency} {low:,.0f} "
                 f"to {high:,.0f}**")
        st.caption("In testing, about 91% of estimates were within 20% "
                   "of the actual listing price.")

        cautions = []
        if price < meta["less_reliable_below"]:
            cautions.append("Estimates for cars priced under "
                            f"{currency} {meta['less_reliable_below']:,} "
                            "are less reliable, because small dollar "
                            "errors are large percentages.")
        if price > meta["less_reliable_above"]:
            cautions.append("Estimates for cars priced above "
                            f"{currency} {meta['less_reliable_above']:,} "
                            "are less reliable, because there are few "
                            "comparable listings.")
        if mileage < 1000:
            cautions.append("Near-new cars are harder to price, because "
                            "trim packages and dealer markups are not in "
                            "the data.")
        for message in cautions:
            st.warning(message)

    st.divider()
    st.caption(
        "Model trained on United States online listings. Results are "
        "estimated asking prices, not guaranteed sale prices. "
        f"Typical test error: about {currency} "
        f"{meta['test_mae_usd']:,} (R-squared {meta['test_r2']})."
    )


def render_india():
    try:
        model = load_india_model()
        data = load_india_data()
    except Exception as error:
        st.error(f"Could not load the India model files: {error}")
        return

    st.info("This model was trained using CarDekho data from India. "
            "Predictions are estimates in Indian Rupees (INR).")

    st.subheader("Vehicle details")

    brand_options = sorted(data["brand"].dropna().unique().tolist())
    fuel_options = sorted(data["fuel"].dropna().unique().tolist())
    trans_options = sorted(data["transmission"].dropna().unique().tolist())
    seller_options = sorted(data["seller_type"].dropna().unique().tolist())
    seat_options = sorted(data["seats"].dropna().astype(int).unique().tolist())
    owner_options = sorted(
        data["owner_rank"].dropna().astype(int).unique().tolist())

    col1, col2 = st.columns(2)
    with col1:
        brand = st.selectbox("Vehicle brand", brand_options)
        fuel = st.selectbox("Fuel type", fuel_options)
        transmission = st.selectbox("Transmission", trans_options)
        seller_type = st.selectbox("Seller type", seller_options)
        car_age = st.number_input("Vehicle age (years)", min_value=0,
                                  max_value=60,
                                  value=int(data["car_age"].median()))
        km_driven = st.number_input("Kilometres driven", min_value=0,
                                    max_value=3000000,
                                    value=int(data["km_driven"].median()),
                                    step=1000)
    with col2:
        mileage_value = st.number_input(
            "Mileage (km per litre)", min_value=1.0, max_value=100.0,
            value=float(data["mileage_value"].median()), step=0.5)
        engine_cc = st.number_input(
            "Engine capacity (CC)", min_value=100, max_value=10000,
            value=int(data["engine_cc"].median()), step=100)
        max_power_bhp = st.number_input(
            "Maximum power (BHP)", min_value=1.0, max_value=2000.0,
            value=float(data["max_power_bhp"].median()), step=1.0)
        seats = st.selectbox("Number of seats", seat_options)
        owner_rank = st.selectbox("Ownership category", owner_options)

    if st.button("Predict vehicle price", type="primary"):
        input_data = pd.DataFrame([{
            "car_age": car_age,
            "km_driven": km_driven,
            "mileage_value": mileage_value,
            "engine_cc": engine_cc,
            "max_power_bhp": max_power_bhp,
            "seats": seats,
            "owner_rank": owner_rank,
            "fuel": fuel,
            "seller_type": seller_type,
            "transmission": transmission,
            "brand": brand,
        }])

        try:
            prediction_log = model.predict(input_data)[0]
            price = float(np.expm1(prediction_log))
            if not np.isfinite(price) or price <= 0:
                st.error("The model returned an invalid prediction.")
            else:
                st.subheader("Estimated selling price")
                st.metric("India (INR)", f"₹{price:,.0f}")
                st.caption("This is a machine-learning estimate, not a "
                           "guaranteed selling price.")
        except Exception as error:
            st.error(f"Prediction error: {error}")

    st.divider()
    st.caption("India model trained on CarDekho listings. "
               "Used Car Price Prediction | Group 2")


st.title("🚗 Used Car Price Estimator")
st.caption("Predictive Modeling of Used Car Prices Using Multiple Regression and Ensemble Regressors")
st.write("Select a country, describe the vehicle, and get an estimated "
         "price in that country's currency.")

country = st.selectbox("Country", COUNTRY_OPTIONS, index=2)

if country == "United States":
    render_usa()
elif country == "India":
    render_india()
else:
    st.info(f"{country} is not available yet. Its model is still being "
            "built, and it will appear here once its data has been "
            "collected, cleaned and tested.")
