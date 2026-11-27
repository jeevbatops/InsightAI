# 📊 InsightAI — AI-Powered Sales Business Analyst

**Transform sales data into actionable business insights using Python, interactive analytics and Generative AI.**

InsightAI is an AI-powered sales analytics application that helps businesses understand sales performance, identify trends, evaluate profitability and generate data-driven insights through natural-language conversations.

Built using Python, Streamlit, Plotly and Google Gemini, the application combines traditional business intelligence with Generative AI to simplify sales analysis and reporting.

## 🌐 Live Demo

**Try InsightAI directly in your browser!**

🚀 [Launch InsightAI — Live Application](https://https://insightai-kl58svfymvi6jwcj5hmkay.streamlit.app/)

Upload a compatible sales CSV dataset and explore interactive dashboards, AI-powered business insights and automated PDF reports.

*Note: The application requires a sales dataset containing the seven mandatory columns listed in the Dataset Requirements section.*

## 🚀 Key Features

- **Sales Data Upload & Validation:** Upload CSV sales datasets with automated column and data-type validation.
- **Interactive Dashboard:** Monitor revenue, profit, profit margins, average order value and sales quantity.
- **Regional Analysis:** Compare revenue performance across different geographical regions.
- **Product Analysis:** Identify top-performing products and compare product revenue.
- **Time-Series Analysis:** Explore monthly revenue trends and sales performance.
- **AI Business Analyst:** Ask questions about sales performance in natural language using Google Gemini.
- **Conversational Analysis:** Maintain contextual conversations with the AI analyst.
- **Automated PDF Reports:** Generate downloadable business reports containing executive summaries, KPIs, visualizations and risk analysis.
- **Loss-Making Transaction Detection:** Identify transactions generating negative profit.

## 📂 Dataset Requirements

InsightAI is currently designed specifically for **sales transaction datasets in CSV format**.

Every uploaded dataset must contain the following seven mandatory columns:

| Column | Description | Expected Type |
|---|---|---|
| `Order_ID` | Unique transaction identifier | Text |
| `Order_Date` | Date of transaction | Date |
| `Product` | Product name or category | Text |
| `Region` | Sales region | Text |
| `Quantity` | Units sold | Numeric |
| `Revenue` | Revenue generated | Numeric |
| `Profit` | Profit or loss generated | Numeric |

### Data Format Guidelines

- Supported file format: `.csv`
- Column names must match the required names exactly.
- Date values must be valid.
- Quantity, Revenue and Profit must contain numeric values.
- Additional columns are permitted.
- All seven mandatory columns must be present.

**Note:** Employee, marketing, customer and other unrelated datasets are not supported.

### Sample Dataset

A sample sales dataset is available in `data/sample_sales.csv` for testing the application.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Plotly, Matplotlib |
| Application Framework | Streamlit |
| Generative AI | Google Gemini API |
| PDF Generation | ReportLab |
| Environment Management | Python Virtual Environment, python-dotenv |
| Version Control | Git, GitHub |

## 📁 Project Structure

```text
InsightAI/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── sample_sales.csv
│
├── src/
│   ├── ai_engine.py
│   ├── context_builder.py
│   ├── data_analyzer.py
│   ├── data_loader.py
│   ├── report_generator.py
│   └── visualizations.py
│
├── tests/
│   ├── test_analyzer.py
│   ├── test_loader.py
│   ├── test_context.py
│   ├── test_report.py
│   └── ...
│
└── screenshots/
    ├── dashboard.png
    ├── ai-analyst.png
    └── pdf-report.png
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/jeevbatops/InsightAI.git
cd InsightAI
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it using Git Bash:

```bash
source .venv/Scripts/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Google Gemini API

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Obtain an API key from [Google AI Studio](https://aistudio.google.com/).

Never upload your API key or `.env` file to GitHub.

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 🧪 Testing

Run the test suite using:

```bash
python -m pytest -v
```

## 🎯 Project Objective

The objective of InsightAI is to demonstrate how Business Intelligence and Generative AI can work together to improve sales analysis, make business data more accessible and support informed decision-making.

The project combines data processing, KPI development, interactive visualization, conversational AI and automated reporting into a single application.

## 🔮 Future Enhancements

- Advanced sales forecasting.
- Customer purchasing behaviour analysis.
- Sales anomaly detection.
- More customizable PDF reports.
- Advanced profitability and performance analysis.
- Additional sales data integrations.

## 👨‍💻 Author

**Jeevan S Chowdary**

MBA — Business Intelligence & Analytics

GitHub: [@jeevbatops](https://github.com/jeevbatops)

Project: [InsightAI](https://github.com/jeevbatops/InsightAI)