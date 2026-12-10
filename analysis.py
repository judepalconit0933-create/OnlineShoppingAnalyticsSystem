
import pandas as pd


def calculate_kpis(df):
    total_orders = df["InvoiceNo"].nunique()
    total_revenue = df["Revenue"].sum()
    total_units = df["Quantity"].sum()
    total_customers = df["CustomerID"].nunique()

    return {
        "Total Orders": total_orders,
        "Total Revenue": total_revenue,
        "Units Sold": total_units,
        "Total Customers": total_customers
    }


def monthly_sales(df):
    monthly = (
        df.set_index("InvoiceDate")
        .resample("ME")
        .agg({
            "Revenue": "sum",
            "InvoiceNo": "nunique",
            "Quantity": "sum"
        })
    )

    monthly.index = monthly.index.strftime("%Y-%m")

    return monthly.reset_index(names="Month")


def daily_sales(df):
    daily = (
        df.set_index("InvoiceDate")
        .resample("D")
        .agg({
            "Revenue": "sum",
            "InvoiceNo": "nunique",
            "Quantity": "sum"
        })
    )

    daily["Moving_Average"] = (
        daily["Revenue"]
        .rolling(window=7, min_periods=1)
        .mean()
    )

    return daily.reset_index()


def top_products(df, limit=10):
    return (
        df.groupby("Description")["Quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(limit)
        .reset_index()
    )


def country_sales(df):
    return (
        df.groupby("Country")["Revenue"]
        .sum()
        .sort_values(ascending=False)
        .reset_index()
    )


def customer_analysis(df):
    customers = (
        df.groupby("CustomerID")
        .agg(
            Total_Orders=("InvoiceNo", "nunique"),
            Total_Spent=("Revenue", "sum"),
            Total_Units=("Quantity", "sum")
        )
        .sort_values("Total_Spent", ascending=False)
        .reset_index()
    )

    return customers


def country_analysis(df):
    countries = (
        df.groupby("Country")
        .agg(
            Total_Orders=("InvoiceNo", "nunique"),
            Total_Revenue=("Revenue", "sum"),
            Total_Units=("Quantity", "sum"),
            Total_Customers=("CustomerID", "nunique")
        )
        .sort_values("Total_Revenue", ascending=False)
        .reset_index()
    )

    return countries
