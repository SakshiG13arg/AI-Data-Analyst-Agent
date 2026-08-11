import plotly.express as px


def create_bar_chart(df, x_column, y_column):
    """Create a bar chart."""

    return px.bar(
        df,
        x=x_column,
        y=y_column,
        title=f"{y_column} by {x_column}"
    )


def create_line_chart(df, x_column, y_column):
    """Create a line chart."""

    return px.line(
        df,
        x=x_column,
        y=y_column,
        title=f"{y_column} over {x_column}"
    )


def create_pie_chart(df, names_column, values_column=None):
    """Create a pie chart."""

    if values_column is None:

        counts = (
            df[names_column]
            .value_counts()
            .reset_index()
        )

        counts.columns = [
            names_column,
            "count"
        ]

        return px.pie(
            counts,
            names=names_column,
            values="count",
            title=f"Distribution of {names_column}"
        )

    grouped = (
        df.groupby(names_column)[values_column]
        .sum()
        .reset_index()
    )

    return px.pie(
        grouped,
        names=names_column,
        values=values_column,
        title=f"{values_column} by {names_column}"
    )


def create_histogram(df, column):
    """Create a histogram."""

    return px.histogram(
        df,
        x=column,
        title=f"Distribution of {column}"
    )


def create_box_plot(df, x_column, y_column):
    """Create a box plot."""

    return px.box(
        df,
        x=x_column,
        y=y_column,
        title=f"{y_column} by {x_column}"
    )


def create_scatter_plot(df, x_column, y_column):
    """Create a scatter plot."""

    return px.scatter(
        df,
        x=x_column,
        y=y_column,
        title=f"{y_column} vs {x_column}"
    )


def create_correlation_heatmap(df):
    """Create a correlation heatmap."""

    numeric_df = df.select_dtypes(
        include="number"
    )

    if numeric_df.shape[1] < 2:
        return None

    correlation = numeric_df.corr()

    return px.imshow(
        correlation,
        text_auto=True,
        title="Correlation Heatmap"
    )