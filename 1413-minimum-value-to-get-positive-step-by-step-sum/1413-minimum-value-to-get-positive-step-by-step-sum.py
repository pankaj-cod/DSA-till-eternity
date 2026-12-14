class Solution:
    def minStartValue(self, nums: list[int]) -> int:
        sumi = 0 
        min_sum = float('inf')

        for i in nums:
            sumi+=i
            min_sum = min(sumi,min_sum)
        
        if min_sum<1:
            return 1-min_sum
        else:
            return 1