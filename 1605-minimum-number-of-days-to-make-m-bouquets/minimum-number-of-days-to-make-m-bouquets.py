class Solution:
    def minDays(self, bloomDay: list[int], m: int, k: int) -> int:
        if m * k > len(bloomDay):
            return -1


        def canBloom(day):
            bouquets = 0
            flowers = 0
            for bloom in bloomDay:
                if bloom <= day:
                    flowers += 1
                    if flowers == k:
                        bouquets += 1
                        flowers = 0
                else:
                    flowers = 0
            return bouquets >= m

        l, r = min(bloomDay), max(bloomDay)
        while l < r:
            mid = (l + r) // 2
            if canBloom(mid):
                r = mid
            else:
                l = mid + 1
        return l
