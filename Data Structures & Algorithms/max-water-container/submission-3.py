class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        i = 0
        j = n-1
        best = 0

        # containers need two sides. Start with the farthest sides.
        # Move inner discarding smaller sides till both sides meet.
        while i != j:
            iH = heights[i]
            jH = heights[j]
            k = j-i
            best = max(best, min(iH,jH)*k)
            if iH > jH:
                j-=1
            else:
                i+=1
        return best
        