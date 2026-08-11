import pandas as pd


def _validate_columns(df, category_column=None, metric_column=None):
    """Validate columns used by query operations."""

    if category_column is not None:
        if category_column not in df.columns:
            raise ValueError(
                f"Column '{category_column}' does not exist."
            )

    if metric_column is not None:
        if metric_column not in df.columns:
            raise ValueError(
                f"Column '{metric_column}' does not exist."
            )

        if not pd.api.types.is_numeric_dtype(
            df[metric_column]
        ):
            raise ValueError(
                f"Column '{metric_column}' must be numeric."
            )


def total_value(df, column):
    """Calculate the total of a numeric column."""

    _validate_columns(
        df,
        metric_column=column
    )

    return df[column].sum()


def average_value(df, column):
    """Calculate the average of a numeric column."""

    _validate_columns(
        df,
        metric_column=column
    )

    return df[column].mean()


def maximum_value(df, column):
    """Find the maximum value."""

    _validate_columns(
        df,
        metric_column=column
    )

    return df[column].max()


def minimum_value(df, column):
    """Find the minimum value."""

    _validate_columns(
        df,
        metric_column=column
    )

    return df[column].min()


def count_rows(df):
    """Count the number of rows."""

    return len(df)


def top_categories(
    df,
    category_column,
    metric_column,
    n=5
):
    """Return the top N categories by total metric."""

    _validate_columns(
        df,
        category_column,
        metric_column
    )

    n = max(1, int(n))

    return (
        df.groupby(category_column)[metric_column]
        .sum()
        .sort_values(ascending=False)
        .head(n)
    )


def bottom_categories(
    df,
    category_column,
    metric_column,
    n=5
):
    """Return the bottom N categories by total metric."""

    _validate_columns(
        df,
        category_column,
        metric_column
    )

    n = max(1, int(n))

    return (
        df.groupby(category_column)[metric_column]
        .sum()
        .sort_values(ascending=True)
        .head(n)
    )


def highest_category(
    df,
    category_column,
    metric_column
):
    """Find the category with the highest total metric."""

    result = top_categories(
        df,
        category_column,
        metric_column,
        n=1
    )

    if result.empty:
        return None, None

    return result.index[0], result.iloc[0]


def lowest_category(
    df,
    category_column,
    metric_column
):
    """Find the category with the lowest total metric."""

    result = bottom_categories(
        df,
        category_column,
        metric_column,
        n=1
    )

    if result.empty:
        return None, None

    return result.index[0], result.iloc[0]


def monthly_trend(
    df,
    date_column,
    metric_column
):
    """Calculate monthly totals for a numeric metric."""

    _validate_columns(
        df,
        metric_column=metric_column
    )

    if date_column not in df.columns:
        raise ValueError(
            f"Column '{date_column}' does not exist."
        )

    data = df.copy()

    data[date_column] = pd.to_datetime(
        data[date_column],
        errors="coerce"
    )

    data = data.dropna(
        subset=[date_column]
    )

    if data.empty:
        return pd.DataFrame(
            columns=["Month", metric_column]
        )

    data["Month"] = (
        data[date_column]
        .dt.to_period("M")
        .astype(str)
    )

    return (
        data.groupby("Month")[metric_column]
        .sum()
        .reset_index()
    )