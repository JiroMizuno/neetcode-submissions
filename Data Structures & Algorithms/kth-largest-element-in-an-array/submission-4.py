class Solution:
    # use heaps lmfao dumbass
    def findKthLargest(self, nums: List[int], k: int) -> int:
        return heapq.nlargest(k,nums)[-1]
            
        