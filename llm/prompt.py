def build_analysis_prompt(question, columns, sample_data):
    """Build a prompt for natural-language dataset analysis."""

    return f"""
You are an AI data analyst.

Dataset columns:
{columns}

Sample data:
{sample_data}

User question:
{question}

Understand the user's question and return a concise,
structured response that can be used to perform the
analysis with Python/Pandas.

Do not invent values that are not present in the dataset.
"""