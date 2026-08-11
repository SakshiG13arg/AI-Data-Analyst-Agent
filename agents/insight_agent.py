def detect_business_metric(df):
    """Detect the most likely business metric column."""

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    priority_keywords = [
        "sales",
        "revenue",
        "profit",
        "amount",
        "income",
        "price",
        "value",
        "total"
    ]

    for keyword in priority_keywords:
        for column in numeric_columns:
            if keyword in column.lower():
                return column

    return numeric_columns[0] if numeric_columns else None


def detect_business_category(df):
    """Detect the most useful categorical column."""

    categorical_columns = df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    priority_keywords = [
        "city",
        "region",
        "country",
        "category",
        "product",
        "customer",
        "segment",
        "department",
        "type"
    ]

    for keyword in priority_keywords:
        for column in categorical_columns:
            if keyword in column.lower():
                return column

    return categorical_columns[0] if categorical_columns else None


def generate_business_recommendations(df):
    """Generate data-driven business recommendations."""

    recommendations = []

    numeric_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    if not numeric_columns:
        return [
            "The dataset does not contain numeric variables "
            "suitable for business analysis."
        ]

    metric_column = detect_business_metric(df)

    if metric_column is None:
        return ["No suitable business metric was detected."]

    category_column = detect_business_category(df)

    if category_column:

        grouped = (
            df.groupby(category_column)[metric_column]
            .sum()
            .sort_values(ascending=False)
        )

        if not grouped.empty:

            highest_category = grouped.index[0]
            highest_value = grouped.iloc[0]

            lowest_category = grouped.index[-1]
            lowest_value = grouped.iloc[-1]

            recommendations.append(
                f"{highest_category} is the strongest performing "
                f"{category_column} based on total {metric_column} "
                f"({highest_value:,.2f}). Consider maintaining or "
                f"increasing resources in this segment."
            )

            if len(grouped) > 1 and lowest_value < highest_value:

                recommendations.append(
                    f"{lowest_category} has the lowest total "
                    f"{metric_column} ({lowest_value:,.2f}). "
                    f"Consider investigating pricing, demand, "
                    f"customer engagement, or other factors "
                    f"affecting performance."
                )

                performance_gap = highest_value - lowest_value

                recommendations.append(
                    f"The performance gap between the highest and "
                    f"lowest {category_column} is "
                    f"{performance_gap:,.2f}. Investigating the "
                    f"causes may reveal opportunities for improvement."
                )

    missing_values = int(df.isnull().sum().sum())

    if missing_values > 0:
        recommendations.append(
            f"The dataset contains {missing_values} missing values. "
            f"Improving data collection and data quality processes "
            f"could make future analysis more reliable."
        )

    duplicates = int(df.duplicated().sum())

    if duplicates > 0:
        recommendations.append(
            f"{duplicates} duplicate rows were detected. "
            f"Consider reviewing the data pipeline to prevent "
            f"duplicate records."
        )

    return recommendations