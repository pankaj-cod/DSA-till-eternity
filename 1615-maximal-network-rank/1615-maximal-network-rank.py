class Solution:
    def maximalNetworkRank(self, n: int, roads: list[list[int]]) -> int:
        visited = set()
        degree = [0]*n
        adj = [[] for _ in range(n)]

        for u,v in roads:
            adj[u].append(v)
            adj[v].append(u)
        for road in roads:
            for nodes in road:
                degree[nodes]+=1
        

        ans = -float('inf')
        for i in range(len(degree)):
            for j in range(i+1,len(degree)):
                curr = degree[i]+degree[j]
                if i in adj[j] or j in adj[i]:
                    curr-=1
                ans = max(curr,ans)
        
        return ans


                
