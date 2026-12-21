class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        # self.count = 0
        N = len(coins)
        
        INF =float('inf')

        dp=[[INF] * (amount + 1) for _ in range(N+1)]

        for i in range(N + 1):
            dp[i][0] = 0

        
        for i in range(1, N+1):
            coin = coins[i-1]
            for rem in range(1, amount + 1):
                not_pick = dp[i - 1][rem]
                pick = INF
                if rem >= coin:
                    pick = 1 + dp[i][rem - coin]
                dp[i][rem] = min(pick, not_pick)
        
        if dp[N][amount] == INF:
            return -1
        return dp[N][amount]