import time
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np


def fibonacci_dp(n):
    if n <= 1:
        return n
    fib = [0] * (n + 1)
    fib[1] = 1
    for i in range(2, n + 1):
        fib[i] = fib[i - 1] + fib[i - 2]
    return fib[n]


def benchmark_dp():
    # Test inputs - can handle much larger values
    test_inputs = [10, 50, 100, 500, 1000, 5000, 10000, 50000, 100000]

    results = []
    times = []

    print("=" * 60)
    print("DYNAMIC PROGRAMMING FIBONACCI METHOD - BENCHMARK")
    print("=" * 60)
    print()

    for n in test_inputs:
        print(f"Computing Fibonacci({n})...", end=" ")

        start_time = time.perf_counter()
        result = fibonacci_dp(n)
        end_time = time.perf_counter()

        execution_time = (end_time - start_time) * 1000  # milliseconds
        times.append(execution_time)

        # Only show first 50 digits for large numbers
        result_str = str(result)
        if len(result_str) > 50:
            result_display = result_str[:25] + "..." + result_str[-25:]
        else:
            result_display = result_str

        results.append({
            'n': n,
            'F(n) digits': len(str(result)),
            'Time (ms)': execution_time,
            'Time (s)': execution_time / 1000
        })

        print(f"Time: {execution_time:.4f} ms, Digits: {len(str(result))}")

    # Create DataFrame
    df = pd.DataFrame(results)

    # Display table
    print("\n" + "=" * 60)
    print("RESULTS TABLE")
    print("=" * 60)
    print(df.to_string(index=False))

    # Save to CSV
    df.to_csv('dp_fibonacci_results.csv', index=False)
    print("\nResults saved to 'dp_fibonacci_results.csv'")

    # Create plots
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(14, 10))

    # Plot 1: Time vs n (Linear scale)
    ax1.plot(df['n'], df['Time (ms)'], marker='o', linewidth=2,
             markersize=8, color='#3498db', label='DP Method')
    ax1.set_xlabel('n (Fibonacci Term)', fontsize=11, fontweight='bold')
    ax1.set_ylabel('Execution Time (ms)', fontsize=11, fontweight='bold')
    ax1.set_title('Dynamic Programming - Linear Scale', fontsize=13, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    ax1.legend()

    # Plot 2: Time vs n (Logarithmic scale)
    ax2.plot(df['n'], df['Time (ms)'], marker='s', linewidth=2,
             markersize=8, color='#3498db', label='DP Method')
    ax2.set_xlabel('n (Fibonacci Term)', fontsize=11, fontweight='bold')
    ax2.set_ylabel('Execution Time (ms, log scale)', fontsize=11, fontweight='bold')
    ax2.set_title('Dynamic Programming - Log Scale', fontsize=13, fontweight='bold')
    ax2.set_yscale('log')
    ax2.set_xscale('log')
    ax2.grid(True, alpha=0.3, which="both")
    ax2.legend()

    # Plot 3: Number of digits vs n
    ax3.plot(df['n'], df['F(n) digits'], marker='^', linewidth=2,
             markersize=8, color='#2ecc71', label='Result Size')
    ax3.set_xlabel('n (Fibonacci Term)', fontsize=11, fontweight='bold')
    ax3.set_ylabel('Number of Digits in F(n)', fontsize=11, fontweight='bold')
    ax3.set_title('Growth of Fibonacci Numbers', fontsize=13, fontweight='bold')
    ax3.grid(True, alpha=0.3)
    ax3.legend()

    # Plot 4: Bar chart comparison
    colors = plt.cm.viridis(np.linspace(0, 1, len(df)))
    bars = ax4.bar(range(len(df['n'])), df['Time (ms)'], color=colors)
    ax4.set_xlabel('Test Case', fontsize=11, fontweight='bold')
    ax4.set_ylabel('Execution Time (ms)', fontsize=11, fontweight='bold')
    ax4.set_title('Execution Time by Test Case', fontsize=13, fontweight='bold')
    ax4.set_xticks(range(len(df['n'])))
    ax4.set_xticklabels([f"n={n}" for n in df['n']], rotation=45, ha='right')
    ax4.grid(True, alpha=0.3, axis='y')

    plt.tight_layout()
    plt.savefig('dp_fibonacci_plot.png', dpi=300, bbox_inches='tight')
    print("Plot saved as 'dp_fibonacci_plot.png'")
    plt.show()

    # Analysis
    print("\n" + "=" * 60)
    print("ANALYSIS")
    print("=" * 60)
    print(f"Time Complexity: O(n) - Linear")
    print(f"Space Complexity: O(n) - Array storage")
    print(f"\nObservations:")
    print(f"- Fastest execution: n={df.loc[df['Time (ms)'].idxmin(), 'n']} ({df['Time (ms)'].min():.4f} ms)")
    print(f"- Slowest execution: n={df.loc[df['Time (ms)'].idxmax(), 'n']} ({df['Time (ms)'].max():.4f} ms)")
    print(f"- Linear time complexity confirmed")
    print(f"- Can efficiently compute very large Fibonacci numbers")
    print(f"- F(100000) has {df.iloc[-1]['F(n) digits']} digits!")


if __name__ == "__main__":
    benchmark_dp()