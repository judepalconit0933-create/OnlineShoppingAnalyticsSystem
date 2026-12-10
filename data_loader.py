
from pathlib import Path
import pandas as pd

# Locate the Excel dataset
DATA_PATH = (
    Path(__file__).parent
    / "data"
    / "Online Retail.xlsx"
)

def load_data():
    """Load the online retail Excel dataset."""

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    df = pd.read_excel(DATA_PATH, engine="openpyxl")

    # Convert InvoiceDate into a date format
    df["InvoiceDate"] = pd.to_datetime(
        df["InvoiceDate"],
        errors="coerce"
    )

    return df
