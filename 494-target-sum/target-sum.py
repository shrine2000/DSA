class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        N = len(nums)
        total_sum = sum(nums)
        if abs(target) > abs(total_sum):
            return 0

        
        if (total_sum + target) % 2 != 0:
            return 0


        S = (total_sum + target) // 2

        dp = [[0] * (S + 1) for _ in range(N + 1)]
        dp[0][0] = 1

        for i in range(1, N + 1):
            for j in range(S + 1):
                dp[i][j] = dp[i - 1][j]
                if j >= nums[i - 1]:
                    dp[i][j] += dp[i - 1][j - nums[i - 1]]
        return dp[N][S]
