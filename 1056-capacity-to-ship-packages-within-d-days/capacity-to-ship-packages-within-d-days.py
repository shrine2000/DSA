class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        def condition(capacity):
            total_wgt = 0
            total_days = 1
            for wgt in weights:
                if total_wgt + wgt <= capacity:
                    total_wgt += wgt
                else:
                    total_wgt = wgt
                    total_days += 1
            return total_days <= days
        l, r = max(weights), sum(weights)
        while l < r:
            mid = (l + r) // 2
            if condition(mid):
                r = mid 
            else:
                l = mid + 1
        return l