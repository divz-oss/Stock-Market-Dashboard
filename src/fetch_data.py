import yfinance as yf
import pandas as pd
ticker=input("Enter your Stock Ticker(eg:AAPL)")
stock=yf.Ticker(ticker)
df=stock.history(period="1y")
if(df.empty):
    print("Ticker not found or no data found")
else:
    print("Data fetched successfully")
df.to_csv("D:\Resume Projects\Project 2 stock market\Data\stock_data.csv")
print("Data saved to data/stock_data.csv")