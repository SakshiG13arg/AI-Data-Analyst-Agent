from analysis.query_engine import (
    total_value,
    average_value,
    maximum_value,
    minimum_value,
    count_rows,
    top_categories,
    bottom_categories,
    highest_category,
    lowest_category,
    monthly_trend
)


def execute_query(df, query):
    """Execute a structured query using Pandas."""

    operation = query.get("operation")

    try:

        # =================================================
        # Simple numeric operations
        # =================================================

        if operation == "total":

            column = query.get("metric_column")

            return total_value(df, column)


        if operation == "average":

            column = query.get("metric_column")

            return average_value(df, column)


        if operation == "maximum":

            column = query.get("metric_column")

            return maximum_value(df, column)


        if operation == "minimum":

            column = query.get("metric_column")

            return minimum_value(df, column)


        if operation == "count":

            return count_rows(df)


        # =================================================
        # Highest category
        # =================================================

        if operation == "highest_category":

            category_column = query.get(
                "category_column"
            )

            metric_column = query.get(
                "metric_column"
            )

            category, value = highest_category(
                df,
                category_column,
                metric_column
            )

            return {
                "category": category,
                "value": value
            }


        # =================================================
        # Lowest category
        # =================================================

        if operation == "lowest_category":

            category_column = query.get(
                "category_column"
            )

            metric_column = query.get(
                "metric_column"
            )

            category, value = lowest_category(
                df,
                category_column,
                metric_column
            )

            return {
                "category": category,
                "value": value
            }


        # =================================================
        # Top categories
        # =================================================

        if operation == "top_categories":

            category_column = query.get(
                "category_column"
            )

            metric_column = query.get(
                "metric_column"
            )

            n = int(
                query.get("n", 5)
            )

            result = top_categories(
                df,
                category_column,
                metric_column,
                n
            )

            return result.to_dict()


        # =================================================
        # Bottom categories
        # =================================================

        if operation == "bottom_categories":

            category_column = query.get(
                "category_column"
            )

            metric_column = query.get(
                "metric_column"
            )

            n = int(
                query.get("n", 5)
            )

            result = bottom_categories(
                df,
                category_column,
                metric_column,
                n
            )

            return result.to_dict()


        # =================================================
        # Trend analysis
        # =================================================

        if operation == "trend":

            date_column = query.get(
                "date_column"
            )

            metric_column = query.get(
                "metric_column"
            )

            return monthly_trend(
                df,
                date_column,
                metric_column
            )


        return {
            "error": "Unsupported operation."
        }

    except Exception as e:

        return {
            "error": f"Query execution failed: {e}"
        }