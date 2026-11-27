
from src.data_loader import load_csv
from src.report_generator import generate_pdf_report

# Load dataset
df = load_csv("data/sample_sales.csv")

# Generate report
file_path = generate_pdf_report(
    df,
    "reports/insightai_business_report.pdf"
)

print("PDF generated successfully!")
print("Location:", file_path)
