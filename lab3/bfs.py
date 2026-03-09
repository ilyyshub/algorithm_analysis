import collections
from typing import Dict, List


# ─────────────────────────────────────────────────────────────────────────────
# Basic BFS – deque-based
# ─────────────────────────────────────────────────────────────────────────────

class BFS:
    """
    Standard Breadth First Search using collections.deque.

    deque.popleft() is O(1) amortised, making this significantly faster than
    using a plain Python list as a queue (which would be O(n) per pop).
    A level_map dictionary tracks BFS depth per vertex.
    """

    def __init__(self):
        self.reset()

    def reset(self):
        self.visited_count: int = 0
        self.edge_count: int    = 0
        self.max_level: int     = 0

    def search(self, adj: Dict[int, List[int]], start: int) -> List[int]:
        """Perform BFS from *start* and return vertices in visit order."""
        self.reset()
        visited               = {start}
        queue: collections.deque = collections.deque([start])
        order: List[int]      = []
        level_map: Dict[int, int] = {start: 0}

        while queue:
            node = queue.popleft()
            self.visited_count += 1
            order.append(node)

            for neighbour in adj[node]:
                self.edge_count += 1
                if neighbour not in visited:
                    visited.add(neighbour)
                    level_map[neighbour] = level_map[node] + 1
                    self.max_level = max(self.max_level, level_map[neighbour])
                    queue.append(neighbour)

        return order


# ─────────────────────────────────────────────────────────────────────────────
# Optimized BFS – level-by-level processing
# ─────────────────────────────────────────────────────────────────────────────

class BFS_Optimized:

    def __init__(self):
        self.reset()

    def reset(self):
        self.visited_count: int = 0
        self.edge_count: int    = 0
        self.max_level: int     = 0

    def search(self, adj: Dict[int, List[int]], start: int) -> List[int]:
        """
        Perform level-by-level BFS from start and return vertices in visit order.
        """
        self.reset()
        visited               = {start}
        current_level: List[int] = [start]
        order: List[int]      = []
        level: int            = 0

        while current_level:
            next_level: List[int] = []

            for node in current_level:
                self.visited_count += 1
                order.append(node)

                for neighbour in adj[node]:
                    self.edge_count += 1
                    if neighbour not in visited:
                        visited.add(neighbour)
                        next_level.append(neighbour)

            if next_level:
                level += 1
                self.max_level = max(self.max_level, level)

            current_level = next_level

        return order
