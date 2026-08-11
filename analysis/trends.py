import pandas as pd
import plotly.express as px


def detect_date_column(df):
    """Detect a likely date column."""

    # Already datetime
    datetime_columns = df.select_dtypes(
        include=["datetime", "datetimetz"]
    ).columns.tolist()

    if datetime_columns:
        return datetime_columns[0]

    # Check date-like column names
    date_keywords = [
        "date",
        "time",
        "month",
        "year",
        "day"
    ]

    for column in df.columns:

        column_lower = str(column).lower()

        if any(
            keyword in column_lower
            for keyword in date_keywords
        ):

            try:

                converted = pd.to_datetime(
                    df[column],
                    errors="coerce"
                )

                # Require at least one valid date
                if converted.notna().sum() > 0:
                    return column

            except Exception:
                continue

    # Last attempt: check object columns
    for column in df.select_dtypes(
        include=["object"]
    ).columns:

        try:

            converted = pd.to_datetime(
                df[column],
                errors="coerce"
            )

            if (
                converted.notna().sum()
                >= max(2, len(df) * 0.5)
            ):
                return column

        except Exception:
            continue

    return None


def create_monthly_trend(
    df,
    date_column,
    metric_column
):
    """Create monthly aggregated trend data."""

    trend_df = df.copy()

    trend_df[date_column] = pd.to_datetime(
        trend_df[date_column],
        errors="coerce"
    )

    trend_df[metric_column] = pd.to_numeric(
        trend_df[metric_column],
        errors="coerce"
    )

    trend_df = trend_df.dropna(
        subset=[
            date_column,
            metric_column
        ]
    )

    if trend_df.empty:
        return pd.DataFrame(
            columns=["Month", metric_column]
        )

    trend_df["Month"] = (
        trend_df[date_column]
        .dt.to_period("M")
        .astype(str)
    )

    monthly_trend = (
        trend_df
        .groupby("Month")[metric_column]
        .sum()
        .reset_index()
        .sort_values("Month")
    )

    return monthly_trend


def create_trend_chart(
    df,
    date_column,
    metric_column
):
    """Create a monthly trend line chart."""

    trend_df = create_monthly_trend(
        df,
        date_column,
        metric_column
    )

    if trend_df.empty:
        return None

    fig = px.line(
        trend_df,
        x="Month",
        y=metric_column,
        markers=True,
        title=f"Monthly {metric_column} Trend"
    )

    fig.update_layout(
        xaxis_title="Month",
        yaxis_title=metric_column
    )

    return fig