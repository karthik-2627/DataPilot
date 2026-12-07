
import pandas as pd
import numpy as np


def perform_eda(df):

    results = {}

    numerical = df.select_dtypes(
        include=np.number
    )

    categorical = df.select_dtypes(
        include=["object", "category"]
    )

    # Numerical analysis
    results["numerical_summary"] = (
        numerical.describe().T
        if not numerical.empty else pd.DataFrame()
    )

    # Categorical analysis
    category_results = {}

    for column in categorical.columns:

        category_results[column] = (
            df[column]
            .value_counts(dropna=False)
            .head(10)
        )

    results["categorical_summary"] = category_results

    # Correlation analysis
    results["correlation"] = (
        numerical.corr()
        if len(numerical.columns) >= 2
        else pd.DataFrame()
    )

    # Outlier analysis using IQR
    outlier_results = {}

    for column in numerical.columns:

        series = numerical[column].dropna()

        if series.empty:
            continue

        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)

        iqr = q3 - q1

        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr

        count = int(
            ((series < lower) | (series > upper)).sum()
        )

        outlier_results[column] = {
            "Lower Bound": lower,
            "Upper Bound": upper,
            "Outlier Count": count
        }

    results["outliers"] = pd.DataFrame(
        outlier_results
    ).T

    return results


def get_column_distribution(df, column):

    return df[column].value_counts(dropna=False)
