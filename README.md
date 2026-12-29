# Used Car Price Prediction

**Predictive Modeling of Used Car Prices Using Multiple Regression and Ensemble Regressors**

## 1. Project Overview

Used Car Price Prediction is a machine learning project that focuses on predicting the market prices of used vehicles using Multiple Regression and Ensemble Regression techniques.

The project explores automobile markets across four countries: the United States, India, Morocco, and Germany. Each country is treated as a separate market to account for differences in vehicle characteristics, pricing patterns, and available datasets.

An interactive web application developed with Streamlit allows users to explore datasets, analyse market trends, examine machine learning models, evaluate predictive performance, and estimate used car prices.

## 2. Problem Statement

Determining the appropriate market value of a used vehicle can be challenging because vehicle prices are influenced by several factors, including:

- Vehicle make and model.
- Manufacturing year and vehicle age.
- Mileage.
- Fuel type.
- Transmission type.
- Engine specifications.
- Other vehicle characteristics.

Traditional methods of estimating used car prices may involve manual comparisons and subjective assessments.

This project applies machine learning techniques to historical used car data to develop predictive models capable of estimating vehicle prices based on relevant vehicle features.

## 3. Project Objectives

The main objectives of this project are to:

1. Collect and prepare used car datasets from different automobile markets.
2. Perform data cleaning and preprocessing to improve data quality.
3. Explore vehicle characteristics and pricing patterns.
4. Develop predictive models using Multiple Regression techniques.
5. Apply Ensemble Regression techniques to improve predictive performance.
6. Evaluate and compare the performance of the developed models.
7. Develop an interactive application for used car price prediction.
8. Examine how predictive models perform across different automobile markets.

## 4. Countries and Dataset Coverage

The project focuses on four automobile markets, with each country considered separately to account for differences in vehicle characteristics, pricing patterns, and dataset availability.

| Country | Project status |
|---|---|
| United States | Model developed |
| India | Model developed |
| Morocco | Model developed |
| Germany | Model developed |

**Dataset Selection:** The project prioritizes actual and sufficiently large datasets to support meaningful model training, testing, and evaluation. Countries without adequate datasets are excluded from the current modelling scope.

## 5. Technologies and Tools

The project uses the following technologies and tools:

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Interactive web application development |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computing |
| Scikit-learn | Machine learning and model evaluation |
| CatBoost | Gradient boosting |
| Matplotlib | Data visualization |
| Seaborn | Statistical data visualization |
| Jupyter Notebook | Data exploration and experimentation |
| Git and GitHub | Version control and project hosting |

## 6. Machine Learning Methodology

The project follows a structured machine learning workflow.

### 6.1 Data Collection

Used car datasets are obtained for the selected automobile markets.

### 6.2 Data Cleaning and Preprocessing

The collected datasets are examined and prepared by addressing issues such as:

- Duplicate records.
- Missing values.
- Invalid or inconsistent entries.
- Irrelevant features.
- Unusual price values.

### 6.3 Exploratory Data Analysis (EDA)

Exploratory Data Analysis is performed to understand the datasets, identify patterns, examine relationships between vehicle characteristics and prices, and discover trends within each automobile market.

### 6.4 Feature Preparation

Relevant vehicle characteristics are selected and transformed into suitable formats for machine learning algorithms.

### 6.5 Model Development

Multiple Regression and Ensemble Regression techniques are applied to develop predictive models for the selected automobile markets.

### 6.6 Model Evaluation

The developed models are evaluated using appropriate performance metrics to determine how accurately they predict used car prices.

### 6.7 Price Prediction

The trained models are integrated into the Streamlit application to provide an interactive price prediction experience.

## 7. Application Features

The project provides an interactive Streamlit application organized into seven main sections.

### 7.1 Project Overview
Introduces the project, its background, purpose, and objectives.

### 7.2 Data & Market Analysis
Provides opportunities to explore used car datasets and examine automobile market trends.

### 7.3 Price Prediction
Allows users to provide relevant vehicle information and obtain estimated used car prices.

### 7.4 Multiple Regression
Explores the application of Multiple Regression techniques in predicting used car prices.

### 7.5 Ensemble Regressors
Examines ensemble learning approaches and their application to used car price prediction.

### 7.6 Model Evaluation
Presents model evaluation results and performance comparisons using different statistical metrics.

### 7.7 Methodology & Information
Provides additional information about the project's methodology, technologies, and implementation.

## 8. Model Evaluation Metrics

The project uses several evaluation metrics to assess the predictive performance of the developed models.

**Mean Absolute Error (MAE)**

Measures the average absolute difference between actual and predicted vehicle prices.

**Root Mean Squared Error (RMSE)**

Measures the square root of the average squared prediction errors, giving greater weight to larger errors.

**Coefficient of Determination (R²)**

Measures how much of the variation in vehicle prices is explained by the model.

**Median Absolute Percentage Error**

Measures the median percentage difference between actual and predicted prices.

**Prediction Accuracy Within Percentage Ranges**

Examines the proportion of predictions that fall within selected percentage differences from actual vehicle prices.

These metrics provide different perspectives on model performance and help compare predictive accuracy.

## 9. Installation and Setup

Follow the instructions below to run the application on your local computer.

### 9.1 Prerequisites

Ensure that the following are installed:

- Python.
- pip package manager.
- Git.

### 9.2 Clone the Repository

Open your terminal or Command Prompt and execute:

```bash
git clone https://github.com/GideonSimonKwofie-123/Used-Car-Price-Prediction.git
```

### 9.3 Navigate to the Project Directory

```bash
cd Used-Car-Price-Prediction
```

### 9.4 Install Dependencies

Install the required Python packages:

```bash
python -m pip install -r requirements.txt
```

### 9.5 Run the Application

Start the Streamlit application using:

```bash
python -m streamlit run app.py
```

The application should automatically open in your default web browser.

Alternatively, access it through:

```text
http://localhost:8501
```

**Note:** If port 8501 is already in use, you can specify another port:

```bash
python -m streamlit run app.py --server.port 8510
```

## 10. Project Structure

The repository contains the components required for data processing, model development, evaluation, and application deployment.

The main components include:

- Streamlit application (`app.py`).
- Project datasets.
- Machine learning models and supporting modules.
- Application assets.
- Python dependencies (`requirements.txt`).
- Project documentation (`README.md`).

## 11. Future Improvements

Potential areas for further development include:

- Expanding the available datasets.
- Improving model performance through additional experimentation.
- Exploring more advanced machine learning algorithms.
- Improving data visualization and interactive features.
- Enhancing the user interface and overall application experience.
- Deploying the application to a publicly accessible platform.

## 12. Author

**Gideon Simon Kwofie**

Computer Science and Engineering Student  
University of Mines and Technology (UMaT), Tarkwa, Ghana.

GitHub: [GideonSimonKwofie-123](https://github.com/GideonSimonKwofie-123)

**Project Repository:**  
[Used Car Price Prediction](https://github.com/GideonSimonKwofie-123/Used-Car-Price-Prediction)

---

*This project demonstrates the application of machine learning, predictive modelling, data analysis, and interactive application development to the used automobile market.*