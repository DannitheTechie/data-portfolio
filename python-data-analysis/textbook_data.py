"""Load the public practice data for Molin's Hands-On Data Analysis with Pandas (2nd ed.).

The data is read from the author's GitHub repository and is not copied into this one.
Set DATA_ROOT to a local clone of that repository to work offline.
"""
import os

import pandas as pd

DATA_ROOT = os.environ.get(
    "DATA_ROOT",
    "https://raw.githubusercontent.com/stefmolin/Hands-On-Data-Analysis-with-Pandas-2nd-edition/master",
)


def load(path, **kwargs):
    return pd.read_csv(f"{DATA_ROOT}/{path}", **kwargs)
