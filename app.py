
import streamlit as st
import pandas as pd
import hashlib
import io
import tempfile
import os

from src.data_analyzer import (
    prepare_data,
    calculate_kpis,
    revenue_by_region,
    revenue_by_product,
    monthly_revenue,
    loss_making_transactions,
)

from src.visualizations import (
    create_region_chart,
    create_product_chart,
    create_monthly_chart,
)

from src.context_builder import build_business_context
from src.ai_engine import generate_conversation_response
from src.report_generator import generate_pdf_report


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="InsightAI | Sales Business Analyst",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


# =====================================================
# 2. CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

[data-testid="stMetric"] {
    background-color: #20242c;
    border: 1px solid #343a46;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    font-size: 14px;
}

[data-testid="stMetricValue"] {
    font-size: 27px;
    font-weight: 600;
}

div.stButton > button {
    border-radius: 9px;
    min-height: 42px;
}

div.stDownloadButton > button {
    border-radius: 9px;
    min-height: 42px;
}

[data-testid="stChatMessage"] {
    border-radius: 12px;
}

h1, h2, h3 {
    letter-spacing: -0.5px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. SESSION STATE INITIALIZATION
# =====================================================

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "dataset_fingerprint" not in st.session_state:
    st.session_state.dataset_fingerprint = None

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None

if "report_bytes" not in st.session_state:
    st.session_state.report_bytes = None

if "report_dataset_fingerprint" not in st.session_state:
    st.session_state.report_dataset_fingerprint = None


# =====================================================
# 4. REQUIRED DATASET CONFIGURATION
# =====================================================

REQUIRED_COLUMNS = [
    "Order_ID",
    "Order_Date",
    "Product",
    "Region",
    "Quantity",
    "Revenue",
    "Profit",
]

NUMERIC_COLUMNS = [
    "Quantity",
    "Revenue",
    "Profit",
]


# =====================================================
# 5. DATASET VALIDATION
# =====================================================

def validate_sales_dataset(df):

    """
    Validate whether the uploaded dataset follows
    InsightAI's required sales transaction structure.
    """

    # Check empty dataset
    if df.empty:
        return False, "The uploaded dataset is empty."

    # Check missing required columns
    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        return False, (
            "Missing required columns: "
            + ", ".join(missing_columns)
        )

    # Check numeric columns
    for column in NUMERIC_COLUMNS:

        converted = pd.to_numeric(
            df[column],
            errors="coerce"
        )

        invalid_count = (
            df[column].notna() & converted.isna()
        ).sum()

        if invalid_count > 0:
            return False, (
                f"The column '{column}' contains "
                f"{invalid_count} non-numeric value(s). "
                "Please correct these values."
            )

        if converted.isna().all():
            return False, (
                f"The column '{column}' does not contain "
                "any valid numeric values."
            )

    # Check Order_Date
    parsed_dates = pd.to_datetime(
        df["Order_Date"],
        errors="coerce"
    )

    invalid_dates = (
        df["Order_Date"].notna() & parsed_dates.isna()
    ).sum()

    if invalid_dates > 0:
        return False, (
            f"Order_Date contains {invalid_dates} "
            "invalid date value(s). "
            "Please use valid dates."
        )

    if parsed_dates.isna().all():
        return False, (
            "Order_Date does not contain valid dates."
        )

    # Check essential categorical columns
    for column in ["Order_ID", "Product", "Region"]:

        if df[column].dropna().empty:
            return False, (
                f"The column '{column}' contains no usable values."
            )

    return True, None


# =====================================================
# 6. SUGGESTED QUESTION GENERATOR
# =====================================================

def generate_suggested_questions(df):

    questions = []

    if "Region" in df.columns:
        questions.extend([
            "Which region generates the most revenue?",
            "Which region has the lowest revenue?",
        ])

    if "Product" in df.columns:
        questions.extend([
            "Which product performs best?",
            "Compare revenue across products.",
        ])

    if "Profit" in df.columns:
        questions.extend([
            "What is the overall profit margin?",
            "Which transactions are loss-making?",
        ])

    if "Order_Date" in df.columns:
        questions.append(
            "How has revenue changed over time?"
        )

    if "Quantity" in df.columns:
        questions.append(
            "What is the total quantity sold?"
        )

    questions.append(
        "What business risks can you identify?"
    )

    return questions


# =====================================================
# 7. HEADER
# =====================================================

header_col1, header_col2 = st.columns([3, 1])

with header_col1:

    st.title("📊 InsightAI")

    st.subheader(
        "Your Personal AI-Powered Sales Business Analyst"
    )

    st.caption(
        "Upload your sales dataset and explore business "
        "performance through intelligent analytics."
    )

with header_col2:

    st.markdown(
        "<h3 style='text-align:right;'>"
        "BUSINESS INTELLIGENCE"
        "</h3>",
        unsafe_allow_html=True
    )

st.divider()


# =====================================================
# 8. SIDEBAR
# =====================================================

with st.sidebar:

    st.title("📊 InsightAI")

    st.caption("Sales Analytics Platform")

    st.divider()

    st.markdown("### Navigation")

    selected_page = st.radio(
        "Go to",
        [
            "Dashboard",
            "AI Business Analyst",
            "PDF Reports",
        ],
        label_visibility="collapsed",
    )

    st.divider()

    st.markdown("### Dataset Information")

    st.caption(
        "Upload a valid sales transaction CSV file "
        "to activate your analytics workspace."
    )

    st.divider()

    if st.button(
        "Clear AI Conversation",
        use_container_width=True
    ):

        st.session_state.chat_history = []
        st.session_state.pending_question = None

        st.success("Conversation cleared.")

        st.rerun()


# =====================================================
# 9. DATASET UPLOAD AND REQUIREMENTS
# =====================================================

st.subheader("Upload Your Sales Dataset")

st.caption(
    "InsightAI currently supports sales transaction "
    "datasets in CSV format."
)

with st.expander("📋 View Dataset Requirements"):

    st.markdown("""
    Your CSV file must contain all seven required columns:

    | Column | Description | Expected Data Type |
    |---|---|---|
    | `Order_ID` | Unique transaction identifier | Text |
    | `Order_Date` | Date of transaction | Date |
    | `Product` | Product name or category | Text |
    | `Region` | Sales region | Text |
    | `Quantity` | Number of units sold | Numeric |
    | `Revenue` | Revenue generated | Numeric |
    | `Profit` | Profit or loss generated | Numeric |

    ### Data Format Guidelines

    - File format: CSV (`.csv`)
    - Column names must match the required names exactly.
    - `Order_Date` must contain valid date values.
    - `Quantity`, `Revenue`, and `Profit` must contain numeric values.
    - `Order_ID`, `Product`, and `Region` must contain usable values.
    - Additional columns are permitted, but all seven required columns must be present.

    **Important:** InsightAI is designed specifically for sales performance analysis.
    Employee, marketing, customer and unrelated datasets are not supported.
    """)

uploaded_file = st.file_uploader(
    "Choose a CSV file",
    type=["csv"],
    help=(
        "Upload a sales transaction CSV containing "
        "Order_ID, Order_Date, Product, Region, "
        "Quantity, Revenue and Profit."
    ),
)


# =====================================================
# 10. EMPTY UPLOAD STATE
# =====================================================

if uploaded_file is None:

    st.info(
        "Upload a sales CSV dataset to activate "
        "your InsightAI analytics workspace."
    )

    st.markdown("### What InsightAI can do")

    feature_cols = st.columns(3)

    with feature_cols[0]:

        st.markdown("#### 📈 Analytics")

        st.caption(
            "Calculate sales KPIs, revenue breakdowns "
            "and business trends."
        )

    with feature_cols[1]:

        st.markdown("#### 🤖 AI Analyst")

        st.caption(
            "Ask questions and receive data-grounded "
            "business insights."
        )

    with feature_cols[2]:

        st.markdown("#### 📄 Reports")

        st.caption(
            "Generate downloadable PDF business "
            "performance reports."
        )

    st.stop()


# =====================================================
# 11. LOAD AND VALIDATE DATASET
# =====================================================

try:

    file_bytes = uploaded_file.getvalue()

    current_fingerprint = hashlib.sha256(
        file_bytes
    ).hexdigest()

    try:
        df = pd.read_csv(
            io.BytesIO(file_bytes)
        )

    except UnicodeDecodeError:
        df = pd.read_csv(
            io.BytesIO(file_bytes),
            encoding="latin-1"
        )

    if df.empty:

        st.error(
            "The uploaded dataset is empty."
        )

        st.stop()

    # Remove accidental spaces around column names
    df.columns = [
        str(column).strip()
        for column in df.columns
    ]

    if df.columns.duplicated().any():

        st.error(
            "Your dataset contains duplicate column names. "
            "Please correct them before uploading."
        )

        st.stop()

    # Validate sales dataset
    is_valid, validation_error = validate_sales_dataset(df)

    if not is_valid:

        st.error(
            "Invalid dataset. InsightAI currently supports "
            "sales transaction datasets only."
        )

        st.markdown("**Dataset validation issue:**")

        st.write(validation_error)

        missing_columns = [
            column
            for column in REQUIRED_COLUMNS
            if column not in df.columns
        ]

        if missing_columns:

            st.markdown("**Missing required columns:**")

            for column in missing_columns:
                st.write(f"- `{column}`")

        st.info(
            "Please upload a CSV containing all seven required "
            "sales columns. Expand 'View Dataset Requirements' "
            "for the complete specifications."
        )

        st.stop()

    # Prepare data using existing analytics engine
    df = prepare_data(df)

    if df.empty:

        st.error(
            "No usable records were found after processing."
        )

        st.stop()

    if df["Order_Date"].isna().all():

        st.error(
            "No valid dates were found in Order_Date."
        )

        st.stop()

    # Reset chat and reports when dataset changes
    if current_fingerprint != st.session_state.dataset_fingerprint:

        st.session_state.chat_history = []

        st.session_state.pending_question = None

        st.session_state.report_bytes = None

        st.session_state.dataset_fingerprint = (
            current_fingerprint
        )

        st.session_state.report_dataset_fingerprint = None

    st.success(
        "Sales dataset uploaded and validated successfully."
    )

except Exception as e:

    st.error(
        f"Unable to process the uploaded dataset: {e}"
    )

    st.stop()


# =====================================================
# 12. DASHBOARD
# =====================================================

if selected_page == "Dashboard":

    st.header("Dataset Preview")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
    )

    st.caption(
        f"Showing {len(df):,} sales transaction records."
    )

    overview_cols = st.columns(3)

    with overview_cols[0]:

        st.metric(
            "Total Records",
            f"{len(df):,}"
        )

    with overview_cols[1]:

        st.metric(
            "Total Columns",
            f"{len(df.columns):,}"
        )

    with overview_cols[2]:

        st.metric(
            "Missing Values",
            f"{df.isna().sum().sum():,}"
        )

    st.divider()


    # =================================================
    # 13. BUSINESS KPIs
    # =================================================

    st.header("Business Performance")

    kpis = calculate_kpis(df)

    kpi_cols = st.columns(5)

    with kpi_cols[0]:

        st.metric(
            "Total Revenue",
            f"₹{kpis['total_revenue']:,.0f}"
        )

    with kpi_cols[1]:

        st.metric(
            "Total Profit",
            f"₹{kpis['total_profit']:,.0f}"
        )

    with kpi_cols[2]:

        st.metric(
            "Profit Margin",
            f"{kpis['profit_margin']:.2f}%"
        )

    with kpi_cols[3]:

        st.metric(
            "Average Order Value",
            f"₹{kpis['average_order_value']:,.0f}"
        )

    with kpi_cols[4]:

        st.metric(
            "Total Quantity",
            f"{kpis['total_quantity']:,}"
        )

    st.divider()


    # =================================================
    # 14. BUSINESS ANALYTICS CHARTS
    # =================================================

    st.header("Business Analytics")

    chart_col1, chart_col2 = st.columns(2)

    try:

        with chart_col1:

            st.subheader("Revenue by Region")

            region_fig = create_region_chart(df)

            st.plotly_chart(
                region_fig,
                use_container_width=True,
            )

        with chart_col2:

            st.subheader("Revenue by Product")

            product_fig = create_product_chart(df)

            st.plotly_chart(
                product_fig,
                use_container_width=True,
            )

        st.subheader("Monthly Revenue Trend")

        monthly_fig = create_monthly_chart(df)

        st.plotly_chart(
            monthly_fig,
            use_container_width=True,
        )

    except Exception as e:

        st.error(
            f"Unable to generate dashboard charts: {e}"
        )


    # =================================================
    # 15. ADDITIONAL BUSINESS INSIGHTS
    # =================================================

    st.divider()

    st.header("Business Insights")

    insight_cols = st.columns(2)

    with insight_cols[0]:

        st.subheader("Revenue by Region")

        region_data = revenue_by_region(df)

        st.dataframe(
            region_data.rename("Revenue").reset_index(),
            use_container_width=True,
            hide_index=True,
        )

    with insight_cols[1]:

        st.subheader("Revenue by Product")

        product_data = revenue_by_product(df)

        st.dataframe(
            product_data.rename("Revenue").reset_index(),
            use_container_width=True,
            hide_index=True,
        )

    losses = loss_making_transactions(df)

    st.subheader("Loss-Making Transactions")

    if losses.empty:

        st.success(
            "No loss-making transactions identified."
        )

    else:

        st.warning(
            f"{len(losses)} loss-making transaction(s) identified."
        )

        st.dataframe(
            losses,
            use_container_width=True,
            hide_index=True,
        )


# =====================================================
# 16. AI BUSINESS ANALYST
# =====================================================

elif selected_page == "AI Business Analyst":

    st.header("🤖 AI Business Analyst")

    st.caption(
        "Ask questions about your sales data. "
        "InsightAI uses your dataset and previous conversation."
    )

    try:

        with st.spinner(
            "Preparing business context..."
        ):

            business_context = build_business_context(df)

    except Exception as e:

        st.error(
            f"Unable to build business context: {e}"
        )

        st.stop()


    # Suggested questions

    st.subheader("Suggested Questions")

    suggested_questions = generate_suggested_questions(df)

    for i in range(0, len(suggested_questions), 2):

        col1, col2 = st.columns(2)

        with col1:

            question_text = suggested_questions[i]

            if st.button(
                question_text,
                key=f"suggested_{i}",
                use_container_width=True,
            ):

                st.session_state.pending_question = question_text

        if i + 1 < len(suggested_questions):

            with col2:

                question_text = suggested_questions[i + 1]

                if st.button(
                    question_text,
                    key=f"suggested_{i+1}",
                    use_container_width=True,
                ):

                    st.session_state.pending_question = question_text


    st.divider()

    st.subheader("Conversation")


    # Display previous messages

    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])


    # User question input

    typed_question = st.chat_input(
        "Ask a question about your sales data..."
    )

    pending_question = st.session_state.pop(
        "pending_question",
        None
    )

    question = typed_question or pending_question


    # Generate AI response

    if question:

        with st.chat_message("user"):

            st.markdown(question)

        try:

            with st.chat_message("assistant"):

                with st.spinner(
                    "InsightAI is analyzing your sales data..."
                ):

                    answer = generate_conversation_response(
                        question,
                        business_context,
                        st.session_state.chat_history,
                    )

                st.markdown(answer)

            st.session_state.chat_history.extend([
                {
                    "role": "user",
                    "content": question,
                },
                {
                    "role": "assistant",
                    "content": answer,
                },
            ])

        except Exception as e:

            error_message = (
                "I couldn't complete the analysis. "
                f"Please try again. Details: {e}"
            )

            st.error(error_message)

            st.session_state.chat_history.extend([
                {
                    "role": "user",
                    "content": question,
                },
                {
                    "role": "assistant",
                    "content": error_message,
                },
            ])


# =====================================================
# 17. PDF REPORT GENERATION
# =====================================================

elif selected_page == "PDF Reports":

    st.header("📄 Business Performance Reports")

    st.write(
        "Generate a professional PDF containing your business "
        "KPIs, charts, executive summary and risk analysis."
    )

    st.info(
        "Generating the report may take some time because "
        "InsightAI uses Gemini to create the executive summary."
    )

    if st.button(
        "Generate Business Report",
        type="primary",
        use_container_width=True,
    ):

        try:

            with st.spinner(
                "Generating your InsightAI business report..."
            ):

                with tempfile.TemporaryDirectory() as temp_dir:

                    report_path = os.path.join(
                        temp_dir,
                        "insightai_business_report.pdf"
                    )

                    generate_pdf_report(
                        df,
                        report_path
                    )

                    with open(report_path, "rb") as report_file:

                        st.session_state.report_bytes = (
                            report_file.read()
                        )

                    st.session_state.report_dataset_fingerprint = (
                        current_fingerprint
                    )

            st.success(
                "Your business report is ready!"
            )

        except Exception as e:

            st.session_state.report_bytes = None

            st.error(
                f"Unable to generate the PDF report: {e}"
            )


    # Download generated report

    if (
        st.session_state.report_bytes is not None
        and st.session_state.report_dataset_fingerprint
        == current_fingerprint
    ):

        st.download_button(
            label="⬇️ Download InsightAI Business Report",
            data=st.session_state.report_bytes,
            file_name="InsightAI_Business_Report.pdf",
            mime="application/pdf",
            type="primary",
            use_container_width=True,
        )

        st.caption(
            "Your report contains the analysis of the "
            "currently uploaded sales dataset."
        )


# =====================================================
# 18. FOOTER
# =====================================================

st.divider()

st.caption(
    "InsightAI | AI-Powered Sales Business Analytics | "
    "Built with Python, Pandas, Plotly, Streamlit and Google Gemini"
)
