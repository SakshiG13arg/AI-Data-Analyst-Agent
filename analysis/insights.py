import pandas as pd


def generate_basic_insights(df):
    """
    Generate automatic insights from a dataset.
    """

    insights = []

    # -------------------------------------------------
    # Dataset size
    # -------------------------------------------------

    rows, columns = df.shape

    insights.append(
        f"The dataset contains {rows} rows and {columns} columns."
    )


    # -------------------------------------------------
    # Missing values
    # -------------------------------------------------

    total_missing = int(
        df.isnull().sum().sum()
    )

    if total_missing == 0:

        insights.append(
            "The dataset contains no missing values."
        )

    else:

        insights.append(
            f"The dataset contains {total_missing} missing values."
        )


    # -------------------------------------------------
    # Duplicate rows
    # -------------------------------------------------

    duplicates = int(
        df.duplicated().sum()
    )

    if duplicates == 0:

        insights.append(
            "No duplicate rows were detected."
        )

    else:

        insights.append(
            f"{duplicates} duplicate rows were detected."
        )


    # -------------------------------------------------
    # Numeric columns
    # -------------------------------------------------

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()


    for column in numeric_columns:

        if df[column].dropna().empty:
            continue

        mean_value = df[column].mean()
        max_value = df[column].max()
        min_value = df[column].min()

        insights.append(
            f"{column}: average = {mean_value:.2f}, "
            f"minimum = {min_value:.2f}, "
            f"maximum = {max_value:.2f}."
        )


        # -------------------------------------------------
    # Categorical columns and top values
    # -------------------------------------------------

    categorical_columns = df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()


    for column in categorical_columns:

        if df[column].dropna().empty:
            continue

        value_counts = df[column].value_counts()

        if value_counts.empty:
            continue

        top_value = value_counts.index[0]
        top_count = value_counts.iloc[0]

        insights.append(
            f"{column}: '{top_value}' is the most common "
            f"value with {top_count} records."
        )


        # ---------------------------------------------
        # Numeric comparison
        # ---------------------------------------------

        for numeric_column in numeric_columns:

            grouped = (
                df.groupby(column)[numeric_column]
                .sum()
                .sort_values(ascending=False)
            )

            if not grouped.empty:

                top_category = grouped.index[0]
                top_amount = grouped.iloc[0]

                insights.append(
                    f"{top_category} has the highest total "
                    f"{numeric_column} ({top_amount:.2f}) "
                    f"among {column} categories."
                )


    return insights