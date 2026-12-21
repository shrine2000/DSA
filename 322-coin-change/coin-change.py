class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        # self.count = 0
        N = len(coins)
        
        @cache
        def dfs(idx, remaining):

            if remaining == 0:
                # self.count+=1
                return 0

            if idx < 0 or remaining < 0:
                return float("inf")

            pick = 1 + dfs(idx, remaining - coins[idx])
            not_pick = dfs(idx - 1, remaining)

            return min(pick, not_pick)

        count = dfs(N - 1, amount)
        return count if count != float("inf") else -1
