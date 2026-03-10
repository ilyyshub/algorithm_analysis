import time
import random
from typing import Dict, List, Tuple

from graph_generator import generate_graph
from dfs import DFS, DFS_Optimized
from bfs import BFS, BFS_Optimized

SIZES:       List[int] = [50, 100, 250, 500, 750, 1000, 1500, 2000]
GRAPH_TYPES: List[str] = ["sparse", "random", "dense", "tree"]
RUNS:        int = 10
RANDOM_SEED: int = 42


def _bench(algo, adj: Dict, start: int, runs: int) -> Tuple[float, int, int]:
    #Return (mean_time_ms, visited_count, edge_count).
    times = []
    for _ in range(runs):
        t0 = time.perf_counter()
        algo.search(adj, start)
        times.append(time.perf_counter() - t0)
    return (sum(times) / len(times)) * 1000, algo.visited_count, algo.edge_count


def run() -> Dict:
    random.seed(RANDOM_SEED)

    dfs     = DFS()
    dfs_opt = DFS_Optimized()
    bfs     = BFS()
    bfs_opt = BFS_Optimized()

    results = {
        gt: {
            "sizes":        SIZES[:],
            "dfs_time":     [], "dfs_opt_time": [],
            "bfs_time":     [], "bfs_opt_time": [],
            "dfs_nodes":    [], "bfs_nodes":    [],
            "dfs_edges":    [], "bfs_edges":    [],
        }
        for gt in GRAPH_TYPES
    }

    for gt in GRAPH_TYPES:
        print(f"\n── Graph type: {gt} ──")
        for n in SIZES:
            adj = generate_graph(n, graph_type=gt)

            t, nv, ne = _bench(dfs,     adj, 0, RUNS)
            results[gt]["dfs_time"].append(t)
            results[gt]["dfs_nodes"].append(nv)
            results[gt]["dfs_edges"].append(ne)

            t, _, _ = _bench(dfs_opt, adj, 0, RUNS)
            results[gt]["dfs_opt_time"].append(t)

            t, nv, ne = _bench(bfs,     adj, 0, RUNS)
            results[gt]["bfs_time"].append(t)
            results[gt]["bfs_nodes"].append(nv)
            results[gt]["bfs_edges"].append(ne)

            t, _, _ = _bench(bfs_opt, adj, 0, RUNS)
            results[gt]["bfs_opt_time"].append(t)

            print(f"  n={n:4d}  "
                  f"DFS={results[gt]['dfs_time'][-1]:7.3f}ms "
                  f"DFS_opt={results[gt]['dfs_opt_time'][-1]:7.3f}ms  "
                  f"BFS={results[gt]['bfs_time'][-1]:7.3f}ms "
                  f"BFS_opt={results[gt]['bfs_opt_time'][-1]:7.3f}ms")

    return results


if __name__ == "__main__":
    run()
