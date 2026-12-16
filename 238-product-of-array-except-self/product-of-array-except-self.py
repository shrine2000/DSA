class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        N = len(nums)

        answer = [1] * N
        prefix = 1

        for i in range(N):
            answer[i] = prefix
            prefix *= nums[i]

        suffix = 1
        for j in range(N - 1, -1, -1):
            answer[j] *= suffix
            suffix *= nums[j]
        return answer