class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        first_seen = {0:-1}

        pre_sum = 0
        max_len = 0

        for i, num in enumerate(nums):
            if num == 0:
                pre_sum -= 1
            else:
                pre_sum += 1

            if pre_sum in first_seen:
                max_len = max(max_len, i - first_seen[pre_sum])
            else:
                first_seen[pre_sum] = i

        return max_len