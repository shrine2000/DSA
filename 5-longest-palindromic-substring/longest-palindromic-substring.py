class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)

        if n < 2:
            return s

        dp = [[False] * n for _ in range(n)]
        start, end = 0, 1
        best_len = 1

        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if s[i] == s[j] and (j-i < 3 or dp[i + 1][j - 1]):
                    dp[i][j] = True
                    if j - i + 1 > best_len:
                        best_len = j - i + 1
                        start = i
        return s[start : start + best_len]
