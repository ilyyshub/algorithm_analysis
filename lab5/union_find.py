class UnionFind:
    """
    Disjoint Set Union over vertices 0 ... n-1.
    """
    def __init__(self, n: int) -> None:
        self.parent: list[int] = list(range(n))
        self.rank: list[int] = [0] * n

    def find(self, x: int) -> int:
        """
        Return the root of x's component using path compression.
        """
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> bool:
        """
        Merge the components containing x and y.
        Returns True if a merge was done, False if they were already in the same component.
        """
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False

        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1

        return True

    def connected(self, x: int, y: int) -> bool:
        """
        Check if x and y are in the same component.
        """
        return self.find(x) == self.find(y)
