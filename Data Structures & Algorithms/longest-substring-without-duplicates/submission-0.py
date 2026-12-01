class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        nearbySeen = {}
        maxLen = 0

        for right, x in enumerate(s):
            if x in nearbySeen and nearbySeen[x] >= left:
                left = nearbySeen[x] + 1
            nearbySeen[x] = right
            maxLen = max(maxLen, right - left + 1)

        return maxLen