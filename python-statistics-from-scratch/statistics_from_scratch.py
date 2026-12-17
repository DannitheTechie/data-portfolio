"""Core statistics written by hand, without NumPy or pandas, checked against the standard library."""
import random
import statistics


def mean(data):
    return sum(data) / len(data)


def median(data):
    ordered = sorted(data)
    mid = len(ordered) // 2
    return ordered[mid] if len(ordered) % 2 else (ordered[mid - 1] + ordered[mid]) / 2


def quantile(data, q):
    """Linear interpolation between the two nearest ranks."""
    ordered = sorted(data)
    position = q * (len(ordered) - 1)
    lower = int(position)
    upper = min(lower + 1, len(ordered) - 1)
    return ordered[lower] + (position - lower) * (ordered[upper] - ordered[lower])


def sample_sd(data):
    center = mean(data)
    return (sum((x - center) ** 2 for x in data) / (len(data) - 1)) ** 0.5


def min_max_scale(data):
    low, high = min(data), max(data)
    return [(x - low) / (high - low) for x in data]


def standardize(data):
    center, spread = mean(data), sample_sd(data)
    return [(x - center) / spread for x in data]


def covariance(x, y):
    mean_x, mean_y = mean(x), mean(y)
    return sum((a - mean_x) * (b - mean_y) for a, b in zip(x, y)) / (len(x) - 1)


def pearson(x, y):
    return covariance(x, y) / (sample_sd(x) * sample_sd(y))


if __name__ == "__main__":
    random.seed(0)
    salaries = [round(random.uniform(40_000, 120_000), 2) for _ in range(100)]
    scaled, z = min_max_scale(salaries), standardize(salaries)

    print("Mean:  ", round(mean(salaries), 2))
    print("Median:", round(median(salaries), 2))
    print("IQR:   ", round(quantile(salaries, 0.75) - quantile(salaries, 0.25), 2))
    print("Correlation of the two scaled versions:", round(pearson(scaled, z), 6))

    assert abs(median(salaries) - statistics.median(salaries)) < 1e-9
    assert abs(sample_sd(salaries) - statistics.stdev(salaries)) < 1e-9
