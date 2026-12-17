"""Reshaping, aggregating and joining FAANG stock prices and COVID-19 case counts."""
import pandas as pd

from textbook_data import load

# Combine one file per company into a single table
tickers = ["aapl", "amzn", "fb", "goog", "nflx"]
faang = pd.concat(
    [load(f"ch_03/exercises/{t}.csv").assign(ticker=t.upper()) for t in tickers],
    ignore_index=True,
)
faang["date"] = pd.to_datetime(faang["date"])
faang["volume"] = faang["volume"].astype(int)
faang = faang.sort_values(["date", "ticker"]).set_index("date")

print("Seven lowest-volume rows")
print(faang.nsmallest(7, "volume")[["ticker", "volume"]])

long_format = faang.reset_index().melt(
    id_vars=["date", "ticker"], value_vars=["open", "high", "low", "close", "volume"]
)
print("\nLong format shape:", long_format.shape)

rules = {"open": "mean", "high": "max", "low": "min", "close": "mean", "volume": "sum"}
print("\nMonthly summary by ticker")
print(faang.groupby("ticker").resample("ME").agg(rules).head(12))
print("\nRolling 60-day summary by ticker")
print(faang.groupby("ticker").rolling("60D").agg(rules).tail())
print("\nAverage values by ticker")
print(faang.pivot_table(index="ticker"))

amazon = faang[faang.ticker == "AMZN"].loc["2018-10":"2018-12"].select_dtypes("number")
print("\nAmazon Q4 2018 z-scores")
print(amazon.apply(lambda x: (x - x.mean()) / x.std()).head())

events = pd.DataFrame({
    "ticker": "FB",
    "date": pd.to_datetime(["2018-07-25", "2018-03-19", "2018-03-20"]),
    "event": ["Disappointing user growth announced after close.",
              "Cambridge Analytica story", "FTC investigation"],
}).set_index(["date", "ticker"])
merged = faang.reset_index().set_index(["date", "ticker"]).join(events, how="outer")
print("\nRows with a news event")
print(merged.dropna(subset=["event"])[["close", "event"]])

indexed = faang.groupby("ticker")[["open", "high", "low", "close", "volume"]].transform(
    lambda x: x / x.iloc[0]
)
print("\nValues relative to each stock's first day")
print(indexed.tail())

# COVID-19 cases
covid = load("ch_04/exercises/covid19_cases.csv")
covid["date"] = pd.to_datetime(covid["dateRep"], format="%d/%m/%Y")
covid["country"] = covid["countriesAndTerritories"].replace(
    {"United_States_of_America": "USA", "United_Kingdom": "UK"}
)
daily = covid.pivot(index="date", columns="country", values="cases").sort_index().fillna(0)

totals = daily.sum()
top_five = totals.nlargest(5).index
print("\nPeak day for the five countries with the most cases")
print(daily[top_five].idxmax())
print("\nAverage daily change over the last 7 days")
print(daily[top_five].diff().tail(7).mean())
print("\nFirst reported case, countries other than China")
print(daily.drop(columns="China").gt(0).idxmax().sort_values().head(10))
print("\nPercentile rank by cumulative cases")
print(totals.rank(pct=True).sort_values(ascending=False).head(10))
