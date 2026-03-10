import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUTPUT_DIR  = "."
GRAPH_TYPES = ["sparse", "random", "dense", "tree"]

COLORS = {
    "DFS (basic)":     "#E63946",
    "DFS (optimized)": "#c1121f",
    "BFS (basic)":     "#1D3557",
    "BFS (optimized)": "#457B9D",
}


def _save(name: str):
    path = os.path.join(OUTPUT_DIR, name)
    plt.savefig(path, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"Saved: {path}")


# ─────────────────────────────────────────────────────────────────────────────

def plot_time_by_graph_type(results: dict):
    """2×2 grid: execution time for all 4 graph types."""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    axes = axes.flatten()
    for idx, gt in enumerate(GRAPH_TYPES):
        ax = axes[idx]
        r  = results[gt]
        ax.plot(r["sizes"], r["dfs_time"],     "o-",  color=COLORS["DFS (basic)"],     label="DFS (basic)",     lw=2)
        ax.plot(r["sizes"], r["dfs_opt_time"], "s--", color=COLORS["DFS (optimized)"], label="DFS (optimized)", lw=2)
        ax.plot(r["sizes"], r["bfs_time"],     "^-",  color=COLORS["BFS (basic)"],     label="BFS (basic)",     lw=2)
        ax.plot(r["sizes"], r["bfs_opt_time"], "D--", color=COLORS["BFS (optimized)"], label="BFS (optimized)", lw=2)
        ax.set_title(f"{gt.capitalize()} Graph", fontsize=13, fontweight="bold")
        ax.set_xlabel("Number of vertices (n)")
        ax.set_ylabel("Execution time (ms)")
        ax.legend(fontsize=8)
        ax.grid(True, alpha=0.3)
    plt.suptitle("DFS vs BFS – Execution Time by Graph Type",
                 fontsize=15, fontweight="bold", y=1.01)
    plt.tight_layout()
    _save("time_by_graph_type.png")


def plot_random_comparison(results: dict):
    """Single-panel time comparison on random graphs."""
    r = results["random"]
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(r["sizes"], r["dfs_time"],     "o-",  color=COLORS["DFS (basic)"],     label="DFS (basic)",     lw=2.5, ms=7)
    ax.plot(r["sizes"], r["dfs_opt_time"], "s--", color=COLORS["DFS (optimized)"], label="DFS (optimized)", lw=2.5, ms=7)
    ax.plot(r["sizes"], r["bfs_time"],     "^-",  color=COLORS["BFS (basic)"],     label="BFS (basic)",     lw=2.5, ms=7)
    ax.plot(r["sizes"], r["bfs_opt_time"], "D--", color=COLORS["BFS (optimized)"], label="BFS (optimized)", lw=2.5, ms=7)
    ax.set_title("DFS vs BFS – Random Graph (edge prob 0.3)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Number of vertices (n)", fontsize=12)
    ax.set_ylabel("Execution time (ms)",    fontsize=12)
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    _save("time_random.png")


def plot_log_scale(results: dict):
    """Log-scale time chart on random graph."""
    r = results["random"]
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.semilogy(r["sizes"], r["dfs_time"],     "o-",  color=COLORS["DFS (basic)"],     label="DFS (basic)",     lw=2.5)
    ax.semilogy(r["sizes"], r["dfs_opt_time"], "s--", color=COLORS["DFS (optimized)"], label="DFS (optimized)", lw=2.5)
    ax.semilogy(r["sizes"], r["bfs_time"],     "^-",  color=COLORS["BFS (basic)"],     label="BFS (basic)",     lw=2.5)
    ax.semilogy(r["sizes"], r["bfs_opt_time"], "D--", color=COLORS["BFS (optimized)"], label="BFS (optimized)", lw=2.5)
    ax.set_title("DFS vs BFS – Logarithmic Scale (Random Graph)", fontsize=14, fontweight="bold")
    ax.set_xlabel("Number of vertices (n)", fontsize=12)
    ax.set_ylabel("Execution time (ms) [log scale]", fontsize=12)
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3, which="both")
    plt.tight_layout()
    _save("time_log_scale.png")


def plot_nodes_visited(results: dict):
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    for ax, gt in zip(axes, ["sparse", "dense"]):
        r = results[gt]
        ax.plot(r["sizes"], r["dfs_nodes"], "o-", color=COLORS["DFS (basic)"], label="DFS", lw=2.5)
        ax.plot(r["sizes"], r["bfs_nodes"], "^-", color=COLORS["BFS (basic)"], label="BFS", lw=2.5)
        ax.set_title(f"Nodes Visited – {gt.capitalize()} Graph", fontsize=13, fontweight="bold")
        ax.set_xlabel("Number of vertices (n)")
        ax.set_ylabel("Nodes visited")
        ax.legend()
        ax.grid(True, alpha=0.3)
    plt.tight_layout()
    _save("nodes_visited.png")


def plot_edges_traversed(results: dict):
    r = results["random"]
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(r["sizes"], r["dfs_edges"], "o-", color=COLORS["DFS (basic)"], label="DFS", lw=2.5)
    ax.plot(r["sizes"], r["bfs_edges"], "^-", color=COLORS["BFS (basic)"], label="BFS", lw=2.5)
    ax.set_title("Edges Traversed – Random Graph", fontsize=14, fontweight="bold")
    ax.set_xlabel("Number of vertices (n)", fontsize=12)
    ax.set_ylabel("Edge traversals",        fontsize=12)
    ax.legend(fontsize=11)
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    _save("edges_traversed.png")


def plot_heatmap(results: dict):
    algos = ["DFS (basic)", "DFS (optimized)", "BFS (basic)", "BFS (optimized)"]
    keys  = ["dfs_time",    "dfs_opt_time",    "bfs_time",    "bfs_opt_time"]
    data  = np.zeros((len(algos), len(GRAPH_TYPES)))
    for j, gt in enumerate(GRAPH_TYPES):
        for i, key in enumerate(keys):
            data[i, j] = results[gt][key][-1]

    fig, ax = plt.subplots(figsize=(10, 5))
    im = ax.imshow(data, cmap="YlOrRd", aspect="auto")
    ax.set_xticks(range(len(GRAPH_TYPES)))
    ax.set_xticklabels([g.capitalize() for g in GRAPH_TYPES], fontsize=11)
    ax.set_yticks(range(len(algos)))
    ax.set_yticklabels(algos, fontsize=11)
    plt.colorbar(im, ax=ax, label="Time (ms)")
    for i in range(len(algos)):
        for j in range(len(GRAPH_TYPES)):
            colour = "white" if data[i, j] > data.max() * 0.6 else "black"
            ax.text(j, i, f"{data[i, j]:.2f}", ha="center", va="center",
                    fontsize=9, color=colour)
    n_largest = results["random"]["sizes"][-1]
    ax.set_title(f"Execution Time Heatmap (n={n_largest})", fontsize=13, fontweight="bold")
    plt.tight_layout()
    _save("heatmap.png")


def plot_bar_comparison(results: dict):
    algos  = ["DFS (basic)", "DFS (opt.)", "BFS (basic)", "BFS (opt.)"]
    keys   = ["dfs_time", "dfs_opt_time", "bfs_time", "bfs_opt_time"]
    colors = [COLORS["DFS (basic)"], COLORS["DFS (optimized)"],
              COLORS["BFS (basic)"], COLORS["BFS (optimized)"]]
    x     = np.arange(len(GRAPH_TYPES))
    width = 0.18
    fig, ax = plt.subplots(figsize=(12, 6))
    for i, (algo, key, c) in enumerate(zip(algos, keys, colors)):
        vals = [results[gt][key][-1] for gt in GRAPH_TYPES]
        ax.bar(x + i * width, vals, width, label=algo, color=c)
    n_largest = results["random"]["sizes"][-1]
    ax.set_xlabel("Graph Type",          fontsize=12)
    ax.set_ylabel("Execution time (ms)", fontsize=12)
    ax.set_title(f"Bar Comparison – All Graph Types (n={n_largest})",
                 fontsize=13, fontweight="bold")
    ax.set_xticks(x + width * 1.5)
    ax.set_xticklabels([g.capitalize() for g in GRAPH_TYPES])
    ax.legend()
    ax.grid(True, axis="y", alpha=0.3)
    plt.tight_layout()
    _save("bar_comparison.png")


def plot_comprehensive_grid(results: dict):
    fig, axes = plt.subplots(2, 4, figsize=(20, 10))
    for col, gt in enumerate(GRAPH_TYPES):
        r = results[gt]
        ax = axes[0, col]
        ax.plot(r["sizes"], r["dfs_time"], "o-", color=COLORS["DFS (basic)"], label="DFS", lw=2)
        ax.plot(r["sizes"], r["bfs_time"], "^-", color=COLORS["BFS (basic)"], label="BFS", lw=2)
        ax.set_title(gt.capitalize(), fontsize=11, fontweight="bold")
        if col == 0:
            ax.set_ylabel("Execution time (ms)", fontsize=10)
        ax.legend(fontsize=8)
        ax.grid(True, alpha=0.3)

        ax = axes[1, col]
        ax.plot(r["sizes"], r["dfs_nodes"], "o-", color=COLORS["DFS (basic)"], label="DFS", lw=2)
        ax.plot(r["sizes"], r["bfs_nodes"], "^-", color=COLORS["BFS (basic)"], label="BFS", lw=2)
        ax.set_xlabel("Vertices (n)")
        if col == 0:
            ax.set_ylabel("Nodes visited", fontsize=10)
        ax.legend(fontsize=8)
        ax.grid(True, alpha=0.3)

    fig.suptitle("Comprehensive DFS vs BFS Analysis", fontsize=15, fontweight="bold")
    plt.tight_layout()
    _save("comprehensive_grid.png")


def plot_dfs_speedup(results: dict):
    """
    DFS speedup: shows iterative is faster on dense/random, ~equal on sparse/tree.
    """
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    # Left: speedup by graph type at largest n
    speedups_by_type = []
    for gt in GRAPH_TYPES:
        r  = results[gt]
        sp = [b / o if o > 0 else 1.0
              for b, o in zip(r["dfs_time"], r["dfs_opt_time"])]
        speedups_by_type.append(sp)

    ax = axes[0]
    for sp, gt in zip(speedups_by_type, GRAPH_TYPES):
        ax.plot(results[gt]["sizes"], sp, "o-", lw=2, label=gt.capitalize())
    ax.axhline(1.0, color="gray", linestyle="--", alpha=0.7, label="No change")
    ax.set_title("DFS Speedup (Basic / Optimized) by Graph Type",
                 fontsize=12, fontweight="bold")
    ax.set_xlabel("Number of vertices (n)")
    ax.set_ylabel("Speedup factor  (>1 = optimized is faster)")
    ax.legend()
    ax.grid(True, alpha=0.3)

    # Right: absolute times for random graph only
    r  = results["random"]
    ax = axes[1]
    ax.plot(r["sizes"], r["dfs_time"],     "o-",  color=COLORS["DFS (basic)"],
            label="DFS basic (recursive)",     lw=2.5, ms=7)
    ax.plot(r["sizes"], r["dfs_opt_time"], "s--", color=COLORS["DFS (optimized)"],
            label="DFS opt (iterative, fixed)", lw=2.5, ms=7)
    ax.set_title("DFS Basic vs Optimized – Random Graph", fontsize=12, fontweight="bold")
    ax.set_xlabel("Number of vertices (n)")
    ax.set_ylabel("Execution time (ms)")
    ax.legend()
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    _save("dfs_speedup.png")


def plot_bfs_speedup(results: dict):
    """
    BFS speedup: shows level-BFS wins on sparse/tree, neutral on dense.
    Panel annotation explains WHY this is expected, not a bug.
    """
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    # Left: speedup curves per graph type
    ax = axes[0]
    for gt in GRAPH_TYPES:
        r  = results[gt]
        sp = [b / o if o > 0 else 1.0
              for b, o in zip(r["bfs_time"], r["bfs_opt_time"])]
        ax.plot(r["sizes"], sp, "o-", lw=2, label=gt.capitalize())
    ax.axhline(1.0, color="gray", linestyle="--", alpha=0.7, label="No change")
    ax.set_title("BFS Speedup (Basic / Optimized) by Graph Type",
                 fontsize=12, fontweight="bold")
    ax.set_xlabel("Number of vertices (n)")
    ax.set_ylabel("Speedup factor  (>1 = optimized is faster)")
    ax.legend()
    ax.grid(True, alpha=0.3)
    ax.text(0.02, 0.97,
            "Sparse/Tree: many BFS levels → overhead savings compound\n"
            "Dense/Random: graph explored in 2-3 levels → O(E) dominates,\n"
            "overhead savings negligible",
            transform=ax.transAxes, fontsize=8, va="top",
            bbox=dict(boxstyle="round,pad=0.3", fc="lightyellow", ec="gray", alpha=0.8))

    # Right: sparse vs dense absolute times
    ax = axes[1]
    for gt, ls in [("sparse", "-"), ("dense", "--")]:
        r = results[gt]
        ax.plot(r["sizes"], r["bfs_time"],     f"o{ls}",
                color=COLORS["BFS (basic)"],
                label=f"BFS basic ({gt})",     lw=2,   alpha=0.7 if gt=="dense" else 1.0)
        ax.plot(r["sizes"], r["bfs_opt_time"], f"D{ls}",
                color=COLORS["BFS (optimized)"],
                label=f"BFS opt ({gt})",       lw=2,   alpha=0.7 if gt=="dense" else 1.0)
    ax.set_title("BFS Basic vs Optimized – Sparse and Dense", fontsize=12, fontweight="bold")
    ax.set_xlabel("Number of vertices (n)")
    ax.set_ylabel("Execution time (ms)")
    ax.legend(fontsize=9)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    _save("bfs_speedup.png")


def generate_all(results: dict):
    print("\nGenerating plots …")
    plot_time_by_graph_type(results)
    plot_random_comparison(results)
    plot_log_scale(results)
    plot_nodes_visited(results)
    plot_edges_traversed(results)
    plot_heatmap(results)
    plot_bar_comparison(results)
    plot_comprehensive_grid(results)
    plot_dfs_speedup(results)
    plot_bfs_speedup(results)
    print("All plots saved.")
