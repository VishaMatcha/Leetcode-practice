class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        next_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        item_graph: list[list[int]] = [[] for _ in range(n)]
        item_indeg = [0] * n

        group_graph: list[set[int]] = [set() for _ in range(total_groups)]
        group_indeg = [0] * total_groups

        for v in range(n):
            gv = group[v]
            for u in beforeItems[v]:
                item_graph[u].append(v)
                item_indeg[v] += 1

                gu = group[u]
                if gu != gv and gv not in group_graph[gu]:
                    group_graph[gu].add(gv)
                    group_indeg[gv] += 1

        def topo_sort_groups() -> list[int]:
            q = deque(g for g in range(total_groups) if group_indeg[g] == 0)
            order: list[int] = []
            while q:
                g = q.popleft()
                order.append(g)
                for nxt in group_graph[g]:
                    group_indeg[nxt] -= 1
                    if group_indeg[nxt] == 0:
                        q.append(nxt)
            return order if len(order) == total_groups else []

        def topo_sort_items() -> list[int]:
            q = deque(i for i in range(n) if item_indeg[i] == 0)
            order: list[int] = []
            while q:
                u = q.popleft()
                order.append(u)
                for nxt in item_graph[u]:
                    item_indeg[nxt] -= 1
                    if item_indeg[nxt] == 0:
                        q.append(nxt)
            return order if len(order) == n else []

        group_order = topo_sort_groups()
        if not group_order:
            return []

        item_order = topo_sort_items()
        if not item_order:
            return []

        grouped_items: list[list[int]] = [[] for _ in range(total_groups)]
        for item in item_order:
            grouped_items[group[item]].append(item)

        ans: list[int] = []
        for g in group_order:
            ans.extend(grouped_items[g])

        return ans