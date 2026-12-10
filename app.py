
import streamlit as st
import pandas as pd

from data_loader import load_data
from cleaning import clean_data

from analysis import (
    calculate_kpis,
    monthly_sales,
    daily_sales,
    top_products,
    country_sales,
    customer_analysis,
    country_analysis
)

from charts import (
    monthly_revenue_chart,
    monthly_orders_chart,
    daily_revenue_chart,
    top_products_chart,
    country_sales_chart,
    top_customers_chart,
    daily_moving_average_chart
)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Online Shopping Analytics System",
    page_icon="🛒",
    layout="wide"
)


@st.cache_data
def get_data():
    return load_data()


# ==========================================
# APPLICATION TITLE
# ==========================================

st.title("🛒 Online Shopping Analytics System")

st.write(
    "Analyze online shopping transactions, "
    "products, customers, countries, and sales trends."
)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select a Module",
    [
        "Dashboard",
        "Product Analysis",
        "Customer Analysis",
        "Country Analysis",
        "Time Series Analysis",
        "Data Quality",
        "Reports"
    ]
)


try:

    # ==========================================
    # LOAD AND CLEAN DATA
    # ==========================================

    df = get_data()

    clean_df, returns_df, cancelled_df, cleaning_summary = clean_data(df)

    # ==========================================
    # CALCULATE ANALYTICS
    # ==========================================

    kpis = calculate_kpis(clean_df)

    monthly_df = monthly_sales(clean_df)
    daily_df = daily_sales(clean_df)
    products_df = top_products(clean_df)
    country_df = country_sales(clean_df)
    customers_df = customer_analysis(clean_df)
    countries_df = country_analysis(clean_df)

    st.sidebar.success("Dataset loaded successfully")
    st.sidebar.write(f"Total records: {len(df):,}")


    # ==========================================
    # DASHBOARD
    # ==========================================

    if page == "Dashboard":

        st.header("Dashboard Overview")

        st.subheader("Sales Performance")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Orders", f"{kpis['Total Orders']:,}")
        col2.metric("Total Revenue", f"£{kpis['Total Revenue']:,.2f}")
        col3.metric("Units Sold", f"{kpis['Units Sold']:,}")
        col4.metric("Total Customers", f"{kpis['Total Customers']:,}")

        st.subheader("Monthly Revenue Trend")

        st.plotly_chart(
            monthly_revenue_chart(monthly_df),
            use_container_width=True
        )

        st.subheader("Monthly Orders")

        st.plotly_chart(
            monthly_orders_chart(monthly_df),
            use_container_width=True
        )

        st.subheader("Daily Revenue Trend")

        st.plotly_chart(
            daily_revenue_chart(daily_df),
            use_container_width=True
        )

        st.subheader("Top 10 Best-Selling Products")

        st.plotly_chart(
            top_products_chart(products_df),
            use_container_width=True
        )

        st.subheader("Top 10 Countries by Revenue")

        st.plotly_chart(
            country_sales_chart(country_df),
            use_container_width=True
        )

        st.subheader("Raw Dataset Overview")

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Records", f"{len(df):,}")
        col2.metric("Unique Invoices", f"{df['InvoiceNo'].nunique():,}")
        col3.metric("Unique Products", f"{df['StockCode'].nunique():,}")

        col4, col5 = st.columns(2)

        col4.metric("Unique Customers", f"{df['CustomerID'].nunique():,}")
        col5.metric("Countries", f"{df['Country'].nunique():,}")

        st.subheader("Dataset Preview")

        st.dataframe(
            df.head(10),
            use_container_width=True
        )

        st.subheader("Dataset Information")

        info_data = pd.DataFrame({
            "Column": df.columns,
            "Missing Values": df.isnull().sum().values,
            "Data Type": df.dtypes.astype(str).values
        })

        st.dataframe(
            info_data,
            use_container_width=True
        )


    # ==========================================
    # PRODUCT ANALYSIS
    # ==========================================

    elif page == "Product Analysis":

        st.header("Product Analysis")

        st.subheader("Top 10 Best-Selling Products")

        st.dataframe(
            products_df,
            use_container_width=True
        )

        st.plotly_chart(
            top_products_chart(products_df),
            use_container_width=True
        )


    # ==========================================
    # CUSTOMER ANALYSIS
    # ==========================================

    elif page == "Customer Analysis":

        st.header("Customer Analysis")

        st.subheader("Customer Performance")

        total_customers = customers_df["CustomerID"].nunique()
        total_customer_orders = customers_df["Total_Orders"].sum()
        average_spending = customers_df["Total_Spent"].mean()

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Customers", f"{total_customers:,}")
        col2.metric("Customer Orders", f"{total_customer_orders:,}")

        col3.metric(
            "Average Customer Spending",
            f"£{average_spending:,.2f}"
        )

        st.subheader("Top 10 Customers by Spending")

        st.dataframe(
            customers_df.head(10),
            use_container_width=True
        )

        st.plotly_chart(
            top_customers_chart(customers_df),
            use_container_width=True
        )


    # ==========================================
    # COUNTRY ANALYSIS
    # ==========================================

    elif page == "Country Analysis":

        st.header("Country Analysis")

        st.subheader("Country Performance")

        total_countries = countries_df["Country"].nunique()
        total_country_revenue = countries_df["Total_Revenue"].sum()
        average_country_revenue = countries_df["Total_Revenue"].mean()

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Countries", f"{total_countries:,}")

        col2.metric(
            "Total Revenue",
            f"£{total_country_revenue:,.2f}"
        )

        col3.metric(
            "Average Country Revenue",
            f"£{average_country_revenue:,.2f}"
        )

        st.subheader("Country Sales Details")

        st.dataframe(
            countries_df,
            use_container_width=True
        )

        st.subheader("Top 10 Countries by Revenue")

        st.plotly_chart(
            country_sales_chart(country_df),
            use_container_width=True
        )


    # ==========================================
    # TIME SERIES ANALYSIS
    # ==========================================

    elif page == "Time Series Analysis":

        st.header("Time Series Analysis")

        st.subheader("Monthly Revenue")

        st.plotly_chart(
            monthly_revenue_chart(monthly_df),
            use_container_width=True
        )

        st.subheader("Monthly Orders")

        st.plotly_chart(
            monthly_orders_chart(monthly_df),
            use_container_width=True
        )

        st.subheader("Daily Revenue")

        st.plotly_chart(
            daily_revenue_chart(daily_df),
            use_container_width=True
        )

        st.subheader("Daily Revenue with 7-Day Moving Average")

        st.plotly_chart(
            daily_moving_average_chart(daily_df),
            use_container_width=True
        )

        st.subheader("Monthly Sales Data")

        st.dataframe(
            monthly_df,
            use_container_width=True
        )

        st.subheader("Daily Sales Data")

        st.dataframe(
            daily_df,
            use_container_width=True
        )


    # ==========================================
    # DATA QUALITY
    # ==========================================

    elif page == "Data Quality":

        st.header("Data Quality Report")

        st.subheader("Cleaning Summary")

        summary_df = pd.DataFrame({
            "Cleaning Metric": list(cleaning_summary.keys()),
            "Records": list(cleaning_summary.values())
        })

        st.dataframe(
            summary_df,
            use_container_width=True
        )

        st.subheader("Cleaning Statistics")

        col1, col2, col3 = st.columns(3)

        col1.metric("Clean Sales Records", f"{len(clean_df):,}")
        col2.metric("Returned Item Records", f"{len(returns_df):,}")
        col3.metric("Cancelled Records", f"{len(cancelled_df):,}")

        st.subheader("Missing Values Analysis")

        missing_df = pd.DataFrame({
            "Column": df.columns,
            "Missing Values": df.isnull().sum().values,
            "Missing Percentage": (
                df.isnull().mean().values * 100
            ).round(2)
        })

        st.dataframe(
            missing_df,
            use_container_width=True
        )

        st.subheader("Duplicate Records")

        duplicate_count = df.duplicated().sum()

        duplicate_percentage = (
            duplicate_count / len(df) * 100
            if len(df) > 0 else 0
        )

        col1, col2 = st.columns(2)

        col1.metric(
            "Duplicate Records",
            f"{duplicate_count:,}"
        )

        col2.metric(
            "Duplicate Percentage",
            f"{duplicate_percentage:.2f}%"
        )

        st.subheader("Cleaned Transaction Preview")

        st.dataframe(
            clean_df.head(20),
            use_container_width=True
        )

        st.subheader("Returned Items Preview")

        st.dataframe(
            returns_df.head(10),
            use_container_width=True
        )

        st.subheader("Cancelled Transactions Preview")

        st.dataframe(
            cancelled_df.head(10),
            use_container_width=True
        )


    # ==========================================
    # REPORTS AND DATA EXPORT
    # ==========================================

    elif page == "Reports":

        st.header("Reports and Data Export")

        st.write(
            "Download your analytics results and cleaned "
            "transaction data as CSV files."
        )

        st.subheader("1. Cleaned Sales Data")

        st.write("Download cleaned transaction records.")

        st.download_button(
            label="Download Cleaned Sales Data (CSV)",
            data=clean_df.to_csv(index=False).encode("utf-8"),
            file_name="cleaned_sales_data.csv",
            mime="text/csv"
        )

        st.divider()

        st.subheader("2. Monthly Sales Report")

        st.write("Download monthly revenue, orders, and units sold.")

        st.download_button(
            label="Download Monthly Sales Report (CSV)",
            data=monthly_df.to_csv(index=False).encode("utf-8"),
            file_name="monthly_sales_report.csv",
            mime="text/csv"
        )

        st.divider()

        st.subheader("3. Customer Analysis Report")

        st.write("Download customer spending and order information.")

        st.download_button(
            label="Download Customer Report (CSV)",
            data=customers_df.to_csv(index=False).encode("utf-8"),
            file_name="customer_analysis_report.csv",
            mime="text/csv"
        )

        st.divider()

        st.subheader("4. Country Analysis Report")

        st.write("Download country sales performance information.")

        st.download_button(
            label="Download Country Report (CSV)",
            data=countries_df.to_csv(index=False).encode("utf-8"),
            file_name="country_analysis_report.csv",
            mime="text/csv"
        )

        st.divider()

        st.subheader("5. Data Quality Report")

        quality_report = pd.DataFrame({
            "Column": df.columns,
            "Missing Values": df.isnull().sum().values,
            "Missing Percentage": (
                df.isnull().mean().values * 100
            ).round(2),
            "Data Type": df.dtypes.astype(str).values
        })

        st.download_button(
            label="Download Data Quality Report (CSV)",
            data=quality_report.to_csv(index=False).encode("utf-8"),
            file_name="data_quality_report.csv",
            mime="text/csv"
        )

        st.divider()

        st.success(
            "Your reports are ready. Click the download buttons "
            "to save each CSV file."
        )


# ==========================================
# ERROR HANDLING
# ==========================================

except Exception as error:

    st.error(f"Unable to load the dataset: {error}")

    st.info(
        "Check that Online Retail.xlsx is inside "
        "the data folder."
    )
