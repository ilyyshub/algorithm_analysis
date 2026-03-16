import random
import math
from typing import Dict, List, Any


# ─── internal helpers ─────────────────────────────────────────────────────────

def _empty(n: int) -> Dict[int, List]:
    return {i: [] for i in range(n)}


def _add_undirected(adj, u, v):
    adj[u].append(v)
    adj[v].append(u)


def _add_directed(adj, u, v):
    adj[u].append(v)


def _add_undirected_w(adj, u, v, w):
    adj[u].append((v, w))
    adj[v].append((u, w))


def _make(adj, directed, weighted, n, name, category):
    return dict(adj=adj, directed=directed, weighted=weighted,
                n=n, name=name, category=category)


# ═══════════════════════════════════════════════════════════════════════════════
# 1. SIMPLE GRAPH  (Basic Graph Types)
#    Undirected, no loops, no multiple edges. Edge probability 0.3.
# ═══════════════════════════════════════════════════════════════════════════════

def generate_simple(n: int, p: float = 0.3) -> Dict:
    """Erdős–Rényi G(n,p) simple undirected graph."""
    adj = _empty(n)
    for u in range(n):
        for v in range(u + 1, n):
            if random.random() < p:
                _add_undirected(adj, u, v)
    return _make(adj, False, False, n,
                 "Simple Graph G(n,p=0.3)",
                 "1. Basic – Simple Graph")


# ═══════════════════════════════════════════════════════════════════════════════
# 2. DIRECTED GRAPH / DIGRAPH  (Direction-Based)
#    Each edge u→v is one-directional. Edge probability 0.3.
# ═══════════════════════════════════════════════════════════════════════════════

def generate_directed(n: int, p: float = 0.3) -> Dict:
    """Random directed graph; each ordered pair (u,v) added with prob p."""
    adj = _empty(n)
    for u in range(n):
        for v in range(n):
            if u != v and random.random() < p:
                _add_directed(adj, u, v)
    return _make(adj, True, False, n,
                 "Directed Graph (Digraph)",
                 "2. Direction – Directed Graph")


# ═══════════════════════════════════════════════════════════════════════════════
# 3. WEIGHTED GRAPH  (Weight-Based)
#    Undirected; integer weights in [1, 20]. Edge probability 0.3.
#    adj[u] = [(v, weight), ...]
# ═══════════════════════════════════════════════════════════════════════════════

def generate_weighted(n: int, p: float = 0.3) -> Dict:
    """Weighted undirected graph; edges carry integer weights in [1, 20]."""
    adj = _empty(n)
    for u in range(n):
        for v in range(u + 1, n):
            if random.random() < p:
                w = random.randint(1, 20)
                _add_undirected_w(adj, u, v, w)
    return _make(adj, False, True, n,
                 "Weighted Graph (w ∈ [1,20])",
                 "3. Weight – Weighted Graph")


# ═══════════════════════════════════════════════════════════════════════════════
# 4. DISCONNECTED GRAPH  (Connectivity-Based)
#    Built as k ≥ 2 separate Erdős–Rényi components.
#    Traversal must be multi-source to visit all vertices.
# ═══════════════════════════════════════════════════════════════════════════════

def generate_disconnected(n: int, num_components: int = None) -> Dict:
    """
    Disconnected graph: vertices partitioned into ≥2 connected components.
    Default: sqrt(n) components, each of roughly equal size.
    """
    if num_components is None:
        num_components = max(2, int(math.sqrt(n)))
    adj = _empty(n)
    size = n // num_components
    for c in range(num_components):
        start = c * size
        end   = (c + 1) * size if c < num_components - 1 else n
        nodes = list(range(start, end))
        # Connect within component (p=0.4) ensuring connectivity via spanning path
        for i in range(len(nodes) - 1):
            _add_undirected(adj, nodes[i], nodes[i + 1])
        for i in range(len(nodes)):
            for j in range(i + 2, len(nodes)):
                if random.random() < 0.3:
                    _add_undirected(adj, nodes[i], nodes[j])
    return _make(adj, False, False, n,
                 f"Disconnected Graph ({num_components} components)",
                 "4. Connectivity – Disconnected Graph")


# ═══════════════════════════════════════════════════════════════════════════════
# 5. CYCLE GRAPH Cn  (Special Structural)
#    All vertices form a single closed loop.
# ═══════════════════════════════════════════════════════════════════════════════

def generate_cycle(n: int) -> Dict:
    """Cycle graph C_n: vertices 0,1,...,n-1,0."""
    adj = _empty(n)
    for i in range(n):
        _add_undirected(adj, i, (i + 1) % n)
    return _make(adj, False, False, n,
                 f"Cycle Graph C_{n}",
                 "5. Special Structural – Cycle Graph")


# ═══════════════════════════════════════════════════════════════════════════════
# 6. BINARY TREE  (Tree-Based)
#    Complete binary tree: parent of node i is (i-1)//2.
# ═══════════════════════════════════════════════════════════════════════════════

def generate_binary_tree(n: int) -> Dict:
    """Complete binary tree stored as an undirected adjacency list."""
    adj = _empty(n)
    for i in range(1, n):
        parent = (i - 1) // 2
        _add_undirected(adj, i, parent)
    return _make(adj, False, False, n,
                 "Binary Tree",
                 "6. Tree-Based – Binary Tree")


# ═══════════════════════════════════════════════════════════════════════════════
# 7. BIPARTITE GRAPH  (Bipartite)
#    Vertices split into sets A and B; edges only A↔B.
# ═══════════════════════════════════════════════════════════════════════════════

def generate_bipartite(n: int, p: float = 0.4) -> Dict:
    """
    Random bipartite graph.
    Set A = [0 .. n//2), Set B = [n//2 .. n).
    Each pair (a, b) connected with probability p.
    """
    adj = _empty(n)
    half = n // 2
    for a in range(half):
        for b in range(half, n):
            if random.random() < p:
                _add_undirected(adj, a, b)
    return _make(adj, False, False, n,
                 "Bipartite Graph (p=0.4)",
                 "7. Bipartite – Bipartite Graph")


# ═══════════════════════════════════════════════════════════════════════════════
# 8. PLANAR GRAPH  (Planarity-Based)
#    Grid graph: vertices arranged in a √n × √n grid.
#    Grid graphs are planar by construction (Kuratowski's theorem).
# ═══════════════════════════════════════════════════════════════════════════════

def generate_planar(n: int) -> Dict:
    """
    2-D grid graph (rows × cols ≈ n).
    Vertex (r,c) has id r*cols+c; edges to right and down neighbours.
    Grid graphs are planar — they can be drawn with no edge crossings.
    """
    cols = max(1, int(math.ceil(math.sqrt(n))))
    rows = max(1, int(math.ceil(n / cols)))
    actual_n = rows * cols
    adj = _empty(actual_n)
    for r in range(rows):
        for c in range(cols):
            u = r * cols + c
            if c + 1 < cols:
                _add_undirected(adj, u, u + 1)        # right
            if r + 1 < rows:
                _add_undirected(adj, u, u + cols)     # down
    return _make(adj, False, False, actual_n,
                 f"Planar Graph (Grid {rows}×{cols})",
                 "8. Planarity – Planar Graph (Grid)")


# ═══════════════════════════════════════════════════════════════════════════════
# 9. DAG — Directed Acyclic Graph  (Cycle-Based)
#    Edges only go from lower-index to higher-index vertices → acyclic.
# ═══════════════════════════════════════════════════════════════════════════════

def generate_dag(n: int, p: float = 0.3) -> Dict:
    """
    Random DAG: edge u→v exists only when u < v, with probability p.
    This guarantees no cycles (topological order = vertex index order).
    """
    adj = _empty(n)
    for u in range(n):
        for v in range(u + 1, n):
            if random.random() < p:
                _add_directed(adj, u, v)
    return _make(adj, True, False, n,
                 "DAG (Directed Acyclic Graph)",
                 "9. Cycle-Based – DAG")


# ═══════════════════════════════════════════════════════════════════════════════
# 10. COMPLETE GRAPH Kn  (Dense/Sparse + Special Structural)
#     Every vertex connected to every other vertex.
#     Represents maximum density; |E| = n(n-1)/2.
# ═══════════════════════════════════════════════════════════════════════════════

def generate_complete(n: int) -> Dict:
    """Complete graph K_n: every pair of vertices is connected."""
    adj = _empty(n)
    for u in range(n):
        for v in range(u + 1, n):
            _add_undirected(adj, u, v)
    return _make(adj, False, False, n,
                 f"Complete Graph K_{n}",
                 "10. Dense – Complete Graph")


# ═══════════════════════════════════════════════════════════════════════════════
# 11. STAR GRAPH  (Special Named Graphs)
#     One central hub connected to all n-1 leaf vertices.
#     Diameter = 2, every leaf has degree 1, hub has degree n-1.
# ═══════════════════════════════════════════════════════════════════════════════

def generate_star(n: int) -> Dict:
    """
    Star graph S_n: vertex 0 is the hub connected to vertices 1..n-1.
    Interesting for BFS (completes in 2 levels) vs DFS (long chain).
    """
    adj = _empty(n)
    for leaf in range(1, n):
        _add_undirected(adj, 0, leaf)
    return _make(adj, False, False, n,
                 f"Star Graph S_{n}",
                 "11. Special Named – Star Graph")


# ═══════════════════════════════════════════════════════════════════════════════
# Registry — ordered list used by benchmark and plots
# ═══════════════════════════════════════════════════════════════════════════════

GRAPH_GENERATORS = {
    "simple":       generate_simple,
    "directed":     generate_directed,
    "weighted":     generate_weighted,
    "disconnected": generate_disconnected,
    "cycle":        generate_cycle,
    "binary_tree":  generate_binary_tree,
    "bipartite":    generate_bipartite,
    "planar":       generate_planar,
    "dag":          generate_dag,
    "complete":     generate_complete,
    "star":         generate_star,
}

GRAPH_TYPES = list(GRAPH_GENERATORS.keys())


def generate(graph_type: str, n: int, **kwargs) -> Dict:
    """Unified entry point: generate(graph_type, n) → graph dict."""
    if graph_type not in GRAPH_GENERATORS:
        raise ValueError(f"Unknown graph_type {graph_type!r}. "
                         f"Choose from: {GRAPH_TYPES}")
    return GRAPH_GENERATORS[graph_type](n, **kwargs)