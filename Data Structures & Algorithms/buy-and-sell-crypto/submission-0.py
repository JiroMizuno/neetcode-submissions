class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        best = 0
        minSoFar = math.inf
        maxSoFar = -1
        #iterate through list
        for i in prices:
            # set max to the every elment after the first one
            # to make sure no past maxes can be recorded
            if minSoFar != math.inf:
                maxSoFar = i
                
            # record the minimum so far as it will yield the best results
            minSoFar = min(i, minSoFar)

            # if there is a potential max, just take the best result
            if maxSoFar != -1:
                best = max(best, maxSoFar-minSoFar)

        return best
        