class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        i = 0
        j = n-1
        currMin = math.inf
        minIdx = math.inf
        # find the minimum via binary search
        while i <= j:
            mid =(i+j)//2

            # early catch if found anyway
            if nums[mid] == target: return mid
            
            # record current minimum idx
            if nums[mid] < currMin:
                currMid = nums[mid]
                minIdx = mid

            # keep dividing by two and incrementing the
            # bottom whenever the right edge is lesser
            # i.e. 6i,1,2j ==>
            if nums[j] <= currMid:
                i = mid + 1
            else:
                j = mid
        
        # if the target is less than min it doesn't exist
        if target < nums[minIdx]: return -1
        
        # define binary search
        def binary_search(i,j,arr,t):
            while i <= j:
                mid = (i+j)//2

                if t == arr[mid]:
                    return mid
                elif t < arr[mid]:
                    j = mid-1
                else:
                    i = mid+1
            return -1
        
        # once minimum is found figure out which side
        # the target is on and binary search
        if target <= nums[n-1]:
            return binary_search(minIdx, n-1, nums, target)
        else:
            return binary_search(0, minIdx, nums, target)
        
