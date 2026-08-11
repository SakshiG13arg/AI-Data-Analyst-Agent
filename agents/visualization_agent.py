def detect_columns(df, question):
    """Detect dataset columns mentioned in the question."""

    question_lower = question.lower()

    detected = []

    for column in df.columns:

        column_name = str(column).lower()

        if column_name in question_lower:
            detected.append(column)

    return detected


def choose_chart_type(question):
    """Determine the appropriate chart type."""

    question_lower = question.lower()

    if any(
        word in question_lower
        for word in [
            "trend",
            "over time",
            "monthly",
            "daily",
            "yearly",
            "timeline"
        ]
    ):
        return "Line Chart"

    if any(
        word in question_lower
        for word in [
            "distribution",
            "frequency",
            "histogram"
        ]
    ):
        return "Histogram"

    if "correlation" in question_lower:
        return "Correlation Heatmap"

    if any(
        word in question_lower
        for word in [
            "relationship",
            "scatter"
        ]
    ):
        return "Scatter Plot"

    if any(
        word in question_lower
        for word in [
            "share",
            "percentage",
            "proportion"
        ]
    ):
        return "Pie Chart"

    if any(
        word in question_lower
        for word in [
            "box plot",
            "outlier"
        ]
    ):
        return "Box Plot"

    return "Bar Chart"


def create_chart_plan(df, question):
    """Create a chart plan from the user's question."""

    chart_type = choose_chart_type(question)

    detected_columns = detect_columns(
        df,
        question
    )

    numeric_columns = (
        df.select_dtypes(include="number")
        .columns
        .tolist()
    )

    categorical_columns = (
        df.select_dtypes(
            include=["object", "category"]
        )
        .columns
        .tolist()
    )

    datetime_columns = (
        df.select_dtypes(
            include=["datetime"]
        )
        .columns
        .tolist()
    )

    x_column = None
    y_column = None

    # Prefer columns explicitly mentioned
    for column in detected_columns:

        if column in numeric_columns:
            y_column = column

        elif column in (
            categorical_columns + datetime_columns
        ):
            x_column = column

    # Fallback X column
    if x_column is None:

        if datetime_columns:
            x_column = datetime_columns[0]

        elif categorical_columns:
            x_column = categorical_columns[0]

    # Fallback Y column
    if y_column is None and numeric_columns:
        y_column = numeric_columns[0]

    # Scatter plot needs two numeric columns
    if chart_type == "Scatter Plot":

        if len(numeric_columns) >= 2:

            if x_column not in numeric_columns:
                x_column = numeric_columns[0]

            if y_column == x_column:
                y_column = numeric_columns[1]

    return {
        "chart_type": chart_type,
        "x_column": x_column,
        "y_column": y_column
    }


def generate_chart(df, chart_plan):
    """Generate a Plotly chart from a chart plan."""

    from analysis.visualization import (
        create_bar_chart,
        create_line_chart,
        create_pie_chart,
        create_histogram,
        create_box_plot,
        create_scatter_plot,
        create_correlation_heatmap
    )

    chart_type = chart_plan.get("chart_type")
    x_column = chart_plan.get("x_column")
    y_column = chart_plan.get("y_column")

    if chart_type == "Correlation Heatmap":
        return create_correlation_heatmap(df)

    if chart_type == "Histogram":

        if y_column is None:
            return None

        return create_histogram(
            df,
            y_column
        )

    if chart_type == "Bar Chart":

        if x_column is None or y_column is None:
            return None

        return create_bar_chart(
            df,
            x_column,
            y_column
        )

    if chart_type == "Line Chart":

        if x_column is None or y_column is None:
            return None

        return create_line_chart(
            df,
            x_column,
            y_column
        )

    if chart_type == "Pie Chart":

        if x_column is None or y_column is None:
            return None

        return create_pie_chart(
            df,
            x_column,
            y_column
        )

    if chart_type == "Box Plot":

        if y_column is None:
            return None

        return create_box_plot(
            df,
            x_column,
            y_column
        )

    if chart_type == "Scatter Plot":

        if x_column is None or y_column is None:
            return None

        return create_scatter_plot(
            df,
            x_column,
            y_column
        )

    return None


def explain_chart(df, chart_plan):
    """Generate a natural-language chart explanation."""

    from llm.ollama import ask_ollama

    chart_type = chart_plan.get("chart_type")
    x_column = chart_plan.get("x_column")
    y_column = chart_plan.get("y_column")

    if (
        x_column in df.columns
        and y_column in df.columns
    ):

        chart_data = (
            df[[x_column, y_column]]
            .dropna()
            .head(100)
            .to_string(index=False)
        )

    else:

        chart_data = "Chart data unavailable."

    prompt = f"""
You are an AI Data Analyst.

Analyze this chart.

Chart type:
{chart_type}

X-axis:
{x_column}

Y-axis:
{y_column}

Dataset values:
{chart_data}

Provide a concise business-oriented explanation.

Mention:
- Main trend or pattern
- Highest or lowest values when relevant
- Noticeable increases or decreases
- One useful business observation

Do not invent information.

Return only the explanation.
"""

    response = ask_ollama(prompt)

    return response.strip()