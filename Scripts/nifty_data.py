import yfinance as yf
import sqlite3
import pandas as pd

# ✅ Define the Nifty 50 symbols list
nifty_50_symbols = [
    "RELIANCE.NS", "TCS.NS", "INFY.NS", "HDFCBANK.NS", "ICICIBANK.NS",
    "HINDUNILVR.NS", "KOTAKBANK.NS", "ITC.NS", "LT.NS", "SBIN.NS",
    "AXISBANK.NS", "BAJFINANCE.NS", "HCLTECH.NS", "MARUTI.NS", "TECHM.NS",
    "SUNPHARMA.NS", "NESTLEIND.NS", "ULTRACEMCO.NS", "TITAN.NS", "POWERGRID.NS"
    # Add more if needed
]

# ✅ Connect to SQLite database
conn = sqlite3.connect("nifty50_data.db")

# ✅ Download and save data
for symbol in nifty_50_symbols:
    data = yf.download(symbol, start="2020-01-01", end="2025-01-01")
    data["Symbol"] = symbol
    data.to_sql(symbol.replace('.NS', ''), conn, if_exists='replace')
    print(f"Saved {symbol} data to SQLite table.")

conn.close()

