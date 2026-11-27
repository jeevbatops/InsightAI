
import os
import re
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from xml.sax.saxutils import escape

from reportlab.lib import colors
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
    PageBreak,
    KeepTogether,
)

from src.data_analyzer import (
    prepare_data,
    calculate_kpis,
    revenue_by_region,
    revenue_by_product,
    monthly_revenue,
    loss_making_transactions,
)

from src.context_builder import build_business_context
from src.ai_engine import generate_executive_summary


# ==========================================
# 1. CHART DIRECTORY
# ==========================================

CHART_DIR = "reports/charts"


def create_chart_directory():
    os.makedirs(CHART_DIR, exist_ok=True)


# ==========================================
# 2. REGIONAL REVENUE BAR CHART
# ==========================================

def create_region_chart(df):

    region_data = revenue_by_region(df)

    fig, ax = plt.subplots(figsize=(8, 4))

    bars = ax.bar(
        region_data.index.astype(str),
        region_data.values
    )

    ax.set_title("Revenue by Region", fontsize=14)
    ax.set_xlabel("Region")
    ax.set_ylabel("Revenue (INR)")

    ax.grid(axis="y", alpha=0.3)

    ax.bar_label(
        bars,
        labels=[f"Rs. {value:,.0f}" for value in region_data.values],
        padding=3,
        fontsize=8
    )

    fig.tight_layout()

    chart_path = os.path.join(
        CHART_DIR,
        "revenue_by_region.png"
    )

    fig.savefig(chart_path, dpi=200)
    plt.close(fig)

    return chart_path


# ==========================================
# 3. PRODUCT REVENUE DOUGHNUT CHART
# ==========================================

def create_product_chart(df):

    product_data = revenue_by_product(df)

    fig, ax = plt.subplots(figsize=(6, 5))

    ax.pie(
        product_data.values,
        labels=product_data.index,
        autopct="%1.1f%%",
        startangle=90,
        wedgeprops={"width": 0.4}
    )

    ax.set_title(
        "Revenue Distribution by Product",
        fontsize=14
    )

    fig.tight_layout()

    chart_path = os.path.join(
        CHART_DIR,
        "revenue_by_product.png"
    )

    fig.savefig(chart_path, dpi=200)
    plt.close(fig)

    return chart_path


# ==========================================
# 4. MONTHLY REVENUE LINE CHART
# ==========================================

def create_monthly_chart(df):

    monthly_data = monthly_revenue(df)

    fig, ax = plt.subplots(figsize=(8, 4))

    ax.plot(
        monthly_data.index.astype(str),
        monthly_data.values,
        marker="o",
        linewidth=2
    )

    ax.set_title("Monthly Revenue Trend", fontsize=14)
    ax.set_xlabel("Month")
    ax.set_ylabel("Revenue (INR)")

    ax.grid(alpha=0.3)

    fig.tight_layout()

    chart_path = os.path.join(
        CHART_DIR,
        "monthly_revenue.png"
    )

    fig.savefig(chart_path, dpi=200)
    plt.close(fig)

    return chart_path


# ==========================================
# 5. REUSABLE PDF TABLE
# ==========================================

def create_table(data):

    table = Table(
        data,
        repeatRows=1,
        hAlign="LEFT"
    )

    table.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.HexColor("#17365D")
            ),
            (
                "TEXTCOLOR",
                (0, 0),
                (-1, 0),
                colors.white
            ),
            (
                "GRID",
                (0, 0),
                (-1, -1),
                0.5,
                colors.lightgrey
            ),
            (
                "FONTNAME",
                (0, 0),
                (-1, 0),
                "Helvetica-Bold"
            ),
            (
                "FONTSIZE",
                (0, 0),
                (-1, -1),
                9
            ),
            (
                "BOTTOMPADDING",
                (0, 0),
                (-1, -1),
                8
            ),
            (
                "TOPPADDING",
                (0, 0),
                (-1, -1),
                8
            ),
            (
                "ROWBACKGROUNDS",
                (0, 1),
                (-1, -1),
                [
                    colors.white,
                    colors.HexColor("#F2F5F9")
                ]
            ),
        ])
    )

    return table


# ==========================================
# 6. FORMAT GEMINI EXECUTIVE SUMMARY
# ==========================================

def add_executive_summary(story, summary, styles, heading_style):

    story.append(
        Paragraph("Executive Summary", heading_style)
    )

    first_heading_skipped = False

    for line in summary.splitlines():

        line = line.strip()

        if not line:
            story.append(Spacer(1, 4))
            continue

        # Remove the model's duplicate Executive Summary heading
        if (
            not first_heading_skipped
            and line.lstrip("# ").strip().lower() == "executive summary"
        ):
            first_heading_skipped = True
            continue

        # Handle Markdown headings
        if line.startswith("#"):

            heading = line.lstrip("#").strip()

            story.append(
                Paragraph(
                    escape(heading),
                    heading_style
                )
            )

            continue

        # Remove basic Markdown bold formatting
        line = re.sub(r"\*\*(.*?)\*\*", r"\1", line)

        # Remove Markdown bullet symbols
        line = re.sub(r"^\s*[-*]\s+", "", line)

        # Convert INR symbol to PDF-compatible text
        line = line.replace("₹", "Rs. ")

        # Escape special XML characters
        line = escape(line)

        story.append(
            Paragraph(
                line,
                styles["Normal"]
            )
        )

        story.append(Spacer(1, 5))


# ==========================================
# 7. MAIN PDF REPORT GENERATOR
# ==========================================

def generate_pdf_report(df, output_path):

    # Prepare dataset
    df = prepare_data(df)

    # Create directories
    output_directory = os.path.dirname(output_path) or "."
    os.makedirs(output_directory, exist_ok=True)

    create_chart_directory()

    # Calculate KPIs
    kpis = calculate_kpis(df)

    # Calculate business breakdowns
    region_data = revenue_by_region(df)
    product_data = revenue_by_product(df)
    monthly_data = monthly_revenue(df)
    losses = loss_making_transactions(df)

    # Generate charts
    region_chart = create_region_chart(df)
    product_chart = create_product_chart(df)
    monthly_chart = create_monthly_chart(df)

    # PDF document configuration
    document = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    # Styles
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontSize=22,
        textColor=colors.HexColor("#17365D"),
        spaceAfter=12
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontSize=14,
        textColor=colors.HexColor("#17365D"),
        spaceBefore=12,
        spaceAfter=8
    )

    subtitle_style = ParagraphStyle(
        "Subtitle",
        parent=styles["Normal"],
        fontSize=10,
        textColor=colors.grey
    )

    story = []

    # ======================================
    # PAGE 1 - EXECUTIVE OVERVIEW
    # ======================================

    story.append(
        Paragraph(
            "InsightAI Business Performance Report",
            title_style
        )
    )

    story.append(
        Paragraph(
            "AI-Powered Business Analytics",
            subtitle_style
        )
    )

    story.append(Spacer(1, 15))

    # Generate Gemini executive summary
    try:

        business_context = build_business_context(df)

        executive_summary = generate_executive_summary(
            business_context
        )

        add_executive_summary(
            story,
            executive_summary,
            styles,
            heading_style
        )

    except Exception as e:

        print(
            f"Executive summary unavailable: {e}",
            flush=True
        )

        story.append(
            Paragraph(
                "AI executive summary is temporarily unavailable. "
                "The numerical business analysis is provided below.",
                styles["Normal"]
            )
        )

    story.append(Spacer(1, 15))

    # ======================================
    # KEY PERFORMANCE INDICATORS
    # ======================================

    story.append(
        Paragraph(
            "1. Key Performance Indicators",
            heading_style
        )
    )

    kpi_table = [
        ["Metric", "Value"],
        [
            "Total Revenue",
            f"Rs. {kpis['total_revenue']:,.2f}"
        ],
        [
            "Total Profit",
            f"Rs. {kpis['total_profit']:,.2f}"
        ],
        [
            "Total Quantity",
            f"{kpis['total_quantity']:,}"
        ],
        [
            "Profit Margin",
            f"{kpis['profit_margin']:.2f}%"
        ],
        [
            "Average Order Value",
            f"Rs. {kpis['average_order_value']:,.2f}"
        ]
    ]

    story.append(create_table(kpi_table))

    # ======================================
    # PAGE 2 - REGIONAL PERFORMANCE
    # ======================================

    story.append(PageBreak())

    region_table = [["Region", "Revenue"]]

    for region, revenue in region_data.items():

        region_table.append([
            str(region),
            f"Rs. {revenue:,.2f}"
        ])

    region_section = KeepTogether([
        Paragraph(
            "2. Revenue by Region",
            heading_style
        ),

        create_table(region_table),

        Spacer(1, 15),

        Image(
            region_chart,
            width=450,
            height=225
        )
    ])

    story.append(region_section)

    # ======================================
    # PAGE 3 - PRODUCT PERFORMANCE
    # ======================================

    story.append(PageBreak())

    product_table = [["Product", "Revenue"]]

    for product, revenue in product_data.items():

        product_table.append([
            str(product),
            f"Rs. {revenue:,.2f}"
        ])

    product_section = KeepTogether([
        Paragraph(
            "3. Revenue by Product",
            heading_style
        ),

        create_table(product_table),

        Spacer(1, 15),

        Image(
            product_chart,
            width=350,
            height=290
        )
    ])

    story.append(product_section)

    # ======================================
    # PAGE 4 - MONTHLY REVENUE ANALYSIS
    # ======================================

    story.append(PageBreak())

    monthly_table = [["Month", "Revenue"]]

    for month, revenue in monthly_data.items():

        monthly_table.append([
            str(month),
            f"Rs. {revenue:,.2f}"
        ])

    monthly_section = KeepTogether([
        Paragraph(
            "4. Monthly Revenue Trend",
            heading_style
        ),

        create_table(monthly_table),

        Spacer(1, 15),

        Image(
            monthly_chart,
            width=450,
            height=225
        )
    ])

    story.append(monthly_section)

    # ======================================
    # PAGE 5 - BUSINESS RISKS
    # ======================================

    story.append(PageBreak())

    story.append(
        Paragraph(
            "5. Loss-Making Transactions",
            heading_style
        )
    )

    if losses.empty:

        story.append(
            Paragraph(
                "No loss-making transactions were identified.",
                styles["Normal"]
            )
        )

    else:

        loss_table = [
            [
                "Order ID",
                "Product",
                "Region",
                "Revenue",
                "Profit"
            ]
        ]

        for _, row in losses.iterrows():

            loss_table.append([
                str(row["Order_ID"]),
                str(row["Product"]),
                str(row["Region"]),
                f"Rs. {row['Revenue']:,.2f}",
                f"Rs. {row['Profit']:,.2f}"
            ])

        story.append(
            KeepTogether([
                create_table(loss_table),
                Spacer(1, 20)
            ])
        )

        story.append(
            Paragraph(
                "Risk Observation",
                heading_style
            )
        )

        story.append(
            Paragraph(
                f"The dataset contains {len(losses)} "
                "loss-making transaction(s). These transactions "
                "should be investigated to understand their "
                "pricing, revenue and cost implications.",
                styles["Normal"]
            )
        )

    # ======================================
    # BUILD PDF
    # ======================================

    document.build(story)

    return output_path
