class Solution:
    def checkSubarraySum(self, nums: list[int], k: int) -> bool:
        freq = {0:-1}

        # sum (i, j) = prefix (j) - prefix(i - 1) % k == 0 and j - i + 1 >= 2



 
        remainder_to_index = {0: -1}
        prefix_sum = 0
        
        for i, num in enumerate(nums):
            prefix_sum += num
            remainder = prefix_sum % k
            
            if remainder in remainder_to_index:
                if i - remainder_to_index[remainder] >= 2:
                    return True
            else:
                remainder_to_index[remainder] = i
                
        return False