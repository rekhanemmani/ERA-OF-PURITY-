import yfinance as yf
from datetime import datetime, timezone

gold = yf.Ticker("GC=F")
price = gold.history(period="1d")["Close"].iloc[-1]
today = datetime.now(timezone.utc).strftime("%Y-%m-%d")

with open("data/gold_prices.csv", "a") as f:
    f.write(f"{today},{price:.2f}\n")

print(f"Saved gold price for {today}: ${price:.2f}")
