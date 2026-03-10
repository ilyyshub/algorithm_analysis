import sys
from typing import Dict, List

sys.setrecursionlimit(100_000)


# ─────────────────────────────────────────────────────────────────────────────
# Basic DFS – recursive
# ─────────────────────────────────────────────────────────────────────────────

class DFS:
    """
    Recursive Depth First Search.

    The visited check happens immediately before each recursive call, so only
    unvisited nodes are ever entered.  Clean and direct, but subject to
    Python's recursion limit on very deep graphs and pays per-call overhead
    for Python stack frame allocation.
    """

    def __init__(self):
        self.reset()

    def reset(self):
        self.visited_count: int = 0
        self.edge_count: int    = 0
        self.max_depth: int     = 0
        self._depth: int        = 0

    def search(self, adj: Dict[int, List[int]], start: int) -> List[int]:
        """Perform DFS from *start* and return vertices in visit order."""
        self.reset()
        visited: set       = set()
        order:   List[int] = []
        self._dfs(adj, start, visited, order)
        return order

    def _dfs(self, adj: Dict, node: int, visited: set, order: List[int]):
        visited.add(node)
        self.visited_count += 1
        order.append(node)

        self._depth += 1
        self.max_depth = max(self.max_depth, self._depth)

        for neighbour in adj[node]:
            self.edge_count += 1
            if neighbour not in visited:
                self._dfs(adj, neighbour, visited, order)

        self._depth -= 1


# ─────────────────────────────────────────────────────────────────────────────
# Optimized DFS – iterative, visited checked at push time
# ─────────────────────────────────────────────────────────────────────────────

class DFS_Optimized:
    def __init__(self):
        self.reset()

    def reset(self):
        self.visited_count: int = 0
        self.edge_count: int    = 0
        self.max_depth: int     = 0

    def search(self, adj: Dict[int, List[int]], start: int) -> List[int]:
        """
        Perform iterative DFS from start and return vertices in visit order.
        Neighbours pushed in reverse order so left-to-right visit order matches
        the recursive version.
        """
        self.reset()
        visited: set       = {start}      # marked here, not at pop
        order:   List[int] = []
        stack = [(start, 0)]              # (node, depth)

        while stack:
            node, depth = stack.pop()
            order.append(node)
            self.visited_count += 1
            self.max_depth = max(self.max_depth, depth)

            for neighbour in reversed(adj[node]):
                self.edge_count += 1
                if neighbour not in visited:
                    visited.add(neighbour)          # mark before pushing
                    stack.append((neighbour, depth + 1))

        return order
