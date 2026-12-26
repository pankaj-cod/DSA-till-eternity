class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)

        prefix = 0 
        d = {0:1}
        ans = 0 
        for i in nums:
            prefix += i 

            needed = prefix-k

            if needed in d:
                ans+= d[needed]
            
            if prefix in d:
                d[prefix]+=1
            else:
                d[prefix]=1
        
        return ans