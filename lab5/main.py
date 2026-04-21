import os

from benchmark import run, print_table
from graph_generator import generate_sparse, generate_dense
from algorithms import prim, kruskal

try:
    from plotter import plot_all
except ImportError:
    def plot_all(*args, **kwargs):
        pass


NODE_SIZES = [10, 25, 50, 75, 100, 150, 200, 300, 500, 750, 1000]
REPEATS = 5
SEED = 42
FIGURES_DIR = 'figures'

def verify_correctness():
    """
    Checks that Prim and Kruskal find identical minimum spanning tree
    totals for small generated graphs to ensure validity.
    """
    print("\n--- Testing Correctness ---")
    for label, gen in [("Sparse", generate_sparse), ("Dense", generate_dense)]:
        adj, edges, n = gen(10, seed=0)
        _, wp = prim(adj, n)
        _, wk = kruskal(edges, n)
        status = "PASS" if wp == wk else f"FAIL (Prim={wp}, Kruskal={wk})"
        print(f"{label} (n=10) : Prim={wp} | Kruskal={wk} -> {status}")

def main():
    print("=============================================================")
    print(" Lab 5: Greedy Algorithms - Prim's and Kruskal's Algorithms")
    print("=============================================================")

    # Sparse graphs
    print(f"\nBenchmarking on SPARSE graphs... ({REPEATS} repeat runs)")
    sparse_result = run(NODE_SIZES, graph_type='sparse', repeats=REPEATS, seed=SEED)
    print_table(sparse_result)

    # Dense graphs
    print(f"\nBenchmarking on DENSE graphs... ({REPEATS} repeat runs)")
    dense_result = run(NODE_SIZES, graph_type='dense', repeats=REPEATS, seed=SEED)
    print_table(dense_result)

    # Output figures
    print("\nGenerating visual result charts...")
    if not os.path.exists(FIGURES_DIR):
        os.makedirs(FIGURES_DIR)
        
    plot_all(sparse_result, dense_result, out_dir=FIGURES_DIR)

    # Check correct functionality
    verify_correctness()

    print("\nBenchmarking complete.\n")


if __name__ == '__main__':
    main()
