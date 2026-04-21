import time
from dataclasses import dataclass, field

from graph_generator import generate_sparse, generate_dense
from algorithms import prim, kruskal

@dataclass
class BenchmarkResult:
    """Stores the execution times and edge counts for graph generation and MSA benchmarks."""
    graph_type: str
    node_sizes: list
    prim_times: list = field(default_factory=list)
    kruskal_times: list = field(default_factory=list)
    edge_counts: list = field(default_factory=list)

def run(node_sizes: list[int], graph_type: str = 'sparse', repeats: int = 5, seed: int = 42) -> BenchmarkResult:
    """
    Benchmarks Prim's and Kruskal's algorithms over a list of node sizes.
    Each configuration is run 'repeats' times and the mean execution time is computed in ms.
    """
    gen = generate_sparse if graph_type == 'sparse' else generate_dense
    result = BenchmarkResult(graph_type=graph_type, node_sizes=node_sizes)

    for n in node_sizes:
        p_total = k_total = 0.0
        ec = 0

        for r in range(repeats):
            adj, edges, _ = gen(n, seed=seed + r)
            ec = len(edges)

            # Benchmark Prim
            t0 = time.perf_counter()
            prim(adj, n)
            p_total += time.perf_counter() - t0

            # Benchmark Kruskal
            t0 = time.perf_counter()
            kruskal(edges, n)
            k_total += time.perf_counter() - t0

        result.prim_times.append((p_total / repeats) * 1000.0)
        result.kruskal_times.append((k_total / repeats) * 1000.0)
        result.edge_counts.append(ec)

    return result

def print_table(result: BenchmarkResult) -> None:
    """Displays benchmark results formatted as a table."""
    label = f"{'Sparse' if result.graph_type == 'sparse' else 'Dense'} Graph Results"
    print(f"\n{'-' * 60}")
    print(f"  {label}")
    print(f"{'-' * 60}")
    print(f"  Nodes       Edges    Prim (ms)     Kruskal (ms)")
    print(f"{'-' * 60}")
    for n, ec, pt, kt in zip(result.node_sizes, result.edge_counts, result.prim_times, result.kruskal_times):
        print(f"  {n:<10}  {ec:<8} {pt:>8.4f}     {kt:>12.4f}")
    print(f"{'-' * 60}")
