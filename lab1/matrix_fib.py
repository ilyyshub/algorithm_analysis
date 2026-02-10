import time
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np


def multiply(F, M):
    x = F[0][0] * M[0][0] + F[0][1] * M[1][0]
    y = F[0][0] * M[0][1] + F[0][1] * M[1][1]
    z = F[1][0] * M[0][0] + F[1][1] * M[1][0]
    w = F[1][0] * M[0][1] + F[1][1] * M[1][1]
    F[0][0] = x
    F[0][1] = y
    F[1][0] = z
    F[1][1] = w


def power(F, n):
    if n == 0 or n == 1:
        return
    M = [[1, 1], [1, 0]]
    power(F, n // 2)
    multiply(F, F)
    if n % 2 != 0:
        multiply(F, M)


def fibonacci_matrix(n):
    if n <= 1:
        return n
    F = [[1, 1], [1, 0]]
    power(F, n - 1)
    return F[0][0]


def benchmark_matrix():
    # Test inputs - logarithmic complexity allows large values
    test_inputs = [10, 50, 100, 500, 1000, 5000, 10000, 50000, 100000, 500000]

    results = []
    times = []

    print("=" * 60)
    print("MATRIX POWER FIBONACCI METHOD - BENCHMARK")
    print("=" * 60)
    print()

    for n in test_inputs:
        print(f"Computing Fibonacci({n})...", end=" ")

        start_time = time.perf_counter()
        result = fibonacci_matrix(n)
        end_time = time.perf_counter()

        execution_time = (end_time - start_time) * 1000  # milliseconds
        times.append(execution_time)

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
    df.to_csv('matrix_fibonacci_results.csv', index=False)
    print("\nResults saved to 'matrix_fibonacci_results.csv'")

    # Create plots
    fig = plt.figure(figsize=(16, 10))
    gs = fig.add_gridspec(2, 3, hspace=0.3, wspace=0.3)

    ax1 = fig.add_subplot(gs[0, :2])
    ax2 = fig.add_subplot(gs[0, 2])
    ax3 = fig.add_subplot(gs[1, 0])
    ax4 = fig.add_subplot(gs[1, 1])
    ax5 = fig.add_subplot(gs[1, 2])

    # Plot 1: Time vs n (Linear scale)
    ax1.plot(df['n'], df['Time (ms)'], marker='o', linewidth=2.5,
             markersize=9, color='#9b59b6', label='Matrix Power Method')
    ax1.set_xlabel('n (Fibonacci Term)', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Execution Time (ms)', fontsize=12, fontweight='bold')
    ax1.set_title('Matrix Power Fibonacci - Linear Scale', fontsize=14, fontweight='bold')
    ax1.grid(True, alpha=0.3)
    ax1.legend(fontsize=11)

    # Plot 2: Time vs n (Log-Log scale)
    ax2.plot(df['n'], df['Time (ms)'], marker='s', linewidth=2,
             markersize=8, color='#9b59b6', label='Matrix Power')
    ax2.set_xlabel('n (log scale)', fontsize=11, fontweight='bold')
    ax2.set_ylabel('Time (ms, log)', fontsize=11, fontweight='bold')
    ax2.set_title('Log-Log Scale', fontsize=12, fontweight='bold')
    ax2.set_yscale('log')
    ax2.set_xscale('log')
    ax2.grid(True, alpha=0.3, which="both")
    ax2.legend(fontsize=10)

    # Plot 3: Digits growth
    ax3.plot(df['n'], df['F(n) digits'], marker='^', linewidth=2,
             markersize=8, color='#e67e22', label='Result Digits')
    ax3.set_xlabel('n', fontsize=11, fontweight='bold')
    ax3.set_ylabel('Digits', fontsize=11, fontweight='bold')
    ax3.set_title('Fibonacci Number Growth', fontsize=12, fontweight='bold')
    ax3.grid(True, alpha=0.3)
    ax3.legend(fontsize=10)

    # Plot 4: Efficiency (n / time)
    efficiency = df['n'] / df['Time (ms)']
    ax4.plot(df['n'], efficiency, marker='D', linewidth=2,
             markersize=7, color='#16a085', label='Terms/ms')
    ax4.set_xlabel('n', fontsize=11, fontweight='bold')
    ax4.set_ylabel('Efficiency (n/ms)', fontsize=11, fontweight='bold')
    ax4.set_title('Computational Efficiency', fontsize=12, fontweight='bold')
    ax4.grid(True, alpha=0.3)
    ax4.legend(fontsize=10)

    # Plot 5: Bar chart
    colors = plt.cm.plasma(np.linspace(0, 1, len(df)))
    bars = ax5.bar(range(len(df['n'])), df['Time (ms)'], color=colors)
    ax5.set_xlabel('Test Case', fontsize=11, fontweight='bold')
    ax5.set_ylabel('Time (ms)', fontsize=11, fontweight='bold')
    ax5.set_title('Execution Time Distribution', fontsize=12, fontweight='bold')
    ax5.set_xticks(range(len(df['n'])))
    ax5.set_xticklabels([f"{n}" for n in df['n']], rotation=45, ha='right', fontsize=8)
    ax5.grid(True, alpha=0.3, axis='y')

    plt.savefig('matrix_fibonacci_plot.png', dpi=300, bbox_inches='tight')
    print("Plot saved as 'matrix_fibonacci_plot.png'")
    plt.show()

    # Analysis
    print("\n" + "=" * 60)
    print("ANALYSIS")
    print("=" * 60)
    print(f"Time Complexity: O(log n) - Logarithmic")
    print(f"Space Complexity: O(log n) - Recursion depth")
    print(f"\nObservations:")
    print(f"- Fastest execution: n={df.loc[df['Time (ms)'].idxmin(), 'n']} ({df['Time (ms)'].min():.4f} ms)")
    print(f"- Slowest execution: n={df.loc[df['Time (ms)'].idxmax(), 'n']} ({df['Time (ms)'].max():.4f} ms)")
    print(f"- Logarithmic complexity allows very large n values")
    print(f"- Excellent performance for large Fibonacci numbers")
    print(f"- F(500000) computed in {df.iloc[-1]['Time (ms)']:.2f} ms!")


if __name__ == "__main__":
    benchmark_matrix()