class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix=0
        tracker = {0:1}
        counts = 0
        #  prefix [j - 1] = k + prefix[i]
        for num in nums:
            prefix+=num
            counts += tracker.get(prefix-k, 0)
            tracker[prefix] = tracker.get(prefix,0) + 1
        return counts  



