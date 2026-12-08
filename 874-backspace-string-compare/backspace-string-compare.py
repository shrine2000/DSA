class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def build(value):
            stack = []

            for char in value:
                if char != '#':
                    stack.append(char)
                elif stack:
                    stack.pop()
            return ''.join(stack)
        return build(t) == build(s)