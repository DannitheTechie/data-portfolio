"""Five scikit-learn models: clustering, linear regression, two logistic
regressions and a support vector machine.

Data is read from the public practice files for Molin's Hands-On Data Analysis
with Pandas (2nd ed.). Set DATA_ROOT to a local clone to work offline.
"""
import os
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import (ConfusionMatrixDisplay, RocCurveDisplay, classification_report,
                             fowlkes_mallows_score, mean_squared_error)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

DATA_ROOT = os.environ.get(
    "DATA_ROOT",
    "https://raw.githubusercontent.com/stefmolin/Hands-On-Data-Analysis-with-Pandas-2nd-edition/master",
)
CHARTS = Path(__file__).parent / "charts"
CHARTS.mkdir(exist_ok=True)


def load(name, **kwargs):
    return pd.read_csv(f"{DATA_ROOT}/ch_09/data/{name}.csv", **kwargs)


def save(name):
    plt.tight_layout()
    plt.savefig(CHARTS / f"{name}.png", dpi=90)
    plt.close()


red = load("winequality-red")
white = load("winequality-white", sep=";")

print("1. K-means: can chemistry alone separate red and white wine?")
wine = pd.concat([red.assign(kind="red"), white.assign(kind="white")])
X = wine.drop(columns=["quality", "kind"])
clusters = make_pipeline(StandardScaler(), KMeans(n_clusters=2, random_state=0, n_init=10)).fit_predict(X)
print(pd.crosstab(wine.kind, clusters))
print("Fowlkes-Mallows score:", round(fowlkes_mallows_score(wine.kind, clusters), 3))

print("\n2. Linear regression: predict star temperature")
stars = load("stars").select_dtypes("number").dropna()
X_train, X_test, y_train, y_test = train_test_split(
    stars.drop(columns="temperature"), stars.temperature, test_size=0.25, random_state=0)
model = LinearRegression().fit(X_train, y_train)
predicted = model.predict(X_test)
print("Rows used:", len(stars))
print("R-squared:", round(model.score(X_test, y_test), 3))
print("RMSE (K):", round(np.sqrt(mean_squared_error(y_test, predicted)), 1))

print("\n3. Logistic regression: is a planet's year shorter than Earth's?")
planets = load("planets").dropna(subset=["period", "eccentricity", "semimajoraxis", "mass"])
X = planets[["eccentricity", "semimajoraxis", "mass"]]
y = planets.period < 365.25
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=0, stratify=y)
model = LogisticRegression(random_state=0).fit(X_train, y_train)
print(classification_report(y_test, model.predict(X_test)))
RocCurveDisplay.from_estimator(model, X_test, y_test)
save("planets_roc")

print("4. Multiclass logistic regression: white wine quality")
X_train, X_test, y_train, y_test = train_test_split(
    white.drop(columns="quality"), white.quality, test_size=0.25, random_state=0, stratify=white.quality)
model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, random_state=0)).fit(X_train, y_train)
print(classification_report(y_test, model.predict(X_test), zero_division=0))
ConfusionMatrixDisplay.from_estimator(model, X_test, y_test)
save("white_wine_confusion_matrix")

print("5. Support vector machine: high-quality red wine (score above 6)")
X = red.drop(columns="quality")
y = (red.quality > 6).astype(int)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.1, random_state=0, stratify=y)
model = make_pipeline(StandardScaler(), SVC(C=5, random_state=0)).fit(X_train, y_train)
print(classification_report(y_test, model.predict(X_test)))
ConfusionMatrixDisplay.from_estimator(model, X_test, y_test)
save("red_wine_confusion_matrix")
