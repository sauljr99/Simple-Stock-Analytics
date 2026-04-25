#References:
#yfinance library: https://pypi.org/project/yfinance/
#GeeksforGeeks - Moving Averages: https://www.geeksforgeeks.org/pandas/how-to-calculate-moving-average-in-a-pandas-dataframe/
#QuantInsti - Stock Analysis in Python: https://www.quantinsti.com/articles/stock-market-data-analysis-python/
#DEV - Python for Stock Market Analysis Working with Moving Averages: https://dev.to/qviper/python-for-stock-market-analysis-working-with-moving-averages-1mmg

import yfinance as yf
import pandas as pd

# Saul Hernandez - Analytics and Data Processing
def run_analysis(ticker):
    # This function takes a stock symbol and returns price data and key numbers.

    # --- DATA DOWNLOAD ---
    # Go to Yahoo Finance and grab the last 6 months of daily prices.
    # auto_adjust=True fixes the prices if the stock ever split.
    # progress=False stops a loading bar from showing up.
    # Note: these 4 lines need to be updated when switching to the new API
    # Source: https://pypi.org/project/yfinance/
    df = yf.download(ticker, period="6mo", interval="1d",
                     auto_adjust=True, progress=False)

    # Only keep the closing price column.
    # Remove any rows that have missing data so nothing breaks later.
    df = df[['Close']].dropna()

    # Rename the column to "Close" so it is easy to call later.
    df.columns = ['Close']

    # --- MOVING AVERAGES ---
    # These three lines create averages to show which direction the stock is going.
    # SMA_30 averages the last 30 days of prices.
    # SMA_60 averages the last 60 days of prices.
    # EMA_20 averages 20 days but cares more about recent prices.
    # Source: https://www.geeksforgeeks.org/pandas/how-to-calculate-moving-average-in-a-pandas-dataframe/
    df['SMA_30'] = df['Close'].rolling(30).mean()
    df['SMA_60'] = df['Close'].rolling(60).mean()
    df['EMA_20'] = df['Close'].ewm(span=20).mean()

    # --- GROWTH RATES ---
    # Daily_Return_% shows how much the price went up or down each day.
    # Total_Return_% shows the total gain or loss from the very first day.
    # Source: https://www.quantinsti.com/articles/stock-market-data-analysis-python/
    df['Daily_Return_%'] = df['Close'].pct_change() * 100
    df['Total_Return_%'] = ((1 + df['Close'].pct_change()).cumprod() - 1) * 100

    # --- TREND SIGNAL ---
    # Remove rows that are still missing data.
    # Then grab the last row, which is the most recent day.
    # Source: https://dev.to/qviper/python-for-stock-market-analysis-working-with-moving-averages-1mmg
    # Source: Help from ChatGPT
    p = df.dropna().iloc[-1]

    # If the 30-day average is higher than the 60-day average, the stock is going up.
    # If it is lower, the stock is going down. If they match, there is no clear direction.
    trend = "Uptrend" if p['SMA_30'] > p['SMA_60'] else ("Downtrend" if p['SMA_30'] < p['SMA_60'] else "Neutral")

    # --- STATS DICTIONARY ---
    # Put all the important numbers into one place so they are easy to use later.
    # round(..., 2) cuts each number to 2 decimal places so it looks clean.
    # Source: ChatGPT
    stats = {
        "ticker"      : ticker,                         # The stock symbol
        "latest"      : round(p['Close'], 2),           # The most recent price
        "avg"         : round(df['Close'].mean(), 2),   # The average price over 6 months
        "high"        : round(df['Close'].max(), 2),    # The highest price in 6 months
        "low"         : round(df['Close'].min(), 2),    # The lowest price in 6 months
        "sma_30"      : round(p['SMA_30'], 2),          # The 30-day average on the latest day
        "sma_60"      : round(p['SMA_60'], 2),          # The 60-day average on the latest day
        "ema_20"      : round(p['EMA_20'], 2),          # The 20-day weighted average on the latest day
        "daily_return": round(p['Daily_Return_%'], 2),  # How much the price changed yesterday
        "total_return": round(p['Total_Return_%'], 2),  # Total gain or loss over 6 months
        "trend"       : trend                           # Whether the stock is going up, down, or flat
    }

    # Send back the full price table and the summary of numbers.
    return df, stats
# Saul Hernandez - Analytics and Data Processing

#####Remove this block for the GUI#####
if __name__ == "__main__":
    ticker = input("Enter stock ticker: ").upper()
    df, stats = run_analysis(ticker)
    print(f"\n {stats['ticker']} | Latest: ${stats['latest']} | Avg: ${stats['avg']} | High: ${stats['high']} | Low: ${stats['low']}")
    print(f"   SMA30: ${stats['sma_30']} | SMA60: ${stats['sma_60']} | EMA20: ${stats['ema_20']} | Daily: {stats['daily_return']}% | Total: {stats['total_return']}%")
    print(f"   Trend: {stats['trend']}")
#####Remove this block for the GUI#####