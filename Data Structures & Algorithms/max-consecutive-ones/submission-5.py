class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max = 0
        seq = 0
        for item in nums:
            if item == 1:
                seq += 1
            else:
                seq = 0
            if seq > max:
                max = seq
                
        return max
