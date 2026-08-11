import pandas as pd


def get_model_ready_data(df, target_column):
    """Prepare numeric data for future ML models."""

    if target_column not in df.columns:
        raise ValueError(
            f"Target column '{target_column}' not found."
        )

    numeric_df = df.select_dtypes(
        include="number"
    ).copy()

    if target_column not in numeric_df.columns:
        raise ValueError(
            "Target column must be numeric for this function."
        )

    X = numeric_df.drop(columns=[target_column])
    y = numeric_df[target_column]

    return X, y