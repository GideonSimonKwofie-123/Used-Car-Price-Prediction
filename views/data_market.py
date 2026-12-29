import streamlit as st

import registry
import ui

ui.page_header("Data & Market Analysis",
               "What the training data looks like, and how prices behave "
               "in each market.")

name = ui.pick("Country", list(registry.COUNTRIES.keys()), "United States",
               key="dm_country")
info = registry.COUNTRIES[name]
code = info["code"]
unit = info["currency"]

stats = registry.load_table(code, "stats")

if stats is None:
    ui.empty_state(
        f"No market analysis for {name} yet",
        "Charts appear here once this country's dataset has been cleaned "
        "and summarised.")
    ui.spacer(14)
    ui.info_card("Dataset", [("Source", info["source"]),
                             ("Records", info["records"]),
                             ("Status", info["status"])], badge=info["status"])
else:
    ui.section_title("Dataset at a glance")
    cols = st.columns(len(stats), gap="medium")
    for col, (_, row) in zip(cols, stats.iterrows()):
        with col:
            ui.stat_card(row["Metric"], row["Value"])

    bands = registry.load_table(code, "price_bands")
    by_year = registry.load_table(code, "by_year")
    by_brand = registry.load_table(code, "by_brand")
    by_fuel = registry.load_table(code, "by_fuel")

    ui.section_title("Price distribution and age")
    left, right = st.columns(2, gap="large")
    with left:
        ui.card_title("Listings by price band")
        if bands is not None:
            ui.bar_v(bands, "Band", "Listings", "Listings",
                     order=list(bands["Band"]))
    with right:
        ui.card_title(f"Median price by model year ({unit})")
        if by_year is not None:
            ui.line(by_year, "Year", "Median price", f"Median price ({unit})")

    ui.section_title("Brands and fuel types")
    left, right = st.columns(2, gap="large")
    with left:
        ui.card_title(f"Median price by brand ({unit})")
        if by_brand is not None:
            ui.bar_h(by_brand, "Brand", "Median price", f"Median ({unit})")
    with right:
        ui.card_title(f"Median price by fuel type ({unit})")
        if by_fuel is not None:
            ui.bar_h(by_fuel, "Fuel", "Median price", f"Median ({unit})",
                     color=ui.GOLD)

    ui.section_title("About this dataset")
    left, right = st.columns(2, gap="large")
    with left:
        ui.info_card("Source", [("Source", info["source"]),
                                ("Records", info["records"]),
                                ("Target", info["target"])],
                     badge=info["status"])
    with right:
        ui.info_card("Model inputs", [("Features", info["features"]),
                                      ("Final model", info["final_model"])])

import sources
ui.section_title("Data sources for all four countries")
sources.render_all()

ui.footer()
