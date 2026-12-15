class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        i = 0
        j = n-1
        currMax = 0
        while i < j:
            iH = heights[i]
            jH = heights[j]
            currMax = max(currMax, (j-i)*min(iH, jH))
            if iH < jH:
                i += 1
            else:
                j -= 1

        return currMax
        