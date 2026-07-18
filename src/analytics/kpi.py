import pandas as pd


def generate_kpis(df: pd.DataFrame):

    kpis = {}

    # ---------------------------
    # Basic Information
    # ---------------------------

    kpis["Rows"] = len(df)
    kpis["Columns"] = len(df.columns)

    if df.empty:
        return kpis

    # ---------------------------
    # Numeric Columns
    # ---------------------------

    numeric_cols = df.select_dtypes(include="number").columns

    if len(numeric_cols) > 0:

        first_numeric = numeric_cols[0]

        kpis["Total"] = round(df[first_numeric].sum(), 2)

        kpis["Average"] = round(df[first_numeric].mean(), 2)

        kpis["Maximum"] = round(df[first_numeric].max(), 2)

        kpis["Minimum"] = round(df[first_numeric].min(), 2)

    # ---------------------------
    # Best Performing Category
    # ---------------------------

    if len(df.columns) >= 2:

        category = df.columns[0]
        value = df.columns[1]

        if pd.api.types.is_numeric_dtype(df[value]):

            best = df.loc[df[value].idxmax()]

            kpis["Top " + category] = best[category]

            kpis["Top Value"] = best[value]

    return kpis