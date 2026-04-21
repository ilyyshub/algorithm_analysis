import heapq
import math

from union_find import UnionFind

def prim(adj: dict, n: int):
    """
    Prim's Minimum Spanning Tree algorithm using a binary min-heap.
    Returns the edges of the MST and the total weight.
    """
    if n == 0:
        return [], 0

    in_mst = [False] * n
    key = [math.inf] * n
    parent = [-1] * n
    key[0] = 0

    heap = [(0, 0)]
    mst_edges = []
    total_weight = 0

    while heap:
        cost, u = heapq.heappop(heap)

        if in_mst[u]:
            continue

        in_mst[u] = True
        total_weight += cost
        if parent[u] != -1:
            mst_edges.append((cost, parent[u], u))

        for v, w in adj.get(u, []):
            if not in_mst[v] and w < key[v]:
                key[v] = w
                parent[v] = u
                heapq.heappush(heap, (w, v))

    return mst_edges, total_weight

def kruskal(edges: list, n: int):
    """
    Kruskal's Minimum Spanning Tree algorithm using Union-Find for cycle detection.
    Returns the edges of the MST and the total weight.
    """
    sorted_edges = sorted(edges)
    uf = UnionFind(n)
    mst_edges = []
    total_weight = 0

    for w, u, v in sorted_edges:
        if uf.union(u, v):
            mst_edges.append((w, u, v))
            total_weight += w
            if len(mst_edges) == n - 1:
                break

    return mst_edges, total_weight
