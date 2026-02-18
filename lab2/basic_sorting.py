import time
from typing import List, Callable, Tuple
import copy

def quicksort(self, arr: List[int]) -> List[int]:

    #QuickSort implementation with last element as pivot
    #Time Complexity: O(n log n) average, O(n²) worst
    #Space Complexity: O(log n) average

    if len(arr) <= 1:
        return arr

    result = arr.copy()
    self._quicksort_helper(result, 0, len(result) - 1)
    return result


def _quicksort_helper(self, arr: List[int], low: int, high: int):
    #Recursive helper for QuickSort
    if low < high:
        pi = self._partition(arr, low, high)
        self._quicksort_helper(arr, low, pi - 1)
        self._quicksort_helper(arr, pi + 1, high)


def _partition(self, arr: List[int], low: int, high: int) -> int:
    #Partition function for QuickSort
    pivot = arr[high]
    self.memory_access += 1
    i = low - 1

    for j in range(low, high):
        self.comparisons += 1
        self.memory_access += 1
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
            self.swaps += 1
            self.memory_access += 2

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    self.swaps += 1
    self.memory_access += 2
    return i + 1