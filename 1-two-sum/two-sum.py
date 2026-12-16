class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hmap = {}
        for idx, a in enumerate(nums):
            # a + b = target
            # b = target - a
            b = target - a
            if b in hmap:
                return [hmap[b], idx]
            hmap[a] = idx
        return [-1, -1]