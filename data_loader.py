
import pandas as pd
import streamlit as st


def load_dataset(uploaded_file):

    if uploaded_file is None:
        return None

    try:
        file_name = uploaded_file.name.lower()

        if file_name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)

        elif file_name.endswith((".xlsx", ".xls")):
            df = pd.read_excel(uploaded_file)

        else:
            st.error("Please upload CSV or Excel files.")
            return None

        if df.empty:
            st.error("The uploaded dataset is empty.")
            return None

        # Remove accidental spaces from column names
        df.columns = df.columns.astype(str).str.strip()

        return df

    except Exception as e:
        st.error(f"Dataset loading error: {e}")
        return None


def get_dataset_overview(df):

    return {
        "rows": len(df),
        "columns": len(df.columns),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicates": int(df.duplicated().sum()),
        "numerical_columns": len(
            df.select_dtypes(include="number").columns
        ),
        "categorical_columns": len(
            df.select_dtypes(include=["object", "category"]).columns
        )
    }
