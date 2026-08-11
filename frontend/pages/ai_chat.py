import streamlit as st
import pandas as pd

from agents.analyst_agent import interpret_question
from analysis.query_executor import execute_query
from agents.visualization_agent import (
    create_chart_plan,
    generate_chart,
    explain_chart
)


def show_ai_chat(df):

    st.header("🤖 Chat With Your Dataset")

    if df is None:
        st.info("Upload a dataset first.")
        return

    # =====================================================
    # Dataset Chat
    # =====================================================

    question = st.text_input(
        "Ask a question about your dataset",
        placeholder="Which city has the highest sales?"
    )

    if st.button("Ask AI", key="dataset_question_button"):

        if not question.strip():

            st.warning("Please enter a question.")

        else:

            with st.spinner("AI is analyzing your question..."):

                try:

                    query = interpret_question(
                        df,
                        question
                    )

                    if query.get("operation") == "invalid":

                        st.error(
                            query.get(
                                "error",
                                "Unable to understand the question."
                            )
                        )

                    else:

                        result = execute_query(
                            df,
                            query
                        )

                        st.subheader("🤖 AI Answer")

                        operation = query.get("operation")

                        if operation == "highest_category":

                            st.success(
                                f"**{result['category']}** has the "
                                f"highest **{query['metric_column']}** "
                                f"with a value of "
                                f"**{result['value']:,.2f}**."
                            )

                        elif operation == "lowest_category":

                            st.info(
                                f"**{result['category']}** has the "
                                f"lowest **{query['metric_column']}** "
                                f"with a value of "
                                f"**{result['value']:,.2f}**."
                            )

                        elif operation in [
                            "total",
                            "average",
                            "maximum",
                            "minimum"
                        ]:

                            st.success(
                                f"The result for "
                                f"**{query['metric_column']}** is "
                                f"**{result:,.2f}**."
                            )

                        elif operation == "count":

                            st.success(
                                f"The dataset contains "
                                f"**{result:,} rows**."
                            )

                        elif operation in [
                            "top_categories",
                            "bottom_categories"
                        ]:

                            result_df = pd.DataFrame(
                                result.items(),
                                columns=[
                                    query["category_column"],
                                    query["metric_column"]
                                ]
                            )

                            st.dataframe(
                                result_df,
                                use_container_width=True
                            )

                        else:

                            st.write(result)

                except Exception as e:

                    st.error(
                        f"Unable to analyze the question: {e}"
                    )

    # =====================================================
    # AI Chart Generator
    # =====================================================

    st.markdown("---")

    st.subheader("📊 Ask AI to Create a Chart")

    chart_question = st.text_input(
        "Describe the chart you want",
        placeholder="Show sales by city",
        key="chart_question"
    )

    if st.button(
        "Generate Chart",
        key="ai_chart_button"
    ):

        if not chart_question.strip():

            st.warning(
                "Please describe the chart you want."
            )

        else:

            with st.spinner(
                "AI is selecting the best chart..."
            ):

                try:

                    chart_plan = create_chart_plan(
                        df,
                        chart_question
                    )

                    st.write(
                        "**Chart Type:**",
                        chart_plan.get("chart_type")
                    )

                    st.write(
                        "**X-axis:**",
                        chart_plan.get("x_column")
                    )

                    st.write(
                        "**Y-axis:**",
                        chart_plan.get("y_column")
                    )

                    fig = generate_chart(
                        df,
                        chart_plan
                    )

                    if fig is not None:

                        st.plotly_chart(
                            fig,
                            use_container_width=True
                        )

                        try:

                            explanation = explain_chart(
                                df,
                                chart_plan
                            )

                            st.subheader(
                                "📊 Chart Explanation"
                            )

                            st.info(explanation)

                        except Exception as e:

                            st.warning(
                                f"Unable to explain chart: {e}"
                            )

                    else:

                        st.warning(
                            "Unable to generate the requested chart."
                        )

                except Exception as e:

                    st.error(
                        f"Unable to generate chart: {e}"
                    )