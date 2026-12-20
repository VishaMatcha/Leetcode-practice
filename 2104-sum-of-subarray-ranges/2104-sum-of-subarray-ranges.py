class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def total_contribution(is_max: bool) -> int:
            stack: list[int] = []
            total = 0

            for i in range(n + 1):
                cur = nums[i] if i < n else (float("inf") if is_max else float("-inf"))
                while stack and (
                    (nums[stack[-1]] <= cur) if is_max else (nums[stack[-1]] >= cur)
                ):
                    mid = stack.pop()
                    left = mid - stack[-1] if stack else mid + 1
                    right = i - mid
                    total += nums[mid] * left * right
                stack.append(i)

            return total

        return total_contribution(True) - total_contribution(False)
