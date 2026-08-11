from io import BytesIO

import pandas as pd
import matplotlib.pyplot as plt

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image,
    PageBreak
)


def generate_pdf_report(
    df,
    insights,
    recommendations
):
    """
    Generate a complete AI Data Analyst PDF report.

    Includes:
    - Dataset overview
    - Data quality
    - Statistics
    - Visualizations
    - AI insights
    - Business recommendations

    Returns:
        PDF file as bytes.
    """

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        fontSize=22,
        spaceAfter=20
    )

    heading_style = ParagraphStyle(
        "Heading",
        parent=styles["Heading2"],
        fontSize=15,
        spaceBefore=15,
        spaceAfter=10
    )

    normal_style = ParagraphStyle(
        "NormalReport",
        parent=styles["BodyText"],
        fontSize=10,
        leading=14,
        spaceAfter=6
    )

    story = []

    # =====================================================
    # TITLE
    # =====================================================

    story.append(
        Paragraph(
            "AI DATA ANALYST REPORT",
            title_style
        )
    )

    story.append(
        Paragraph(
            "Automated Dataset Analysis Report",
            normal_style
        )
    )

    story.append(Spacer(1, 15))

    # =====================================================
    # 1. DATASET OVERVIEW
    # =====================================================

    story.append(
        Paragraph(
            "1. Dataset Overview",
            heading_style
        )
    )

    overview_data = [
        ["Metric", "Value"],
        ["Rows", str(df.shape[0])],
        ["Columns", str(df.shape[1])],
        [
            "Missing Values",
            str(int(df.isnull().sum().sum()))
        ],
        [
            "Duplicate Rows",
            str(int(df.duplicated().sum()))
        ]
    ]

    overview_table = Table(
        overview_data,
        colWidths=[3 * inch, 2 * inch]
    )

    overview_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("ALIGN", (1, 1), (-1, -1), "CENTER"),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ("TOPPADDING", (0, 0), (-1, -1), 7)
        ])
    )

    story.append(overview_table)

    # =====================================================
    # 2. DATA QUALITY
    # =====================================================

    story.append(
        Paragraph(
            "2. Data Quality",
            heading_style
        )
    )

    missing = df.isnull().sum()

    missing_columns = missing[
        missing > 0
    ]

    if missing_columns.empty:

        story.append(
            Paragraph(
                "No missing values were detected in the dataset.",
                normal_style
            )
        )

    else:

        story.append(
            Paragraph(
                "Columns containing missing values:",
                normal_style
            )
        )

        quality_data = [
            ["Column", "Missing Values"]
        ]

        for column, count in missing_columns.items():

            quality_data.append([
                str(column),
                str(int(count))
            ])

        quality_table = Table(
            quality_data,
            colWidths=[3 * inch, 2 * inch]
        )

        quality_table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("ALIGN", (1, 1), (-1, -1), "CENTER"),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 6)
            ])
        )

        story.append(quality_table)

    # =====================================================
    # 3. KEY STATISTICS
    # =====================================================

    story.append(
        Paragraph(
            "3. Key Statistics",
            heading_style
        )
    )

    numeric_df = df.select_dtypes(
        include="number"
    )

    if numeric_df.empty:

        story.append(
            Paragraph(
                "No numeric columns were available for statistical analysis.",
                normal_style
            )
        )

    else:

        statistics = numeric_df.describe().round(2)

        statistics_data = [
            ["Statistic"] +
            [str(column) for column in statistics.columns]
        ]

        for index, row in statistics.iterrows():

            statistics_data.append(
                [str(index)] +
                [
                    str(value)
                    for value in row.values
                ]
            )

        statistics_table = Table(
            statistics_data,
            repeatRows=1
        )

        statistics_table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 7),
                ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 5)
            ])
        )

        story.append(statistics_table)

    # =====================================================
    # 4. VISUALIZATIONS
    # =====================================================

    story.append(
        PageBreak()
    )

    story.append(
        Paragraph(
            "4. Visualizations",
            heading_style
        )
    )

    # -----------------------------------------------------
    # Visualization 1 - Numeric Distribution
    # -----------------------------------------------------

    if not numeric_df.empty:

        column = numeric_df.columns[0]

        fig, ax = plt.subplots(
            figsize=(7, 4)
        )

        ax.hist(
            numeric_df[column].dropna(),
            bins=20
        )

        ax.set_title(
            f"Distribution of {column}"
        )

        ax.set_xlabel(column)
        ax.set_ylabel("Frequency")

        plt.tight_layout()

        image_buffer = BytesIO()

        plt.savefig(
            image_buffer,
            format="png",
            dpi=150
        )

        plt.close(fig)

        image_buffer.seek(0)

        story.append(
            Image(
                image_buffer,
                width=6.5 * inch,
                height=3.7 * inch
            )
        )

        story.append(
            Spacer(1, 15)
        )

    # -----------------------------------------------------
    # Visualization 2 - Category Performance
    # -----------------------------------------------------

    categorical_columns = df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    if categorical_columns and not numeric_df.empty:

        category_column = categorical_columns[0]
        metric_column = numeric_df.columns[0]

        grouped = (
            df.groupby(category_column)[metric_column]
            .sum()
            .sort_values(ascending=False)
            .head(10)
        )

        if not grouped.empty:

            fig, ax = plt.subplots(
                figsize=(7, 4)
            )

            grouped.plot(
                kind="bar",
                ax=ax
            )

            ax.set_title(
                f"{metric_column} by {category_column}"
            )

            ax.set_xlabel(category_column)
            ax.set_ylabel(metric_column)

            plt.xticks(rotation=45, ha="right")

            plt.tight_layout()

            image_buffer = BytesIO()

            plt.savefig(
                image_buffer,
                format="png",
                dpi=150
            )

            plt.close(fig)

            image_buffer.seek(0)

            story.append(
                Image(
                    image_buffer,
                    width=6.5 * inch,
                    height=3.7 * inch
                )
            )

            story.append(
                Spacer(1, 15)
            )

    # -----------------------------------------------------
    # Visualization 3 - Correlation
    # -----------------------------------------------------

    if len(numeric_df.columns) >= 2:

        correlation = numeric_df.corr()

        fig, ax = plt.subplots(
            figsize=(7, 5)
        )

        image = ax.imshow(
            correlation,
            interpolation="nearest",
            aspect="auto"
        )

        ax.set_xticks(
            range(len(correlation.columns))
        )

        ax.set_yticks(
            range(len(correlation.columns))
        )

        ax.set_xticklabels(
            correlation.columns,
            rotation=45,
            ha="right"
        )

        ax.set_yticklabels(
            correlation.columns
        )

        ax.set_title(
            "Correlation Heatmap"
        )

        fig.colorbar(image)

        plt.tight_layout()

        image_buffer = BytesIO()

        plt.savefig(
            image_buffer,
            format="png",
            dpi=150
        )

        plt.close(fig)

        image_buffer.seek(0)

        story.append(
            Image(
                image_buffer,
                width=6.5 * inch,
                height=4.2 * inch
            )
        )

    # =====================================================
    # 5. AI INSIGHTS
    # =====================================================

    story.append(
        PageBreak()
    )

    story.append(
        Paragraph(
            "5. AI Insights",
            heading_style
        )
    )

    if insights:

        for insight in insights:

            story.append(
                Paragraph(
                    f"• {str(insight)}",
                    normal_style
                )
            )

    else:

        story.append(
            Paragraph(
                "No AI insights were generated.",
                normal_style
            )
        )

    # =====================================================
    # 6. BUSINESS RECOMMENDATIONS
    # =====================================================

    story.append(
        Paragraph(
            "6. Business Recommendations",
            heading_style
        )
    )

    if recommendations:

        for recommendation in recommendations:

            story.append(
                Paragraph(
                    f"• {str(recommendation)}",
                    normal_style
                )
            )

    else:

        story.append(
            Paragraph(
                "No business recommendations were generated.",
                normal_style
            )
        )

    # =====================================================
    # BUILD PDF
    # =====================================================

    document.build(story)

    buffer.seek(0)

    return buffer.getvalue()