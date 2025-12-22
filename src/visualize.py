
import pandas as pd
import matplotlib.pyplot as plt

# Load analyzed data
df = pd.read_csv("D:\Resume Projects\Project 2 stock market\Data\stock_data.csv")

# Convert 'Date' column to datetime
df['Date'] = pd.to_datetime(df['Date'])
# Daily Returns already exist in analyzed data
# Top 5 gain days
top_gains = df.nlargest(5, 'Daily_Return')
print("Top 5 gain days:")
print(top_gains[['Date', 'Close', 'Daily_Return']])

# Top 5 loss days
top_losses = df.nsmallest(5, 'Daily_Return')
print("\nTop 5 loss days:")
print(top_losses[['Date', 'Close', 'Daily_Return']])

top_gains = df.nlargest(5, 'Daily_Return')
top_losses = df.nsmallest(5, 'Daily_Return')

# Format for JS
top_gain_list = [f"{row['Date']} - {row['Daily_Return']:.2%}" for index, row in top_gains.iterrows()]
top_loss_list = [f"{row['Date']} - {row['Daily_Return']:.2%}" for index, row in top_losses.iterrows()]

print("top_gain_list =", top_gain_list)
print("top_loss_list =", top_loss_list)

# Create figure and axes
fig, ax1 = plt.subplots(figsize=(14, 7))
# Buy signal: SMA_20 crosses above SMA_50
df['Signal'] = 0
df['Signal'][df['SMA_20'] > df['SMA_50']] = 1
df['Crossover'] = df['Signal'].diff()

# PRICE + SMA LINES
ax1.plot(df['Date'], df['Close'], label='Close Price', color='blue')
ax1.plot(df['Date'], df['SMA_20'], label='SMA 20', color='orange')
ax1.plot(df['Date'], df['SMA_50'], label='SMA 50', color='green')
ax1.set_xlabel('Date')
ax1.set_ylabel('Price')
ax1.legend(loc='upper left')
ax1.grid(True)

# VOLUME BARS on SECONDARY AXIS
ax2 = ax1.twinx()
ax2.bar(df['Date'], df['Volume'], color='gray', alpha=0.3)
ax2.set_ylabel('Volume')

# Rotate date labels
plt.xticks(rotation=45)
plt.title('Stock Price with Moving Averages and Volume')
plt.tight_layout()
plt.show()
buy_signals = df[df['Crossover'] == 1]
sell_signals = df[df['Crossover'] == -1]

ax1.scatter(buy_signals['Date'], buy_signals['Close'], marker='^', color='green', s=100, label='Buy Signal')
ax1.scatter(sell_signals['Date'], sell_signals['Close'], marker='v', color='red', s=100, label='Sell Signal')

# Save charts as images instead of just showing
fig.savefig("D:\Resume Projects\Project 2 stock market\Charts\price_sma.png")  # Save first figure
plt.close(fig)

# Create volume chart figure
fig2, ax3 = plt.subplots(figsize=(12,4))
ax3.bar(df['Date'], df['Volume'], color='gray', alpha=0.3)
ax3.set_title("Trading Volume")
ax3.set_xlabel("Date")
ax3.set_ylabel("Volume")
fig2.savefig("D:\Resume Projects\Project 2 stock market\Charts/volume.png")
plt.close(fig2)

