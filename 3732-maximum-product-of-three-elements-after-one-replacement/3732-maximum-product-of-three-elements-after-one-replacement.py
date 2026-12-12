class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max1 = max2 = float("-inf")
        min1 = min2 = float("inf")

        for x in nums:
            if x >= max1:
                max2 = max1
                max1 = x
            elif x > max2:
                max2 = x

            if x <= min1:
                min2 = min1
                min1 = x
            elif x < min2:
                min2 = x

        pos_prod = max(max1 * max2, min1 * min2) * 100000
        neg_prod = min1 * max1 * (-100000)

        return int(max(0, pos_prod, neg_prod))
