"""Filtering, binning and summarizing earthquake data."""
import pandas as pd

from textbook_data import load

quakes = load("ch_04/exercises/earthquakes.csv")

japan = quakes[(quakes.parsed_place == "Japan") & (quakes.magType == "mb")]
print("Japan mb quakes of 4.9 or greater:", (japan.mag >= 4.9).sum())
print("95th percentile mb magnitude in Japan:", japan.mag.quantile(0.95))

ml = quakes[quakes.magType == "ml"].mag
print("\nml magnitudes per whole-number bin")
print(pd.cut(ml, bins=range(0, int(ml.max()) + 2)).value_counts().sort_index())

ring_of_fire = [
    "Alaska", "Antarctic", "Bolivia", "California", "Canada", "Chile", "Costa Rica",
    "Ecuador", "Fiji", "Guatemala", "Indonesia", "Japan", "Kermadec Islands", "Mexico",
    "New Zealand", "Peru", "Philippines", "Russia", "Taiwan", "Tonga", "Washington",
]
# "New Mexico" contains "Mexico", so it is excluded explicitly
in_ring = (quakes.parsed_place.str.contains("|".join(ring_of_fire))
           & ~quakes.parsed_place.str.contains("New Mexico"))

print("\nNevada quakes:", quakes.parsed_place.str.contains("Nevada").sum())
print("Ring of Fire quakes:", in_ring.sum())
print("Outside the Ring of Fire:", (~in_ring).sum())
print("Ring of Fire tsunamis:", quakes[in_ring].tsunami.sum())

print("\nLargest magnitude by tsunami flag and magnitude type")
print(pd.crosstab(quakes.tsunami, quakes.magType, values=quakes.mag, aggfunc="max"))
