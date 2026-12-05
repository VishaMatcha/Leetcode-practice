class Solution:
    def resultingString(self, s: str) -> str:
        def are_consecutive(a: str, b: str) -> bool:
            diff = abs(ord(a) - ord(b))
            return diff == 1 or diff == 25

        stack: list[str] = []
        for ch in s:
            if stack and are_consecutive(stack[-1], ch):
                stack.pop()
            else:
                stack.append(ch)

        return "".join(stack)