import streamlit as st

import ui

ui.page_header("Methodology & Information",
               "How the models were built, what they cannot do, and who "
               "made them.")

ui.section_title("Method")
steps = [
    ("Collection", "Each country's data comes from public listing data. "
     "Sources and licences are recorded on the Data & Market Analysis "
     "page."),
    ("Cleaning", "Exact duplicates are removed. Impossible values, such as "
     "a zero engine size or mileage above 500,000 miles, are set to "
     "missing rather than guessed. Prices far from the typical price of "
     "the same model and year are checked, and clear errors are removed."),
    ("Scope", "Models are trained on mainstream vehicles. The United "
     "States model uses model years 2000 to 2024, because collector cars "
     "follow a different pricing pattern."),
    ("Features", "Text descriptions of fuel, transmission and drivetrain "
     "are standardised into clean categories. Engine size is extracted as "
     "a number. Unknown values are kept as Unknown and never invented."),
    ("Target", "Prices are strongly skewed, so the India and United "
     "States models predict the logarithm of the price, and the result is "
     "converted back to currency."),
    ("Evaluation", "Data is split 80/20 into training and test sets with a "
     "fixed random seed (42). The test set is not used to choose or tune "
     "a model. Models are compared using MAE, RMSE and R-squared."),
    ("Algorithms", "Multiple linear regression and ridge regression as "
     "regression baselines, a decision tree, and ensemble regressors "
     "(random forest, extra trees, gradient boosting, CatBoost)."),
]
for number, (title, text) in enumerate(steps, start=1):
    ui.step(number, title, text)

ui.section_title("Limitations")
st.markdown(
    "- Prices are advertised asking prices, not final sale prices.\n"
    "- Each country has its own model, and prices are never converted "
    "between currencies.\n"
    "- Estimates are less reliable for very cheap, very expensive and "
    "nearly new vehicles, and for rare trims.\n"
    "- The India model was trained on cars aged 6 to 32 years, so "
    "estimates for newer cars are flagged as outside its range.\n")

ui.section_title("Project information")
left, right = st.columns([1.2, 1], gap="large")
with left:
    ui.info_card("Project", [
        ("Title", ui.PROJECT_TITLE),
        ("Group", ui.GROUP_NAME),
        ("Institution", ui.INSTITUTION),
    ])
    ui.card_title("How to use the estimator")
    st.markdown(
        "1. Open **Price Prediction** from the menu.\n"
        "2. Choose a country.\n"
        "3. Enter the vehicle details. Choose Not sure where you don't "
        "know a detail.\n"
        "4. Read the estimate on the right. It updates as you change any "
        "input.")
with right:
    ui.card_title("Team")
    if ui.TEAM_MEMBERS:
        for member in ui.TEAM_MEMBERS:
            st.write(f"- {member}")
    else:
        ui.note("Add your group members' names to TEAM_MEMBERS in ui.py.")
    import sources
ui.card_title("Data credits")
st.markdown(sources.credits_markdown())

ui.footer()
