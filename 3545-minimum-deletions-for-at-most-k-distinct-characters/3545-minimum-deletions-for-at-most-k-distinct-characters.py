class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freqs = sorted(Counter(s).values(), reverse=True)
        if len(freqs) <= k:
            return 0
        return sum(freqs[k:])
