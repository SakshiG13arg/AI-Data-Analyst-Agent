import pandas as pd


def get_numeric_statistics(df):
    """Return descriptive statistics for numeric columns."""

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.empty:
        return pd.DataFrame()

    return numeric_df.describe().T


def get_categorical_statistics(df):
    """Return basic statistics for categorical columns."""

    categorical_columns = df.select_dtypes(
        include=["object", "category"]
    ).columns

    results = []

    for column in categorical_columns:
        results.append({
            "column": column,
            "unique_values": df[column].nunique(),
            "most_common": (
                df[column].mode().iloc[0]
                if not df[column].mode().empty
                else None
            )
        })

    return pd.DataFrame(results)


def get_dataset_statistics(df):
    """Return overall dataset statistics."""

    return {
        "rows": len(df),
        "columns": len(df.columns),
        "numeric_columns": len(
            df.select_dtypes(include="number").columns
        ),
        "categorical_columns": len(
            df.select_dtypes(
                include=["object", "category"]
            ).columns
        ),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum())
    }