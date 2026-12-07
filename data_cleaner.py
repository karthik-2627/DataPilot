
import pandas as pd
import numpy as np


def recommend_cleaning(df):

    recommendations = []

    for column in df.columns:

        missing_count = int(df[column].isnull().sum())

        if missing_count == 0:
            continue

        dtype = df[column].dtype

        if pd.api.types.is_numeric_dtype(dtype):

            skewness = df[column].skew()

            if pd.isna(skewness):
                method = "median"
            elif abs(skewness) > 1:
                method = "median"
            else:
                method = "mean"

        else:
            method = "mode"

        recommendations.append({
            "Column": column,
            "Missing Values": missing_count,
            "Missing Percentage": round(
                df[column].isnull().mean() * 100, 2
            ),
            "Recommended Method": method
        })

    return pd.DataFrame(recommendations)


def clean_dataset(df, approved_methods, remove_duplicates=False):

    cleaned_df = df.copy()

    for column, method in approved_methods.items():

        if column not in cleaned_df.columns:
            continue

        if cleaned_df[column].isnull().sum() == 0:
            continue

        if method == "mean":

            if pd.api.types.is_numeric_dtype(
                cleaned_df[column]
            ):
                cleaned_df[column] = cleaned_df[column].fillna(
                    cleaned_df[column].mean()
                )

        elif method == "median":

            if pd.api.types.is_numeric_dtype(
                cleaned_df[column]
            ):
                cleaned_df[column] = cleaned_df[column].fillna(
                    cleaned_df[column].median()
                )

        elif method == "mode":

            modes = cleaned_df[column].mode(dropna=True)

            if not modes.empty:
                cleaned_df[column] = cleaned_df[column].fillna(
                    modes.iloc[0]
                )

        elif method == "drop":

            cleaned_df = cleaned_df.dropna(
                subset=[column]
            )

    if remove_duplicates:
        cleaned_df = cleaned_df.drop_duplicates()

    return cleaned_df.reset_index(drop=True)


def get_cleaning_summary(original_df, cleaned_df):

    return {
        "Original Rows": len(original_df),
        "Cleaned Rows": len(cleaned_df),
        "Original Missing Values": int(
            original_df.isnull().sum().sum()
        ),
        "Remaining Missing Values": int(
            cleaned_df.isnull().sum().sum()
        ),
        "Original Duplicates": int(
            original_df.duplicated().sum()
        ),
        "Remaining Duplicates": int(
            cleaned_df.duplicated().sum()
        )
    }
