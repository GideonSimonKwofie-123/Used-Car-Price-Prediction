import streamlit as st

import registry
import ui

CONFIRM = "Not recorded"

# EDIT THIS: one entry per country. Use None to hide a line.
SOURCES = {
    "United States": {
        "Dataset": "Used Cars Dataset (Andrei Novikov)",
        "Provider": "Kaggle, listings scraped from cars.com",
        "Link": "https://www.kaggle.com/datasets/andreinovikov/used-cars-dataset",
        "Licence": "CC0 (public domain)",
        "Collected": "April 2023",
        "File": "cars.csv",
    },
    "India": {
        "Dataset": "Vehicle dataset from CarDekho (Car details v3)",
        "Provider": "Kaggle (Nehal Birla), used-car listings including CarDekho",
        "Link": "https://www.kaggle.com/datasets/nehalbirla/vehicle-dataset-from-cardekho",
        "Licence": "See the Kaggle page",
        "Collected": None,
        "File": "Car details v3.csv",
    },
    "Morocco": {
        "Dataset": "Moroccan Used Cars Dataset (MUCars-2024)",
        "Provider": "Mendeley Data (Tabarnoust, Mghari and Zaz)",
        "Link": "https://data.mendeley.com/datasets/vjrbcb2rrt",
        "Licence": "CC BY 4.0",
        "Collected": "2024 (published 17 December 2024)",
        "File": "cars_dataframe.csv",
    },
    "Germany": {
        "Dataset": "German subset of a multi-country European used-car dataset",
        "Provider": "Original dataset name not recorded",
        "Link": None,
        "Licence": CONFIRM,
        "Collected": CONFIRM,
        "File": "germany_cars_processed.csv",
    },
}

CSS = """<style>
.src-grid {display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1.2rem; align-items: stretch;}
@media (max-width: 900px) {.src-grid {grid-template-columns: 1fr;}}
.src-card {background: #FFFFFF; border: 1px solid #E3E8EF; border-radius: 14px; padding: 1.1rem 1.3rem; box-shadow: 0 1px 4px rgba(15,42,74,0.06); min-width: 0;}
.src-head {display: flex; align-items: center; gap: 0.6rem; margin-bottom: 0.5rem;}
.src-name {font-weight: 700; color: #0F2A4A; font-size: 1.05rem;}
.src-row {display: grid; grid-template-columns: 110px minmax(0, 1fr); gap: 0.8rem; padding: 0.5rem 0; border-bottom: 1px solid #EEF1F5; font-size: 0.9rem;}
.src-k {color: #5B6776;}
.src-v {color: #0F2A4A; font-weight: 500; overflow-wrap: anywhere;}
.src-v a {color: #0E7C86; text-decoration: underline;}
.src-todo {color: #7A8594; font-weight: 400;}
</style>"""


def _val(v):
    if v == CONFIRM:
        return f'<span class="src-todo">{ui.esc(v)}</span>'
    if str(v).startswith("http"):
        u = ui.esc(v)
        return f'<a href="{u}" target="_blank" rel="noopener">{u}</a>'
    return ui.esc(v)


def _card(name):
    info = registry.COUNTRIES[name]
    s = SOURCES.get(name, {})
    kind = {"Live": "ok", "In development": "info"}.get(info["status"], "muted")
    rows = [(k, s.get(k)) for k in ("Dataset", "Provider", "Link", "Licence",
                                    "Collected", "File")]
    rows.append(("Records used", info["records"]))
    rows.append(("Price currency", info["currency"]))
    body = "".join(f'<div class="src-row"><div class="src-k">{ui.esc(k)}</div>'
                   f'<div class="src-v">{_val(v)}</div></div>'
                   for k, v in rows if v)
    return ('<div class="src-card"><div class="src-head">'
            f'<span class="src-name">{ui.esc(name)}</span>'
            f'{ui.chip(info["status"], kind)}</div>{body}</div>')


def render_all():
    cards = "".join(_card(n) for n in registry.COUNTRIES)
    ui.html_block(CSS + f'<div class="src-grid">{cards}</div>')


def credits_markdown():
    lines = []
    for name, s in SOURCES.items():
        if name not in registry.COUNTRIES:
            continue
        text = f"- **{name}:** {s.get('Dataset')} ({s.get('Provider')})"
        if s.get("Link"):
            text += f", {s['Link']}"
        if s.get("Licence") and s["Licence"] != CONFIRM:
            text += f". Licence: {s['Licence']}"
        lines.append(text + ".")
    lines.append("- Built with Python, pandas, scikit-learn, CatBoost and Streamlit.")
    return "\\n".join(lines)
