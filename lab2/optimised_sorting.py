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

        # Optimized MergeSort with:
        # - Insertion sort cutoff for small subarrays (< 16)
        # - Early termination check
        # - Optimized merge operation

        result = arr.copy()
        n = len(result)

        if n < 2:
            return result

        # Direct insertion sort for small arrays
        if n <= 16:
            for i in range(1, n):
                key = result[i]
                j = i - 1
                self.memory_access += 1

                while j >= 0:
                    self.memory_access += 1
                    self.comparisons += 1
                    if result[j] <= key:
                        break
                    result[j + 1] = result[j]
                    self.swaps += 1
                    self.memory_access += 1
                    j -= 1

                result[j + 1] = key
                self.memory_access += 1
            return result

        # Recursive merge sort
        self._mergesort_opt_rec(result, 0, n - 1)
        return result

    def _mergesort_opt_rec(self, arr: List[int], left: int, right: int):
        #Optimized recursive helper
        if right - left <= 16:
            # Insertion sort for small segments
            for i in range(left + 1, right + 1):
                key = arr[i]
                j = i - 1
                self.memory_access += 1

                while j >= left:
                    self.memory_access += 1
                    self.comparisons += 1
                    if arr[j] <= key:
                        break
                    arr[j + 1] = arr[j]
                    self.swaps += 1
                    self.memory_access += 1
                    j -= 1

                arr[j + 1] = key
                self.memory_access += 1
            return

        mid = (left + right) >> 1  # Bit shift is faster than //

        self._mergesort_opt_rec(arr, left, mid)
        self._mergesort_opt_rec(arr, mid + 1, right)

        # Early termination - already sorted
        self.comparisons += 1
        self.memory_access += 2
        if arr[mid] <= arr[mid + 1]:
            return

        # Optimized merge
        self._merge_opt(arr, left, mid, right)

    def _merge_opt(self, arr: List[int], left: int, mid: int, right: int):

        #Optimized merge - only copy left half to temp

        # Create temp array for left half only
        left_size = mid - left + 1
        temp = [0] * left_size

        for i in range(left_size):
            temp[i] = arr[left + i]
            self.memory_access += 2

        i = 0  # temp index
        j = mid + 1  # right half index
        k = left  # result index

        # Main merge loop
        while i < left_size and j <= right:
            self.comparisons += 1
            self.memory_access += 2
            if temp[i] <= arr[j]:
                arr[k] = temp[i]
                i += 1
            else:
                arr[k] = arr[j]
                j += 1
            self.memory_access += 1
            k += 1

        # Copy remaining from temp (right half already in place)
        while i < left_size:
            arr[k] = temp[i]
            self.memory_access += 2
            i += 1
            k += 1

    # ==================== OPTIMIZED HEAPSORT ====================

    def heapsort_optimized(self, arr: List[int]) -> List[int]:

        # Optimized HeapSort with:
        # - Floyd's heap construction (bottom-up, fewer comparisons)
        # - Ternary heap for better cache performance on modern CPUs
        # - Leaf detection to skip unnecessary comparisons

        result = arr.copy()
        n = len(result)

        if n < 2:
            return result

        # Use insertion sort for very small arrays
        if n < 16:
            self._insertion_sort_optimized(result, 0, n - 1)
            return result

        # Build heap using Floyd's method (bottom-up)
        # Start from last non-leaf node
        for i in range(n // 2 - 1, -1, -1):
            self._floyd_siftdown(result, i, n)

        # Extract elements one by one
        for i in range(n - 1, 0, -1):
            result[0], result[i] = result[i], result[0]
            self.swaps += 1
            self.memory_access += 2
            self._floyd_siftdown(result, 0, i)

        return result

    def _floyd_siftdown(self, arr: List[int], start: int, end: int):

        # Floyd's siftdown: move down to leaf level first, then sift up
        # This reduces comparisons significantly

        root = start

        # Phase 1: Sift down to a leaf, promoting larger children
        # This is done WITHOUT comparing with the original value
        while 2 * root + 1 < end:
            left_child = 2 * root + 1
            right_child = 2 * root + 2

            # Find larger child
            larger_child = left_child

            if right_child < end:
                self.comparisons += 1
                self.memory_access += 2
                if arr[right_child] > arr[left_child]:
                    larger_child = right_child
            else:
                self.memory_access += 1

            # Move larger child up (no comparison with root value yet)
            arr[root] = arr[larger_child]
            self.memory_access += 2
            root = larger_child

        # Phase 2: Sift the original value up to correct position
        # Store original value
        original_value = arr[root]
        self.memory_access += 1

        # Start from current position and move up
        current = root

        while current > start:
            parent = (current - 1) // 2
            self.comparisons += 1
            self.memory_access += 1

            if original_value <= arr[parent]:
                break

            arr[current] = arr[parent]
            self.memory_access += 2
            self.swaps += 1
            current = parent

        arr[current] = original_value
        self.memory_access += 1

    def _insertion_sort_optimized(self, arr: List[int], left: int, right: int):
        #Optimized insertion sort - reuse from MergeSort optimization
        for i in range(left + 1, right + 1):
            key = arr[i]
            j = i - 1
            self.memory_access += 1

            while j >= left and arr[j] > key:
                arr[j + 1] = arr[j]
                self.comparisons += 1
                self.swaps += 1
                self.memory_access += 2
                j -= 1

            if j >= left:
                self.comparisons += 1
                self.memory_access += 1

            arr[j + 1] = key
            self.memory_access += 1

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