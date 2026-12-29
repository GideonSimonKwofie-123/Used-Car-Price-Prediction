import streamlit as st

import engines
import registry
import ui

SPECS = {
    "Germany": {
        "prefix": "€", "maker": "make", "model": "model",
        "maker_label": "Make", "model_label": "Model",
        "year": "first_registration_year",
        "fields": [
            ("first_registration_year", "First registration year", "year"),
            ("mileage_km", "Mileage (km)", "km"),
            ("power_hp", "Power (hp)", "int"),
            ("fuel_category", "Fuel type", "cat"),
            ("transmission_category", "Transmission", "cat"),
            ("body_type", "Body type", "cat"),
            ("seller_category", "Seller type", "cat"),
        ],
    },
    "Morocco": {
        "prefix": "MAD ", "maker": "brand", "model": "model",
        "maker_label": "Brand", "model_label": "Model",
        "year": "year",
        "fields": [
            ("year", "Model year", "year"),
            ("mileage_km", "Mileage (km)", "km"),
            ("fiscal_power", "Fiscal power (CV)", "int"),
            ("doors", "Number of doors", "int"),
            ("condition", "Condition", "cat"),
            ("gearbox", "Gearbox", "cat"),
            ("fuel", "Fuel type", "cat"),
            ("origin", "Origin", "cat"),
            ("first_owner", "First owner", "cat"),
        ],
    },
}


def _field(col, code, meta, key, label, kind):
    k = f"{code}_{key}"
    if kind == "cat":
        return col.selectbox(label, meta["choices"][key], key=k)
    s = meta["num_stats"][key]
    step = 1000 if kind == "km" else 1
    return float(col.number_input(
        label, min_value=int(s["min"]), max_value=int(s["max"]),
        value=int(round(s["median"])), step=step, key=k))


def render(name):
    spec = SPECS[name]
    info = registry.COUNTRIES[name]
    code = info["code"]
    prefix = spec["prefix"]
    try:
        meta, model = engines.load_generic(code)
    except Exception as error:
        st.error(f"Could not load the {name} model files: {error}")
        return

    makers = sorted(meta["models_by_maker"])
    inputs = {}
    left, right = st.columns([1.15, 1], gap="large")
    with left:
        with ui.card(f"{code}_vehicle"):
            ui.card_title("Vehicle")
            c1, c2 = st.columns(2)
            maker = c1.selectbox(spec["maker_label"], makers, key=f"{code}_maker")
            model_name = c2.selectbox(spec["model_label"],
                                      meta["models_by_maker"][maker],
                                      key=f"{code}_model_{maker}")
            inputs[spec["maker"]] = maker
            inputs[spec["model"]] = model_name
            fields = spec["fields"]
            for i in range(0, len(fields), 2):
                cols = st.columns(2)
                for col, (key, label, kind) in zip(cols, fields[i:i + 2]):
                    inputs[key] = _field(col, code, meta, key, label, kind)

    try:
        price = round(engines.predict_generic(meta, model, inputs), -2)
    except Exception as error:
        with right:
            st.error(f"Prediction error: {error}")
        return

    low, high = price * 0.8, price * 1.2
    chips = []
    if price < meta["less_reliable_below"]:
        chips.append(ui.chip("Lower accuracy for very low prices", "warn"))
    elif price > meta["less_reliable_above"]:
        chips.append(ui.chip("Lower accuracy for very high prices", "warn"))
    else:
        chips.append(ui.chip("Within the most accurate price range", "ok"))
    chips.append(ui.chip("Asking-price estimate", "info"))

    rows = [("Vehicle", f"{int(inputs[spec['year']])} {maker} {model_name}")]
    for key, label, kind in spec["fields"]:
        if key == spec["year"]:
            continue
        v = inputs[key]
        rows.append((label, f"{v:,.0f}" if kind != "cat" else str(v)))

    with right:
        ui.result_card("Estimated listing price", f"{prefix}{price:,.0f}",
                       f"Likely range {prefix}{low:,.0f} to {prefix}{high:,.0f}",
                       ("20% lower", "20% higher"), "".join(chips), rows)
        ui.spacer(14)
        ui.info_card("About this model", [
            ("Algorithm", info["final_model"]),
            ("Training data", info["records"]),
            ("Typical error (MAE)", f"{prefix}{meta['test_mae']:,}"),
            ("R-squared (test)", f"{meta['test_r2']}"),
            ("Within 20% of listing", f"{meta['within20']}% of test cars"),
        ])
