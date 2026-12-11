class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m = len(s)

        if m > len(t):
            return False

        exact = 0

        changed = 0

        for ch in t:

            if changed < m and s[changed] == ch:
                changed += 1

            if exact < m:
                changed = max(changed, exact + 1)

            if exact < m and s[exact] == ch:
                exact += 1

            if changed == m or exact == m:
                return True

        return False
