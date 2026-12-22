class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> bool:
        N = len(s)
        word_set = set(wordDict)
        @cache
        def dfs(idx):
            if idx == N:
                return True
            for i in range(idx + 1, N + 1):
                if s[idx:i] in word_set and dfs(i):
                    return True
            return False

        return dfs(0)
