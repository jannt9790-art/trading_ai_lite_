import yfinance as yf
import pandas as pd
import numpy as np

def fetch_data(symbol="AAPL", interval="1d", period="5d"):
    try:
        data = yf.download(symbol, interval=interval, period=period)
        return data.tail()
    except Exception as e:
        print("Error fetching data:", e)
        return None

if __name__ == "__main__":
    df = fetch_data("AAPL", "1h", "5d")
    if df is not None:
        print(df)
