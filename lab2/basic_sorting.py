from typing import List, Callable, Tuple

class SortingAlgorithms:
    #Class containing implementations of various sorting algorithms

    def __init__(self):
        self.comparisons = 0
        self.swaps = 0
        self.memory_access = 0

    def reset_metrics(self):
        #Reset performance metrics
        self.comparisons = 0
        self.swaps = 0
        self.memory_access = 0

    # ==================== QUICKSORT ====================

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

    # ==================== MERGESORT ====================

    def mergesort(self, arr: List[int]) -> List[int]:

        #MergeSort implementation
        #Time Complexity: O(n log n)
        #Space Complexity: O(n)

        if len(arr) <= 1:
            return arr

        result = arr.copy()
        self._mergesort_helper(result, 0, len(result) - 1)
        return result

    def _mergesort_helper(self, arr: List[int], left: int, right: int):
        #Recursive helper for MergeSort
        if left < right:
            mid = (left + right) // 2
            self._mergesort_helper(arr, left, mid)
            self._mergesort_helper(arr, mid + 1, right)
            self._merge(arr, left, mid, right)

    def _merge(self, arr: List[int], left: int, mid: int, right: int):
        #Merge function for MergeSort
        left_part = arr[left:mid + 1]
        right_part = arr[mid + 1:right + 1]
        self.memory_access += len(left_part) + len(right_part)

        i = j = 0
        k = left

        while i < len(left_part) and j < len(right_part):
            self.comparisons += 1
            self.memory_access += 2
            if left_part[i] <= right_part[j]:
                arr[k] = left_part[i]
                i += 1
            else:
                arr[k] = right_part[j]
                j += 1
            self.memory_access += 1
            k += 1

        while i < len(left_part):
            arr[k] = left_part[i]
            self.memory_access += 2
            i += 1
            k += 1

        while j < len(right_part):
            arr[k] = right_part[j]
            self.memory_access += 2
            j += 1
            k += 1

    # ==================== HEAPSORT ====================

    def heapsort(self, arr: List[int]) -> List[int]:

        #HeapSort implementation
        #Time Complexity: O(n log n)
        #Space Complexity: O(1)

        result = arr.copy()
        n = len(result)

        # Build max heap
        for i in range(n // 2 - 1, -1, -1):
            self._heapify(result, n, i)

        # Extract elements from heap one by one
        for i in range(n - 1, 0, -1):
            result[0], result[i] = result[i], result[0]
            self.swaps += 1
            self.memory_access += 2
            self._heapify(result, i, 0)

        return result

    def _heapify(self, arr: List[int], n: int, i: int):
        #Heapify subtree rooted at index i
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2

        if left < n:
            self.comparisons += 1
            self.memory_access += 2
            if arr[left] > arr[largest]:
                largest = left

        if right < n:
            self.comparisons += 1
            self.memory_access += 2
            if arr[right] > arr[largest]:
                largest = right

        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            self.swaps += 1
            self.memory_access += 2
            self._heapify(arr, n, largest)

    # ==================== FLASHSORT ====================

    def flashsort(self, arr: List[int]) -> List[int]:

        #FlashSort implementation
        #Time Complexity: O(n) for uniform distribution, O(n²) worst case
        #Space Complexity: O(m) where m ≈ 0.1n

        result = arr.copy()
        n = len(result)

        if n <= 1:
            return result

        # Choose number of classes (typically 0.43 * n for optimal performance)
        m = max(1, int(0.43 * n))

        # Find min and max
        min_val = min(result)
        max_val = max(result)
        self.memory_access += n * 2

        if min_val == max_val:
            return result

        # Classification
        L = [0] * m
        c1 = (m - 1) / (max_val - min_val)

        for i in range(n):
            k = int(c1 * (result[i] - min_val))
            L[k] += 1
            self.comparisons += 1
            self.memory_access += 1

        # Accumulation
        for i in range(1, m):
            L[i] += L[i - 1]

        # Permutation
        move = 0
        j = 0
        k = m - 1

        while move < n - 1:
            while j > L[k] - 1:
                j += 1
                k = int(c1 * (result[j] - min_val))

            flash = result[j]
            self.memory_access += 1

            while j != L[k]:
                k = int(c1 * (flash - min_val))
                hold = result[L[k] - 1]
                result[L[k] - 1] = flash
                flash = hold
                L[k] -= 1
                move += 1
                self.swaps += 1
                self.memory_access += 2
                self.comparisons += 1

        # Insertion sort for final arrangement
        for i in range(1, n):
            hold = result[i]
            j = i - 1
            self.memory_access += 1

            while j >= 0 and result[j] > hold:
                result[j + 1] = result[j]
                j -= 1
                self.comparisons += 1
                self.swaps += 1
                self.memory_access += 2

            result[j + 1] = hold
            self.memory_access += 1

        return result

