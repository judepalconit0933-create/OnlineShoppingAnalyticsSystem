import plotly.express as px


def monthly_revenue_chart(monthly_df):
    fig = px.line(
        monthly_df,
        x="Month",
        y="Revenue",
        title="Monthly Revenue Trend",
        markers=True,
        labels={
            "Month": "Month",
            "Revenue": "Revenue (£)"
        }
    )

    fig.update_layout(
        xaxis_title="Month",
        yaxis_title="Revenue (£)",
        template="plotly_white",
        hovermode="x unified"
    )

    return fig
def monthly_orders_chart(monthly_df):
    fig = px.bar(
        monthly_df,
        x="Month",
        y="InvoiceNo",
        title="Monthly Orders",
        labels={
            "Month": "Month",
            "InvoiceNo": "Number of Orders"
        }
    )

    fig.update_layout(
        xaxis_title="Month",
        yaxis_title="Number of Orders",
        template="plotly_white"
    )

    return fig
def daily_revenue_chart(daily_df):
    fig = px.line(
        daily_df,
        x="InvoiceDate",
        y="Revenue",
        title="Daily Revenue Trend",
        labels={
            "InvoiceDate": "Date",
            "Revenue": "Revenue (£)"
        }
    )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Revenue (£)",
        template="plotly_white",
        hovermode="x unified"
    )

    return fig
def top_products_chart(products_df):
    fig = px.bar(
        products_df,
        x="Quantity",
        y="Description",
        orientation="h",
        title="Top 10 Best-Selling Products"
    )

    fig.update_layout(
        xaxis_title="Units Sold",
        yaxis_title="Product",
        template="plotly_white",
        yaxis={"categoryorder": "total ascending"}
    )

    return fig
def country_sales_chart(country_df):
    fig = px.bar(
        country_df.head(10),
        x="Country",
        y="Revenue",
        title="Top 10 Countries by Revenue",
        labels={
            "Country": "Country",
            "Revenue": "Revenue (£)"
        }
    )

    fig.update_layout(
        xaxis_title="Country",
        yaxis_title="Revenue (£)",
        template="plotly_white"
    )

    return fig
def top_customers_chart(customers_df):
    fig = px.bar(
        customers_df.head(10),
        x="Total_Spent",
        y="CustomerID",
        orientation="h",
        title="Top 10 Customers by Spending",
        labels={
            "Total_Spent": "Total Spending (£)",
            "CustomerID": "Customer ID"
        }
    )

    fig.update_layout(
        xaxis_title="Total Spending (£)",
        yaxis_title="Customer ID",
        template="plotly_white",
        yaxis={"categoryorder": "total ascending"}
    )

    return fig
def daily_moving_average_chart(daily_df):
    fig = px.line(
        daily_df,
        x="InvoiceDate",
        y=["Revenue", "Moving_Average"],
        title="Daily Revenue with 7-Day Moving Average",
        labels={
            "InvoiceDate": "Date",
            "value": "Revenue (£)",
            "variable": "Metric"
        }
    )

    fig.update_layout(
        xaxis_title="Date",
        yaxis_title="Revenue (£)",
        template="plotly_white",
        hovermode="x unified"
    )

    return fig
