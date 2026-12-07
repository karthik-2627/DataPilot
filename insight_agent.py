
import pandas as pd
import numpy as np


def generate_insights(df):

    insights = []

    rows, columns = df.shape

    insights.append(
        f"The dataset contains {rows} rows and {columns} columns."
    )

    missing = int(df.isnull().sum().sum())

    if missing > 0:

        insights.append(
            f"The dataset contains {missing} missing values."
        )

    else:

        insights.append(
            "There are no missing values in the dataset."
        )

    duplicates = int(df.duplicated().sum())

    insights.append(
        f"The dataset contains {duplicates} duplicate rows."
    )

    numerical = df.select_dtypes(include=np.number)

    for column in numerical.columns:

        series = numerical[column].dropna()

        if series.empty:
            continue

        insights.append(
            f"{column}: Average is {series.mean():.2f}, "
            f"minimum is {series.min():.2f}, "
            f"maximum is {series.max():.2f}."
        )

        if len(series) > 1:

            skewness = series.skew()

            if skewness > 1:
                insights.append(
                    f"{column} has a positively skewed distribution."
                )

            elif skewness < -1:
                insights.append(
                    f"{column} has a negatively skewed distribution."
                )

    categorical = df.select_dtypes(
        include=["object", "category"]
    )

    for column in categorical.columns:

        modes = df[column].mode(dropna=True)

        if not modes.empty:

            insights.append(
                f"The most frequent value in {column} "
                f"is {modes.iloc[0]}."
            )

    if len(numerical.columns) >= 2:

        corr = numerical.corr()

        for i in range(len(corr.columns)):

            for j in range(i + 1, len(corr.columns)):

                value = corr.iloc[i, j]

                if pd.notna(value) and abs(value) >= 0.7:

                    insights.append(
                        f"{corr.columns[i]} and "
                        f"{corr.columns[j]} have a strong "
                        f"correlation of {value:.2f}."
                    )

    return insights


def answer_dataset_question(df, question):

    question = question.lower().strip()

    if not question:
        return "Please enter a question."

    # Find columns mentioned in the question
    matching_columns = [
        column for column in df.columns
        if str(column).lower() in question
    ]

    if "missing" in question or "null" in question:

        return (
            df.isnull().sum()
            .to_string()
        )

    if "duplicate" in question:

        return (
            f"Total duplicate rows: {df.duplicated().sum()}"
        )

    if "average" in question or "mean" in question:

        if matching_columns:

            column = matching_columns[0]

            if pd.api.types.is_numeric_dtype(df[column]):

                return (
                    f"Average {column}: "
                    f"{df[column].mean():.2f}"
                )

        return "Please mention a numerical column."

    if "maximum" in question or "highest" in question:

        if matching_columns:

            column = matching_columns[0]

            if pd.api.types.is_numeric_dtype(df[column]):

                return (
                    f"Maximum {column}: "
                    f"{df[column].max()}"
                )

        return "Please mention a numerical column."

    if "minimum" in question or "lowest" in question:

        if matching_columns:

            column = matching_columns[0]

            if pd.api.types.is_numeric_dtype(df[column]):

                return (
                    f"Minimum {column}: "
                    f"{df[column].min()}"
                )

        return "Please mention a numerical column."

    if "top" in question or "most common" in question:

        if matching_columns:

            column = matching_columns[0]

            return (
                df[column]
                .value_counts()
                .head(10)
                .to_string()
            )

    return (
        "I could not identify that question. "
        "Try asking about averages, maximum, minimum, "
        "missing values, duplicates or top categories."
    )
