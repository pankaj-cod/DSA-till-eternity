class Solution:
    def minimumTime(self, time: list[int], totalTrips: int) -> int:

        l,r = min(time),min(time)*totalTrips

        while l<r:
            mid = (l+r)//2

            trips = 0

            for t in time:
                trips+= mid//t
            
            if trips<totalTrips:
                l = mid+1
            else:
                r = mid
        
        return l
