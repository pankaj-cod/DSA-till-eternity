class Solution:
    def getDistances(self, arr: list[int]) -> list[int]:
        
        dic = {}

        for i in range(len(arr)):
            if arr[i] in dic:
                dic[arr[i]].append(i)
            else:
                dic[arr[i]] = [i]
        
        ans = [0]*len(arr)

        def prefix(lst):
            ans = [0]*len(lst)
            ans[0] = lst[0]
            for i in range(1,len(lst)):
                ans[i] = ans[i-1]+lst[i]
            return ans
        
        for num in dic:
            indices = dic[num]
            prf = prefix(indices)
            n = len(indices)
            if n>1:
                for idx in range(n):
                    x = indices[idx]
                    if idx>0:
                        left = idx*x - prf[idx-1]
                    else:
                        left = 0 
                    right = (prf[-1]-prf[idx])-x*(n-idx-1)
                    ans[x] = left+right
        return ans
