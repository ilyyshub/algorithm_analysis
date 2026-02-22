from typing import List, Tuple

class OptimizedSortingAlgorithms:
    #Class containing optimized implementations of various sorting algorithms

    def __init__(self):
        self.comparisons = 0
        self.swaps = 0
        self.memory_access = 0

    def reset_metrics(self):
        #Reset performance metrics
        self.comparisons = 0
        self.swaps = 0
        self.memory_access = 0

    # ==================== OPTIMIZED QUICKSORT ====================

    def quicksort_optimized(self, arr: List[int]) -> List[int]:

        #Optimized QuickSort with:
        # - Median-of-three pivot selection
        # - Insertion sort for small subarrays
        # - Tail recursion optimization

        result = arr.copy()
        self._quicksort_optimized_helper(result, 0, len(result) - 1)
        return result

    def _quicksort_optimized_helper(self, arr: List[int], low: int, high: int):
        #Optimized recursive helper for QuickSort
        while low < high:
            # Use insertion sort for small subarrays
            if high - low < 10:
                self._insertion_sort(arr, low, high)
                break

            # Partition and continue with larger subarray
            pi = self._partition_optimized(arr, low, high)

            # Tail recursion optimization: recurse on smaller partition
            if pi - low < high - pi:
                self._quicksort_optimized_helper(arr, low, pi - 1)
                low = pi + 1
            else:
                self._quicksort_optimized_helper(arr, pi + 1, high)
                high = pi - 1

    def _partition_optimized(self, arr: List[int], low: int, high: int) -> int:
        #Optimized partition with median-of-three pivot selection
        # Median-of-three pivot selection
        mid = (low + high) // 2

        # Sort low, mid, high
        if arr[low] > arr[mid]:
            arr[low], arr[mid] = arr[mid], arr[low]
            self.swaps += 1
        if arr[mid] > arr[high]:
            arr[mid], arr[high] = arr[high], arr[mid]
            self.swaps += 1
        if arr[low] > arr[mid]:
            arr[low], arr[mid] = arr[mid], arr[low]
            self.swaps += 1

        self.comparisons += 3
        self.memory_access += 6

        # Use middle element as pivot
        pivot = arr[mid]
        arr[mid], arr[high - 1] = arr[high - 1], arr[mid]
        self.swaps += 1
        self.memory_access += 3

        i = low
        j = high - 1

        while True:
            i += 1
            while arr[i] < pivot:
                i += 1
                self.comparisons += 1
                self.memory_access += 1

            j -= 1
            while arr[j] > pivot:
                j -= 1
                self.comparisons += 1
                self.memory_access += 1

            if i >= j:
                break

            arr[i], arr[j] = arr[j], arr[i]
            self.swaps += 1
            self.memory_access += 2

        arr[i], arr[high - 1] = arr[high - 1], arr[i]
        self.swaps += 1
        self.memory_access += 2

        return i

    def _insertion_sort(self, arr: List[int], low: int, high: int):
        #Insertion sort for small subarrays
        for i in range(low + 1, high + 1):
            key = arr[i]
            j = i - 1
            self.memory_access += 1

            while j >= low and arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
                self.comparisons += 1
                self.swaps += 1
                self.memory_access += 2

            arr[j + 1] = key
            self.memory_access += 1

    # ==================== OPTIMIZED MERGESORT ====================

    def mergesort_optimized(self, arr: List[int]) -> List[int]:

        #Optimized MergeSort with:
        # - Insertion sort for small subarrays
        # - Check if already sorted before merging
        #- Iterative bottom-up approach for better cache performance

        result = arr.copy()
        n = len(result)

        # Use insertion sort for small arrays
        if n < 20:
            self._insertion_sort(result, 0, n - 1)
            return result

        # Bottom-up iterative merge sort
        size = 1
        while size < n:
            for start in range(0, n, size * 2):
                mid = min(start + size - 1, n - 1)
                end = min(start + size * 2 - 1, n - 1)

                if mid < end:
                    # Check if already sorted
                    if result[mid] <= result[mid + 1]:
                        self.comparisons += 1
                        self.memory_access += 2
                        continue

                    self._merge_optimized(result, start, mid, end)

            size *= 2

        return result

    def _merge_optimized(self, arr: List[int], left: int, mid: int, right: int):
        #Optimized merge function
        left_part = arr[left:mid + 1]
        right_part = arr[mid + 1:right + 1]
        self.memory_access += len(left_part) + len(right_part)

        i = j = 0
        k = left

        # Merge while both parts have elements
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

        # Copy remaining elements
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

    # ==================== OPTIMIZED HEAPSORT ====================

    def heapsort_optimized(self, arr: List[int]) -> List[int]:

        #Optimized HeapSort with:
        #- Bottom-up heapify
        #- Improved siftDown procedure

        result = arr.copy()
        n = len(result)

        # Build heap (bottom-up)
        for i in range(n // 2 - 1, -1, -1):
            self._siftdown_optimized(result, i, n)

        # Extract elements from heap
        for i in range(n - 1, 0, -1):
            result[0], result[i] = result[i], result[0]
            self.swaps += 1
            self.memory_access += 2
            self._siftdown_optimized(result, 0, i)

        return result

    def _siftdown_optimized(self, arr: List[int], start: int, end: int):
        #Optimized siftDown procedure
        root = start

        while 2 * root + 1 < end:
            child = 2 * root + 1
            swap = root

            self.memory_access += 1
            if arr[swap] < arr[child]:
                swap = child
                self.comparisons += 1
                self.memory_access += 1

            if child + 1 < end:
                self.memory_access += 2
                self.comparisons += 1
                if arr[swap] < arr[child + 1]:
                    swap = child + 1

            if swap == root:
                return

            arr[root], arr[swap] = arr[swap], arr[root]
            self.swaps += 1
            self.memory_access += 2
            root = swap

    # ==================== OPTIMIZED FLASHSORT ====================

    def flashsort_optimized(self, arr: List[int]) -> List[int]:

        #Optimized FlashSort with:
        #- Better class number selection
        #- Optimized insertion sort
        #- Early termination checks

        result = arr.copy()
        n = len(result)

        if n <= 1:
            return result

        # Optimized class number (0.43 * n gives best performance)
        m = max(int(0.43 * n), 2)

        # Find min and max in single pass
        min_val = result[0]
        max_val = result[0]
        max_idx = 0

        for i in range(1, n):
            self.memory_access += 1
            if result[i] < min_val:
                min_val = result[i]
                self.comparisons += 1
            if result[i] > max_val:
                max_val = result[i]
                max_idx = i
                self.comparisons += 1

        if min_val == max_val:
            return result

        # Move maximum to end
        result[max_idx], result[n - 1] = result[n - 1], result[max_idx]
        self.swaps += 1
        self.memory_access += 2

        # Classification
        L = [0] * m
        c1 = (m - 1) / (max_val - min_val)

        for i in range(n - 1):
            k = int(c1 * (result[i] - min_val))
            L[k] += 1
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

        # Optimized insertion sort
        for i in range(1, n):
            if result[i - 1] > result[i]:
                hold = result[i]
                j = i - 1
                self.memory_access += 2
                self.comparisons += 1

                while j >= 0 and result[j] > hold:
                    result[j + 1] = result[j]
                    j -= 1
                    self.comparisons += 1
                    self.swaps += 1
                    self.memory_access += 2

                result[j + 1] = hold
                self.memory_access += 1

        return result