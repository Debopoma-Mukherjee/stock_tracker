from django.shortcuts import render
from django.conf import settings
import os
import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")  # No GUI
import matplotlib.pyplot as plt

def home(request):
    chart_path = None
    info = None

    if request.method == "POST":
        ticker = request.POST.get("ticker")

        if ticker:
            # Fetch last 6 months data
            data = yf.download(ticker, period="6mo")

            if not data.empty:
                # 30-day moving average
                data["MA30"] = data["Close"].rolling(30).mean()
                # Daily returns
                data["Daily Return"] = data["Close"].pct_change()

                # Plot
                plt.clf()
                plt.figure(figsize=(8, 4))
                plt.plot(data.index, data["Close"], label="Close Price")
                plt.plot(data.index, data["MA30"], label="30-Day MA", color="orange")
                plt.legend()
                plt.title(f"{ticker} Stock Price & Moving Average")
                plt.xlabel("Date")
                plt.ylabel("Price")

                # Save chart in /media
                chart_path = os.path.join(settings.MEDIA_ROOT, "stock_chart.png")
                os.makedirs(settings.MEDIA_ROOT, exist_ok=True)
                plt.savefig(chart_path)

                # Info
                latest_price = round(data["Close"].iloc[-1], 2)
                avg_return = round(data["Daily Return"].mean() * 100, 2)
                info = {
                    "ticker": ticker.upper(),
                    "latest_price": latest_price,
                    "avg_return": avg_return,
                }

    return render(request, "home.html", {
        "chart_path": chart_path,
        "info": info
    })
