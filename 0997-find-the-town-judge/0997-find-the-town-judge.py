class Solution:
    def findJudge(self, n: int, trust: list[list[int]]) -> int:
        ins = [0]*n
        outs = [0]*n

        for a,b in trust:
            ins[b-1]+=1
            outs[a-1]+=1

        for i in range(n):
            if ins[i]==n-1 and outs[i]==0:
                return i+1
        
        return -1
        