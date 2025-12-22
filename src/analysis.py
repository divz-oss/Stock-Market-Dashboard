import pandas as pd
import numpy as np
df = pd.read_csv("D:\Resume Projects\Project 2 stock market\Data\stock_data.csv")
print(df.head())
df["Daily_Return"]=df["Close"   ].pct_change()
##calculates percentage change##
volatility=df["Daily_Return"].std()
print("Volatility : " ,volatility)
#volatility calculates the risk
#calculating the closing price of 20 previous days (rolling creates sliding window) and finding mean
df["SMA_20"]=df["Close"].rolling(window=20).mean()
df["SMA_50"]=df["Close"].rolling(window=50).mean()
df.to_csv("D:\Resume Projects\Project 2 stock market\Data\stock_data.csv" , index=False)
print("Analysis completed and saved.")



