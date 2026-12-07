
import streamlit as st
import plotly.express as px
import pandas as pd


def display_dashboard(df):

    st.header("Interactive Data Dashboard")

    numerical_columns = list(
        df.select_dtypes(include="number").columns
    )

    categorical_columns = list(
        df.select_dtypes(
            include=["object", "category"]
        ).columns
    )

    # Numerical chart
    if numerical_columns:

        st.subheader("Numerical Analysis")

        selected_num = st.selectbox(
            "Select numerical column",
            numerical_columns,
            key="dashboard_num"
        )

        fig = px.histogram(
            df,
            x=selected_num,
            title=f"Distribution of {selected_num}",
            marginal="box"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # Box plot
        box_fig = px.box(
            df,
            y=selected_num,
            title=f"Outlier Analysis: {selected_num}"
        )

        st.plotly_chart(
            box_fig,
            use_container_width=True
        )

    # Categorical chart
    if categorical_columns:

        st.subheader("Categorical Analysis")

        selected_cat = st.selectbox(
            "Select categorical column",
            categorical_columns,
            key="dashboard_cat"
        )

        counts = (
            df[selected_cat]
            .astype("string")
            .fillna("Missing")
            .value_counts()
            .head(15)
            .reset_index()
        )

        counts.columns = ["Category", "Count"]

        fig = px.bar(
            counts,
            x="Category",
            y="Count",
            title=f"Category Distribution: {selected_cat}"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    # Correlation heatmap
    if len(numerical_columns) >= 2:

        st.subheader("Correlation Heatmap")

        correlation = df[numerical_columns].corr()

        fig = px.imshow(
            correlation,
            text_auto=".2f",
            color_continuous_scale="RdBu_r",
            title="Feature Correlation"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    if not numerical_columns and not categorical_columns:
        st.info("No supported numerical or categorical columns found.")
