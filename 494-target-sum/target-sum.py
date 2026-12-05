class Solution:
    def findTargetSumWays(self, nums: list[int], target: int) -> int:
        n = len(nums)
        total = sum(nums)
        if abs(target) > sum(nums):
            return 0

        off =total
        size = 2 * total + 1
        dp = [[0] * size for _ in range(n + 1)]
        dp[0][off] = 1

        for i in range(1, n + 1):
            for j in range(size):
                if j - nums[i - 1] >= 0:
                    dp[i][j] += dp[i - 1][j - nums[i - 1]]
                if j + nums[i - 1] < size:
                    dp[i][j] += dp[i - 1][j + nums[i - 1]]
        return dp[n][target + off]

                
