"""
Laboratory Work #4 - Dynamic Programming
Dijkstra and Floyd-Warshall Algorithms
Empirical Analysis: Sparse vs Dense Graphs
"""

import heapq
import random
import time

try:
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import numpy as np
    PLOTTING_AVAILABLE = True
except ImportError as e:
    PLOTTING_AVAILABLE = False
    print(f"Warning: Plotting libraries not available ({e})")
    print("Install with: pip install matplotlib numpy")
    print("Algorithms will still run, but plots will not be generated.\n")


# ─────────────────────────────────────────────
#  GRAPH GENERATION
# ─────────────────────────────────────────────

def generate_sparse_graph(n, weight_range=(1, 20)):
    """Sparse graph: ~E = 1.5*V edges (tree + few extras)."""
    adj = {i: [] for i in range(n)}
    matrix = [[float('inf')] * n for _ in range(n)]
    for i in range(n):
        matrix[i][i] = 0

    # Ensure connectivity via a random spanning tree
    nodes = list(range(n))
    random.shuffle(nodes)
    for i in range(1, n):
        u = nodes[i]
        v = nodes[random.randint(0, i - 1)]
        w = random.randint(*weight_range)
        adj[u].append((v, w))
        adj[v].append((u, w))
        matrix[u][v] = w
        matrix[v][u] = w

    # Add a few extra edges (total ≈ 1.5n)
    extra = max(1, n // 2)
    for _ in range(extra):
        u = random.randint(0, n - 1)
        v = random.randint(0, n - 1)
        if u != v and matrix[u][v] == float('inf'):
            w = random.randint(*weight_range)
            adj[u].append((v, w))
            adj[v].append((u, w))
            matrix[u][v] = w
            matrix[v][u] = w

    return adj, matrix


def generate_dense_graph(n, weight_range=(1, 20)):
    """Dense graph: ~70% of all possible edges."""
    adj = {i: [] for i in range(n)}
    matrix = [[float('inf')] * n for _ in range(n)]
    for i in range(n):
        matrix[i][i] = 0

    for u in range(n):
        for v in range(u + 1, n):
            if random.random() < 0.7:
                w = random.randint(*weight_range)
                adj[u].append((v, w))
                adj[v].append((u, w))
                matrix[u][v] = w
                matrix[v][u] = w

    return adj, matrix


def edge_count(adj):
    return sum(len(v) for v in adj.values()) // 2


# ─────────────────────────────────────────────
#  DIJKSTRA  (Dynamic Programming / Greedy)
# ─────────────────────────────────────────────

def dijkstra(adj, source, n):
    """
    Single-source shortest paths using a min-heap.
    Time: O((V + E) log V)
    """
    dist = [float('inf')] * n
    dist[source] = 0
    heap = [(0, source)]          # (distance, node)

    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(heap, (dist[v], v))

    return dist


# ─────────────────────────────────────────────
#  FLOYD-WARSHALL  (Dynamic Programming)
# ─────────────────────────────────────────────

def floyd_warshall(matrix, n):
    """
    All-pairs shortest paths using DP recurrence:
        dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
    Time: O(V^3)
    """
    dist = [row[:] for row in matrix]      # deep copy

    for k in range(n):
        for i in range(n):
            if dist[i][k] == float('inf'):
                continue
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist


# ─────────────────────────────────────────────
#  EMPIRICAL ANALYSIS
# ─────────────────────────────────────────────

def benchmark(node_sizes, graph_type='sparse', repeats=3):
    """
    Run both algorithms for each node size and return timing results.
    graph_type: 'sparse' | 'dense'
    """
    dijkstra_times = []
    fw_times = []
    edge_counts = []

    gen_fn = generate_sparse_graph if graph_type == 'sparse' else generate_dense_graph

    for n in node_sizes:
        d_total = 0.0
        fw_total = 0.0
        ec = 0

        for _ in range(repeats):
            adj, matrix = gen_fn(n)
            ec = edge_count(adj)

            # Dijkstra from node 0
            t0 = time.perf_counter()
            dijkstra(adj, 0, n)
            d_total += time.perf_counter() - t0

            # Floyd-Warshall
            t0 = time.perf_counter()
            floyd_warshall(matrix, n)
            fw_total += time.perf_counter() - t0

        dijkstra_times.append(d_total / repeats)
        fw_times.append(fw_total / repeats)
        edge_counts.append(ec)
        print(f"  n={n:4d}  edges={ec:6d}  "
              f"Dijkstra={dijkstra_times[-1]*1000:.3f} ms  "
              f"Floyd-Warshall={fw_times[-1]*1000:.3f} ms")

    return dijkstra_times, fw_times, edge_counts


# ─────────────────────────────────────────────
#  PLOTTING
# ─────────────────────────────────────────────

def plot_results(node_sizes, sparse_results, dense_results, save_path="benchmark_results.png"):
    if not PLOTTING_AVAILABLE:
        print("\n⚠️  Plotting skipped (matplotlib/numpy not installed)")
        print("   Install with: pip install matplotlib numpy")
        return
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle("Dijkstra vs Floyd-Warshall — Empirical Analysis", fontsize=15, fontweight='bold')

    colors = {'dijkstra': '#2196F3', 'fw': '#F44336'}

    # ── Sparse graph ──
    ax = axes[0, 0]
    d_sp, fw_sp, _ = sparse_results
    ax.plot(node_sizes, [t * 1000 for t in d_sp],  marker='o', color=colors['dijkstra'], label='Dijkstra')
    ax.plot(node_sizes, [t * 1000 for t in fw_sp], marker='s', color=colors['fw'],       label='Floyd-Warshall')
    ax.set_title("Sparse Graph — Time (ms)")
    ax.set_xlabel("Number of nodes")
    ax.set_ylabel("Time (ms)")
    ax.legend()
    ax.grid(True, alpha=0.3)

    # ── Dense graph ──
    ax = axes[0, 1]
    d_dn, fw_dn, _ = dense_results
    ax.plot(node_sizes, [t * 1000 for t in d_dn],  marker='o', color=colors['dijkstra'], label='Dijkstra')
    ax.plot(node_sizes, [t * 1000 for t in fw_dn], marker='s', color=colors['fw'],       label='Floyd-Warshall')
    ax.set_title("Dense Graph — Time (ms)")
    ax.set_xlabel("Number of nodes")
    ax.set_ylabel("Time (ms)")
    ax.legend()
    ax.grid(True, alpha=0.3)

    # ── Log-scale comparison ──
    ax = axes[1, 0]
    ax.semilogy(node_sizes, d_sp,  marker='o', linestyle='--', color=colors['dijkstra'], label='Dijkstra Sparse')
    ax.semilogy(node_sizes, fw_sp, marker='s', linestyle='--', color=colors['fw'],       label='F-W Sparse')
    ax.semilogy(node_sizes, d_dn,  marker='^', linestyle='-',  color=colors['dijkstra'], label='Dijkstra Dense')
    ax.semilogy(node_sizes, fw_dn, marker='D', linestyle='-',  color=colors['fw'],       label='F-W Dense')
    ax.set_title("Log-scale Comparison")
    ax.set_xlabel("Number of nodes")
    ax.set_ylabel("Time (s) — log scale")
    ax.legend(fontsize=8)
    ax.grid(True, alpha=0.3)

    # ── Theoretical complexity curves ──
    ax = axes[1, 1]
    ns = np.array(node_sizes, dtype=float)
    # Normalize to last point for visual alignment
    dijk_theory = ns * np.log2(np.maximum(ns, 2))
    fw_theory   = ns ** 3

    scale_d  = d_sp[-1] / dijk_theory[-1]  if dijk_theory[-1] > 0 else 1
    scale_fw = fw_sp[-1] / fw_theory[-1]   if fw_theory[-1] > 0  else 1

    ax.plot(node_sizes, dijk_theory * scale_d,  linestyle=':', color=colors['dijkstra'], label='O(E log V) theory')
    ax.plot(node_sizes, fw_theory   * scale_fw, linestyle=':', color=colors['fw'],       label='O(V³) theory')
    ax.plot(node_sizes, d_sp,  marker='o', color=colors['dijkstra'], label='Dijkstra (measured)')
    ax.plot(node_sizes, fw_sp, marker='s', color=colors['fw'],       label='Floyd-Warshall (measured)')
    ax.set_title("Measured vs Theoretical (sparse)")
    ax.set_xlabel("Number of nodes")
    ax.set_ylabel("Time (s)")
    ax.legend(fontsize=8)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches='tight')
    plt.close()
    print(f"\nPlot saved → {save_path}")


# ─────────────────────────────────────────────
#  DEMO  (small graph correctness check)
# ─────────────────────────────────────────────

def demo_small_graph():
    print("=" * 55)
    print("Demo — 5-node weighted graph")
    print("=" * 55)
    n = 5
    # Undirected edges (will be added in both directions)
    edges = [
        (0, 1, 10), (0, 2, 3),
        (1, 2, 4),  (1, 3, 2),
        (2, 3, 8),  (2, 4, 2),
        (3, 4, 5),
    ]
    adj = {i: [] for i in range(n)}
    matrix = [[float('inf')] * n for _ in range(n)]
    for i in range(n):
        matrix[i][i] = 0
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
        matrix[u][v] = w
        matrix[v][u] = w

    print("\nDijkstra from node 0:")
    dist = dijkstra(adj, 0, n)
    for i, d in enumerate(dist):
        print(f"  0 → {i}: {d}")

    print("\nFloyd-Warshall all-pairs:")
    fw_dist = floyd_warshall(matrix, n)
    header = "     " + "".join(f"{j:6}" for j in range(n))
    print(header)
    for i in range(n):
        row = f"  {i}: " + "".join(
            f"{int(fw_dist[i][j]):6}" if fw_dist[i][j] != float('inf') else "   inf"
            for j in range(n)
        )
        print(row)


# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────

if __name__ == "__main__":
    demo_small_graph()

    # Node sizes to benchmark
    node_sizes = [10, 25, 50, 75, 100, 150, 200, 250, 300]

    print("\n" + "=" * 55)
    print("BENCHMARK — SPARSE GRAPHS")
    print("=" * 55)
    sparse_results = benchmark(node_sizes, graph_type='sparse')

    print("\n" + "=" * 55)
    print("BENCHMARK — DENSE GRAPHS")
    print("=" * 55)
    dense_results = benchmark(node_sizes, graph_type='dense')

    plot_results(node_sizes, sparse_results, dense_results,
                 save_path="benchmark_results.png")

    print("\nDone. All results saved.")