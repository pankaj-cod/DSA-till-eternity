
import heapq

class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        adj = [[] for _ in range(n+1)]

        for u, v, w in times:
            adj[u].append((v, w))

        pq = [(0, k)]
        dist = [float('inf')] * n
        dist[k-1] = 0

        while pq:
            d, u = heapq.heappop(pq)

            if d > dist[u-1]:
                continue

            for v, weight in adj[u]:
                new_dist = d + weight

                if new_dist < dist[v-1]:
                    dist[v-1] = new_dist
                    heapq.heappush(pq, (new_dist, v))

        ans = max(dist)

        return ans if ans != float('inf') else -1