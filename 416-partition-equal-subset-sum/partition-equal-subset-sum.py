class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        N = len(nums)
        if total % 2 != 0:
            return False

        target = total // 2


        dp = [[False] * (target + 1) for _ in range(N + 1)]

        for i in range(N + 1):
            dp[i][0] = True


        for i in range(N - 1, -1, -1):
            for j in range(1, target + 1):
                exclude = dp[i + 1][j]
                include = False
                if j >= nums[i]:
                    include = dp[i+1][j - nums[i]]
                dp[i][j] = include or exclude
        return dp[0][target]