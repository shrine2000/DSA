class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        
        N = len(temperatures)
        stack = []
        res = [0] * N

        for i in range(N - 1, -1, -1):
            while stack and temperatures[i] >= temperatures[stack[-1]]:
                stack.pop()
            if stack:
                res[i] = stack[-1] - i
            stack.append(i)
        return res