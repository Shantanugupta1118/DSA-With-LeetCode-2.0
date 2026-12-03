from collections import defaultdict, deque


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        next_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        item_graph: list[list[int]] = [[] for _ in range(n)]
        item_in_degree = [0] * n

        group_graph: list[set[int]] = [set() for _ in range(total_groups)]
        group_in_degree = [0] * total_groups

        for curr in range(n):
            g_curr = group[curr]
            for prev in beforeItems[curr]:
                g_prev = group[prev]
                item_graph[prev].append(curr)
                item_in_degree[curr] += 1

                if g_prev != g_curr and g_curr not in group_graph[g_prev]:
                    group_graph[g_prev].add(g_curr)
                    group_in_degree[g_curr] += 1

        def topo_sort(
            nodes: list[int] | range,
            adj: list[list[int]] | list[set[int]],
            in_deg: list[int],
        ) -> list[int]:
            queue = deque(node for node in nodes if in_deg[node] == 0)
            order: list[int] = []

            while queue:
                u = queue.popleft()
                order.append(u)
                for v in adj[u]:
                    in_deg[v] -= 1
                    if in_deg[v] == 0:
                        queue.append(v)

            return order if len(order) == len(nodes) else []

        group_order = topo_sort(range(total_groups), group_graph, group_in_degree)
        if not group_order:
            return []

        item_order = topo_sort(range(n), item_graph, item_in_degree)
        if not item_order:
            return []

        group_items: dict[int, list[int]] = defaultdict(list)
        for item in item_order:
            group_items[group[item]].append(item)

        result: list[int] = []
        for g in group_order:
            result.extend(group_items[g])

        return result