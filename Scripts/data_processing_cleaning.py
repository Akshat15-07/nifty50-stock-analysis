import sqlite3
import pandas as pd

# Connect to the existing database
conn = sqlite3.connect("nifty50_data.db")

# Get all table names (stock symbols)
tables = pd.read_sql_query("SELECT name FROM sqlite_master WHERE type='table';", conn)
tables = tables["name"].tolist()

# Create a new database to store processed data (optional)
processed_conn = sqlite3.connect("nifty50_processed.db")

for table in tables:
    print(f"\n🔄 Processing: {table}")
    
    # Read data
    df = pd.read_sql_query(f"SELECT * FROM {table}", conn, parse_dates=["Date"])

    # Check columns
    print(f"Columns in {table}: {df.columns.tolist()}")

    # Drop rows with missing values (optional)
    df.dropna(inplace=True)

    # Try to find the correct 'Close', 'Open', 'High', 'Low' column names
    close_col = next((col for col in df.columns if 'close' in col.lower()), None)
    open_col = next((col for col in df.columns if 'open' in col.lower()), None)
    high_col = next((col for col in df.columns if 'high' in col.lower()), None)
    low_col = next((col for col in df.columns if 'low' in col.lower()), None)

    # Skip if required columns are missing
    if not all([close_col, open_col, high_col, low_col]):
        print(f"⚠️ Missing required columns in {table}, skipping.")
        continue

    # Calculate indicators
    df["MA_7"] = df[close_col].rolling(window=7).mean()
    df["MA_30"] = df[close_col].rolling(window=30).mean()
    df["Daily_Return"] = df[close_col].pct_change()
    df["Volatility_7d"] = df["Daily_Return"].rolling(window=7).std()

    # Calculate weekly high and low prices
    df["Week"] = df["Date"].dt.isocalendar().week
    df["Year"] = df["Date"].dt.year

    weekly_high = df.groupby(["Year", "Week"])[high_col].transform("max")
    weekly_low = df.groupby(["Year", "Week"])[low_col].transform("min")

    df["Weekly_High"] = weekly_high
    df["Weekly_Low"] = weekly_low

    # Drop helper columns
    df.drop(columns=["Week", "Year"], inplace=True)

    # Save to processed database
    df.to_sql(table, processed_conn, if_exists="replace", index=False)
    print(f"✅ Saved processed data for {table}")

# Close connections
conn.close()
processed_conn.close()
