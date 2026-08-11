import json
import re

from llm.ollama import ask_ollama


def create_dataset_context(df):
    """Create a description of the dataset for the LLM."""

    context = [
        f"Rows: {df.shape[0]}",
        f"Columns: {df.shape[1]}",
        "Columns and data types:"
    ]

    for column in df.columns:
        context.append(
            f"- {column}: {df[column].dtype}"
        )

    return "\n".join(context)


def interpret_question(df, question):
    """Convert a natural-language question into a structured JSON query."""

    context = create_dataset_context(df)

    prompt = f"""
You are a data analysis query parser.

Dataset information:
{context}

User question:
{question}

Choose exactly ONE operation:

- total
- average
- maximum
- minimum
- count
- top_categories
- bottom_categories
- highest_category
- lowest_category
- trend

Examples:

"Which city has the highest sales?"
{{"operation":"highest_category","category_column":"City","metric_column":"Sales"}}

"What is the maximum sales value?"
{{"operation":"maximum","metric_column":"Sales"}}

"What is the total sales?"
{{"operation":"total","metric_column":"Sales"}}

"What are the top 5 cities by sales?"
{{"operation":"top_categories","category_column":"City","metric_column":"Sales","n":5}}

If the user asks:

"Show me the sales trend over time"

return:

{{"operation":"trend","date_column":"Date","metric_column":"Sales"}}

Rules:

- Use ONLY columns that exist in the dataset.
- Never invent column names.
- Return ONLY one JSON object.
- Do NOT explain your answer.
- Do NOT use markdown.
"""

    try:

        response = ask_ollama(prompt)

        response = response.strip()

        # Extract JSON object
        match = re.search(
            r"\{.*\}",
            response,
            re.DOTALL
        )

        if not match:
            return {
                "operation": "invalid",
                "error": "No JSON object found in AI response."
            }

        json_text = match.group(0)

        # Parse JSON
        try:

            query = json.loads(json_text)

        except json.JSONDecodeError:

            return {
                "operation": "invalid",
                "error": "The AI returned invalid JSON."
            }

        # Validate operation
        allowed_operations = [
    "total",
    "average",
    "maximum",
    "minimum",
    "count",
    "top_categories",
    "bottom_categories",
    "highest_category",
    "lowest_category",
    "trend"
]

        operation = query.get("operation")

        if operation not in allowed_operations:

            return {
                "operation": "invalid",
                "error": "Unsupported operation."
            }

        # Validate columns
        for key in [
            "metric_column",
            "category_column"
        ]:

            if key in query:

                column = query[key]

                if column not in df.columns:

                    return {
                        "operation": "invalid",
                        "error": (
                            f"Column '{column}' "
                            "does not exist in the dataset."
                        )
                    }

        return query

    except Exception as e:

        return {
            "operation": "invalid",
            "error": f"AI query processing failed: {e}"
        }