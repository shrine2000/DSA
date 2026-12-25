class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[1])
        first_interval = intervals[0][1]
        removal = 0
        for interval in intervals[1:]:
            start, end = interval[0], interval[1]
            if start < first_interval:
                removal += 1
            else:
                first_interval = end
        return removal
