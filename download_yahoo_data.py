# Downloads daily prices (open, high, low, close) of the 25 indices from Yahoo Finance
# and saves them in data/yahoo_daily_prices.csv. Prepared for a check on the years after
# February 2020, where the Oxford-Man data stop. The notebook does not use it yet.
#
# Run it once in the Terminal, from the project folder, with the course environment active:
#     python download_yahoo_data.py

import os                    # to create the data folder
import pandas as pd          # tables
import yfinance as yf        # Yahoo Finance download, as in the LLM notebook of the course

# name in the Oxford-Man data -> ticker on Yahoo Finance
TICKERS = {".AEX": "^AEX", ".AORD": "^AORD", ".BFX": "^BFX", ".BSESN": "^BSESN", ".BVSP": "^BVSP",
           ".DJI": "^DJI", ".FCHI": "^FCHI", ".FTSE": "^FTSE", ".GDAXI": "^GDAXI", ".GSPTSE": "^GSPTSE",
           ".HSI": "^HSI", ".IBEX": "^IBEX", ".IXIC": "^IXIC", ".KS11": "^KS11", ".KSE": "^KSE",
           ".MXX": "^MXX", ".N225": "^N225", ".NSEI": "^NSEI", ".OSEAX": "OSEAX.OL", ".RUT": "^RUT",
           ".SPX": "^GSPC", ".SSEC": "000001.SS", ".SSMI": "^SSMI", ".STI": "^STI", ".STOXX50E": "^STOXX50E"}

os.makedirs("data", exist_ok=True)
tables = []
for symbol, ticker in TICKERS.items():
    try:
        prices = yf.download(ticker, start="2000-01-01", auto_adjust=False, progress=False)   # daily prices since 2000
        if isinstance(prices.columns, pd.MultiIndex):          # newer yfinance versions return two header rows
            prices.columns = prices.columns.droplevel(1)       # keep only Open, High, Low, Close, ...
        prices = prices[["Open", "High", "Low", "Close"]].dropna()   # the four prices that are needed
        prices = prices.reset_index().rename(columns={"Date": "date"})
        prices["Symbol"] = symbol                              # same index names as in the main data
        tables.append(prices)
        print(f"{symbol:10s} {ticker:10s} {len(prices):5d} days, {prices['date'].min().date()} to {prices['date'].max().date()}")
    except Exception as error:                                 # an index that Yahoo does not have is skipped
        print(f"{symbol:10s} {ticker:10s} failed: {error}")

pd.concat(tables, ignore_index=True).to_csv("data/yahoo_daily_prices.csv", index=False)
print("saved data/yahoo_daily_prices.csv")
