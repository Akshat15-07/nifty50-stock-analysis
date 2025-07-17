import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from datetime import datetime, timedelta


os.makedirs("output", exist_ok=True)


conn = sqlite3.connect("nifty50_processed.db")
tables = pd.read_sql_query("SELECT name FROM sqlite_master WHERE type='table';", conn)
tables = tables["name"].tolist()


gains = []
momentum = {}
close_data = {}


end_date = datetime(2025, 1, 1)
start_date = end_date - timedelta(days=30)


for table in tables:
    print(f"\n🔍 Analyzing {table}...")

    df = pd.read_sql_query(f"SELECT * FROM {table}", conn, parse_dates=["Date"])
    df = df.sort_values("Date")
    df = df[df["Date"] >= start_date]

    close_col = next((col for col in df.columns if 'close' in col.lower()), None)
    if close_col is None or df.empty:
        continue

    close_data[table] = df[close_col].reset_index(drop=True)

    if len(df) > 1:
        pct_gain = ((df[close_col].iloc[-1] - df[close_col].iloc[0]) / df[close_col].iloc[0]) * 100
        gains.append((table, pct_gain))

    if "MA_7" in df.columns and "MA_30" in df.columns:
        if df["MA_7"].iloc[-1] > df["MA_30"].iloc[-1]:
            momentum[table] = (df["MA_7"].iloc[-1], df["MA_30"].iloc[-1])

conn.close()


gains.sort(key=lambda x: x[1], reverse=True)
top_5 = gains[:5]
bottom_5 = gains[-5:]


labels, values = zip(*top_5)
plt.figure(figsize=(10,5))
plt.bar(labels, values, color='green')
plt.title("Top 5 Gainers (Last 30 Days)")
plt.ylabel("Gain (%)")
plt.savefig("output/top_gainers.png")
plt.show()


labels, values = zip(*bottom_5)
plt.figure(figsize=(10,5))
plt.bar(labels, values, color='red')
plt.title("Top 5 Losers (Last 30 Days)")
plt.ylabel("Loss (%)")
plt.savefig("output/top_losers.png")
plt.show()


print("\n📈 Momentum Stocks (MA_7 > MA_30):")
for stock, (ma7, ma30) in momentum.items():
    print(f"{stock}: MA_7 = {ma7:.2f}, MA_30 = {ma30:.2f}")


close_df = pd.DataFrame(close_data).dropna(axis=1)
correlation_matrix = close_df.corr()

plt.figure(figsize=(12, 8))
sns.heatmap(correlation_matrix, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Between NIFTY 50 Stocks (Last 30 Days)")
plt.tight_layout()
plt.savefig("output/correlation_heatmap.png")
plt.show()

