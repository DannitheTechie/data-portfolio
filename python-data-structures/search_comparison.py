"""Linear search against binary search on one million integers."""
import random
import time


def linear_search(arr, target):
    for i, value in enumerate(arr):
        if value == target:
            return i
    return -1


def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def timed(search, data, target):
    start = time.perf_counter()
    index = search(data, target)
    return index, time.perf_counter() - start


if __name__ == "__main__":
    data = random.sample(range(2_000_000), 1_000_000)  # unique values
    target = data[-1]
    index, seconds = timed(linear_search, data, target)
    print(f"Linear search: index {index} in {seconds:.6f}s")
    data.sort()
    index, seconds = timed(binary_search, data, target)
    print(f"Binary search: index {index} in {seconds:.6f}s (after sorting)")
