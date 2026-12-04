#Run "pip install yfinance" in a terminal

import yfinance as yf
ticks= ["AAPL", "AMZN", "NFLX", "DIS", "GOOGL", "MSFT", "META", "MCD", "SHAK", "KO", "NKE"]

stock = yf.Ticker(ticks[0])

for i in range(0,10):
    stock = yf.Ticker(ticks[i])
    current_price = stock.history(period="1d")["Close"].iloc[-1]
    info = stock.info
print(info["longName"])
print(info["website"])
print("GOOGL Current Price:", current_price)
