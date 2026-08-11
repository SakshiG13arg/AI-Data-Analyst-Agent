import streamlit as st
import pandas as pd

from frontend.pages.dashboard import show_dashboard
from frontend.pages.cleaning import show_cleaning
from frontend.pages.visualization import show_visualization
from frontend.pages.ai_chat import show_ai_chat
from frontend.pages.reports import show_reports

from agents.insight_agent import generate_business_recommendations


# =========================================================
# Page Configuration
# =========================================================

st.set_page_config(
    page_title="AI Data Analyst Agent",
    page_icon="📊",
    layout="wide"
)


# =========================================================
# Session State
# =========================================================

if "df" not in st.session_state:
    st.session_state.df = None

if "cleaned_df" not in st.session_state:
    st.session_state.cleaned_df = None

if "uploaded_file_name" not in st.session_state:
    st.session_state.uploaded_file_name = None


# =========================================================
# Sidebar
# =========================================================

st.sidebar.title("📊 AI Data Analyst")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Data Cleaning",
        "Visualization",
        "AI Chat",
        "Insights",
        "Reports"
    ]
)

st.sidebar.markdown("---")
st.sidebar.info("AI Data Analyst Agent v1.0")


# =========================================================
# Upload Dataset
# =========================================================

st.title("📊 AI Data Analyst Agent")

st.write(
    "Analyze datasets using data cleaning, "
    "visualizations, AI insights and reports."
)

st.markdown("---")

st.header("📂 Upload Dataset")

uploaded_file = st.file_uploader(
    "Upload CSV or Excel File",
    type=["csv", "xlsx", "xls"]
)


if uploaded_file is not None:

    try:

        if uploaded_file.name.lower().endswith(".csv"):
            df = pd.read_csv(uploaded_file)

        else:
            df = pd.read_excel(uploaded_file)

        if df.empty:

            st.error(
                "The uploaded dataset is empty."
            )

        else:

            # Reset dataset only when a new file is uploaded
            if (
                st.session_state.uploaded_file_name
                != uploaded_file.name
            ):

                st.session_state.df = df.copy()

                st.session_state.cleaned_df = df.copy()

                st.session_state.uploaded_file_name = (
                    uploaded_file.name
                )

            else:

                df = st.session_state.df

    except Exception as e:

        st.error(
            f"Unable to read the uploaded file: {e}"
        )

else:

    df = st.session_state.df


# =========================================================
# Pages
# =========================================================

if page == "Dashboard":

    show_dashboard(df)


elif page == "Data Cleaning":

    cleaned_df = show_cleaning(df)

    if cleaned_df is not None:
        st.session_state.cleaned_df = cleaned_df


elif page == "Visualization":

    analysis_df = (
        st.session_state.cleaned_df
        if st.session_state.cleaned_df is not None
        else df
    )

    show_visualization(analysis_df)


elif page == "AI Chat":

    analysis_df = (
        st.session_state.cleaned_df
        if st.session_state.cleaned_df is not None
        else df
    )

    show_ai_chat(analysis_df)


elif page == "Insights":

    st.header("💡 AI Business Insights")

    analysis_df = (
        st.session_state.cleaned_df
        if st.session_state.cleaned_df is not None
        else df
    )

    if analysis_df is None:

        st.info(
            "Upload a dataset first."
        )

    else:

        if st.button(
            "💡 Generate Insights"
        ):

            with st.spinner(
                "Analyzing your dataset..."
            ):

                try:

                    recommendations = (
                        generate_business_recommendations(
                            analysis_df
                        )
                    )

                    if recommendations:

                        st.subheader(
                            "📌 Key Findings & Recommendations"
                        )

                        for recommendation in recommendations:

                            st.success(
                                f"💡 {recommendation}"
                            )

                    else:

                        st.info(
                            "No significant insights detected."
                        )

                except Exception as e:

                    st.error(
                        f"Unable to generate insights: {e}"
                    )


elif page == "Reports":

    analysis_df = (
        st.session_state.cleaned_df
        if st.session_state.cleaned_df is not None
        else df
    )

    show_reports(analysis_df)