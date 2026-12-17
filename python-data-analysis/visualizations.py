"""Stock, earthquake and COVID-19 charts with pandas, Matplotlib and Seaborn.

Charts are saved to the charts/ folder.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from matplotlib.ticker import EngFormatter

from textbook_data import load

CHARTS = Path(__file__).parent / "charts"
CHARTS.mkdir(exist_ok=True)


def save(name):
    plt.tight_layout()
    plt.savefig(CHARTS / f"{name}.png", dpi=90)
    plt.close()


fb = load("ch_06/data/fb_stock_prices_2018.csv", index_col="date", parse_dates=True)
quakes = load("ch_06/data/earthquakes.csv")
covid = load("ch_06/data/covid19_cases.csv")
covid["date"] = pd.to_datetime(covid["dateRep"], format="%d/%m/%Y")

fb.close.rolling("20D").min().plot(figsize=(10, 4), title="Facebook: rolling 20-day minimum close")
save("rolling_minimum")

change = (fb.close - fb.open) / fb.open
change.plot(kind="hist", bins=25, density=True, figsize=(8, 4),
            title="Facebook: open-to-close change")
change.plot(kind="kde")
save("open_to_close_histogram")

(fb.high.resample("W").max() - fb.low.resample("W").min()).plot(
    figsize=(10, 4), title="Facebook: weekly price range")
save("weekly_range")

after_hours = (fb.open - fb.close.shift(1)).resample("ME").sum()
plt.figure(figsize=(9, 4))
plt.bar(after_hours.index.strftime("%b"), after_hours,
        color=["green" if x > 0 else "red" for x in after_hours])
plt.title("Facebook: net after-hours change by month")
save("after_hours_by_month")

_, axes = plt.subplots(1, 2, figsize=(10, 4))
for ax, column in zip(axes, ["volume", "close"]):
    ax.boxplot(fb[column], whis=1.5)  # whiskers are Tukey fences
    ax.set_title(f"Facebook {column}")
    ax.yaxis.set_major_formatter(EngFormatter())
save("tukey_box_plots")

quakes[quakes.parsed_place == "Indonesia"].boxplot(column="mag", by="magType", figsize=(8, 4))
plt.suptitle("")
plt.title("Indonesia: magnitude by magnitude type")
save("indonesia_magnitudes")

mb = quakes[quakes.magType == "mb"][["mag", "tsunami"]]
plt.figure(figsize=(5, 4))
sns.heatmap(mb.corr(), annot=True, vmin=-1, vmax=1, cmap="coolwarm")
plt.title("Magnitude and tsunami correlation (mb)")
save("magnitude_tsunami_heatmap")

worldwide = covid.groupby("date").cases.sum().sort_index().cumsum()
ax = worldwide.plot(figsize=(10, 4), title="Cumulative worldwide COVID-19 cases")
ax.axhline(1_000_000, linestyle="--", color="gray")
ax.yaxis.set_major_formatter(EngFormatter())
save("cumulative_cases")

countries = ["Brazil", "China", "India", "Italy", "Spain", "United_States_of_America"]
cases = covid[covid.countriesAndTerritories.isin(countries)].pivot(
    index="date", columns="countriesAndTerritories", values="cases").sort_index()
trend = cases.diff().rolling(14).mean()
_, axes = plt.subplots(1, 3, figsize=(15, 4))
trend["China"].plot(ax=axes[0], title="China")
trend[["Spain", "Italy"]].plot(ax=axes[1], title="Spain and Italy")
trend[["Brazil", "India", "United_States_of_America"]].plot(ax=axes[2], title="Brazil, India, USA")
save("14_day_average_change")

print("Charts saved to", CHARTS.name + "/")
