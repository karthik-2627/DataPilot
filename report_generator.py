
import pandas as pd
from io import BytesIO
from datetime import datetime


def generate_csv(df):

    return df.to_csv(index=False).encode("utf-8")


def generate_excel(df):

    output = BytesIO()

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        df.to_excel(
            writer,
            sheet_name="Cleaned Data",
            index=False
        )

    return output.getvalue()


def generate_text_report(df, insights):

    lines = []

    lines.append("DATAPILOT - DATA ANALYSIS REPORT")
    lines.append("=" * 45)

    lines.append(
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    )

    lines.append(
        f"Total Rows: {df.shape[0]}"
    )

    lines.append(
        f"Total Columns: {df.shape[1]}"
    )

    lines.append(
        f"Missing Values: {df.isnull().sum().sum()}"
    )

    lines.append(
        f"Duplicate Rows: {df.duplicated().sum()}"
    )

    lines.append("")
    lines.append("AI-STYLE DATA INSIGHTS")
    lines.append("=" * 45)

    for index, insight in enumerate(insights, start=1):

        lines.append(f"{index}. {insight}")

    return "\n".join(lines).encode("utf-8")
