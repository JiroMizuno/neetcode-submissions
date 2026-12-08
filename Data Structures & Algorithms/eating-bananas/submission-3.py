class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        right = max(piles) # the maximum rate of consumption
        n = len(piles)
        # edge case of limit being max rate
        # or there is only one pile
        if h == right and n == 1: return 1
    
        # slowest rate is 1 per hr
        left = 1

        best = math.inf

        # use binary halving to get to minimum in lim value
        while left <= right:
            cand = (left + right) //2
            currTime = 0
            inLim = True
            # sum up the total time of consumption time
            for i in piles:
                # get rounded up consumption time
                currTime += math.ceil(i/cand)
                # limit is breached, start left from cand
                if currTime > h:
                    inLim = False 
                    break  

            # if the current rate results within limits, record it
            if inLim:
                right = cand-1
                best = min(best, cand)
            # if the current rate is bad, continue
            else:
                left = cand+1

        return best
        
        