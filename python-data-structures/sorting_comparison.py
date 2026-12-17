"""Time five sorting algorithms on the same random data.

Run with: python3 sorting_comparison.py [sizes...]
The default sizes take several minutes because of the O(n^2) sorts.
"""
import random
import sys
import time


def insertion_sort(arr):
    for i in range(1, len(arr)):
        key, j = arr[i], i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


def selection_sort(arr):
    for i in range(len(arr)):
        smallest = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[smallest]:
                smallest = j
        arr[i], arr[smallest] = arr[smallest], arr[i]


def bubble_sort(arr):
    for i in range(len(arr)):
        swapped = False
        for j in range(len(arr) - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break


def merge_sort(arr):
    if len(arr) <= 1:
        return
    mid = len(arr) // 2
    left, right = arr[:mid], arr[mid:]
    merge_sort(left)
    merge_sort(right)
    i = j = k = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            arr[k] = left[i]
            i += 1
        else:
            arr[k] = right[j]
            j += 1
        k += 1
    arr[k:] = left[i:] + right[j:]


def quick_sort(arr, low=0, high=None):
    if high is None:
        high = len(arr) - 1
    if low >= high:
        return
    pivot, i = arr[high], low - 1
    for j in range(low, high):
        if arr[j] < pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    quick_sort(arr, low, i)
    quick_sort(arr, i + 2, high)


SORTS = [insertion_sort, selection_sort, bubble_sort, merge_sort, quick_sort]

if __name__ == "__main__":
    sizes = [int(a) for a in sys.argv[1:]] or [5000, 10000, 25000, 50000]
    print(f"{'Algorithm':<18}" + "".join(f"{'n=' + str(n):>14}" for n in sizes))
    datasets = {n: [random.random() for _ in range(n)] for n in sizes}
    for sort in SORTS:
        row = f"{sort.__name__:<18}"
        for n in sizes:
            data = datasets[n].copy()
            start = time.perf_counter()
            sort(data)
            row += f"{time.perf_counter() - start:>13.4f}s"
            assert data == sorted(datasets[n])
        print(row)
