
import streamlit as st
import pandas as pd
import numpy as np
import joblib
import os

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Used Car Price Predictor",
    page_icon="🚗",
    layout="wide"
)

# ---------------- LOAD PROJECT FILES ----------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR, "models", "final_gradient_boosting.joblib"
)

DATA_PATH = os.path.join(
    BASE_DIR, "datasets", "processed", "car_details_v3_final.csv"
)

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

try:
    model = load_model()
    data = load_data()
except Exception as error:
    st.error(f"Could not load project files: {error}")
    st.stop()

# ---------------- APPLICATION HEADER ----------------

st.title("🚗 Used Car Price Predictor")

st.write(
    "Estimate the selling price of a used vehicle "
    "using a trained machine learning model."
)

st.info(
    "This model was trained using CarDekho data from India. "
    "Predictions are estimates in Indian Rupees (INR), "
    "not Ghanaian market prices."
)

st.divider()

# ---------------- INPUT FEATURES ----------------

st.subheader("Enter Vehicle Information")

col1, col2 = st.columns(2)

with col1:
    brand_options = sorted(data["brand"].dropna().unique().tolist())
    fuel_options = sorted(data["fuel"].dropna().unique().tolist())
    transmission_options = sorted(
        data["transmission"].dropna().unique().tolist()
    )

    seller_options = sorted(
        data["seller_type"].dropna().unique().tolist()
    )

    brand = st.selectbox("Vehicle Brand", brand_options)

    fuel = st.selectbox("Fuel Type", fuel_options)

    transmission = st.selectbox(
        "Transmission", transmission_options
    )

    seller_type = st.selectbox(
        "Seller Type", seller_options
    )

    car_age = st.number_input(
        "Vehicle Age (years)",
        min_value=0,
        max_value=60,
        value=int(data["car_age"].median())
    )

    km_driven = st.number_input(
        "Kilometres Driven",
        min_value=0,
        max_value=3000000,
        value=int(data["km_driven"].median()),
        step=1000
    )

with col2:
    mileage_value = st.number_input(
        "Mileage (km per litre)",
        min_value=1.0,
        max_value=100.0,
        value=float(data["mileage_value"].median()),
        step=0.5
    )

    engine_cc = st.number_input(
        "Engine Capacity (CC)",
        min_value=100,
        max_value=10000,
        value=int(data["engine_cc"].median()),
        step=100
    )

    max_power_bhp = st.number_input(
        "Maximum Power (BHP)",
        min_value=1.0,
        max_value=2000.0,
        value=float(data["max_power_bhp"].median()),
        step=1.0
    )

    seats = st.selectbox(
        "Number of Seats",
        sorted(data["seats"].dropna().astype(int).unique().tolist())
    )

    owner_rank = st.selectbox(
        "Ownership Category",
        sorted(data["owner_rank"].dropna().astype(int).unique().tolist())
    )

# ---------------- PREDICTION ----------------

st.divider()

if st.button("Predict Vehicle Price", type="primary"):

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
        "brand": brand
    }])

    try:
        prediction_log = model.predict(input_data)[0]
        predicted_price = np.expm1(prediction_log)

        if not np.isfinite(predicted_price) or predicted_price <= 0:
            st.error("The model returned an invalid prediction.")
        else:
            st.success("Prediction completed successfully!")

            st.metric(
                "Estimated Vehicle Price",
                f"₹{predicted_price:,.0f}"
            )

            st.caption(
                "This is a machine-learning estimate, not a "
                "guaranteed selling price. Accuracy depends on "
                "the quality and representativeness of the input."
            )

            st.subheader("Vehicle Details")
            st.dataframe(input_data, use_container_width=True)

    except Exception as error:
        st.error(f"Prediction error: {error}")

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "Used Car Price Prediction | Machine Learning Project | Group 2"
)
