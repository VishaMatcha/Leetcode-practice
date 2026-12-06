class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        graph: dict[int, list[int]] = defaultdict(list)
        in_deg: dict[int, int] = defaultdict(int)
        out_deg: dict[int, int] = defaultdict(int)

        for u, v in pairs:
            graph[u].append(v)
            out_deg[u] += 1
            in_deg[v] += 1

        start = pairs[0][0]
        for u in out_deg:
            if out_deg[u] - in_deg[u] == 1:
                start = u
                break

        stack: list[int] = [start]
        path: list[int] = []

        while stack:
            u = stack[-1]
            if graph[u]:
                v = graph[u].pop()
                stack.append(v)
            else:
                path.append(stack.pop())

        path.reverse()
        return [[path[i], path[i + 1]] for i in range(len(path) - 1)]