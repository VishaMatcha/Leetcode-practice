class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def digit_lengths(s: str, idx: int):
            val = 0
            k = idx
            while k < len(s) and s[k].isdigit():
                val = val * 10 + int(s[k])
                k += 1
                yield k, val

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            if diff > 0:
                if j == n2:
                    return False
                if s2[j].isdigit():
                    for nj, val in digit_lengths(s2, j):
                        if dfs(i, nj, diff - val):
                            return True
                    return False
                return dfs(i, j + 1, diff - 1)

            if diff < 0:
                if i == n1:
                    return False
                if s1[i].isdigit():
                    for ni, val in digit_lengths(s1, i):
                        if dfs(ni, j, diff + val):
                            return True
                    return False
                return dfs(i + 1, j, diff + 1)

            # diff == 0
            if i == n1 or j == n2:
                return False

            if s1[i].isalpha() and s2[j].isalpha():
                return s1[i] == s2[j] and dfs(i + 1, j + 1, 0)

            if s1[i].isdigit():
                for ni, val in digit_lengths(s1, i):
                    if dfs(ni, j, val):
                        return True
            if s2[j].isdigit():
                for nj, val in digit_lengths(s2, j):
                    if dfs(i, nj, -val):
                        return True

            return False

        return dfs(0, 0, 0)
