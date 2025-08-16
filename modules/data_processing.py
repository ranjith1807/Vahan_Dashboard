import sqlite3
import pandas as pd

def load_data(db_path="vahan.db"):
    """Load vehicle registration data from SQLite DB."""
    conn = sqlite3.connect(db_path)

    # Load tables from SQLite
    category_df = pd.read_sql_query("SELECT * FROM category_data", conn)
    manufacturer_df = pd.read_sql_query("SELECT * FROM manufacturer_data", conn)

    conn.close()

    # Ensure dates are parsed correctly
    category_df["date"] = pd.to_datetime(category_df["date"])
    manufacturer_df["date"] = pd.to_datetime(manufacturer_df["date"])

    return category_df, manufacturer_df


def calculate_growth(df, group_col, value_col="registrations"):
    """Calculate YoY and QoQ growth for given group."""
    df = df.copy()
    df["year"] = df["date"].dt.year
    df["quarter"] = df["date"].dt.to_period("Q")

    # YoY growth
    yoy = df.groupby([group_col, "year"])[value_col].sum().pct_change().reset_index()
    yoy.rename(columns={value_col: "yoy_growth"}, inplace=True)

    # QoQ growth
    qoq = df.groupby([group_col, "quarter"])[value_col].sum().pct_change().reset_index()
    qoq.rename(columns={value_col: "qoq_growth"}, inplace=True)

    return yoy, qoq
