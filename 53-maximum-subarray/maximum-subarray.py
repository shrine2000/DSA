class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        max_sum = float('-inf')
        curr_sum = 0

        for num in nums:
            curr_sum = max(num, num + curr_sum)
            max_sum = max(max_sum, curr_sum)
        return max_sum