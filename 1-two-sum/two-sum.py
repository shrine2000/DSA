class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}

        for idx, b in enumerate(nums):
            # a + b = target
            # a = target - b
            a = target - b
            if a in seen:
                return [seen[a], idx]
            seen[b] = idx
        return []