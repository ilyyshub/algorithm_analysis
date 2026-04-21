import random
from collections import defaultdict

def _add_edge(adj, edges, edge_set, u, v, w):
    """Adds an undirected edge to the adjacency list and edge list."""
    adj[u].append((v, w))
    adj[v].append((u, w))
    edges.append((w, u, v))
    edge_set.add((min(u, v), max(u, v)))

def _spanning_tree(n, weight_range, adj, edges, edge_set):
    """Builds a random spanning tree over vertices 0 to n-1 to ensure connectivity."""
    nodes = list(range(n))
    random.shuffle(nodes)
    for i in range(1, n):
        u = nodes[i]
        v = nodes[random.randint(0, i - 1)]
        w = random.randint(*weight_range)
        _add_edge(adj, edges, edge_set, u, v, w)

def generate_sparse(n: int, weight_range=(1, 20), seed=None):
    """
    Generates a sparse connected graph.
    Returns the adjacency list, edge list, and number of vertices.
    """
    if seed is not None:
        random.seed(seed)

    adj = defaultdict(list)
    edges = []
    edge_set = set()

    _spanning_tree(n, weight_range, adj, edges, edge_set)

    extra = max(1, n // 2)
    added = 0
    attempts = 0
    while added < extra and attempts < extra * 10:
        u = random.randint(0, n - 1)
        v = random.randint(0, n - 1)
        key = (min(u, v), max(u, v))
        if u != v and key not in edge_set:
            w = random.randint(*weight_range)
            _add_edge(adj, edges, edge_set, u, v, w)
            added += 1
        attempts += 1

    return dict(adj), edges, n

def generate_dense(n: int, weight_range=(1, 20), seed=None):
    """
    Generates a dense connected graph.
    Returns the adjacency list, edge list, and number of vertices.
    """
    if seed is not None:
        random.seed(seed)

    adj = defaultdict(list)
    edges = []
    edge_set = set()

    _spanning_tree(n, weight_range, adj, edges, edge_set)

    for u in range(n):
        for v in range(u + 1, n):
            key = (u, v)
            if key not in edge_set and random.random() < 0.70:
                w = random.randint(*weight_range)
                _add_edge(adj, edges, edge_set, u, v, w)

    return dict(adj), edges, n
