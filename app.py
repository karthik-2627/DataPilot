
import streamlit as st
import pandas as pd

from data_loader import load_dataset, get_dataset_overview
from data_profiler import profile_dataset, get_data_quality_score
from data_cleaner import (
    recommend_cleaning,
    clean_dataset,
    get_cleaning_summary
)
from eda_agent import perform_eda
from dashboard import display_dashboard
from insight_agent import (
    generate_insights,
    answer_dataset_question
)
from report_generator import (
    generate_csv,
    generate_excel,
    generate_text_report
)


# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="DataPilot",
    page_icon="📊",
    layout="wide"
)

st.title("🚀 DataPilot")
st.subheader("AI-Powered Automated Data Analysis Agent")

st.markdown(
    """
    Upload any CSV or Excel dataset.

    DataPilot will profile, clean, analyze and visualize
    your dataset automatically.
    """
)


# ----------------------------------
# SESSION STATE
# ----------------------------------

if "cleaned_df" not in st.session_state:
    st.session_state.cleaned_df = None

if "original_df" not in st.session_state:
    st.session_state.original_df = None

if "file_signature" not in st.session_state:
    st.session_state.file_signature = None


# ----------------------------------
# DATASET UPLOAD
# ----------------------------------

uploaded_file = st.file_uploader(
    "Upload your dataset",
    type=["csv", "xlsx", "xls"]
)


if uploaded_file is not None:

    signature = (
        uploaded_file.name,
        uploaded_file.size
    )

    # Reset state when a new file is uploaded
    if signature != st.session_state.file_signature:

        df = load_dataset(uploaded_file)

        if df is not None:

            st.session_state.original_df = df.copy()
            st.session_state.cleaned_df = None
            st.session_state.file_signature = signature

    original_df = st.session_state.original_df

    if original_df is not None:

        st.success(
            f"Successfully loaded: {uploaded_file.name}"
        )

        # ----------------------------------
        # SIDEBAR
        # ----------------------------------

        st.sidebar.title("DataPilot Navigation")

        st.sidebar.info(
            "Your dataset is ready for analysis."
        )

        # ----------------------------------
        # OVERVIEW
        # ----------------------------------

        st.header("1. Dataset Overview")

        overview = get_dataset_overview(original_df)

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Total Rows",
            overview["rows"]
        )

        c2.metric(
            "Total Columns",
            overview["columns"]
        )

        c3.metric(
            "Missing Values",
            overview["missing_values"]
        )

        c4.metric(
            "Duplicate Rows",
            overview["duplicates"]
        )

        st.metric(
            "Data Quality Score",
            f"{get_data_quality_score(original_df)} / 100"
        )

        # ----------------------------------
        # TABS
        # ----------------------------------

        tabs = st.tabs([
            "Dataset Preview",
            "Data Profiling",
            "Data Cleaning",
            "EDA",
            "Dashboard",
            "AI Insights",
            "Data Analyst Chat",
            "Downloads"
        ])


        # ----------------------------------
        # TAB 1: DATASET PREVIEW
        # ----------------------------------

        with tabs[0]:

            st.header("Dataset Preview")

            st.dataframe(
                original_df.head(100),
                use_container_width=True
            )

            st.write("Dataset Information")

            st.write(
                f"Rows: {original_df.shape[0]}"
            )

            st.write(
                f"Columns: {original_df.shape[1]}"
            )

            st.write(
                f"Memory Usage: "
                f"{original_df.memory_usage(deep=True).sum() / 1024:.2f} KB"
            )


        # ----------------------------------
        # TAB 2: DATA PROFILING
        # ----------------------------------

        with tabs[1]:

            st.header("Automated Data Profiling")

            profile = profile_dataset(original_df)

            st.subheader("Column Information")

            column_info = pd.DataFrame({
                "Column": original_df.columns,
                "Data Type": original_df.dtypes.astype(str).values,
                "Missing Values": original_df.isnull().sum().values,
                "Missing Percentage": (
                    original_df.isnull().mean().values * 100
                ).round(2)
            })

            st.dataframe(
                column_info,
                use_container_width=True
            )

            st.subheader("Missing Value Report")

            st.dataframe(
                profile["missing_report"],
                use_container_width=True
            )

            st.subheader("Statistical Summary")

            st.dataframe(
                profile["summary"],
                use_container_width=True
            )

            st.write(
                "**Numerical Columns:**",
                profile["numerical_columns"]
            )

            st.write(
                "**Categorical Columns:**",
                profile["categorical_columns"]
            )


        # ----------------------------------
        # TAB 3: DATA CLEANING
        # ----------------------------------

        with tabs[2]:

            st.header("Automated Data Cleaning")

            st.write(
                "DataPilot recommends suitable methods "
                "for handling missing values."
            )

            recommendations = recommend_cleaning(
                original_df
            )

            if recommendations.empty:

                st.success(
                    "No missing values found!"
                )

            else:

                st.subheader("Cleaning Recommendations")

                st.dataframe(
                    recommendations,
                    use_container_width=True
                )

                st.write(
                    "Review the recommended method for each column."
                )

                approved_methods = {}

                for _, row in recommendations.iterrows():

                    column = row["Column"]

                    recommended = row["Recommended Method"]

                    options = [
                        "mean",
                        "median",
                        "mode",
                        "drop"
                    ]

                    default_index = options.index(recommended)

                    selected_method = st.selectbox(
                        f"Cleaning method for {column}",
                        options,
                        index=default_index,
                        key=f"clean_{column}"
                    )

                    approved_methods[column] = selected_method

                st.divider()

                remove_duplicates = st.checkbox(
                    "Remove duplicate rows",
                    value=False
                )

                if st.button(
                    "Approve and Clean Dataset",
                    type="primary"
                ):

                    cleaned = clean_dataset(
                        original_df,
                        approved_methods,
                        remove_duplicates
                    )

                    st.session_state.cleaned_df = cleaned

                    st.success(
                        "Cleaning completed successfully!"
                    )

            if st.session_state.cleaned_df is not None:

                st.subheader("Cleaning Results")

                cleaned = st.session_state.cleaned_df

                summary = get_cleaning_summary(
                    original_df,
                    cleaned
                )

                st.dataframe(
                    pd.DataFrame(
                        summary.items(),
                        columns=["Metric", "Value"]
                    ),
                    use_container_width=True
                )

                st.write("Cleaned Dataset Preview")

                st.dataframe(
                    cleaned.head(20),
                    use_container_width=True
                )


        # ----------------------------------
        # SELECT DATA FOR ANALYSIS
        # ----------------------------------

        analysis_df = (
            st.session_state.cleaned_df
            if st.session_state.cleaned_df is not None
            else original_df
        )


        # ----------------------------------
        # TAB 4: EDA
        # ----------------------------------

        with tabs[3]:

            st.header("Exploratory Data Analysis")

            eda = perform_eda(analysis_df)

            st.subheader("Numerical Analysis")

            if not eda["numerical_summary"].empty:

                st.dataframe(
                    eda["numerical_summary"],
                    use_container_width=True
                )

            else:

                st.info("No numerical columns available.")

            st.subheader("Categorical Analysis")

            if eda["categorical_summary"]:

                for column, values in eda[
                    "categorical_summary"
                ].items():

                    st.write(f"**{column}**")

                    st.dataframe(values)

            else:

                st.info("No categorical columns available.")

            st.subheader("Correlation Analysis")

            if not eda["correlation"].empty:

                st.dataframe(
                    eda["correlation"],
                    use_container_width=True
                )

            else:

                st.info(
                    "At least two numerical columns are required."
                )

            st.subheader("Outlier Analysis")

            st.dataframe(
                eda["outliers"],
                use_container_width=True
            )


        # ----------------------------------
        # TAB 5: DASHBOARD
        # ----------------------------------

        with tabs[4]:

            display_dashboard(analysis_df)


        # ----------------------------------
        # TAB 6: AI INSIGHTS
        # ----------------------------------

        with tabs[5]:

            st.header("Automated Data Insights")

            insights = generate_insights(
                analysis_df
            )

            for index, insight in enumerate(
                insights,
                start=1
            ):

                st.markdown(
                    f"**{index}.** {insight}"
                )


        # ----------------------------------
        # TAB 7: DATA ANALYST CHAT
        # ----------------------------------

        with tabs[6]:

            st.header("Ask Your Dataset")

            st.write(
                "Ask questions about your uploaded dataset."
            )

            question = st.text_input(
                "Enter your question",
                placeholder="What is the average sales?"
            )

            if st.button("Analyze Question"):

                if question.strip():

                    answer = answer_dataset_question(
                        analysis_df,
                        question
                    )

                    st.success("Analysis Result")

                    st.write(answer)

                else:

                    st.warning(
                        "Please enter a question."
                    )


        # ----------------------------------
        # TAB 8: DOWNLOADS
        # ----------------------------------

        with tabs[7]:

            st.header("Download Your Results")

            st.write(
                "Download the original or cleaned dataset."
            )

            st.download_button(
                "Download Original CSV",
                data=generate_csv(original_df),
                file_name="original_dataset.csv",
                mime="text/csv"
            )

            st.download_button(
                "Download Analysis CSV",
                data=generate_csv(analysis_df),
                file_name="datapilot_cleaned_dataset.csv",
                mime="text/csv"
            )

            st.download_button(
                "Download Analysis Excel",
                data=generate_excel(analysis_df),
                file_name="datapilot_analysis.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )

            insights = generate_insights(
                analysis_df
            )

            report = generate_text_report(
                analysis_df,
                insights
            )

            st.download_button(
                "Download Analysis Report",
                data=report,
                file_name="datapilot_report.txt",
                mime="text/plain"
            )


else:

    st.info(
        "Upload a CSV or Excel file to start using DataPilot."
    )

    st.markdown(
        """
        ### What DataPilot can do

        - Automated data profiling
        - Missing value recommendations
        - Data cleaning with approval
        - Exploratory data analysis
        - Interactive dashboards
        - Automated data insights
        - Dataset question answering
        - Downloadable reports
        """
    )
