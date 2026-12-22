class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        left = max(weights)
        right = sum(weights)
        while left < right:
            mid = (left + right) // 2
            d = self.calculateDays(weights, mid)
            if d <= days:
                right = mid
            else:
                left = mid + 1
        return left

    def calculateDays(self, weights: list[int], capacity: int) -> int:
        daysNeeded = 1
        currentLoad = 0

        for weight in weights:
            if currentLoad + weight <= capacity:
                currentLoad += weight
            else:
                currentLoad = weight
                daysNeeded += 1
        return daysNeeded
        