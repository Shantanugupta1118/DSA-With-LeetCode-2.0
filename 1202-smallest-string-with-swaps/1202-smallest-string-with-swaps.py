from collections import defaultdict

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))
        rank = [0] * n

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # Path compression
                x = parent[x]
            return x

        def union(x: int, y: int) -> None:
            rx, ry = find(x), find(y)
            if rx != ry:
                if rank[rx] < rank[ry]:
                    parent[rx] = ry
                elif rank[rx] > rank[ry]:
                    parent[ry] = rx
                else:
                    parent[ry] = rx
                    rank[rx] += 1

        # 1. Build connected components
        for a, b in pairs:
            union(a, b)

        # 2. Group indices and characters by component root
        comp_indices = defaultdict(list)
        comp_chars = defaultdict(list)
        for i, ch in enumerate(s):
            root = find(i)
            comp_indices[root].append(i)
            comp_chars[root].append(ch)

        # 3. Sort characters within each component and place them at sorted indices
        res = [''] * n
        for root in comp_indices:
            indices = comp_indices[root]  # Already in ascending order
            chars = sorted(comp_chars[root])
            for idx, ch in zip(indices, chars):
                res[idx] = ch

        return "".join(res)