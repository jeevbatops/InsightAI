# InsightAI — AI-Powered Business Analyst

**Transform raw business data into actionable insights using Python, interactive analytics, and Generative AI.**

InsightAI is an AI-powered business analytics application that helps users analyze sales data, identify business trends, generate insights through natural-language questions, and create automated PDF reports.

## Application Screenshots

### Interactive Dashboard
![InsightAI Dashboard](screenshots/dashboard.png)

### AI Business Analyst
![AI Business Analyst](screenshots/ai-analyst.png)

### Automated PDF Reports
![PDF Reports](screenshots/pdf-report.png)

### Report Visualizations
![Report Charts](screenshots/report-charts.png)

## Key Features

- **Data Upload & Validation:** Upload CSV datasets with automated validation and data-quality checks.
- **Interactive Dashboard:** View key business metrics and explore sales performance through interactive Plotly visualizations.
- **Business Analytics:** Analyze revenue, profit, profit margins, regional performance, product performance, and monthly trends.
- **AI Business Analyst:** Ask business-related questions in natural language and receive context-aware responses powered by Google Gemini.
- **Automated PDF Reports:** Generate downloadable business reports containing executive summaries, KPIs, charts, and analytical findings.
- **Conversational Analysis:** Maintain a conversation with the AI analyst using previous questions and responses as context.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Plotly, Matplotlib |
| Application | Streamlit |
| Generative AI | Google Gemini API |
| PDF Generation | ReportLab |
| Environment Management | Python Virtual Environment, python-dotenv |

## Project Structure

```text
InsightAI/
├── app.py
├── data/
│   └── sample_sales.csv
├── src/
│   ├── ai_engine.py
│   ├── context_builder.py
│   ├── data_analyzer.py
│   ├── data_loader.py
│   ├── report_generator.py
│   └── visualizations.py
├── tests/
├── reports/
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/jeevbatops/InsightAI.git
cd InsightAI
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
source .venv/Scripts/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Get an API key from [Google AI Studio](https://aistudio.google.com/).

**Security:** Never upload your `.env` file or API key to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser.

## Sample Dataset

The project includes a sample sales dataset with the following fields:

- Order ID
- Order Date
- Product
- Region
- Quantity
- Revenue
- Profit

The application uses these fields to calculate business KPIs and generate analytical insights.

## Testing

Run the test suite using:

```bash
python -m pytest -v
```

## Project Objective

The objective of InsightAI is to demonstrate how traditional business intelligence and modern Generative AI can work together to simplify business analysis, improve accessibility to data insights, and support data-driven decision-making.

## Future Enhancements

- Support for Excel and database connections.
- Advanced forecasting and predictive analytics.
- More customizable business reports.
- Deployment as a publicly accessible web application.
- Enhanced data-quality diagnostics and anomaly detection.

## Author

**Jeevan S Chowdary**

MBA — Business Intelligence & Analytics  
GitHub: [@jeevbatops](https://github