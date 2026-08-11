import streamlit as st

from analysis.profiler import (
    get_basic_info,
    get_column_info,
    get_numeric_columns,
    get_categorical_columns
)


def show_dashboard(df):
    """Display the main dataset dashboard."""

    st.header("📊 Dashboard")

    if df is None:
        st.info("Upload a dataset first.")
        return

    # =====================================================
    # Dataset Overview
    # =====================================================

    info = get_basic_info(df)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Rows",
        info["rows"]
    )

    col2.metric(
        "Columns",
        info["columns"]
    )

    col3.metric(
        "Missing Values",
        info["missing_values"]
    )

    col4.metric(
        "Duplicates",
        info["duplicates"]
    )

    # =====================================================
    # Dataset Preview
    # =====================================================

    st.subheader("👀 Dataset Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True
    )

    # =====================================================
    # Column Information
    # =====================================================

    st.subheader("📋 Column Information")

    column_info = get_column_info(df)

    st.dataframe(
        column_info,
        use_container_width=True
    )

    # =====================================================
    # Column Categories
    # =====================================================

    st.subheader("📊 Column Categories")

    numeric_columns = get_numeric_columns(df)
    categorical_columns = get_categorical_columns(df)

    col1, col2 = st.columns(2)

    with col1:

        st.write("**Numeric Columns**")

        if numeric_columns:
            st.write(numeric_columns)
        else:
            st.info("No numeric columns found.")

    with col2:

        st.write("**Categorical Columns**")

        if categorical_columns:
            st.write(categorical_columns)
        else:
            st.info("No categorical columns found.")