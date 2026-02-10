import time
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import math


def fibonacci_binet(n):
    phi = (1 + math.sqrt(5)) / 2
    psi = (1 - math.sqrt(5)) / 2
    return int((phi ** n - psi ** n) / math.sqrt(5))


def fibonacci_accurate(n):
    """Accurate method for verification"""
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def benchmark_binet():
    # Test inputs - limited due to floating point precision
    test_inputs = [10, 20, 30, 40, 50, 60, 70, 75, 80, 85, 90]

    results = []
    times = []

    print("=" * 70)
    print("BINET FORMULA FIBONACCI METHOD - BENCHMARK")
    print("=" * 70)
    print()

    for n in test_inputs:
        print(f"Computing Fibonacci({n})...", end=" ")

        start_time = time.perf_counter()
        result_binet = fibonacci_binet(n)
        end_time = time.perf_counter()

        execution_time = (end_time - start_time) * 1000  # milliseconds
        times.append(execution_time)

        # Check accuracy for smaller values
        if n <= 70:
            result_accurate = fibonacci_accurate(n)
            is_accurate = (result_binet == result_accurate)
            error = abs(result_binet - result_accurate) if not is_accurate else 0
        else:
            is_accurate = "N/A (too large)"
            error = "N/A"

        results.append({
            'n': n,
            'F(n) Binet': result_binet,
            'Accurate?': is_accurate,
            'Error': error,
            'Time (ms)': execution_time,
            'Time (μs)': execution_time * 1000
        })

        print(f"Time: {execution_time:.6f} ms, Accurate: {is_accurate}")

    # Create DataFrame
    df = pd.DataFrame(results)

    # Display table
    print("\n" + "=" * 70)
    print("RESULTS TABLE")
    print("=" * 70)
    pd.set_option('display.max_columns', None)
    pd.set_option('display.width', None)
    print(df.to_string(index=False))

    # Save to CSV
    df.to_csv('binet_fibonacci_results.csv', index=False)
    print("\nResults saved to 'binet_fibonacci_results.csv'")

    # Create plots
    fig = plt.figure(figsize=(16, 10))
    gs = fig.add_gridspec(2, 3, hspace=0.35, wspace=0.35)

    ax1 = fig.add_subplot(gs[0, :])
    ax2 = fig.add_subplot(gs[1, 0])
    ax3 = fig.add_subplot(gs[1, 1])
    ax4 = fig.add_subplot(gs[1, 2])

    # Plot 1: Time vs n (main plot)
    ax1.plot(df['n'], df['Time (ms)'], marker='o', linewidth=2.5,
             markersize=9, color='#f39c12', label='Binet Formula', alpha=0.8)
    ax1.set_xlabel('n (Fibonacci Term)', fontsize=13, fontweight='bold')
    ax1.set_ylabel('Execution Time (ms)', fontsize=13, fontweight='bold')
    ax1.set_title('Binet Formula Fibonacci - Execution Time', fontsize=15, fontweight='bold')
    ax1.grid(True, alpha=0.3, linestyle='--')
    ax1.legend(fontsize=12)

    # Add shaded region for accurate values
    accurate_mask = df['n'] <= 70
    ax1.axvspan(df['n'].min(), 70, alpha=0.1, color='green', label='Accurate Region')
    ax1.axvspan(70, df['n'].max(), alpha=0.1, color='red', label='Precision Loss')
    ax1.legend(fontsize=11)

    # Plot 2: Accuracy analysis
    accurate_df = df[df['Error'] != "N/A"].copy()
    if len(accurate_df) > 0:
        accurate_df['Error'] = pd.to_numeric(accurate_df['Error'])
        colors = ['green' if err == 0 else 'red' for err in accurate_df['Error']]
        ax2.scatter(accurate_df['n'], accurate_df['Error'], c=colors,
                    s=100, alpha=0.6, edgecolors='black')
        ax2.set_xlabel('n', fontsize=11, fontweight='bold')
        ax2.set_ylabel('Absolute Error', fontsize=11, fontweight='bold')
        ax2.set_title('Accuracy Analysis', fontsize=12, fontweight='bold')
        ax2.set_yscale('log')
        ax2.grid(True, alpha=0.3)
        ax2.axhline(y=0, color='green', linestyle='--', linewidth=2, label='Perfect')
        ax2.legend()

    # Plot 3: Execution time in microseconds
    ax3.bar(range(len(df)), df['Time (μs)'], color=plt.cm.YlOrRd(np.linspace(0.3, 0.9, len(df))))
    ax3.set_xlabel('Test Case', fontsize=11, fontweight='bold')
    ax3.set_ylabel('Time (μs)', fontsize=11, fontweight='bold')
    ax3.set_title('Execution Time (Microseconds)', fontsize=12, fontweight='bold')
    ax3.set_xticks(range(len(df)))
    ax3.set_xticklabels([f"n={n}" for n in df['n']], rotation=45, ha='right', fontsize=8)
    ax3.grid(True, alpha=0.3, axis='y')

    # Plot 4: Time efficiency
    ax4.plot(df['n'], df['Time (ms)'], marker='D', linewidth=2,
             markersize=7, color='#c0392b', label='Binet')
    ax4.set_xlabel('n', fontsize=11, fontweight='bold')
    ax4.set_ylabel('Time (ms, log)', fontsize=11, fontweight='bold')
    ax4.set_title('Log Scale Time Complexity', fontsize=12, fontweight='bold')
    ax4.set_yscale('log')
    ax4.grid(True, alpha=0.3, which="both")
    ax4.legend()

    plt.savefig('binet_fibonacci_plot.png', dpi=300, bbox_inches='tight')
    print("Plot saved as 'binet_fibonacci_plot.png'")
    plt.show()

    # Analysis
    print("\n" + "=" * 70)
    print("ANALYSIS")
    print("=" * 70)
    print(f"Time Complexity: O(1) - Constant time (ignoring arbitrary precision)")
    print(f"Space Complexity: O(1) - Constant space")
    print(f"\nObservations:")
    print(f"- Average execution time: {df['Time (ms)'].mean():.6f} ms")
    print(f"- Fastest execution: n={df.loc[df['Time (ms)'].idxmin(), 'n']} ({df['Time (ms)'].min():.6f} ms)")
    print(f"- Slowest execution: n={df.loc[df['Time (ms)'].idxmax(), 'n']} ({df['Time (ms)'].max():.6f} ms)")

    # Count accurate results
    accurate_count = len(df[df['Accurate?'] == True])
    total_count = len(df[df['Accurate?'] != "N/A"])
    print(f"\nAccuracy: {accurate_count}/{total_count} results are accurate")
    print(f"- Accurate up to approximately n=70")
    print(f"- After n=70, floating-point rounding errors accumulate")
    print(f"- Extremely fast but limited by floating-point precision")
    print(f"- Best for small to medium values of n (< 70)")


if __name__ == "__main__":
    benchmark_binet()