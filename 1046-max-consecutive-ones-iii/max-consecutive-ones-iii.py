class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        window_size = 0
        l = 0
        res = 0

        for r in range(len(nums)):
            if nums[r] == 0:
                window_size += 1
            
            while window_size > k:
                if nums[l] == 0:
                    window_size -= 1
                l += 1
            res = max(res, r - l + 1)
        return res