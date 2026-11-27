
import json

from src.data_analyzer import (
    prepare_data,
    calculate_kpis,
    revenue_by_region,
    revenue_by_product,
    monthly_revenue,
    loss_making_transactions,
)


def build_business_context(df):
    """
    Build a compact, verified business context for the AI.
    Pandas performs calculations; Gemini interprets the results.
    """

    df = prepare_data(df)

    kpis = calculate_kpis(df)

    region_revenue = revenue_by_region(df)
    product_revenue = revenue_by_product(df)
    monthly_sales = monthly_revenue(df)
    loss_transactions = loss_making_transactions(df)

    context = {
        "dataset_overview": {
            "total_records": len(df),
            "columns": list(df.columns),
            "date_range": {
                "start": str(df["Order_Date"].min()),
                "end": str(df["Order_Date"].max()),
            },
        },

        "key_performance_indicators": kpis,

        "revenue_by_region": region_revenue.to_dict(),

        "revenue_by_product": product_revenue.to_dict(),

        "monthly_revenue": {
            str(period): amount
            for period, amount in monthly_sales.items()
        },

        "loss_making_transactions": {
            "count": len(loss_transactions),
            "records": loss_transactions[
                ["Order_ID", "Product", "Region", "Revenue", "Profit"]
            ].to_dict(orient="records"),
        },

        "data_limitations": [
            "The dataset contains a limited number of transactions.",
            "It does not contain customer demographics.",
            "It does not contain marketing or advertising expenditure.",
            "It does not explain the causes behind regional performance.",
            "It covers only the dates present in this dataset.",
        ],
    }

    return json.dumps(
        context,
        indent=4,
        default=lambda value: (
            value.item() if hasattr(value, "item") else str(value)
        ),
    )
