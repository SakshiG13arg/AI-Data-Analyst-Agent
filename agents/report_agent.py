from reports.pdf_generator import generate_pdf_report


def create_report(
    df,
    insights=None,
    recommendations=None
):
    """Generate the final PDF analysis report."""

    return generate_pdf_report(
        df=df,
        insights=insights or [],
        recommendations=recommendations or []
    )