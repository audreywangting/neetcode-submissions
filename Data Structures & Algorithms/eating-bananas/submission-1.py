class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # finding the min k banana/hr
        # low < k < high => at least 1 banana/hr, at most max(piles)/hr

        low = 1
        high = max(piles)

        while low < high:
            hour = 0
            mid = (low+high) // 2

            for pile in piles:
                hour += (pile + mid - 1)//mid

            if hour <= h:
                high = mid 
            else:
                low = mid + 1

        return low

        