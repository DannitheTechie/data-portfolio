"""FAANG stock analysis for 2019-2020: support and resistance, after-hours trading,
risk metrics, an ARIMA forecast and a weekly USD/JPY candlestick chart.

Data is read from the public practice files for Molin's Hands-On Data Analysis
with Pandas (2nd ed.). Set DATA_ROOT to a local clone to work offline.
"""
import os
import warnings
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA

DATA_ROOT = os.environ.get(
    "DATA_ROOT",
    "https://raw.githubusercontent.com/stefmolin/Hands-On-Data-Analysis-with-Pandas-2nd-edition/master",
)
CHARTS = Path(__file__).parent / "charts"
CHARTS.mkdir(exist_ok=True)
RISK_FREE_RATE = 0.0093  # assumed 10-year Treasury yield at the end of 2020


def load(path):
    return pd.read_csv(f"{DATA_ROOT}/{path}", index_col="date", parse_dates=True)


def support_resistance(data):
    """Three pivot-point levels from the last day in the data."""
    high, low, close = data.high.iat[-1], data.low.iat[-1], data.close.iat[-1]
    pivot = (high + low + close) / 3
    return pd.DataFrame({
        "support": [2 * pivot - high, pivot - (high - low), low - 2 * (high - pivot)],
        "resistance": [2 * pivot - low, pivot + (high - low), high + 2 * (pivot - low)],
    }, index=pd.Index([1, 2, 3], name="level"))


def risk_metrics(data, index):
    """Annualized volatility, beta, alpha and Sharpe ratio over the last 252 days."""
    returns = pd.concat([data.close, index.close], axis=1, keys=["stock", "index"]).dropna()
    returns = returns.pct_change().dropna().tail(252)
    annual = returns.mean() * 252
    volatility = returns.stock.std() * 252 ** 0.5
    beta = returns.stock.cov(returns["index"]) / returns["index"].var()
    alpha = annual.stock - (RISK_FREE_RATE + beta * (annual["index"] - RISK_FREE_RATE))
    return {"volatility": volatility, "beta": beta, "alpha": alpha,
            "sharpe": (annual.stock - RISK_FREE_RATE) / volatility}


names = ["facebook", "apple", "amazon", "netflix", "google"]
stocks = {name: load(f"ch_07/data/{name}.csv") for name in names}
sp500 = load("ch_07/data/sp500.csv")

print("Netflix support and resistance")
print(support_resistance(stocks["netflix"]).round(2))

print("\nRisk metrics against the S&P 500, 2020")
print(pd.DataFrame({n: risk_metrics(d, sp500) for n, d in stocks.items()}).T.round(3))

print("\nAfter-hours change (open minus prior close), months with a net gain out of 24")
for name, data in stocks.items():
    monthly = (data.open - data.close.shift()).resample("ME").sum()
    print(f"  {name:<10}{(monthly > 0).sum():>3}")

# ARIMA: train through November 2020, test on December 2020
train, test = sp500.loc["2019":"2020-11"].close, sp500.loc["2020-12"].close
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    model = ARIMA(train.to_numpy(), order=(15, 1, 5)).fit()
    predicted = pd.Series(model.forecast(len(test)), index=test.index)
error = (test - predicted).abs()
print("\nARIMA(15, 1, 5) forecast for December 2020")
print(f"  mean absolute error: ${error.mean():,.2f} ({(error / test).mean():.2%})")
print(f"  actual change:    {test.iat[-1] / train.iat[-1] - 1:+.2%}")
print(f"  predicted change: {predicted.iat[-1] / train.iat[-1] - 1:+.2%}")

ax = train.tail(120).plot(figsize=(12, 4), label="training data")
test.plot(ax=ax, label="actual")
predicted.plot(ax=ax, label="predicted", linestyle="--")
ax.set_title("S&P 500: ARIMA forecast vs. actual")
ax.legend()
plt.tight_layout()
plt.savefig(CHARTS / "sp500_arima.png", dpi=90)
plt.close()

# Weekly USD/JPY candlesticks
forex = load("ch_07/exercises/forex.csv").loc["2019-02":"2020-01"]
weekly = forex.resample("W").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna()
colors = ["white" if c > o else "black" for o, c in zip(weekly.open, weekly.close)]
x = range(len(weekly))
plt.figure(figsize=(12, 4))
plt.vlines(x, weekly.low, weekly.high, color="black", linewidth=1)
plt.bar(x, (weekly.close - weekly.open).abs(), bottom=weekly[["open", "close"]].min(axis=1),
        color=colors, edgecolor="black")
plt.xticks(list(x)[::4], weekly.index[::4].strftime("%b %Y"), rotation=45)
plt.ylabel("JPY per USD")
plt.title("USD to JPY, weekly (Feb 2019 to Jan 2020)")
plt.tight_layout()
plt.savefig(CHARTS / "usd_jpy_candlestick.png", dpi=90)
plt.close()
