import streamlit as st

from analysis.insights import generate_basic_insights
from agents.insight_agent import generate_business_recommendations
from reports.pdf_generator import generate_pdf_report


def show_reports(df):

    st.header("📄 AI Data Analyst Report")

    if df is None:
        st.info("Upload a dataset first.")
        return

    st.write(
        "Generate a complete PDF report containing "
        "dataset statistics, visualizations, AI insights "
        "and business recommendations."
    )

    if st.button(
        "📄 Generate PDF Report",
        key="generate_pdf_report"
    ):

        with st.spinner(
            "Generating your AI Data Analyst report..."
        ):

            try:

                # -----------------------------------------
                # Generate basic insights
                # -----------------------------------------

                insights = generate_basic_insights(df)

                # -----------------------------------------
                # Generate business recommendations
                # -----------------------------------------

                recommendations = (
                    generate_business_recommendations(df)
                )

                # -----------------------------------------
                # Generate PDF
                # -----------------------------------------

                pdf_file = generate_pdf_report(
                    df,
                    insights,
                    recommendations
                )

                st.success(
                    "PDF report generated successfully!"
                )

                # -----------------------------------------
                # Download PDF
                # -----------------------------------------

                st.download_button(
                    label="⬇️ Download PDF Report",
                    data=pdf_file,
                    file_name="ai_data_analyst_report.pdf",
                    mime="application/pdf",
                    key="download_pdf_report"
                )

            except Exception as e:

                st.error(
                    f"Unable to generate PDF report: {e}"
                )