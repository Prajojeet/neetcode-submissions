class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def hours(k):
            time = 0
            for pile in piles:
                time += (pile + k - 1)//k
            return time

        
        l = 1
        r = max(piles) 
        
        res = 0
        while(l <= r):
            mid = (l + r)//2

            if hours(mid) > h:
                l = mid + 1
            else:
                res = mid
                r = mid - 1

        return res