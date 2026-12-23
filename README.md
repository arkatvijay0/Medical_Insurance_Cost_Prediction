
# Medical Insurance Cost Prediction

![Python](https://img.shields.io/badge/Python-ML-blue)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-Regression-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![R2](https://img.shields.io/badge/Test_R²-0.9223-success)
![MAE](https://img.shields.io/badge/MAE_Reduction-75.47%25-success)

## Project Overview

An end-to-end machine learning solution designed to
estimate medical insurance charges using demographic
and lifestyle information.

The project combines statistical analysis, exploratory
data analysis, domain-informed feature engineering,
regression modelling, hyperparameter optimization and
an interactive predictive analytics dashboard.

**Capstone Project:** PRCP-1021 - Insurance Cost Prediction

## Project Objectives

- Understand the factors associated with medical charges.
- Perform comprehensive exploratory and statistical analysis.
- Identify meaningful relationships between input features.
- Develop and compare multiple regression models.
- Optimize model performance using cross-validation.
- Build an interactive application for medical cost estimation.

## Dataset Description

| Parameter | Details |
|---|---|
| Original records | 1,338 |
| Cleaned records | 1,337 |
| Original input features | 6 |
| Engineered input features | 9 |
| Training records | 1,069 |
| Testing records | 268 |
| Target variable | charges |
| Problem type | Supervised Learning - Regression |

### Input Variables

- Age
- Sex
- Body Mass Index (BMI)
- Number of children
- Smoking status
- Residential region

## Project Architecture

```mermaid
flowchart TD
    A[Raw Dataset] --> B[Data Understanding]
    B --> C[Data Cleaning]
    C --> D[Exploratory Data Analysis]
    D --> E[Statistical Hypothesis Testing]
    E --> F[Feature Engineering]
    F --> G[Train-Test Split]
    G --> H[Preprocessing Pipeline]
    H --> I[Regression Model Development]
    I --> J[Cross-Validation]
    J --> K[Hyperparameter Tuning]
    K --> L[Final Model Selection]
    L --> M[Test Evaluation]
    M --> N[Model Serialization]
    N --> O[Streamlit Analytics Dashboard]
```

## Feature Engineering

Four additional features were created:

- smoker_flag
- high_bmi_flag
- bmi_smoker_interaction
- high_bmi_smoker

Feature engineering reduced the cross-validation MAE
of Linear Regression by approximately 40.39%.

## Statistical Analysis

- Descriptive statistics
- Univariate analysis
- Bivariate analysis
- Multivariate analysis
- Pearson correlation
- Spearman correlation
- Interquartile Range (IQR) analysis
- Welch's independent samples t-test

Smoking status demonstrated a statistically significant
association with medical charges.

## Machine Learning Algorithms

- Dummy Regressor
- Simple Linear Regression
- Multiple Linear Regression
- Ridge Regression
- Lasso Regression
- Decision Tree Regression
- Random Forest Regression
- Gradient Boosting Regression
- XGBoost Regression

A total of 19 model comparison entries, including
initial and tuned configurations, were evaluated.

## Final Model

**Tuned Lasso Regression with Engineered Features**

- Optimal alpha: 25
- Validation strategy: Five-fold cross-validation
- Transformed features: 11
- Active coefficients: 9
- Zero coefficients: 2

## Model Performance

| Metric | Cross-Validation | Testing |
|---|---:|---:|
| MAE | 2,600.89 | 1,997.24 |
| RMSE | 4,612.54 | 3,347.33 |
| R² | 0.8501 | 0.9223 |

### Baseline Comparison

| Model | Test MAE |
|---|---:|
| Dummy Regressor | $8,140.53 |
| Tuned Lasso Regression | $1,997.24 |

**Reduction in test MAE: 75.47%**

## Model Comparison

![Model Comparison](visualizations/model_comparison.png)

## Actual vs Predicted Charges

![Actual vs Predicted](visualizations/actual_vs_predicted.png)

## Residual Analysis

![Residual Distribution](visualizations/residual_distribution.png)

## Key Business Insights

- Smokers recorded substantially higher average medical
  charges than non-smokers.
- BMI demonstrated a stronger association with medical
  charges among smokers.
- Domain-informed feature engineering significantly
  improved predictive performance.
- Regularized regression outperformed the other
  evaluated configurations under the selected
  validation strategy.

## Streamlit Dashboard

The project includes an interactive predictive analytics
application for medical cost estimation.

The upgraded dashboard is designed to provide:

- Customer-level medical cost prediction
- Interactive KPI metrics
- Model performance comparison
- Smoking-related what-if analysis
- BMI sensitivity analysis
- Prediction contribution analysis
- Feature engineering insights
- Downloadable prediction results

The original application has been verified locally.
The upgraded dashboard requires final runtime verification.

## Technologies Used

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn, Altair |
| Statistics | SciPy |
| Machine Learning | Scikit-learn, XGBoost |
| Model Optimization | GridSearchCV |
| Model Serialization | Joblib |
| Web Application | Streamlit |
| Development | Jupyter Notebook, Anaconda |
| Version Control | Git, GitHub |

## Project Documentation

[Complete Technical Project Report](reports/Medical_Insurance_Cost_Prediction_Report.docx)

[Model Comparison Results](reports/model_comparison.csv)

[Final Evaluation Results](reports/final_evaluation.csv)

## Installation

Clone this repository using its GitHub HTTPS URL.

Navigate to the project directory and install dependencies:

    python -m pip install -r requirements.txt

Launch the application:

    python -m streamlit run app.py

The application requires the saved trained model in
the models directory.

Notebook reproduction additionally requires the original
authorized insurance dataset in data/raw/insurance.csv.

## Limitations

- Relatively small dataset with limited input variables.
- Initial exploratory analysis preceded the train-test split,
  potentially introducing optimism into evaluation.
- External validation and comprehensive fairness assessment
  have not been completed.
- Predictions may not generalize to other populations.
- Predictions do not represent official insurance quotations.

## Future Enhancements

- Independent external validation
- Larger and more representative datasets
- Prediction intervals
- Demographic fairness assessment
- Model monitoring and automated retraining
- Public cloud deployment

## Author

**Vijay Kumar A G**

M.Tech - Data Science

Data Science | Machine Learning | Predictive Analytics

## Disclaimer

This project is developed for educational and analytical
purposes. Predictions represent statistical estimates
of medical charges and should not be used as official
insurance premiums or medical advice.
