import streamlit as st

from analysis.cleaning import (
    remove_duplicates,
    fill_missing_numeric,
    fill_missing_categorical,
    drop_missing_rows,
    convert_column_type
)


def show_cleaning(df):
    """Display dataset cleaning tools."""

    st.header("🧹 Data Cleaning")

    if df is None:
        st.info("Upload a dataset first.")
        return df

    cleaned_df = df.copy()

    # =====================================================
    # Duplicate Removal
    # =====================================================

    st.subheader("🔁 Duplicate Rows")

    remove_dupes = st.checkbox(
        "Remove duplicate rows"
    )

    if remove_dupes:

        original_rows = len(cleaned_df)

        cleaned_df = remove_duplicates(
            cleaned_df
        )

        removed = (
            original_rows - len(cleaned_df)
        )

        st.success(
            f"Removed {removed} duplicate rows."
        )

    # =====================================================
    # Missing Values
    # =====================================================

    st.subheader("❓ Missing Values")

    missing = cleaned_df.isnull().sum()
    missing = missing[missing > 0]

    if missing.empty:

        st.success(
            "No missing values detected."
        )

    else:

        st.dataframe(
            missing.rename("Missing Values"),
            use_container_width=True
        )

        missing_action = st.selectbox(
            "Choose how to handle missing values",
            [
                "Do nothing",
                "Fill numeric with median",
                "Fill numeric with mean",
                "Fill categorical with Unknown",
                "Drop rows with missing values"
            ]
        )

        if missing_action == "Fill numeric with median":

            numeric_columns = (
                cleaned_df
                .select_dtypes(
                    include="number"
                )
                .columns
                .tolist()
            )

            cleaned_df = fill_missing_numeric(
                cleaned_df,
                numeric_columns,
                method="median"
            )

            st.success(
                "Numeric missing values filled using median."
            )

        elif missing_action == "Fill numeric with mean":

            numeric_columns = (
                cleaned_df
                .select_dtypes(
                    include="number"
                )
                .columns
                .tolist()
            )

            cleaned_df = fill_missing_numeric(
                cleaned_df,
                numeric_columns,
                method="mean"
            )

            st.success(
                "Numeric missing values filled using mean."
            )

        elif missing_action == "Fill categorical with Unknown":

            categorical_columns = (
                cleaned_df
                .select_dtypes(
                    include=["object", "category"]
                )
                .columns
                .tolist()
            )

            cleaned_df = fill_missing_categorical(
                cleaned_df,
                categorical_columns
            )

            st.success(
                "Categorical missing values filled with Unknown."
            )

        elif missing_action == "Drop rows with missing values":

            original_rows = len(cleaned_df)

            cleaned_df = drop_missing_rows(
                cleaned_df
            )

            removed = (
                original_rows - len(cleaned_df)
            )

            st.success(
                f"Removed {removed} rows."
            )

    # =====================================================
    # Data Type Correction
    # =====================================================

    st.subheader("🔧 Data Type Correction")

    if len(cleaned_df.columns) > 0:

        column = st.selectbox(
            "Select Column",
            cleaned_df.columns,
            key="cleaning_type_column"
        )

        target_type = st.selectbox(
            "Convert To",
            [
                "Numeric",
                "String",
                "Datetime"
            ],
            key="cleaning_target_type"
        )

        if st.button(
            "Convert Data Type",
            key="cleaning_convert_button"
        ):

            cleaned_df = convert_column_type(
                cleaned_df,
                column,
                target_type
            )

            st.success(
                f"{column} converted to {target_type}."
            )

    # =====================================================
    # Preview
    # =====================================================

    st.subheader("✨ Cleaned Dataset")

    st.dataframe(
        cleaned_df.head(20),
        use_container_width=True
    )

    # =====================================================
    # Summary
    # =====================================================

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Rows",
        len(cleaned_df)
    )

    col2.metric(
        "Columns",
        len(cleaned_df.columns)
    )

    col3.metric(
        "Missing Values",
        int(cleaned_df.isnull().sum().sum())
    )

    # =====================================================
    # Download
    # =====================================================

    st.subheader("⬇️ Download Cleaned Dataset")

    csv_data = cleaned_df.to_csv(
        index=False
    )

    st.download_button(
        "Download Cleaned CSV",
        data=csv_data,
        file_name="cleaned_dataset.csv",
        mime="text/csv",
        key="download_cleaned_csv"
    )

    return cleaned_df