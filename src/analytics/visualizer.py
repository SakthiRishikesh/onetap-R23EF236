import pandas as pd
import plotly.express as px


def create_chart(df: pd.DataFrame):

    if df.empty:
        return None

    # Get numeric columns
    numeric_cols = df.select_dtypes(include="number").columns.tolist()

    # Get categorical columns
    categorical_cols = df.select_dtypes(exclude="number").columns.tolist()

    # -----------------------------
    # Case 1
    # One category + one numeric
    # -----------------------------
    if len(categorical_cols) >= 1 and len(numeric_cols) >= 1:

        x = categorical_cols[0]
        y = numeric_cols[0]

        # Small number of categories → Pie chart
        if len(df) <= 8:

            fig = px.pie(
                df,
                names=x,
                values=y,
                title=f"{y} by {x}"
            )

            return fig

        # Larger dataset → Bar chart

        fig = px.bar(
            df,
            x=x,
            y=y,
            title=f"{y} by {x}",
            text_auto=True
        )

        return fig

    # -----------------------------
    # Case 2
    # Two numeric columns
    # -----------------------------

    if len(numeric_cols) >= 2:

        fig = px.scatter(
            df,
            x=numeric_cols[0],
            y=numeric_cols[1],
            title="Scatter Plot"
        )

        return fig

    # -----------------------------
    # Case 3
    # One numeric column
    # -----------------------------

    if len(numeric_cols) == 1:

        fig = px.histogram(
            df,
            x=numeric_cols[0],
            title=f"Distribution of {numeric_cols[0]}"
        )

        return fig

    return None