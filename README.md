

\# Medical Insurance Cost Prediction



!\[Python](https://img.shields.io/badge/Python-ML-blue)

!\[Scikit-learn](https://img.shields.io/badge/Scikit--learn-Regression-orange)

!\[Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)

!\[R2](https://img.shields.io/badge/Test\_R²-0.9223-success)

!\[MAE](https://img.shields.io/badge/MAE\_Reduction-75.47%25-success)



\## Project Overview



An end-to-end machine learning solution designed to

estimate medical insurance charges using demographic

and lifestyle information.



The project combines statistical analysis, exploratory

data analysis, domain-informed feature engineering,

regression modelling, hyperparameter optimization and

an interactive predictive analytics dashboard.



\*\*Capstone Project:\*\* PRCP-1021 - Insurance Cost Prediction



\## Project Objectives



\- Understand the factors associated with medical charges.

\- Perform comprehensive exploratory and statistical analysis.

\- Identify meaningful relationships between input features.

\- Develop and compare multiple regression models.

\- Optimize model performance using cross-validation.

\- Build an interactive application for medical cost estimation.



\## Dataset Description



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



\### Input Variables



\- Age

\- Sex

\- Body Mass Index (BMI)

\- Number of children

\- Smoking status

\- Residential region



\## Project Architecture



```mermaid

flowchart TD

&#x20;   A\[Raw Dataset] --> B\[Data Understanding]

&#x20;   B --> C\[Data Cleaning]

&#x20;   C --> D\[Exploratory Data Analysis]

&#x20;   D --> E\[Statistical Hypothesis Testing]

&#x20;   E --> F\[Feature Engineering]

&#x20;   F --> G\[Train-Test Split]

&#x20;   G --> H\[Preprocessing Pipeline]

&#x20;   H --> I\[Regression Model Development]

&#x20;   I --> J\[Cross-Validation]

&#x20;   J --> K\[Hyperparameter Tuning]

&#x20;   K --> L\[Final Model Selection]

&#x20;   L --> M\[Test Evaluation]

&#x20;   M --> N\[Model Serialization]

&#x20;   N --> O\[Streamlit Analytics Dashboard]

```



\## Feature Engineering



Four additional features were created:



\- smoker\_flag

\- high\_bmi\_flag

\- bmi\_smoker\_interaction

\- high\_bmi\_smoker



Feature engineering reduced the cross-validation MAE

of Linear Regression by approximately 40.39%.



\## Statistical Analysis



\- Descriptive statistics

\- Univariate analysis

\- Bivariate analysis

\- Multivariate analysis

\- Pearson correlation

\- Spearman correlation

\- Interquartile Range (IQR) analysis

\- Welch's independent samples t-test



Smoking status demonstrated a statistically significant

association with medical charges.



\## Machine Learning Algorithms



\- Dummy Regressor

\- Simple Linear Regression

\- Multiple Linear Regression

\- Ridge Regression

\- Lasso Regression

\- Decision Tree Regression

\- Random Forest Regression

\- Gradient Boosting Regression

\- XGBoost Regression



A total of 19 model comparison entries, including

initial and tuned configurations, were evaluated.



\## Final Model



\*\*Tuned Lasso Regression with Engineered Features\*\*



\- Optimal alpha: 25

\- Validation strategy: Five-fold cross-validation

\- Transformed features: 11

\- Active coefficients: 9

\- Zero coefficients: 2



\## Model Performance



| Metric | Cross-Validation | Testing |

|---|---:|---:|

| MAE | 2,600.89 | 1,997.24 |

| RMSE | 4,612.54 | 3,347.33 |

| R² | 0.8501 | 0.9223 |



\### Baseline Comparison



| Model | Test MAE |

|---|---:|

| Dummy Regressor | $8,140.53 |

| Tuned Lasso Regression | $1,997.24 |



\*\*Reduction in test MAE: 75.47%\*\*



\## Model Comparison



!\[Model Comparison](visualizations/model\_comparison.png)



\## Actual vs Predicted Charges



!\[Actual vs Predicted](visualizations/actual\_vs\_predicted.png)



\## Residual Analysis



!\[Residual Distribution](visualizations/residual\_distribution.png)



\## Key Business Insights



\- Smokers recorded substantially higher average medical

&#x20; charges than non-smokers.

\- BMI demonstrated a stronger association with medical

&#x20; charges among smokers.

\- Domain-informed feature engineering significantly

&#x20; improved predictive performance.

\- Regularized regression outperformed the other

&#x20; evaluated configurations under the selected

&#x20; validation strategy.



\## Streamlit Dashboard



The project includes an interactive predictive analytics

application for medical cost estimation.



The upgraded dashboard is designed to provide:



\- Customer-level medical cost prediction

\- Interactive KPI metrics

\- Model performance comparison

\- Smoking-related what-if analysis

\- BMI sensitivity analysis

\- Prediction contribution analysis

\- Feature engineering insights

\- Downloadable prediction results



The original application has been verified locally.

The upgraded dashboard requires final runtime verification.



\## Technologies Used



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



\## Project Documentation



\[Complete Technical Project Report](reports/Medical\_Insurance\_Cost\_Prediction\_Report.docx)



\[Model Comparison Results](reports/model\_comparison.csv)



\[Final Evaluation Results](reports/final\_evaluation.csv)



\## Installation



Clone this repository using its GitHub HTTPS URL.



Navigate to the project directory and install dependencies:



&#x20;   python -m pip install -r requirements.txt



Launch the application:



&#x20;   python -m streamlit run app.py



The application requires the saved trained model in

the models directory.



Notebook reproduction additionally requires the original

authorized insurance dataset in data/raw/insurance.csv.



\## Limitations



\- Relatively small dataset with limited input variables.

\- Initial exploratory analysis preceded the train-test split,

&#x20; potentially introducing optimism into evaluation.

\- External validation and comprehensive fairness assessment

&#x20; have not been completed.

\- Predictions may not generalize to other populations.

\- Predictions do not represent official insurance quotations.



\## Future Enhancements



\- Independent external validation

\- Larger and more representative datasets

\- Prediction intervals

\- Demographic fairness assessment

\- Model monitoring and automated retraining

\- Public cloud deployment



\## Author



\*\*Vijay Kumar A G\*\*



M.Tech - Data Science



Data Science | Machine Learning | Predictive Analytics



\## Disclaimer



This project is developed for educational and analytical

purposes. Predictions represent statistical estimates

of medical charges and should not be used as official

insurance premiums or medical advice.



