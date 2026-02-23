import time
import json
import numpy as np
import random
import matplotlib
from typing import Dict, List, Callable

# Use non-interactive backend for matplotlib
matplotlib.use('Agg')

# Local imports
from basic_sorting import SortingAlgorithms
from optimised_sorting import OptimizedSortingAlgorithms
from data_generator import DataGenerator, get_data_types

# Set seeds for reproducibility
random.seed(42)
np.random.seed(42)

class SortingAnalyzer:
    #Unified analyzer for benchmarking and comparing sorting implementations.

    def __init__(self):
        self.basic_algos = SortingAlgorithms()
        self.optimized_algos = OptimizedSortingAlgorithms()
        self.results = {}

    def benchmark_algorithm(self, algo_func: Callable, data: List[int], algo_obj) -> Dict:
        #Benchmark a single algorithm implementation.
        algo_obj.reset_metrics()

        # Deep copy data if algorithms sort in-place to ensure fair runs
        test_data = list(data)

        start_time = time.perf_counter()
        sorted_data = algo_func(test_data)
        end_time = time.perf_counter()

        execution_time = end_time - start_time
        is_correct = sorted_data == sorted(data)

        return {
            'time': execution_time,
            'comparisons': algo_obj.comparisons,
            'swaps': algo_obj.swaps,
            'memory_access': algo_obj.memory_access,
            'is_correct': is_correct
        }

    def run_analysis(self,
                    sizes: List[int],
                    data_types: List[str] = None,
                    use_optimized: bool = False,
                    runs_per_config: int = 3) -> Dict:

        #Runs analysis across sizes and data types.
        #Set use_optimized=True for the 'Extended' analysis mode.

        if data_types is None:
            data_types = ['Random', 'Sorted', 'Reverse Sorted', 'Nearly Sorted', 'Uniform Distribution']

        data_generators = get_data_types()
        algo_source = self.optimized_algos if use_optimized else self.basic_algos

        # Mapping algorithm names to their functions
        if use_optimized:
            algorithms = {
                'QuickSort': algo_source.quicksort_optimized,
                'MergeSort': algo_source.mergesort_optimized,
                'HeapSort': algo_source.heapsort_optimized,
                'FlashSort': algo_source.flashsort_optimized,
            }
        else:
            algorithms = {
                'QuickSort': algo_source.quicksort,
                'MergeSort': algo_source.mergesort,
                'HeapSort': algo_source.heapsort,
                'FlashSort': algo_source.flashsort,
            }

        local_results = {}

        for algo_name, algo_func in algorithms.items():
            local_results[algo_name] = {}
            for data_type in data_types:
                local_results[algo_name][data_type] = {
                    'sizes': [], 'times': [], 'comparisons': [], 'swaps': [], 'memory_access': []
                }

                print(f"Testing {'Optimized ' if use_optimized else ''}{algo_name} on {data_type}...")

                for size in sizes:
                    samples = {'time': [], 'comp': [], 'swap': [], 'mem': []}

                    for _ in range(runs_per_config):
                        # Handle generator parameters for specific types
                        if data_type == 'Uniform Distribution':
                            data = data_generators[data_type](size, size // 10)
                        elif data_type == 'Few Unique':
                            data = data_generators[data_type](size, 10)
                        else:
                            data = data_generators[data_type](size)

                        try:
                            res = self.benchmark_algorithm(algo_func, data, algo_source)
                            samples['time'].append(res['time'])
                            samples['comp'].append(res['comparisons'])
                            samples['swap'].append(res['swaps'])
                            samples['mem'].append(res['memory_access'])
                        except Exception as e:
                            print(f"  Error on size {size}: {e}")
                            continue

                    if samples['time']:
                        local_results[algo_name][data_type]['sizes'].append(size)
                        local_results[algo_name][data_type]['times'].append(np.mean(samples['time']))
                        local_results[algo_name][data_type]['comparisons'].append(np.mean(samples['comp']))
                        local_results[algo_name][data_type]['swaps'].append(np.mean(samples['swap']))
                        local_results[algo_name][data_type]['memory_access'].append(np.mean(samples['mem']))
                        print(f"    Size {size}: {np.mean(samples['time']):.6f}s")

        return local_results

    def compare_optimizations(self, sizes: List[int], runs_per_config: int = 3) -> Dict:
        #Explicitly compares Basic vs Optimized implementations.
        results = {algo: {'Basic': {}, 'Optimized': {}} for algo in ['QuickSort', 'MergeSort', 'HeapSort', 'FlashSort']}

        comparisons = {
            'QuickSort': (self.basic_algos.quicksort, self.optimized_algos.quicksort_optimized),
            'MergeSort': (self.basic_algos.mergesort, self.optimized_algos.mergesort_optimized),
            'HeapSort': (self.basic_algos.heapsort, self.optimized_algos.heapsort_optimized),
            'FlashSort': (self.basic_algos.flashsort, self.optimized_algos.flashsort_optimized),
        }

        for algo_name, (basic_func, opt_func) in comparisons.items():
            for version, func, obj in [('Basic', basic_func, self.basic_algos),
                                       ('Optimized', opt_func, self.optimized_algos)]:
                results[algo_name][version] = {'sizes': [], 'times': []}
                print(f"Comparing {version} {algo_name}...")

                for size in sizes:
                    time_samples = []
                    for _ in range(runs_per_config):
                        data = DataGenerator.random_array(size)
                        res = self.benchmark_algorithm(func, data, obj)
                        time_samples.append(res['time'])

                    avg_time = np.mean(time_samples)
                    results[algo_name][version]['sizes'].append(size)
                    results[algo_name][version]['times'].append(avg_time)

        # Calculate speedup
        for algo in results:
            b_times = results[algo]['Basic']['times']
            o_times = results[algo]['Optimized']['times']
            results[algo]['Optimized']['speedup'] = [b/o if o > 0 else 0 for b, o in zip(b_times, o_times)]

        return results

def save_to_json(data, filename):
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)
    print(f"Results saved to {filename}")

def main():
    analyzer = SortingAnalyzer()

    print("="*60)
    print("STARTING UNIFIED SORTING ANALYSIS")
    print("="*60)

    # 1. Comprehensive Analysis (Basic Implementations)
    print("\n[PART 1] Running Comprehensive Analysis (Basic)...")
    comp_results = analyzer.run_analysis(
        sizes=[100, 500, 1000, 2000, 5000],
        data_types=['Random', 'Nearly Sorted', 'Uniform Distribution'],
        use_optimized=False
    )
    save_to_json(comp_results, 'comprehensive_results.json')

    # 2. Optimization Comparison
    print("\n[PART 2] Running Optimization Comparison...")
    opt_results = analyzer.compare_optimizations(
        sizes=[100, 500, 1000, 2000],
        runs_per_config=3
    )
    save_to_json(opt_results, 'optimization_results.json')

    # 3. Extended Analysis (Optimized/Safe Implementations for all data types)
    print("\n[PART 3] Running Extended Analysis (Optimized/Safe)...")
    extended_results = analyzer.run_analysis(
        sizes=[100, 500, 1000, 2000, 5000],
        data_types=['Random', 'Sorted', 'Reverse Sorted', 'Nearly Sorted', 'Uniform Distribution', 'Few Unique'],
        use_optimized=True
    )
    save_to_json(extended_results, 'extended_results.json')

    print("\n" + "="*60)
    print("ANALYSIS COMPLETE")
    print("="*60)

if __name__ == '__main__':
    main()