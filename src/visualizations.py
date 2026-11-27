import pandas as pd
import plotly.express as px

def create_region_chart(df):
    """
    Create a bar chart for regional revenue comparision
    """

    region_data = ( 
        df.groupby("Region", as_index = False)["Revenue"]
        .sum()
        .sort_values("Revenue", ascending = False)
    )

    fig = px.bar(
        region_data,
        x = "Region",
        y = "Revenue",
        title = "Revenue by Region",
        labels={
            "Revenue" : "Total Revenue (INR)",
            "Region" : "Sales Region"
        },
        text_auto=True 
    )

    fig.update_layout(
        template = "plotly_white",
        title_x = 0.5
    )

    return fig

def create_product_chart(df):
    """
    Create a Pie Chart of Product Contribution to the Revenue
    """

    product_data = (
        df.groupby("Product", as_index = False)["Revenue"]
        .sum()
    )

    fig = px.pie(
        product_data,
        names = "Product",
        values= "Revenue",
        title = "Revenue Distribution by Product",
        hole= 0.4 
      )

    fig.update_layout(
        template = "plotly_white",
        title_x = 0.5
    )

    return fig

def create_monthly_chart(df):
    """
    Creates a line chart showing MoM Revenue
    """

    data = df.copy()

    data["Order_Date"] = pd.to_datetime(
        data["Order_Date"],
        errors = "coerce"
    )

    data = data.dropna(subset=["Order_Date"])

    monthly_data = (
        data.groupby(
            data["Order_Date"].dt.to_period("M")
        )["Revenue"]
        .sum()
        .reset_index()
    )

    monthly_data["Order_Date"] = (
        monthly_data["Order_Date"].astype(str)
    )

    fig = px.line(
        monthly_data,
        x="Order_Date",
        y="Revenue",
        markers=True,
        title="Monthly Revenue Trend",
        labels={
            "Order_Date": "Month",
            "Revenue": "Revenue (INR)"
        }
    )

    fig.update_layout(
        template="plotly_white",
        title_x=0.5
    )

    return fig
