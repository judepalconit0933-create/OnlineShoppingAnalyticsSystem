
import pandas as pd

def clean_data(df):
    """
    Clean online retail transaction data.
    Returns cleaned sales, returns, cancelled invoices,
    and a data quality summary.
    """

    data = df.copy()

    original_rows = len(data)

    # Remove duplicate records
    data = data.drop_duplicates()
    duplicates_removed = original_rows - len(data)

    # Identify cancelled invoices (invoice number starts with C)
    cancelled_mask = (
        data["InvoiceNo"]
        .astype("string")
        .str.startswith("C", na=False)
    )

    cancelled = data[cancelled_mask].copy()
    data = data[~cancelled_mask].copy()

    # Convert numeric columns
    data["Quantity"] = pd.to_numeric(
        data["Quantity"], errors="coerce"
    )

    data["UnitPrice"] = pd.to_numeric(
        data["UnitPrice"], errors="coerce"
    )

    # Remove records missing essential transaction information
    required_columns = [
        "InvoiceNo",
        "StockCode",
        "InvoiceDate",
        "Quantity",
        "UnitPrice"
    ]

    missing_before = data[required_columns].isna().any(axis=1)
    missing_removed = int(missing_before.sum())

    data = data.dropna(subset=required_columns)

    # Separate returned items
    returns = data[data["Quantity"] < 0].copy()
    data = data[data["Quantity"] > 0].copy()

    # Remove zero or negative prices
    invalid_price_mask = data["UnitPrice"] <= 0
    invalid_prices_removed = int(invalid_price_mask.sum())

    data = data[~invalid_price_mask].copy()

    # Calculate sales revenue
    data["Revenue"] = data["Quantity"] * data["UnitPrice"]

    # Data quality summary
    summary = {
        "Original Records": original_rows,
        "Duplicates Removed": duplicates_removed,
        "Cancelled Records": len(cancelled),
        "Missing Required Values Removed": missing_removed,
        "Returned Item Records": len(returns),
        "Invalid Price Records Removed": invalid_prices_removed,
        "Clean Sales Records": len(data)
    }

    return data, returns, cancelled, summary