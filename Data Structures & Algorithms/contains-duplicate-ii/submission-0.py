class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        nearSeen = {}
        for i, x in enumerate(nums):
            if x in nearSeen and i - nearSeen[x] <= k:
                return True
            nearSeen[x] = i
        return False