
import pandas as pd


def prepare_features(data):

    required_columns = [
        "age", "sex", "bmi",
        "children", "smoker", "region"
    ]

    if not set(required_columns).issubset(data.columns):
        raise ValueError("Required input columns are missing.")

    data = data[required_columns].copy()

    if data.isna().any().any():
        raise ValueError("Input data contains missing values.")

    if not data["smoker"].isin(["yes", "no"]).all():
        raise ValueError("Invalid smoking category.")

    data["smoker_flag"] = (
        data["smoker"].map({"no": 0, "yes": 1})
    )

    data["high_bmi_flag"] = (
        data["bmi"] >= 30
    ).astype(int)

    data["bmi_smoker_interaction"] = (
        data["bmi"] * data["smoker_flag"]
    )

    data["high_bmi_smoker"] = (
        data["high_bmi_flag"] * data["smoker_flag"]
    )

    return data[[
        "age",
        "sex",
        "bmi",
        "children",
        "region",
        "smoker_flag",
        "high_bmi_flag",
        "bmi_smoker_interaction",
        "high_bmi_smoker"
    ]]
