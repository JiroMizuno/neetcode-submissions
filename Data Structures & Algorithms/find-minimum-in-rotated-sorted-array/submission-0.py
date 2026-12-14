class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        i = 0
        j = n-1
        currMin = math.inf
        minIdx = math.inf
        # find the minimum via binary search
        while i <= j:
            mid =(i+j)//2
            currMid = min(currMin, nums[mid])

            # keep dividing by two and incrementing the
            # bottom whenever the right edge is lesser
            # i.e. 6i,1,2j ==>
            if nums[j] <= currMid:
                i = mid + 1
            else:
                j = mid
        
        return currMid
        