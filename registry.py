from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).parent

# Edit a country's entry here when its data, model or status changes.
COUNTRIES = {'United States': {'code': 'usa',
                   'currency': 'USD',
                   'status': 'Live',
                   'source': 'cars.com listings (Kaggle: Used Cars Dataset by Andrei '
                             'Novikov), collected April 2023, CC0 licence',
                   'records': '746,967 listings used for modelling (762,091 raw)',
                   'target': 'Advertised price (USD), modelled on the log scale',
                   'final_model': 'CatBoost',
                   'features': 'Manufacturer, model and trim, year, mileage, engine '
                               'size, fuel type, transmission, drivetrain, vehicle '
                               'history flags'},
 'India': {'code': 'india',
           'currency': 'INR',
           'status': 'Live',
           'source': 'CarDekho used-car listings (Car details v3, Kaggle)',
           'records': '6,715 listings after cleaning (8,128 raw)',
           'target': 'Selling price (INR), modelled on the log scale',
           'final_model': 'Gradient Boosting (tuned)',
           'features': 'Brand, vehicle age, kilometres driven, fuel economy, engine '
                       'capacity, power, seats, owners, fuel type, seller type, '
                       'transmission'},
 'Morocco': {'code': 'morocco',
             'currency': 'MAD',
             'status': 'Live',
             'source': 'Moroccan Used Cars Dataset (MUCars-2024), Mendeley Data',
             'records': '73,745 listings used for modelling (101,589 raw)',
             'target': 'Advertised price (MAD), modelled on the log scale',
             'final_model': 'CatBoost',
             'features': 'Brand, model, year, mileage, fiscal power, doors, condition, '
                         'gearbox, fuel type, origin, first owner'},
 'Germany': {'code': 'germany',
             'currency': 'EUR',
             'status': 'Live',
             'source': 'German subset of a multi-country European used-car dataset',
             'records': '74,358 listings used for modelling (76,972 raw)',
             'target': 'Advertised price (EUR), modelled on the log scale',
             'final_model': 'CatBoost',
             'features': 'Make, model, first registration year, mileage, power, fuel, '
                         'transmission, body type, seller type'}}


def load_table(code, name):
    path = BASE_DIR / "results" / "countries" / code / f"{name}.csv"
    if not path.exists():
        return None
    return pd.read_csv(path)


def load_results(code):
    df = load_table(code, "model_comparison")
    if df is not None and "Notes" in df.columns:
        df["Notes"] = df["Notes"].fillna("")
    return df


def selected_result(code):
    df = load_results(code)
    if df is None or "Notes" not in df.columns:
        return None
    hit = df[df["Notes"].astype(str).str.contains("Selected", case=False)]
    return None if hit.empty else hit.iloc[0]
