from enum import Enum
import random
import time
#import numpy as np
import sys
sys.setrecursionlimit(10**6)

class PivotType(Enum):
    LAST = 0
    RANDOM = 1
    MEDIAN_OF_THREE = 2

# quicksort
def pickPivot(list: list[int], low: int, hi: int, type_: PivotType) -> None:
    if type_ == PivotType.LAST:
        return
    elif type_ == PivotType.RANDOM:
        index = random.randint(low, hi)
        list[index], list[hi] = list[hi], list[index]
    elif type_ == PivotType.MEDIAN_OF_THREE:
        mid = (low + hi) //2

        if list[mid] < list[low]:
            list[mid], list[low] = list[low], list[mid]
        if list[hi] < list[low]:
            list[hi], list[low] - list[low], list[hi]
        if list[mid] < list[hi]:
            list[mid], list[hi] = list[hi], list[mid]
        
        # list[hi] should be median of 3 points
    
def partition(list: list[int], low: int, hi: int, type_: PivotType) -> int:
    pickPivot(list, low, hi, type_)
    pivot = list[hi]
    i = low - 1
    for j in range(low, hi):
        if list[j] <= pivot: 
            i += 1
            list[i], list[j] = list[j], list[i]
    list[i+1], list[hi] = list[hi], list[i+1]
    return i + 1

def quicksort(lst: list[int], low: int, hi: int, type_: PivotType) -> None:
    if low < hi:
        p = partition(lst, low, hi, type_)
        quicksort(lst, low, p - 1, type_)
        quicksort(lst, p + 1, hi, type_)


# insertion sort
def insertionSort(list: list[int], low: int, hi: int) -> None:
    for i in range(low + 1, hi + 1):
        key = list[i]
        j = i - 1
        while j >= low and list[j] > key:
            list[j + 1] = list[j]
            j -= 1
        list[j + 1] = key
    

# merge
def merge(list: list[int], low: int, mid: int, hi: int) -> None:
    left = list[low : mid + 1]
    right = list[mid + 1 : hi + 1]
    i = j = 0
    k = low
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            list[k] = left[i]
            i += 1
        else:
            list[k] = right[j]
            j += 1
        k += 1
    while i < len(left):
        list[k] = left[i]
        i += 1
        k += 1
    while j < len(right):
        list[k] = right[j]
        j += 1
        k += 1

# timsort
MIN_RUN = 32
def timsort(list: list[int], low: int, hi: int) -> None:
    # inserstion sort small chunck
    size = hi - low + 1
    for start in range(low, hi + 1, MIN_RUN):
        end = min(start + MIN_RUN - 1, hi)
        insertionSort(list, start, end)
    
    # merge run
    run_size = MIN_RUN
    while run_size < size:
        for start in range(low, hi + 1, 2 * run_size):
            mid = min(start + run_size - 1, hi)
            end = min(start + 2 * run_size - 1, hi)
            if mid < end:
                merge(list, start, mid, end)
        run_size *= 2


# time tests
def time_alg(alg, arr, *args):
    copy = arr.copy()
    start = time.time()
    alg(copy, 0, len(copy) - 1, *args) if args else alg(copy, 0, len(copy) - 1)
    return time.time() - start    

def run_tests():
    sizes = [10_000, 100_000, 1_000_000]
    inits = {
        "random": lambda n: [random.randint(0, 1_000_000) for _ in range(n)],
        "reverse": lambda n: list(range(n, 0, -1)),
        "sorted": lambda n: list(range(n)),
    }

    results = []

    for n in sizes:
        for name, gen in inits.items():
            arr = gen(n)
            timings = {}

            # Quicksort (LAST pivot only for N <= 100K)
            if n <= 100_000:
                timings["quicksort_LAST"] = sum(
                    time_alg(quicksort, arr, PivotType.LAST) for _ in range(3)
                ) / 3

            timings["quicksort_RANDOM"] = sum(
                time_alg(quicksort, arr, PivotType.RANDOM) for _ in range(3)
            ) / 3
            timings["quicksort_MEDIAN"] = sum(
                time_alg(quicksort, arr, PivotType.MEDIAN_OF_THREE) for _ in range(3)
            ) / 3
            timings["timsort"] = sum(
                time_alg(timsort, arr) for _ in range(3)
            ) / 3

            results.append((n, name, timings))

    # formatting
    print("\n timing Results (avg of 3 runs, seconds) ")
    for n, init, timing in results:
        print(f"\nN={n}, init={init}")
        for k, v in timing.items():
            print(f"  {k:20s} {v:.5f}")

if __name__ == "__main__":
    run_tests()