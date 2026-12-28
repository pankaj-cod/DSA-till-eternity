class Solution:
    def distance(self, nums: List[int]) -> List[int]:
        dic = {}
        for i in range(len(nums)):
            if nums[i] in dic:
                dic[nums[i]].append(i)
            else:
                dic[nums[i]] = [i]

        ans = [0]*len(nums)

        def prefix(lst):
            answer = [0]*len(lst)
            answer[0] = lst[0]
            for i in range(1,len(lst)):
                answer[i] = answer[i-1]+lst[i]
            return answer

        for i in dic:
            indices = dic[i]
            prf = prefix(indices)
            n = len(indices)

            if n>1:
                for idx in range(n):
                    x = indices[idx]
                    if idx>0:
                        left = idx*x - prf[idx-1]
                    else:
                        left = 0 
                    
                    right = prf[-1]-prf[idx] - x*(n-idx-1)
                    ans[x] = left+right
        return ans
        
