import streamlit as st
import pandas as pd
import sqlite3
from analytics.regression import hedge_ratio
from analytics.stats import compute_zscore
from analytics.alerts import check_alert

st.set_page_config(layout="wide")
st.title("📊 Live Pair Trading Analytics")

conn = sqlite3.connect("ticks.db")

df = pd.read_sql("SELECT * FROM ticks", conn)

if len(df) < 50:
    st.warning("Waiting for data...")
    st.stop()

# Filter symbols
btc = df[df.symbol == "BTCUSDT"]
eth = df[df.symbol == "ETHUSDT"]

btc = btc.set_index("timestamp").resample("1s").last()
eth = eth.set_index("timestamp").resample("1s").last()

data = pd.concat([btc.price, eth.price], axis=1)
data.columns = ["BTC", "ETH"]
data.dropna(inplace=True)

beta = hedge_ratio(data["BTC"], data["ETH"])
data["spread"] = data["ETH"] - beta * data["BTC"]
data["zscore"] = compute_zscore(data["spread"])

# Charts
st.subheader("Prices")
st.line_chart(data[["BTC", "ETH"]])

st.subheader("Spread")
st.line_chart(data["spread"])

st.subheader("Z-Score")
st.line_chart(data["zscore"])

# Alert
latest_z = data["zscore"].iloc[-1]
if check_alert(latest_z):
    st.error(f"🚨 Alert! Z-Score = {latest_z:.2f}")
else:
    st.success(f"Z-Score Normal: {latest_z:.2f}")
