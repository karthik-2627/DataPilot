
import pandas as pd
import numpy as np


def profile_dataset(df):

    profile = {}

    profile["shape"] = df.shape

    profile["columns"] = list(df.columns)

    profile["data_types"] = df.dtypes.astype(str)

    profile["missing_values"] = df.isnull().sum()

    profile["missing_percentage"] = (
        df.isnull().mean() * 100
    ).round(2)

    profile["duplicates"] = int(df.duplicated().sum())

    profile["numerical_columns"] = list(
        df.select_dtypes(include=np.number).columns
    )

    profile["categorical_columns"] = list(
        df.select_dtypes(include=["object", "category"]).columns
    )

    profile["summary"] = df.describe(
        include="all"
    ).transpose()

    profile["missing_report"] = pd.DataFrame({
        "Column": df.columns,
        "Missing Values": df.isnull().sum().values,
        "Missing Percentage": (
            df.isnull().mean().values * 100
        ).round(2)
    })

    return profile


def get_data_quality_score(df):

    total_cells = df.shape[0] * df.shape[1]

    if total_cells == 0:
        return 0

    missing = int(df.isnull().sum().sum())

    duplicates = int(df.duplicated().sum())

    missing_score = (missing / total_cells) * 100

    duplicate_score = (
        duplicates / max(len(df), 1)
    ) * 100

    score = 100 - missing_score - duplicate_score

    return round(max(0, score), 2)
