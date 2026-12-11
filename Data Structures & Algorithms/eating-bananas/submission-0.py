class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        

        maxPile = max(piles)
        l, r = 1, maxPile

        ret = maxPile

        while l <= r:

            numHours = 0
            mid = l + (r - l) // 2

            for pile in piles:
                numHours += math.ceil(pile / mid)
            
            if numHours <= h:
                ret = min(ret, mid)
                r = mid - 1
            else:
                l = mid + 1
        
        return ret


        

        