class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        parent = list(range(n))

        def find(x: int) -> int:
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            return x

        def union(a: int, b: int) -> None:
            ra, rb = find(a), find(b)
            if ra != rb:
                parent[rb] = ra

        for a, b in pairs:
            union(a, b)

        comp_indices = defaultdict(list)
        comp_chars = defaultdict(list)
        for i, ch in enumerate(s):
            root = find(i)
            comp_indices[root].append(i)
            comp_chars[root].append(ch)

        res = [''] * n
        for root, indices in comp_indices.items():
            chars = sorted(comp_chars[root])
            indices.sort()
            for idx, ch in zip(indices, chars):
                res[idx] = ch

        return "".join(res)