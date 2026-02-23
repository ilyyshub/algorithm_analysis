#Data Generation Utilities
#Generates various types of input data for algorithm testing

import random
from typing import List


class DataGenerator:
    #Class for generating various types of test data"""

    @staticmethod
    def random_array(size: int, min_val: int = 0, max_val: int = 10000) -> List[int]:
        #Generate random array
        return [random.randint(min_val, max_val) for _ in range(size)]

    @staticmethod
    def sorted_array(size: int) -> List[int]:
        #Generate already sorted array (best case for some algorithms)
        return list(range(size))

    @staticmethod
    def reverse_sorted_array(size: int) -> List[int]:
        #Generate reverse sorted array (worst case for QuickSort)
        return list(range(size, 0, -1))

    @staticmethod
    def nearly_sorted_array(size: int, swaps: int = None) -> List[int]:
        #Generate nearly sorted array with few elements out of place
        if swaps is None:
            swaps = max(1, size // 20)  # 5% of elements swapped

        arr = list(range(size))
        for _ in range(swaps):
            i = random.randint(0, size - 1)
            j = random.randint(0, size - 1)
            arr[i], arr[j] = arr[j], arr[i]

        return arr

    @staticmethod
    def uniform_distribution(size: int, num_buckets: int = 100) -> List[int]:
        #Generate uniformly distributed data (best case for FlashSort)
        return [random.randint(0, num_buckets - 1) for _ in range(size)]

    @staticmethod
    def few_unique_array(size: int, unique_values: int = 10) -> List[int]:
        #Generate array with few unique values
        values = list(range(unique_values))
        return [random.choice(values) for _ in range(size)]

    @staticmethod
    def gaussian_distribution(size: int, mean: float = 5000, std: float = 1000) -> List[int]:
        #Generate array with Gaussian distribution
        return [max(0, int(random.gauss(mean, std))) for _ in range(size)]

    @staticmethod
    def sawtooth_array(size: int, teeth: int = 10) -> List[int]:
        #Generate sawtooth pattern array
        tooth_size = size // teeth
        arr = []
        for _ in range(teeth):
            arr.extend(range(tooth_size))
        arr.extend(range(size % teeth))
        return arr

    @staticmethod
    def all_same_array(size: int, value: int = 5000) -> List[int]:
        #Generate array with all same elements
        return [value] * size

    @staticmethod
    def random_with_duplicates(size: int, max_val: int = None) -> List[int]:
        #Generate random array with many duplicates
        if max_val is None:
            max_val = size // 10  # 10% unique values
        return [random.randint(0, max_val) for _ in range(size)]


def get_data_types():
    #Return dictionary of data type generators
    return {
        'Random': DataGenerator.random_array,
        'Sorted': DataGenerator.sorted_array,
        'Reverse Sorted': DataGenerator.reverse_sorted_array,
        'Nearly Sorted': DataGenerator.nearly_sorted_array,
        'Uniform Distribution': DataGenerator.uniform_distribution,
        'Few Unique': DataGenerator.few_unique_array,
        'Gaussian': DataGenerator.gaussian_distribution,
        'All Same': DataGenerator.all_same_array,
    }