import pandas as pd


def get_basic_info(df):
    """Return basic information about the dataset."""

    return {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "missing_values": int(
            df.isnull().sum().sum()
        ),
        "duplicates": int(
            df.duplicated().sum()
        )
    }


def get_column_info(df):
    """Return information about every column."""

    data = []

    for column in df.columns:

        data.append({
            "Column": column,
            "Data Type": str(df[column].dtype),
            "Missing Values": int(
                df[column].isnull().sum()
            ),
            "Unique Values": int(
                df[column].nunique()
            )
        })

    return pd.DataFrame(data)


def get_numeric_columns(df):
    """Return numeric column names."""

    return df.select_dtypes(
        include="number"
    ).columns.tolist()


def get_categorical_columns(df):
    """Return categorical column names."""

    return df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()


def profile_dataset(df):
    """Create a complete dataset profile."""

    return {
        "basic_info": get_basic_info(df),
        "column_info": get_column_info(df),
        "numeric_columns": get_numeric_columns(df),
        "categorical_columns": get_categorical_columns(df),
        "missing_values": df.isnull().sum().to_dict()
    }