import time
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np


def fibonacci_recursive(n):
    if n <= 1:
        return n
    else:
        return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def benchmark_recursive():
    # Test inputs - smaller range due to exponential complexity
    test_inputs = [5, 10, 15, 20, 25, 30, 35, 40]

    results = []
    times = []

    print("=" * 60)
    print("RECURSIVE FIBONACCI METHOD - BENCHMARK")
    print("=" * 60)
    print()

    for n in test_inputs:
        print(f"Computing Fibonacci({n})...", end=" ")

        start_time = time.perf_counter()
        result = fibonacci_recursive(n)
        end_time = time.perf_counter()

        execution_time = (end_time - start_time) * 1000  # milliseconds
        times.append(execution_time)

        results.append({
            'n': n,
            'F(n)': result,
            'Time (ms)': execution_time,
            'Time (s)': execution_time / 1000
        })

        print(f"F({n}) = {result}, Time: {execution_time:.4f} ms")

    # Create DataFrame
    df = pd.DataFrame(results)

    # Display table
    print("\n" + "=" * 60)
    print("RESULTS TABLE")
    print("=" * 60)
    print(df.to_string(index=False))

    # Save to CSV
    df.to_csv('recursive_fibonacci_results.csv', index=False)
    print("\nResults saved to 'recursive_fibonacci_results.csv'")

    # Create plots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    # Plot 1: Time vs n (Linear scale)
    ax1.plot(df['n'], df['Time (ms)'], marker='o', linewidth=2,
             markersize=8, color='#e74c3c', label='Recursive Method')
    ax1.set_xlabel('n (Fibonacci Term)', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Execution Time (ms)', fontsize=12, fontweight='bold')
    ax1.set_title('Recursive Fibonacci - Linear Scale', fontsize=14, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    ax1.legend()

    # Add value labels
    for i, (x, y) in enumerate(zip(df['n'], df['Time (ms)'])):
        if i % 2 == 0:  # Label every other point to avoid crowding
            ax1.annotate(f'{y:.2f}', (x, y), textcoords="offset points",
                         xytext=(0, 10), ha='center', fontsize=8)

    # Plot 2: Time vs n (Logarithmic scale)
    ax2.plot(df['n'], df['Time (ms)'], marker='s', linewidth=2,
             markersize=8, color='#e74c3c', label='Recursive Method')
    ax2.set_xlabel('n (Fibonacci Term)', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Execution Time (ms, log scale)', fontsize=12, fontweight='bold')
    ax2.set_title('Recursive Fibonacci - Logarithmic Scale', fontsize=14, fontweight='bold')
    ax2.set_yscale('log')
    ax2.grid(True, alpha=0.3, which="both")
    ax2.legend()

    plt.tight_layout()
    plt.savefig('recursive_fibonacci_plot.png', dpi=300, bbox_inches='tight')
    print("Plot saved as 'recursive_fibonacci_plot.png'")
    plt.show()

    # Analysis
    print("\n" + "=" * 60)
    print("ANALYSIS")
    print("=" * 60)
    print(f"Time Complexity: O(2^n) - Exponential")
    print(f"Space Complexity: O(n) - Due to recursion stack")
    print(f"\nObservations:")
    print(f"- Fastest execution: n={df.loc[df['Time (ms)'].idxmin(), 'n']} ({df['Time (ms)'].min():.4f} ms)")
    print(f"- Slowest execution: n={df.loc[df['Time (ms)'].idxmax(), 'n']} ({df['Time (ms)'].max():.4f} ms)")
    print(f"- Execution time doubles approximately every 1-2 terms")
    print(f"- Not practical for n > 40 due to exponential growth")


if __name__ == "__main__":
    benchmark_recursive()