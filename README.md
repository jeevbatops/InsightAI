# InsightAI — AI-Powered Sales Business Analyst

**Transform raw sales data into meaningful business insights using Python, interactive dashboards, and Generative AI.**

InsightAI is an AI-powered sales analytics application designed to help businesses understand their sales performance, identify trends, detect potential risks, and make data-driven decisions.

The application combines traditional data analytics with Generative AI to provide interactive visualizations, conversational business insights, and downloadable PDF reports.

## 🌐 Live Demo

🚀 **[Launch InsightAI — Live Application](https://insightai-kl58svfymvi6jwcj5hmkay.streamlit.app/)**

Upload a compatible sales CSV dataset and explore interactive dashboards, AI-powered business insights, and automated PDF reports.

## 📌 Project Overview

Businesses generate large volumes of sales data, but extracting meaningful insights often requires technical knowledge and time-consuming analysis.

InsightAI simplifies this process by allowing users to upload sales datasets and automatically generate:

- Key business performance indicators.
- Regional and product-level sales analysis.
- Monthly revenue trends.
- Identification of loss-making transactions.
- AI-generated business insights through natural language questions.
- Downloadable PDF business reports.

The goal is to make sales analytics more accessible through an intuitive, AI-powered interface.

## ✨ Key Features

### 1. Interactive Sales Dashboard
- Total Revenue, Total Profit, Profit Margin, Average Order Value, and Quantity Sold.
- Revenue analysis by region.
- Product-wise revenue comparison.
- Monthly revenue trends.
- Identification of loss-making transactions.
- Interactive charts and data tables.

### 2. AI Business Analyst
- Ask questions about your sales performance using natural language.
- Identify the highest-performing regions and products.
- Understand revenue and profitability trends.
- Generate actionable business recommendations.
- Maintain conversational context for follow-up questions.

### 3. Automated PDF Reports
- Generate downloadable business reports.
- Executive summary and key performance indicators.
- Regional and product performance analysis.
- Monthly revenue analysis.
- Loss-making transaction observations.
- Visual charts and supporting tables.

### 4. Dataset Validation
- Validates uploaded CSV files.
- Checks mandatory columns and data types.
- Detects missing and invalid data.
- Provides meaningful error messages for incompatible datasets.

## 📊 Dataset Requirements

InsightAI is specifically designed for **sales datasets**.

Uploaded CSV files must contain the following seven columns:

| Column | Description |
|---|---|
| Order_ID | Unique order identifier |
| Order_Date | Date of the transaction |
| Product | Product purchased |
| Region | Sales region |
| Quantity | Number of units sold |
| Revenue | Revenue generated |
| Profit | Profit earned or loss incurred |

Additional columns are permitted, but the seven mandatory columns must be present.

**Sample dataset:** `data/sample_sales.csv`

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Plotly, Matplotlib |
| Frontend | Streamlit |
| Generative AI | Google Gemini API |
| PDF Generation | ReportLab |
| Environment Management | Python venv, python-dotenv |
| Testing | Pytest |
| Version Control | Git, GitHub |
| Deployment | Streamlit Community Cloud |

## 📁 Project Structure

```text
InsightAI/
│
├── app.py
├── check_models.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── sample_sales.csv
│
├── src/
│   ├── data_loader.py
│   ├── data_analyzer.py
│   ├── visualizations.py
│   ├── ai_engine.py
│   ├── context_builder.py
│   └── report_generator.py
│
├── tests/
│   ├── test_ai_connection.py
│   ├── test_analyzer.py
│   ├── test_business_insight.py
│   ├── test_context.py
│   ├── test_executive_summary.py
│   ├── test_loader.py
│   ├── test_pdf_charts.py
│   ├── test_report.py
│   └── test_visualizations.py
│
├── reports/
│
└── screenshots/
    ├── dashboard.png
    ├── ai-analyst.png
    └── pdf-report.png
```

## 🖥️ Application Screenshots

### Sales Dashboard

![Sales Dashboard](screenshots/dashboard.png)

### AI Business Analyst

![AI Business Analyst](screenshots/ai-analyst.png)

### Automated PDF Report

![PDF Report](screenshots/pdf-report.png)

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or later.
- Git.
- Google Gemini API key.

### 1. Clone the repository

```bash
git clone https://github.com/jeevbatops/InsightAI.git
cd InsightAI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

**Git Bash (Windows):**

```bash
source .venv/Scripts/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own API key.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧪 Testing

The project includes automated tests for its core components.

Run the test suite using:

```bash
python -m pytest -v
```

To check Python syntax across the application:

```bash
python -m compileall app.py src tests
```

## 🎯 Project Objectives

- Demonstrate practical application of Python in business analytics.
- Combine traditional data analysis with Generative AI.
- Simplify business intelligence through conversational analytics.
- Automate the generation of business performance reports.
- Build an end-to-end analytics application suitable for real-world business scenarios.

## 🔮 Future Enhancements

- Advanced forecasting and predictive sales analytics.
- More sophisticated anomaly detection.
- Comparative analysis across multiple reporting periods.
- Enhanced AI-driven recommendations.
- Additional business performance metrics.

## 👨‍💻 Author

**Jeevan S Chowdary**

MBA — Business Intelligence & Analytics  
B.Tech — Computer Science and Engineering

**GitHub:** [jeevbatops](https://github.com/jeevbatops)

**Project Repository:** [InsightAI](https://github.com/jeevbatops/InsightAI)

---

*InsightAI — Turning Sales Data into Business Decisions.*