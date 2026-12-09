class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n = len(s)
        m = len(sub)
        if m > n:
            return False

        allowed = {(old, new) for old, new in mappings}

        for i in range(n - m + 1):
            matched = True
            for j in range(m):
                sc = s[i + j]
                tc = sub[j]
                if sc != tc and (tc, sc) not in allowed:
                    matched = False
                    break
            if matched:
                return True

        return False