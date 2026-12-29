import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st
from catboost import CatBoostRegressor, Pool

BASE_DIR = Path(__file__).parent
USA_DIR = BASE_DIR / "models" / "countries" / "usa"
INDIA_MODEL_PATH = BASE_DIR / "models" / "final_gradient_boosting.joblib"
INDIA_DATA_PATH = (BASE_DIR / "datasets" / "processed"
                   / "car_details_v3_final.csv")

# Share of test-set estimates that fell within 20% of the listed price
WITHIN_20 = {"usa": 91, "india": 75}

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

INDIA_FEATURES = ["car_age", "km_driven", "mileage_value", "engine_cc",
                  "max_power_bhp", "seats", "owner_rank", "fuel",
                  "seller_type", "transmission", "brand"]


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


def predict_india(model, inputs):
    row = pd.DataFrame([inputs])[INDIA_FEATURES]
    price = float(np.expm1(model.predict(row)[0]))
    if not np.isfinite(price) or price <= 0:
        raise ValueError("The model returned an invalid prediction.")
    return price


@st.cache_resource
def load_generic(code):
    folder = BASE_DIR / "models" / "countries" / code
    meta = json.loads((folder / f"{code}_app_inputs.json").read_text(encoding="utf-8"))
    model = CatBoostRegressor()
    model.load_model(str(folder / f"{code}_catboost.cbm"))
    return meta, model


def predict_generic(meta, model, inputs):
    row = pd.DataFrame([inputs])[meta["feature_cols"]]
    pool = Pool(row, cat_features=meta["cat_cols"])
    price = float(np.expm1(model.predict(pool)[0]))
    if not np.isfinite(price) or price <= 0:
        raise ValueError("The model returned an invalid prediction.")
    return price
