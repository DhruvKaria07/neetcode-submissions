class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        left = 1
        right = max(piles)
        while left < right:
            mid = (left + right) // 2
            hours = self.calculateHours(piles, mid)
            if hours <= h:
                right = mid
            elif hours > h:
                left = mid + 1
        return left
    
    def calculateHours(self, piles: list[int], k: int) -> int:
        hours = 0

        for pile in piles:
            hours += (pile + k - 1) // k 

        return hours