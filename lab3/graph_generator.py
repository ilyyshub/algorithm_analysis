# Utility for generating adjacency-list graphs of various types.
# Used by the DFS/BFS empirical analysis

import random
from typing import Dict, List

def generate_graph(n: int,
                   edge_prob: float = 0.3,
                   graph_type: str = "random") -> Dict[int, List[int]]:

    #Return an undirected graph as an adjacency list with vertices 0 .. n-1.

    adj: Dict[int, List[int]] = {i: [] for i in range(n)}

    if graph_type == "random":
        # Erdos–Renyi G(n, p)
        for u in range(n):
            for v in range(u + 1, n):
                if random.random() < edge_prob:
                    adj[u].append(v)
                    adj[v].append(u)

    elif graph_type == "sparse":
        # Tree-like: each node connects to exactly one earlier node
        for u in range(1, n):
            v = random.randint(0, u - 1)
            adj[u].append(v)
            adj[v].append(u)

    elif graph_type == "dense":
        # High-connectivity random graph
        for u in range(n):
            for v in range(u + 1, n):
                if random.random() < 0.7:
                    adj[u].append(v)
                    adj[v].append(u)

    elif graph_type == "tree":
        # Binary-tree-like: parent of node u is (u-1)//2
        for u in range(1, n):
            v = (u - 1) // 2
            adj[u].append(v)
            adj[v].append(u)

    elif graph_type == "complete":
        for u in range(n):
            for v in range(n):
                if u != v:
                    adj[u].append(v)

    else:
        raise ValueError(f"Unknown graph_type: {graph_type!r}")

    return adj
