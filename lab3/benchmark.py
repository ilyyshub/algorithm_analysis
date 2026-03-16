import time
import random
from typing import Dict, List, Tuple

from graph_generator import generate, GRAPH_TYPES
from dfs import DFS, DFS_Optimized
from bfs import BFS, BFS_Optimized

SIZES:       List[int] = [50, 100, 250, 500, 750, 1000, 1500, 2000]
RUNS:        int = 10
RANDOM_SEED: int = 42

# Complete graph is O(n²) in edges — limit size to avoid minutes of runtime
COMPLETE_MAX_N = 500


def _bench(algo, graph: Dict, runs: int) -> Tuple[float, int, int, int]:
    #Return (mean_ms, visited_count, edge_count, components).
    times = []
    for _ in range(runs):
        t0 = time.perf_counter()
        algo.search(graph)
        times.append(time.perf_counter() - t0)
    return (
        (sum(times) / len(times)) * 1000,
        algo.visited_count,
        algo.edge_count,
        getattr(algo, "components", 1),
    )


def run() -> Dict:
    random.seed(RANDOM_SEED)

    dfs     = DFS()
    dfs_opt = DFS_Optimized()
    bfs     = BFS()
    bfs_opt = BFS_Optimized()

    results: Dict[str, Dict] = {}

    for gt in GRAPH_TYPES:
        print(f"\n── {gt} ──")
        sizes_used = []
        r = dict(
            sizes=[], name="", category="",
            dfs_time=[], dfs_opt_time=[],
            bfs_time=[], bfs_opt_time=[],
            dfs_nodes=[], bfs_nodes=[],
            dfs_edges=[], bfs_edges=[],
            components=[],
        )

        for n in SIZES:
            # Complete graph blows up at large n — cap it
            if gt == "complete" and n > COMPLETE_MAX_N:
                continue

            graph = generate(gt, n)
            r["name"]     = graph["name"]
            r["category"] = graph["category"]
            actual_n      = graph["n"]     # planar may differ slightly
            r["sizes"].append(actual_n)

            t, nv, ne, comp = _bench(dfs,     graph, RUNS)
            r["dfs_time"].append(t);   r["dfs_nodes"].append(nv)
            r["dfs_edges"].append(ne); r["components"].append(comp)

            t, _, _, _ = _bench(dfs_opt, graph, RUNS)
            r["dfs_opt_time"].append(t)

            t, nv, ne, _ = _bench(bfs,     graph, RUNS)
            r["bfs_time"].append(t);   r["bfs_nodes"].append(nv)
            r["bfs_edges"].append(ne)

            t, _, _, _ = _bench(bfs_opt, graph, RUNS)
            r["bfs_opt_time"].append(t)

            print(f"  n={actual_n:4d}  "
                  f"DFS={r['dfs_time'][-1]:7.3f}ms  "
                  f"DFS_opt={r['dfs_opt_time'][-1]:7.3f}ms  "
                  f"BFS={r['bfs_time'][-1]:7.3f}ms  "
                  f"BFS_opt={r['bfs_opt_time'][-1]:7.3f}ms  "
                  f"comp={comp}")

        results[gt] = r

    return results


if __name__ == "__main__":
    run()