README.txt
Stock Analysis - Data Processing Module

A Python module I built that pulls 6 months of stock price data and
runs analysis on it. You give it a ticker symbol and it calculates
moving averages, daily and total return, and tells you whether the
stock is in an uptrend or downtrend based on the averages.

This file is the analytics and data processing layer. It was built
to be plugged into a GUI later, so the bottom test block should be
removed once that is done.

Language: Python
Libraries: yfinance (downloads live stock data from Yahoo Finance),
           pandas (cleans the data and calculates moving averages and returns)

Notes:
- Install libraries first: pip install yfinance pandas
- You can run it standalone by typing a ticker when prompted.
- SMA_30 and SMA_60 are simple moving averages, EMA_20 weighs
  recent prices more heavily.
- Trend signal is based on whether SMA_30 is above or below SMA_60.
