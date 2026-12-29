import numpy as np
import streamlit as st

import engines
import registry
import ui

ORDER = ["United States", "India", "Morocco", "Germany"]

OWNER_LABELS = {0: "Test drive car", 1: "First owner", 2: "Second owner",
                3: "Third owner", 4: "Fourth owner or more"}


def country_strip(name):
    info = registry.COUNTRIES[name]
    kind = {"Live": "ok", "In development": "info"}.get(info["status"], "muted")
    ui.html_block(
        '<div class="strip">' + ui.chip(info["status"], kind)
        + f'<span class="strip-text">{ui.esc(info["source"])}</span></div>')


def render_usa():
    meta, model = engines.load_usa()
    info = registry.COUNTRIES["United States"]
    makers = sorted(meta["models_by_maker"].keys())
    left, right = st.columns([1.15, 1], gap="large")

    with left:
        with ui.card("us_vehicle"):
            ui.card_title("Vehicle")
            c1, c2 = st.columns(2)
            maker = c1.selectbox("Manufacturer", makers, key="us_maker")
            model_name = c2.selectbox("Model and trim",
                                      meta["models_by_maker"][maker],
                                      key=f"us_model_{maker}")
            c3, c4 = st.columns(2)
            default_year = min(max(2018, meta["year_min"]), meta["year_max"])
            year = c3.number_input("Model year", min_value=meta["year_min"],
                                   max_value=meta["year_max"],
                                   value=default_year, step=1, key="us_year")
            mileage = c4.number_input("Mileage (miles)", min_value=0,
                                      max_value=int(meta["mileage_max"]),
                                      value=60000, step=1000,
                                      key="us_mileage")

        with ui.card("us_spec"):
            ui.card_title("Specification")
            c5, c6 = st.columns(2)
            fuel_label = c5.selectbox("Fuel type", engines.FUELS,
                                      key="us_fuel")
            trans_label = c6.selectbox("Transmission",
                                       list(engines.TRANSMISSIONS),
                                       key="us_trans")
            c7, c8 = st.columns(2)
            drive_label = c7.selectbox("Drivetrain", engines.DRIVETRAINS,
                                       key="us_drive")
            with c8:
                if fuel_label in engines.NO_ENGINE_FUELS:
                    engine_value = 0.0
                    st.markdown("**Engine size**")
                    st.caption("Not needed for electric vehicles.")
                else:
                    unknown_before = st.session_state.get("us_eng_unknown",
                                                          False)
                    engine_input = st.number_input(
                        "Engine size (litres)", min_value=0.6,
                        max_value=float(meta["engine_max"]), value=2.0,
                        step=0.1, disabled=unknown_before, key="us_engine")
                    unknown = st.checkbox("I don't know the engine size",
                                          key="us_eng_unknown")
                    engine_value = np.nan if unknown else engine_input

        with st.expander("Optional: vehicle history"):
            h1, h2, h3 = st.columns(3)
            acc_label = h1.selectbox("Accident or damage reported?",
                                     list(engines.YES_NO), key="us_acc")
            owner_label = h2.selectbox("One owner only?",
                                       list(engines.YES_NO), key="us_owner")
            personal_label = h3.selectbox("Personal use only?",
                                          list(engines.YES_NO),
                                          key="us_personal")

    inputs = {
        "manufacturer": maker,
        "model": model_name,
        "transmission_category": engines.TRANSMISSIONS[trans_label],
        "drivetrain": ("Unknown" if drive_label == "Not sure"
                       else drive_label),
        "fuel_type": "Unknown" if fuel_label == "Not sure" else fuel_label,
        "accidents_or_damage": engines.YES_NO[acc_label],
        "one_owner": engines.YES_NO[owner_label],
        "personal_use_only": engines.YES_NO[personal_label],
        "year": int(year),
        "mileage": float(mileage),
        "engine_litres": engine_value,
    }

    try:
        price = round(engines.predict_usa(meta, model, inputs), -2)
    except Exception as error:
        with right:
            st.error(f"Prediction error: {error}")
        return

    low, high = price * 0.8, price * 1.2

    chips = []
    if price < meta["less_reliable_below"]:
        chips.append(ui.chip(
            f"Lower accuracy below ${meta['less_reliable_below']:,}", "warn"))
    elif price > meta["less_reliable_above"]:
        chips.append(ui.chip(
            f"Lower accuracy above ${meta['less_reliable_above']:,}", "warn"))
    else:
        chips.append(ui.chip("Within the most accurate price range", "ok"))
    if mileage < 1000:
        chips.append(ui.chip("Near-new: options and markups not in data",
                             "warn"))
    chips.append(ui.chip("Asking-price estimate", "info"))

    if fuel_label in engines.NO_ENGINE_FUELS:
        engine_text = "None (electric)"
    elif np.isnan(engine_value):
        engine_text = "Not sure"
    else:
        engine_text = f"{engine_value:.1f} L"

    rows = [
        ("Vehicle", f"{int(year)} {maker} {model_name}"),
        ("Mileage", f"{int(mileage):,} miles"),
        ("Fuel", fuel_label),
        ("Transmission", trans_label),
        ("Drivetrain", drive_label),
        ("Engine", engine_text),
    ]

    with right:
        ui.result_card("Estimated listing price", f"${price:,.0f}",
                       f"Likely range ${low:,.0f} to ${high:,.0f}",
                       ("20% lower", "20% higher"), "".join(chips), rows)
        ui.spacer(14)
        ui.info_card("About this model", [
            ("Algorithm", info["final_model"]),
            ("Training data", info["records"]),
            ("Typical error (MAE)", f"${meta['test_mae_usd']:,}"),
            ("R-squared (test)", f"{meta['test_r2']}"),
            ("Within 20% of listing",
             f"{engines.WITHIN_20['usa']}% of test cars"),
        ])


def render_india():
    info = registry.COUNTRIES["India"]
    try:
        model = engines.load_india_model()
        data = engines.load_india_data()
    except Exception as error:
        st.error(f"Could not load the India model files: {error}")
        return

    brands = sorted(data["brand"].dropna().unique().tolist())
    fuels = sorted(data["fuel"].dropna().unique().tolist())
    transmissions = sorted(data["transmission"].dropna().unique().tolist())
    sellers = sorted(data["seller_type"].dropna().unique().tolist())
    seat_options = sorted(data["seats"].dropna().astype(int).unique().tolist())
    owner_options = sorted(
        data["owner_rank"].dropna().astype(int).unique().tolist())
    seat_index = seat_options.index(5) if 5 in seat_options else 0
    owner_index = owner_options.index(1) if 1 in owner_options else 0

    left, right = st.columns([1.15, 1], gap="large")

    with left:
        with ui.card("in_vehicle"):
            ui.card_title("Vehicle")
            c1, c2 = st.columns(2)
            brand = c1.selectbox("Brand", brands, key="in_brand")
            owner_rank = c2.selectbox(
                "Ownership", owner_options, index=owner_index,
                format_func=lambda x: OWNER_LABELS.get(x, str(x)),
                key="in_owner")
            c3, c4 = st.columns(2)
            car_age = c3.number_input("Vehicle age (years)", min_value=0,
                                      max_value=60,
                                      value=int(data["car_age"].median()),
                                      key="in_age")
            km_driven = c4.number_input("Kilometres driven", min_value=0,
                                        max_value=3000000,
                                        value=int(data["km_driven"].median()),
                                        step=1000, key="in_km")

        with ui.card("in_spec"):
            ui.card_title("Specification")
            c5, c6 = st.columns(2)
            fuel = c5.selectbox("Fuel type", fuels, key="in_fuel")
            transmission = c6.selectbox("Transmission", transmissions,
                                        key="in_trans")
            c7, c8 = st.columns(2)
            seller_type = c7.selectbox("Seller type", sellers,
                                       key="in_seller")
            seats = c8.selectbox("Seats", seat_options, index=seat_index,
                                 key="in_seats")
            c9, c10, c11 = st.columns(3)
            engine_cc = c9.number_input(
                "Engine (cc)", min_value=100, max_value=10000,
                value=int(data["engine_cc"].median()), step=100,
                key="in_cc")
            max_power_bhp = c10.number_input(
                "Power (bhp)", min_value=1.0, max_value=2000.0,
                value=float(data["max_power_bhp"].median()), step=1.0,
                key="in_bhp")
            mileage_value = c11.number_input(
                "Fuel economy (km/l)", min_value=1.0, max_value=100.0,
                value=float(data["mileage_value"].median()), step=0.5,
                key="in_kmpl")

    inputs = {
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
    }

    try:
        price = round(engines.predict_india(model, inputs), -2)
    except Exception as error:
        with right:
            st.error(f"Prediction error: {error}")
        return

    low, high = price * 0.8, price * 1.2
    youngest = int(data["car_age"].min())

    chips = []
    if car_age < youngest:
        chips.append(ui.chip(
            f"Outside training range (cars aged {youngest}+ years)", "warn"))
    else:
        chips.append(ui.chip("Within the training range", "ok"))
    chips.append(ui.chip("Selling-price estimate", "info"))

    rows = [
        ("Vehicle", f"{brand}, {int(car_age)} years old"),
        ("Distance", f"{int(km_driven):,} km"),
        ("Fuel", fuel),
        ("Transmission", transmission),
        ("Ownership", OWNER_LABELS.get(owner_rank, str(owner_rank))),
        ("Engine and power", f"{int(engine_cc)} cc, {max_power_bhp:.0f} bhp"),
    ]

    selected = registry.selected_result("india")
    about = [("Algorithm", info["final_model"]),
             ("Training data", info["records"])]
    if selected is not None:
        about.append(("Typical error (MAE)", f"₹{selected['MAE']:,.0f}"))
        about.append(("R-squared (test)", f"{selected['R2']:.3f}"))
    about.append(("Within 20% of listing",
                  f"{engines.WITHIN_20['india']}% of test cars"))

    with right:
        ui.result_card("Estimated selling price", f"₹{price:,.0f}",
                       f"Likely range ₹{low:,.0f} to ₹{high:,.0f}",
                       ("20% lower", "20% higher"), "".join(chips), rows)
        ui.spacer(14)
        ui.info_card("About this model", about)


def render_unavailable(name):
    info = registry.COUNTRIES[name]
    if name == "Morocco":
        message = ("A model is still being evaluated. Early results are "
                   "shown under Model Evaluation. It will appear here once "
                   "the final model is validated and saved.")
    else:
        message = "A dataset has not been selected for this country yet."

    left, right = st.columns([1.15, 1], gap="large")
    with left:
        ui.empty_state(f"{name} is not available yet", message)
    with right:
        ui.info_card("Where this country stands", [
            ("Status", info["status"]),
            ("Data", info["records"]),
            ("Source", info["source"]),
            ("Model", info["final_model"]),
        ])


ui.page_header("Price Prediction",
               "Choose a country, describe the vehicle and get an estimate "
               "in that country's currency. It updates as you change any "
               "input.")

country = ui.pick("Country", ORDER, "United States", key="country")
country_strip(country)

if country == "United States":
    render_usa()
elif country == "India":
    render_india()
elif country in ("Morocco", "Germany"):
    import generic_form
    generic_form.render(country)
else:
    render_unavailable(country)

ui.footer()
