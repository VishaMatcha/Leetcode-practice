class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        total = sum(nums)
        left_sum = 0
        best_diff = float("inf")
        best_idx = 0

        for i, val in enumerate(nums):
            left_sum += val
            left_avg = left_sum // (i + 1)
            rem = n - i - 1
            right_avg = (total - left_sum) // rem if rem > 0 else 0
            diff = abs(left_avg - right_avg)

            if diff < best_diff:
                best_diff = diff
                best_idx = i

        return best_idx