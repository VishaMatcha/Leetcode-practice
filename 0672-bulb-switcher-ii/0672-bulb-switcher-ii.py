class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        if presses == 0:
            return 1

        k = min(n, 4)
        states = set()

        for mask in range(16):
            b1 = (mask >> 0) & 1
            b2 = (mask >> 1) & 1
            b3 = (mask >> 2) & 1
            b4 = (mask >> 3) & 1

            s = b1 + b2 + b3 + b4
            if s > presses or (presses - s) % 2 != 0:
                continue

            state = []
            for i in range(1, k + 1):
                val = 1 ^ b1
                if i % 2 == 0:
                    val ^= b2
                else:
                    val ^= b3
                if i % 3 == 1:
                    val ^= b4
                state.append(val)
            states.add(tuple(state))

        return len(states)
