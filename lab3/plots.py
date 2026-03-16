import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUTPUT_DIR = "."

from graph_generator import GRAPH_TYPES

C = {
    "DFS (basic)":     "#E63946",
    "DFS (optimized)": "#c1121f",
    "BFS (basic)":     "#1D3557",
    "BFS (optimized)": "#457B9D",
}

# Short display labels for axes / legends
SHORT = {
    "simple":       "Simple",
    "directed":     "Directed",
    "weighted":     "Weighted",
    "disconnected": "Disconnected",
    "cycle":        "Cycle",
    "binary_tree":  "Bin.Tree",
    "bipartite":    "Bipartite",
    "planar":       "Planar",
    "dag":          "DAG",
    "complete":     "Complete",
    "star":         "Star",
}


def _save(name):
    p = os.path.join(OUTPUT_DIR, name)
    plt.savefig(p, dpi=150, bbox_inches="tight")
    plt.close()
    print(f"Saved: {p}")


# ─── 1. Individual time plots: one panel per graph type ───────────────────────

def plot_all_individual(results):
    """4-column grid; each cell = one graph type, all 4 algorithms."""
    n_types = len(GRAPH_TYPES)
    cols = 4
    rows = int(np.ceil(n_types / cols))
    fig, axes = plt.subplots(rows, cols, figsize=(cols * 5, rows * 4))
    axes = axes.flatten()

    for idx, gt in enumerate(GRAPH_TYPES):
        ax = axes[idx]
        r  = results[gt]
        ax.plot(r["sizes"], r["dfs_time"],     "o-",  color=C["DFS (basic)"],     label="DFS basic",  lw=2)
        ax.plot(r["sizes"], r["dfs_opt_time"], "s--", color=C["DFS (optimized)"], label="DFS opt",    lw=2)
        ax.plot(r["sizes"], r["bfs_time"],     "^-",  color=C["BFS (basic)"],     label="BFS basic",  lw=2)
        ax.plot(r["sizes"], r["bfs_opt_time"], "D--", color=C["BFS (optimized)"], label="BFS opt",    lw=2)
        ax.set_title(r["category"].split("–")[-1].strip(), fontsize=9, fontweight="bold")
        ax.set_xlabel("n", fontsize=8)
        ax.set_ylabel("ms", fontsize=8)
        ax.legend(fontsize=6)
        ax.tick_params(labelsize=7)
        ax.grid(True, alpha=0.3)

    # Hide unused panels
    for idx in range(n_types, len(axes)):
        axes[idx].set_visible(False)

    fig.suptitle("DFS vs BFS — Execution Time Across All Graph Types",
                 fontsize=14, fontweight="bold")
    plt.tight_layout()
    _save("time_all_graphs.png")


# ─── 2. DFS basic vs DFS opt — all graph types overlay ───────────────────────

def plot_dfs_comparison(results):
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))

    ax = axes[0]
    for gt in GRAPH_TYPES:
        r = results[gt]
        ax.plot(r["sizes"], r["dfs_time"], "o-", lw=1.8, label=SHORT[gt])
    ax.set_title("DFS Basic — All Graph Types", fontsize=12, fontweight="bold")
    ax.set_xlabel("n"); ax.set_ylabel("Time (ms)")
    ax.legend(fontsize=7, ncol=2); ax.grid(True, alpha=0.3)

    ax = axes[1]
    for gt in GRAPH_TYPES:
        r = results[gt]
        sp = [b / o if o > 0 else 1 for b, o in zip(r["dfs_time"], r["dfs_opt_time"])]
        ax.plot(r["sizes"], sp, "o-", lw=1.8, label=SHORT[gt])
    ax.axhline(1.0, color="gray", ls="--", alpha=0.6, label="No change")
    ax.set_title("DFS Speedup (Basic / Optimized) — All Graph Types",
                 fontsize=12, fontweight="bold")
    ax.set_xlabel("n"); ax.set_ylabel("Speedup factor (>1 = opt is faster)")
    ax.legend(fontsize=7, ncol=2); ax.grid(True, alpha=0.3)

    plt.tight_layout()
    _save("dfs_speedup_all.png")


# ─── 3. BFS basic vs BFS opt — all graph types overlay ───────────────────────

def plot_bfs_comparison(results):
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))

    ax = axes[0]
    for gt in GRAPH_TYPES:
        r = results[gt]
        ax.plot(r["sizes"], r["bfs_time"], "o-", lw=1.8, label=SHORT[gt])
    ax.set_title("BFS Basic — All Graph Types", fontsize=12, fontweight="bold")
    ax.set_xlabel("n"); ax.set_ylabel("Time (ms)")
    ax.legend(fontsize=7, ncol=2); ax.grid(True, alpha=0.3)

    ax = axes[1]
    for gt in GRAPH_TYPES:
        r = results[gt]
        sp = [b / o if o > 0 else 1 for b, o in zip(r["bfs_time"], r["bfs_opt_time"])]
        ax.plot(r["sizes"], sp, "o-", lw=1.8, label=SHORT[gt])
    ax.axhline(1.0, color="gray", ls="--", alpha=0.6, label="No change")
    ax.set_title("BFS Speedup (Basic / Optimized) — All Graph Types",
                 fontsize=12, fontweight="bold")
    ax.set_xlabel("n"); ax.set_ylabel("Speedup factor (>1 = opt is faster)")
    ax.legend(fontsize=7, ncol=2); ax.grid(True, alpha=0.3)

    plt.tight_layout()
    _save("bfs_speedup_all.png")


# ─── 4. DFS vs BFS head-to-head — all graph types overlay ────────────────────

def plot_dfs_vs_bfs(results):
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))

    ax = axes[0]
    for gt in GRAPH_TYPES:
        r = results[gt]
        ratio = [d / b if b > 0 else 1 for d, b in zip(r["dfs_time"], r["bfs_time"])]
        ax.plot(r["sizes"], ratio, "o-", lw=1.8, label=SHORT[gt])
    ax.axhline(1.0, color="gray", ls="--", alpha=0.6, label="Equal")
    ax.set_title("DFS/BFS Time Ratio (>1 means BFS faster)", fontsize=12, fontweight="bold")
    ax.set_xlabel("n"); ax.set_ylabel("DFS time / BFS time")
    ax.legend(fontsize=7, ncol=2); ax.grid(True, alpha=0.3)

    ax = axes[1]
    # Nodes visited (should be equal for connected, < n for directed/DAG from single source)
    for gt in GRAPH_TYPES:
        r = results[gt]
        ax.plot(r["sizes"], r["dfs_nodes"], "o-", lw=1.8, label=SHORT[gt])
    ax.set_title("Nodes Visited by DFS — All Graph Types", fontsize=12, fontweight="bold")
    ax.set_xlabel("n"); ax.set_ylabel("Nodes visited")
    ax.legend(fontsize=7, ncol=2); ax.grid(True, alpha=0.3)

    plt.tight_layout()
    _save("dfs_vs_bfs_ratio.png")


# ─── 5. Edges traversed ───────────────────────────────────────────────────────

def plot_edges(results):
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))

    for ax, key, title in [
        (axes[0], "dfs_edges", "Edge Traversals — DFS Basic"),
        (axes[1], "bfs_edges", "Edge Traversals — BFS Basic"),
    ]:
        for gt in GRAPH_TYPES:
            r = results[gt]
            ax.plot(r["sizes"], r[key], "o-", lw=1.8, label=SHORT[gt])
        ax.set_title(title, fontsize=12, fontweight="bold")
        ax.set_xlabel("n"); ax.set_ylabel("Edge traversals")
        ax.legend(fontsize=7, ncol=2); ax.grid(True, alpha=0.3)

    plt.tight_layout()
    _save("edges_all_graphs.png")


# ─── 6. Heatmap at largest n ──────────────────────────────────────────────────

def plot_heatmap(results):
    algos = ["DFS basic", "DFS opt", "BFS basic", "BFS opt"]
    keys  = ["dfs_time",  "dfs_opt_time", "bfs_time", "bfs_opt_time"]

    data = np.zeros((len(algos), len(GRAPH_TYPES)))
    for j, gt in enumerate(GRAPH_TYPES):
        r = results[gt]
        for i, key in enumerate(keys):
            data[i, j] = r[key][-1] if r[key] else 0

    fig, ax = plt.subplots(figsize=(16, 5))
    im = ax.imshow(data, cmap="YlOrRd", aspect="auto")
    ax.set_xticks(range(len(GRAPH_TYPES)))
    ax.set_xticklabels([SHORT[gt] for gt in GRAPH_TYPES], fontsize=10, rotation=30, ha="right")
    ax.set_yticks(range(len(algos)))
    ax.set_yticklabels(algos, fontsize=11)
    plt.colorbar(im, ax=ax, label="Time (ms)")
    for i in range(len(algos)):
        for j in range(len(GRAPH_TYPES)):
            c = "white" if data[i, j] > data.max() * 0.55 else "black"
            ax.text(j, i, f"{data[i, j]:.1f}", ha="center", va="center",
                    fontsize=8, color=c)
    ax.set_title("Execution Time Heatmap — Largest Tested n per Graph Type",
                 fontsize=13, fontweight="bold")
    plt.tight_layout()
    _save("heatmap_all.png")


# ─── 7. Log-scale time — selected graph types ─────────────────────────────────

def plot_log_scale(results):
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    focus_sparse = ["simple", "cycle", "binary_tree", "bipartite", "planar", "star", "disconnected"]
    focus_dense  = ["directed", "weighted", "dag", "complete"]

    for ax, focus, title in [
        (axes[0], focus_sparse, "Log-Scale: Sparse/Structural Graph Types"),
        (axes[1], focus_dense,  "Log-Scale: Dense/Directed Graph Types"),
    ]:
        for gt in focus:
            if gt not in results:
                continue
            r = results[gt]
            ax.semilogy(r["sizes"], r["dfs_time"], "o-",  lw=1.8, label=f"DFS {SHORT[gt]}")
            ax.semilogy(r["sizes"], r["bfs_time"], "^--", lw=1.5, alpha=0.7, label=f"BFS {SHORT[gt]}")
        ax.set_title(title, fontsize=11, fontweight="bold")
        ax.set_xlabel("n"); ax.set_ylabel("Time (ms) [log]")
        ax.legend(fontsize=6, ncol=2); ax.grid(True, alpha=0.3, which="both")

    plt.tight_layout()
    _save("time_log_scale.png")


# ─── 8. Bar chart at largest n ────────────────────────────────────────────────

def plot_bar(results):
    labels = [SHORT[gt] for gt in GRAPH_TYPES]
    dfs_v  = [results[gt]["dfs_time"][-1]     if results[gt]["dfs_time"]     else 0 for gt in GRAPH_TYPES]
    dfo_v  = [results[gt]["dfs_opt_time"][-1] if results[gt]["dfs_opt_time"] else 0 for gt in GRAPH_TYPES]
    bfs_v  = [results[gt]["bfs_time"][-1]     if results[gt]["bfs_time"]     else 0 for gt in GRAPH_TYPES]
    bfo_v  = [results[gt]["bfs_opt_time"][-1] if results[gt]["bfs_opt_time"] else 0 for gt in GRAPH_TYPES]

    x = np.arange(len(GRAPH_TYPES))
    w = 0.2
    fig, ax = plt.subplots(figsize=(18, 6))
    ax.bar(x - 1.5*w, dfs_v, w, label="DFS basic",  color=C["DFS (basic)"])
    ax.bar(x - 0.5*w, dfo_v, w, label="DFS opt",    color=C["DFS (optimized)"])
    ax.bar(x + 0.5*w, bfs_v, w, label="BFS basic",  color=C["BFS (basic)"])
    ax.bar(x + 1.5*w, bfo_v, w, label="BFS opt",    color=C["BFS (optimized)"])
    ax.set_xticks(x); ax.set_xticklabels(labels, rotation=30, ha="right", fontsize=9)
    ax.set_ylabel("Execution time (ms)"); ax.set_xlabel("Graph Type")
    ax.set_title("Performance at Largest Tested n — All Graph Types",
                 fontsize=13, fontweight="bold")
    ax.legend(); ax.grid(True, axis="y", alpha=0.3)
    plt.tight_layout()
    _save("bar_all_graphs.png")


# ─── 9. Components discovered (disconnected graph focus) ──────────────────────

def plot_components(results):
    gt = "disconnected"
    r  = results[gt]
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(r["sizes"], r["components"], "o-", color=C["DFS (basic)"], lw=2.5, ms=7)
    ax.set_title("Components Discovered — Disconnected Graph (DFS multi-source)",
                 fontsize=12, fontweight="bold")
    ax.set_xlabel("Number of vertices (n)")
    ax.set_ylabel("Connected components found")
    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    _save("components_disconnected.png")


# ─── master caller ────────────────────────────────────────────────────────────

def generate_all(results):
    print("\nGenerating plots …")
    plot_all_individual(results)
    plot_dfs_comparison(results)
    plot_bfs_comparison(results)
    plot_dfs_vs_bfs(results)
    plot_edges(results)
    plot_heatmap(results)
    plot_log_scale(results)
    plot_bar(results)
    plot_components(results)
    print("All plots saved.")