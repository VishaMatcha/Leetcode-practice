class Solution:
    def appealSum(self, s: str) -> int:
        last_pos = [-1] * 26
        curr = 0
        total = 0

        for i, ch in enumerate(s):
            c = ord(ch) - 97
            curr += i - last_pos[c]
            total += curr
            last_pos[c] = i

        return total
