import time
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np


def fibonacci_fast_doubling(n):
    def fib(n):
        if n == 0:
            return (0, 1)
        a, b = fib(n >> 1)
        c = a * (2 * b - a)
        d = a * a + b * b
        if n & 1:
            return (d, c + d)
        else:
            return (c, d)

    return fib(n)[0]


def benchmark_fast_doubling():
    # Test inputs - can handle very large values efficiently
    test_inputs = [10, 50, 100, 500, 1000, 5000, 10000, 50000, 100000, 500000, 1000000]

    results = []
    times = []

    print("=" * 70)
    print("FAST DOUBLING FIBONACCI METHOD - BENCHMARK")
    print("=" * 70)
    print()

    for n in test_inputs:
        print(f"Computing Fibonacci({n})...", end=" ")

        start_time = time.perf_counter()
        result = fibonacci_fast_doubling(n)
        end_time = time.perf_counter()

        execution_time = (end_time - start_time) * 1000  # milliseconds
        times.append(execution_time)

        result_str = str(result)
        num_digits = len(result_str)

        results.append({
            'n': n,
            'F(n) digits': num_digits,
            'Time (ms)': execution_time,
            'Time (s)': execution_time / 1000,
            'Digits/ms': num_digits / execution_time if execution_time > 0 else 0
        })

        print(f"Time: {execution_time:.4f} ms, Digits: {num_digits}")

    # Create DataFrame
    df = pd.DataFrame(results)

    # Display table
    print("\n" + "=" * 70)
    print("RESULTS TABLE")
    print("=" * 70)
    print(df.to_string(index=False))

    # Save to CSV
    df.to_csv('fast_doubling_fibonacci_results.csv', index=False)
    print("\nResults saved to 'fast_doubling_fibonacci_results.csv'")

    # Create comprehensive plots
    fig = plt.figure(figsize=(18, 12))
    gs = fig.add_gridspec(3, 3, hspace=0.35, wspace=0.35)

    ax1 = fig.add_subplot(gs[0, :2])
    ax2 = fig.add_subplot(gs[0, 2])
    ax3 = fig.add_subplot(gs[1, 0])
    ax4 = fig.add_subplot(gs[1, 1])
    ax5 = fig.add_subplot(gs[1, 2])
    ax6 = fig.add_subplot(gs[2, :])

    # Plot 1: Time vs n (Linear scale)
    ax1.plot(df['n'], df['Time (ms)'], marker='o', linewidth=3,
             markersize=10, color='#27ae60', label='Fast Doubling', alpha=0.8)
    ax1.fill_between(df['n'], df['Time (ms)'], alpha=0.3, color='#27ae60')
    ax1.set_xlabel('n (Fibonacci Term)', fontsize=13, fontweight='bold')
    ax1.set_ylabel('Execution Time (ms)', fontsize=13, fontweight='bold')
    ax1.set_title('Fast Doubling Fibonacci - Linear Scale', fontsize=15, fontweight='bold')
    ax1.grid(True, alpha=0.3, linestyle='--')
    ax1.legend(fontsize=12)

    # Plot 2: Log-Log scale
    ax2.plot(df['n'], df['Time (ms)'], marker='s', linewidth=2.5,
             markersize=8, color='#27ae60', label='Fast Doubling')
    ax2.set_xlabel('n (log)', fontsize=11, fontweight='bold')
    ax2.set_ylabel('Time (ms, log)', fontsize=11, fontweight='bold')
    ax2.set_title('Log-Log Complexity', fontsize=12, fontweight='bold')
    ax2.set_yscale('log')
    ax2.set_xscale('log')
    ax2.grid(True, alpha=0.3, which="both")
    ax2.legend(fontsize=10)

    # Plot 3: Digits growth
    ax3.plot(df['n'], df['F(n) digits'], marker='^', linewidth=2.5,
             markersize=8, color='#e74c3c', label='Result Size')
    ax3.set_xlabel('n', fontsize=11, fontweight='bold')
    ax3.set_ylabel('Number of Digits', fontsize=11, fontweight='bold')
    ax3.set_title('Fibonacci Number Growth', fontsize=12, fontweight='bold')
    ax3.grid(True, alpha=0.3)
    ax3.legend(fontsize=10)
    ax3.set_yscale('log')

    # Plot 4: Efficiency metric
    ax4.plot(df['n'], df['Digits/ms'], marker='D', linewidth=2.5,
             markersize=8, color='#3498db', label='Efficiency')
    ax4.set_xlabel('n', fontsize=11, fontweight='bold')
    ax4.set_ylabel('Digits per ms', fontsize=11, fontweight='bold')
    ax4.set_title('Computational Efficiency', fontsize=12, fontweight='bold')
    ax4.grid(True, alpha=0.3)
    ax4.legend(fontsize=10)

    # Plot 5: Time in seconds for large n
    large_df = df[df['Time (s)'] > 0.001]
    if len(large_df) > 0:
        ax5.bar(range(len(large_df)), large_df['Time (s)'],
                color=plt.cm.Greens(np.linspace(0.4, 0.9, len(large_df))))
        ax5.set_xlabel('Test Case', fontsize=11, fontweight='bold')
        ax5.set_ylabel('Time (seconds)', fontsize=11, fontweight='bold')
        ax5.set_title('Time in Seconds', fontsize=12, fontweight='bold')
        ax5.set_xticks(range(len(large_df)))
        ax5.set_xticklabels([f"n={n}" for n in large_df['n']], rotation=45, ha='right', fontsize=9)
        ax5.grid(True, alpha=0.3, axis='y')

    # Plot 6: Detailed bar chart
    colors = plt.cm.viridis(np.linspace(0, 1, len(df)))
    bars = ax6.bar(range(len(df)), df['Time (ms)'], color=colors, edgecolor='black', linewidth=1.5)
    ax6.set_xlabel('Test Case Index', fontsize=12, fontweight='bold')
    ax6.set_ylabel('Execution Time (ms)', fontsize=12, fontweight='bold')
    ax6.set_title('Execution Time Distribution - All Test Cases', fontsize=14, fontweight='bold')
    ax6.set_xticks(range(len(df)))
    ax6.set_xticklabels([f"n={n}" for n in df['n']], rotation=45, ha='right', fontsize=10)
    ax6.grid(True, alpha=0.3, axis='y')

    # Add value labels on bars for clarity
    for i, (bar, time_val) in enumerate(zip(bars, df['Time (ms)'])):
        height = bar.get_height()
        if i % 2 == 0:  # Label every other bar
            ax6.text(bar.get_x() + bar.get_width() / 2., height,
                     f'{time_val:.2f}',
                     ha='center', va='bottom', fontsize=8, fontweight='bold')

    plt.savefig('fast_doubling_fibonacci_plot.png', dpi=300, bbox_inches='tight')
    print("Plot saved as 'fast_doubling_fibonacci_plot.png'")
    plt.show()

    # Analysis
    print("\n" + "=" * 70)
    print("ANALYSIS")
    print("=" * 70)
    print(f"Time Complexity: O(log n) - Logarithmic")
    print(f"Space Complexity: O(log n) - Recursion depth")
    print(f"\nAlgorithm: Fast Doubling (Matrix Exponentiation Variant)")
    print(f"Method: Uses bit manipulation and recursive halving")
    print(f"\nPerformance Statistics:")
    print(f"- Fastest execution: n={df.loc[df['Time (ms)'].idxmin(), 'n']} ({df['Time (ms)'].min():.6f} ms)")
    print(f"- Slowest execution: n={df.loc[df['Time (ms)'].idxmax(), 'n']} ({df['Time (ms)'].max():.6f} ms)")
    print(f"- Average execution time: {df['Time (ms)'].mean():.4f} ms")
    print(f"- Median execution time: {df['Time (ms)'].median():.4f} ms")
    print(f"\nScalability:")
    print(f"- F(1000000) has {df.iloc[-1]['F(n) digits']} digits")
    print(f"- Computed in {df.iloc[-1]['Time (ms)']:.2f} ms")
    print(f"- Excellent performance for extremely large Fibonacci numbers")
    print(f"\nKey Advantages:")
    print(f"- Logarithmic time complexity O(log n)")
    print(f"- Uses bit shifting (n >> 1) for division by 2")
    print(f"- Uses bitwise AND (n & 1) to check odd/even")
    print(f"- Recursive doubling reduces computation dramatically")
    print(f"- No iteration needed - pure divide and conquer")


if __name__ == "__main__":
    benchmark_fast_doubling()