class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        def count_down(rows: list[list[int]]) -> int:
            total = 0
            prev = [0] * n
            for r in range(m - 1, -1, -1):
                curr = [0] * n
                row = rows[r]
                for c in range(n):
                    if row[c] == 1:
                        if r + 1 < m and c > 0 and c + 1 < n:
                            val = 1 + min(prev[c - 1], prev[c], prev[c + 1])
                        else:
                            val = 1
                        curr[c] = val
                        if val > 1:
                            total += val - 1
                prev = curr
            return total

        upright = count_down(grid)
        inverse = count_down(list(reversed(grid)))
        return upright + inverse