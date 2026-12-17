class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        left: list[dict[int, int]] = [{} for _ in range(n)]
        ans = 2

        for i in range(1, n):
            d = nums[i] - nums[i - 1]
            length = left[i - 1].get(d, 1) + 1
            left[i][d] = length
            if length > ans:
                ans = length

        right: list[dict[int, int]] = [{} for _ in range(n)]
        for i in range(n - 2, -1, -1):
            d = nums[i + 1] - nums[i]
            length = right[i + 1].get(d, 1) + 1
            right[i][d] = length
            if length > ans:
                ans = length

        for p in range(n):
            if p > 0:
                l_map = left[p - 1]
                prev_val = nums[p - 1]
                for d, l_len in l_map.items():
                    new_val = prev_val + d
                    ext = l_len + 1
                    if p + 1 < n and nums[p + 1] - new_val == d:
                        ext += right[p + 1].get(d, 1)
                    if ext > ans:
                        ans = ext

            if p + 1 < n:
                r_map = right[p + 1]
                next_val = nums[p + 1]
                for d, r_len in r_map.items():
                    new_val = next_val - d
                    ext = 1 + r_len
                    if p > 0 and new_val - nums[p - 1] == d:
                        ext += left[p - 1].get(d, 1)
                    if ext > ans:
                        ans = ext

        return ans