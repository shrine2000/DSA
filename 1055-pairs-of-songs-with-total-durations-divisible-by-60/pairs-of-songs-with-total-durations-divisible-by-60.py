class Solution:
    def numPairsDivisibleBy60(self, time: list[int]) -> int:
        pairs = 0
        freq = [0] * 60
        for duration in time:
            a = duration  % 60
            b = (60 - a) % 60
            pairs += freq[a]
            freq[b] += 1
        return pairs

