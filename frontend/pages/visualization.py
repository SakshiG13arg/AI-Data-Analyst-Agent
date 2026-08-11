import streamlit as st

from analysis.visualization import (
    create_bar_chart,
    create_line_chart,
    create_pie_chart,
    create_histogram,
    create_box_plot,
    create_scatter_plot,
    create_correlation_heatmap
)

from analysis.trends import (
    detect_date_column,
    create_monthly_trend,
    create_trend_chart
)


def show_visualization(df):
    """Display visualization tools."""

    st.header("📊 Data Visualization")

    if df is None:
        st.info("Upload a dataset first.")
        return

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

    chart_type = st.selectbox(
        "Select Chart Type",
        [
            "Bar Chart",
            "Line Chart",
            "Pie Chart",
            "Histogram",
            "Box Plot",
            "Scatter Plot",
            "Correlation Heatmap",
            "Trend Analysis"
        ]
    )

    # =====================================================
    # Correlation Heatmap
    # =====================================================

    if chart_type == "Correlation Heatmap":

        if len(numeric_columns) < 2:

            st.warning(
                "At least two numeric columns are required."
            )

        else:

            fig = create_correlation_heatmap(df)

            if fig is not None:
                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

        return

    # =====================================================
    # Histogram
    # =====================================================

    if chart_type == "Histogram":

        if not numeric_columns:

            st.warning(
                "No numeric columns available."
            )

            return

        column = st.selectbox(
            "Select Numeric Column",
            numeric_columns,
            key="histogram_page_column"
        )

        if st.button(
            "Generate Histogram",
            key="histogram_page_button"
        ):

            fig = create_histogram(
                df,
                column
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        return

    # =====================================================
    # Pie Chart
    # =====================================================

    if chart_type == "Pie Chart":

        if not categorical_columns:

            st.warning(
                "A pie chart requires a categorical column."
            )

            return

        category_column = st.selectbox(
            "Select Category",
            categorical_columns,
            key="pie_category"
        )

        use_metric = st.checkbox(
            "Use a numeric metric",
            value=True,
            key="pie_use_metric"
        )

        if use_metric and numeric_columns:

            metric_column = st.selectbox(
                "Select Numeric Metric",
                numeric_columns,
                key="pie_metric"
            )

            if st.button(
                "Generate Pie Chart",
                key="pie_button"
            ):

                fig = create_pie_chart(
                    df,
                    category_column,
                    metric_column
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

        else:

            if st.button(
                "Generate Pie Chart",
                key="pie_count_button"
            ):

                fig = create_pie_chart(
                    df,
                    category_column
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

        return

    # =====================================================
    # Trend Analysis
    # =====================================================

    if chart_type == "Trend Analysis":

        date_column = detect_date_column(df)

        if date_column is None:

            st.warning(
                "No date column could be detected."
            )

            return

        if not numeric_columns:

            st.warning(
                "No numeric columns available for trend analysis."
            )

            return

        st.info(
            f"Detected date column: **{date_column}**"
        )

        metric_column = st.selectbox(
            "Select Metric",
            numeric_columns,
            key="trend_metric"
        )

        fig = create_trend_chart(
            df,
            date_column,
            metric_column
        )

        if fig is not None:

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            trend_df = create_monthly_trend(
                df,
                date_column,
                metric_column
            )

            st.subheader("📈 Monthly Trend Data")

            st.dataframe(
                trend_df,
                use_container_width=True
            )

        else:

            st.warning(
                "Unable to generate trend analysis."
            )

        return

    # =====================================================
    # Bar Chart
    # =====================================================

    if chart_type == "Bar Chart":

        if not categorical_columns or not numeric_columns:

            st.warning(
                "A bar chart requires a categorical "
                "and numeric column."
            )

            return

        x_column = st.selectbox(
            "Select Category",
            categorical_columns,
            key="bar_x"
        )

        y_column = st.selectbox(
            "Select Numeric Metric",
            numeric_columns,
            key="bar_y"
        )

        if st.button(
            "Generate Bar Chart",
            key="bar_button"
        ):

            fig = create_bar_chart(
                df,
                x_column,
                y_column
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        return

    # =====================================================
    # Line Chart
    # =====================================================

    if chart_type == "Line Chart":

        if not numeric_columns:

            st.warning(
                "A line chart requires a numeric column."
            )

            return

        x_options = (
            categorical_columns
            + numeric_columns
        )

        x_column = st.selectbox(
            "Select X-axis",
            x_options,
            key="line_x"
        )

        y_column = st.selectbox(
            "Select Numeric Y-axis",
            numeric_columns,
            key="line_y"
        )

        if st.button(
            "Generate Line Chart",
            key="line_button"
        ):

            fig = create_line_chart(
                df,
                x_column,
                y_column
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        return

    # =====================================================
    # Box Plot
    # =====================================================

    if chart_type == "Box Plot":

        if not numeric_columns:

            st.warning(
                "A box plot requires a numeric column."
            )

            return

        x_column = None

        if categorical_columns:

            x_column = st.selectbox(
                "Select Category (Optional)",
                ["None"] + categorical_columns,
                key="box_x"
            )

            if x_column == "None":
                x_column = None

        y_column = st.selectbox(
            "Select Numeric Column",
            numeric_columns,
            key="box_y"
        )

        if st.button(
            "Generate Box Plot",
            key="box_button"
        ):

            fig = create_box_plot(
                df,
                x_column,
                y_column
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        return

    # =====================================================
    # Scatter Plot
    # =====================================================

    if chart_type == "Scatter Plot":

        if len(numeric_columns) < 2:

            st.warning(
                "A scatter plot requires at least "
                "two numeric columns."
            )

            return

        x_column = st.selectbox(
            "Select X-axis",
            numeric_columns,
            key="scatter_x"
        )

        y_column = st.selectbox(
            "Select Y-axis",
            numeric_columns,
            key="scatter_y"
        )

        if st.button(
            "Generate Scatter Plot",
            key="scatter_button"
        ):

            fig = create_scatter_plot(
                df,
                x_column,
                y_column
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )