# Medical Insurance Cost Prediction

![Python 3.11](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Scikit-learn](https://img.shields.io/badge/scikit--learn-1.9.0-F7931E?logo=scikitlearn&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white)
![Test R2](https://img.shields.io/badge/Test_R2-0.9223-087F83)
![MAE reduction](https://img.shields.io/badge/MAE_reduction-75.47%25-087F83)

An end-to-end data science project for estimating medical insurance charges using demographic and lifestyle information. The workflow combines statistical analysis, exploratory data analysis, domain-informed feature engineering, regression modelling, hyperparameter optimization and an interactive predictive analytics dashboard.

**Capstone:** PRCP-1021 — Insurance Cost Prediction | DataMites Certified Data Scientist

## Live Application

[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://medicalinsurancecostprediction-gwnrqvwrik4dwxdnxt9fwd.streamlit.app/)

[Launch Medical Insurance Cost Predictor](https://medicalinsurancecostprediction-gwnrqvwrik4dwxdnxt9fwd.streamlit.app/)

The dashboard has been deployed on Streamlit Community Cloud. Access may depend on application sharing settings.

## Results at a Glance

| Test R² | Test MAE | Test RMSE | Test MAE Reduction |
| :---: | :---: | :---: | :---: |
| **0.9223** | **$1,997.24** | **$3,347.33** | **75.47%** |

**Selected model:** Tuned Lasso Regression with engineered features (alpha = 25). The MAE reduction is measured against a median-based Dummy Regressor on the same test set. R² is a regression metric, not classification accuracy.

## Table of Contents

- [Project Objectives](#project-objectives)
- [Dataset Description](#dataset-description)
- [Project Architecture](#project-architecture)
- [Statistical Analysis](#statistical-analysis)
- [Feature Engineering](#feature-engineering)
- [Experimental Design](#experimental-design)
- [Machine Learning Algorithms](#machine-learning-algorithms)
- [Model Performance](#model-performance)
- [Key Business Insights](#key-business-insights)
- [Streamlit Dashboard](#streamlit-dashboard)
- [Technologies Used](#technologies-used)
- [Project Structure](#project-structure)
- [Installation and Usage](#installation-and-usage)
- [Project Documentation](#project-documentation)
- [Limitations and Future Enhancements](#limitations-and-future-enhancements)

## Project Objectives

- Understand the factors associated with medical insurance charges.
- Perform comprehensive exploratory and statistical analysis.
- Identify meaningful relationships and interactions between input features.
- Develop and compare multiple regression algorithms under a consistent validation strategy.
- Optimize model performance through hyperparameter tuning.
- Build an interactive application for medical cost estimation and scenario analysis.

## Dataset Description

| Parameter | Details |
| --- | --- |
| Original records | 1,338 |
| Records after cleaning | 1,337 |
| Original input features | 6 |
| Input features after feature engineering | 9 |
| Transformed features after preprocessing | 11 |
| Training records | 1,069 |
| Testing records | 268 |
| Target variable | `charges` |
| Problem type | Supervised learning — regression |

### Input Variables

| Variable | Description |
| --- | --- |
| `age` | Customer age in years |
| `sex` | Recorded sex category |
| `bmi` | Body Mass Index (BMI) |
| `children` | Number of children |
| `smoker` | Smoking status |
| `region` | Residential region |
| `charges` | Medical charges (target) |

One exact duplicate was removed. Extreme but plausible medical charges were retained following outlier analysis. The raw dataset is excluded from version control pending redistribution permission.

## Project Architecture

```mermaid
flowchart TD
    A[Raw dataset] --> B[Data understanding and cleaning]
    B --> C[Exploratory data analysis]
    C --> D[Statistical hypothesis testing]
    D --> E[Feature engineering]
    E --> F[Train-test split]
    F --> G[Preprocessing pipeline]
    G --> H[Regression model comparison]
    H --> I[Five-fold cross-validation]
    I --> J[Hyperparameter tuning]
    J --> K[Final Lasso model selection]
    K --> L[Held-out test evaluation]
    L --> M[Joblib model serialization]
    M --> N[Streamlit analytics dashboard]
    N --> O[Cloud deployment]
```

The preprocessing pipeline applies numerical standardization and one-hot encoding, while engineered binary indicators are passed through unchanged. Preprocessing is fitted within the training folds to avoid fitting transformations on the test set.

## Statistical Analysis

- Descriptive statistics and distribution analysis
- Univariate, bivariate and multivariate exploratory data analysis
- Pearson and Spearman correlation analysis
- Interquartile Range (IQR) outlier analysis
- Welch's independent-samples t-test for smoking status

| Finding | Observed result |
| --- | ---: |
| Mean charges for non-smokers | $8,440.66 |
| Mean charges for smokers | $32,050.23 |
| BMI–charges correlation among smokers | 0.8065 |
| BMI–charges correlation among non-smokers | 0.0841 |
| Welch's t-statistic | 32.7423 |
| Two-sided p-value | 6.26 × 10⁻¹⁰³ |

The exploratory results indicate a statistically significant difference in mean charges by smoking status. These associations do not establish causation.

## Feature Engineering

Four derived features capture interactions between BMI and smoking status. The original categorical smoking feature is replaced by its binary representation in the engineered input set.

| Derived feature | Definition |
| --- | --- |
| `smoker_flag` | 1 for smokers, 0 otherwise |
| `high_bmi_flag` | 1 when BMI ≥ 30, 0 otherwise |
| `bmi_smoker_interaction` | BMI × smoker flag |
| `high_bmi_smoker` | High BMI flag × smoker flag |

| Linear Regression configuration | Cross-validation MAE |
| --- | ---: |
| Original features | $4,378.24 |
| Engineered features | $2,609.70 |
| Relative error reduction | **40.39%** |

## Experimental Design

- 80:20 train-test split with stratification by smoking status.
- Five-fold cross-validation using consistent training folds.
- Mean Absolute Error (MAE) used as the primary model-selection metric.
- Root Mean Squared Error (RMSE) and R² used as additional regression metrics.
- GridSearchCV used to tune selected model configurations.
- Final model selected before evaluating the reserved test set.

Initial exploratory analysis was conducted before the train-test split; the test results may therefore contain some selection optimism.

## Machine Learning Algorithms

| Category | Algorithms |
| --- | --- |
| Baseline | Dummy Regressor |
| Linear models | Simple and Multiple Linear Regression |
| Regularized regression | Ridge and Lasso Regression |
| Tree-based model | Decision Tree Regression |
| Ensemble models | Random Forest, Gradient Boosting and XGBoost |

A total of **19 model comparison entries** were evaluated: 16 initial configurations and three tuned candidates.

## Model Performance

### Selected Model

**Tuned Lasso Regression with engineered features**

| Parameter | Value |
| --- | --- |
| Optimal alpha among tested values | 25 |
| Validation folds | 5 |
| Transformed features | 11 |
| Non-zero coefficients | 9 |
| Zero coefficients | 2 |

Lasso assigned zero coefficients to the standalone BMI and smoker flag terms. Their information remains available through engineered interaction features, so the original customer inputs are still required.

### Cross-Validation and Test Results

| Metric | Cross-Validation | Testing |
| --- | ---: | ---: |
| MAE | $2,600.89 | **$1,997.24** |
| RMSE | $4,612.54 | **$3,347.33** |
| R² | 0.8501 | **0.9223** |

### Baseline Comparison

| Model | Test MAE |
| --- | ---: |
| Dummy Regressor | $8,140.53 |
| Tuned Lasso Regression | **$1,997.24** |
| Relative MAE reduction | **75.47%** |

### Model Comparison

![Cross-validation model comparison](visualizations/model_comparison.png)

[View the complete model comparison results](reports/model_comparison.csv)

### Actual vs Predicted Charges

![Actual versus predicted medical charges](visualizations/actual_vs_predicted.png)

### Residual Analysis

![Distribution of prediction residuals](visualizations/residual_distribution.png)

Residuals were calculated as actual charges minus predicted charges. Residual analysis and subgroup evaluation were used to examine prediction errors and potential limitations.

## Key Business Insights

- Smokers recorded approximately 3.8 times the average charges of non-smokers in the dataset.
- BMI demonstrated a substantially stronger association with charges among smokers.
- Domain-informed feature engineering improved predictive performance more substantially than subsequent hyperparameter tuning.
- Regularized regression achieved the lowest cross-validation MAE among the evaluated configurations.
- Medical cost estimation and what-if scenarios can support exploratory expenditure analysis, but should not replace professional actuarial decisions.

## Streamlit Dashboard

The application integrates the saved Lasso pipeline with a reusable feature engineering module. Users enter the original six customer inputs; derived features, preprocessing and inference are handled automatically.

The dashboard is designed to provide:

- Customer-level medical cost estimates
- Model performance indicators and comparison charts
- Smoker versus non-smoker what-if analysis
- BMI sensitivity analysis
- Prediction contributions based on fitted Lasso coefficients
- Feature engineering insights
- Downloadable prediction results

The upgraded application passed a local Streamlit AppTest with no execution errors, and cloud startup was subsequently confirmed. Individual cloud interactions should be checked before relying on them.

[Open the deployed dashboard](https://medicalinsurancecostprediction-gwnrqvwrik4dwxdnxt9fwd.streamlit.app/)

## Technologies Used

| Category | Technologies |
| --- | --- |
| Programming | Python |
| Data analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn, Altair |
| Statistics | SciPy |
| Machine learning | scikit-learn, XGBoost |
| Model optimization | GridSearchCV |
| Model serialization | Joblib |
| Web application | Streamlit |
| Development | Jupyter Notebook, Anaconda |
| Version control | Git, GitHub |
| Hosting | Streamlit Community Cloud |

## Project Structure

```text
Medical_Insurance_Cost_Prediction/
├── .streamlit/
│   └── config.toml
├── models/
│   └── insurance_lasso_bundle.joblib
├── notebooks/
│   └── insurance_ml.ipynb
├── reports/
│   ├── Medical_Insurance_Cost_Prediction_Report.docx
│   ├── model_comparison.csv
│   ├── ridge_tuning_results.csv
│   ├── tuned_model_comparison.csv
│   ├── final_evaluation.csv
│   ├── feature_importance.csv
│   └── lasso_coefficients.csv
├── visualizations/
│   ├── model_comparison.png
│   ├── actual_vs_predicted.png
│   └── residual_distribution.png
├── .gitignore
├── app.py
├── feature_engineering.py
├── requirements.txt
└── README.md
```

## Installation and Usage

### 1. Clone the repository

```bash
git clone https://github.com/arkatvijay0/Medical_Insurance_Cost_Prediction.git
cd Medical_Insurance_Cost_Prediction
```

### 2. Create an environment

Python 3.11 was used in the local development environment.

```bash
conda create -n insurance_ml python=3.11 -y
conda activate insurance_ml
python -m pip install -r requirements.txt
```

### 3. Launch the application locally

```bash
python -m streamlit run app.py --server.headless false
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

The application requires the supplied `models/insurance_lasso_bundle.joblib` and `feature_engineering.py`. Use scikit-learn 1.9.0, matching the model's training version. Load serialized models only from trusted sources.

### 4. Reproduce the notebook (optional)

Obtain an authorized copy of the original dataset. The local project stores it at `data/insurance.csv`; adjust the notebook's CSV-loading path to match your directory structure if necessary. The dataset is intentionally excluded from GitHub.

Open [insurance_ml.ipynb](notebooks/insurance_ml.ipynb) in Jupyter and execute the cells in sequence using the project environment.

## Project Documentation

| Resource | Description |
| --- | --- |
| [Complete technical report](reports/Medical_Insurance_Cost_Prediction_Report.docx) | End-to-end project methodology, analysis, results and conclusions |
| [Jupyter Notebook](notebooks/insurance_ml.ipynb) | Complete analysis and model development workflow |
| [Model comparison](reports/model_comparison.csv) | Initial and tuned model comparison results |
| [Ridge tuning](reports/ridge_tuning_results.csv) | Regularization experiments |
| [Tuned model comparison](reports/tuned_model_comparison.csv) | Selected hyperparameter search results |
| [Final evaluation](reports/final_evaluation.csv) | Cross-validation and testing metrics |
| [Feature importance](reports/feature_importance.csv) | Tree-based feature importance results |
| [Lasso coefficients](reports/lasso_coefficients.csv) | Final model coefficients |

## Limitations and Future Enhancements

| Current limitation | Potential enhancement |
| --- | --- |
| Relatively small dataset with limited predictors | Collect larger, more representative datasets |
| Exploratory analysis before the train-test split | Evaluate on an independent external dataset |
| Point estimates only | Develop and validate prediction intervals |
| Limited demographic fairness assessment | Conduct systematic subgroup and fairness evaluation |
| Static trained model | Introduce model monitoring and controlled retraining |
| Cloud startup confirmed; interactions need final checks | Add automated inference and deployment tests |

## Author

**Vijay Kumar A G**  
M.Tech — Data Science  
Data Science · Machine Learning · Predictive Analytics

[GitHub Profile](https://github.com/arkatvijay0)

## Disclaimer

This project is developed for educational and analytical purposes. Predictions represent statistical estimates of medical charges and must not be interpreted as official insurance premiums, quotations or medical advice. External validation is necessary before real-world adoption.
