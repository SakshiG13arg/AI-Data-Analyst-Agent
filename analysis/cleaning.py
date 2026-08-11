import pandas as pd


def detect_missing_values(df):
    """Return missing-value counts for each column."""

    return df.isnull().sum()


def remove_duplicates(df):
    """Remove duplicate rows."""

    return df.drop_duplicates().reset_index(drop=True)


def fill_missing_numeric(
    df,
    columns,
    method="median"
):
    """Fill missing numeric values using mean or median."""

    data = df.copy()

    for column in columns:

        if column not in data.columns:
            continue

        if not pd.api.types.is_numeric_dtype(
            data[column]
        ):
            continue

        if method == "mean":

            value = data[column].mean()

        else:

            value = data[column].median()

        if pd.notna(value):

            data[column] = data[column].fillna(
                value
            )

    return data


def fill_missing_categorical(
    df,
    columns
):
    """Fill missing categorical values with Unknown."""

    data = df.copy()

    for column in columns:

        if column in data.columns:

            data[column] = data[column].fillna(
                "Unknown"
            )

    return data


def fill_missing_values(df):
    """
    Automatically fill missing values.

    Numeric columns -> median
    Categorical columns -> Unknown
    """

    data = df.copy()

    numeric_columns = (
        data
        .select_dtypes(include="number")
        .columns
        .tolist()
    )

    categorical_columns = (
        data
        .select_dtypes(
            include=["object", "category"]
        )
        .columns
        .tolist()
    )

    data = fill_missing_numeric(
        data,
        numeric_columns,
        method="median"
    )

    data = fill_missing_categorical(
        data,
        categorical_columns
    )

    return data


def drop_missing_rows(df):
    """Remove rows containing missing values."""

    return df.dropna().reset_index(drop=True)


def convert_column_type(
    df,
    column,
    target_type
):
    """Convert a column to the selected data type."""

    data = df.copy()

    if column not in data.columns:
        return data

    if target_type == "Numeric":

        data[column] = pd.to_numeric(
            data[column],
            errors="coerce"
        )

    elif target_type == "String":

        data[column] = data[column].astype(
            "string"
        )

    elif target_type == "Datetime":

        data[column] = pd.to_datetime(
            data[column],
            errors="coerce"
        )

    return data


def convert_data_types(df):
    """
    Automatically attempt safe data-type corrections.
    """

    data = df.copy()

    for column in data.columns:

        # Don't alter already numeric columns
        if pd.api.types.is_numeric_dtype(
            data[column]
        ):
            continue

        # Try datetime only for date-like names
        column_lower = str(column).lower()

        date_keywords = [
            "date",
            "time",
            "year",
            "month",
            "day"
        ]

        if any(
            keyword in column_lower
            for keyword in date_keywords
        ):

            converted = pd.to_datetime(
                data[column],
                errors="coerce"
            )

            if (
                converted.notna().sum()
                >= max(2, len(data) * 0.5)
            ):

                data[column] = converted
                continue

        # Try numeric conversion
        converted_numeric = pd.to_numeric(
            data[column],
            errors="coerce"
        )

        if (
            converted_numeric.notna().sum()
            >= max(2, len(data) * 0.8)
        ):

            data[column] = converted_numeric

    return data