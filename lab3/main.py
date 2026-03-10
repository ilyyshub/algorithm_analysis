# Print benchmark results to stdout.
# Saves all plots as PNG files in the current directory.

import benchmark
import plots

def main():
    print("=" * 60)
    print("  Lab 3 – DFS / BFS Empirical Analysis")
    print("=" * 60)

    results = benchmark.run()
    plots.generate_all(results)

    print("\nDone. All outputs saved to the current directory.")


if __name__ == "__main__":
    main()
