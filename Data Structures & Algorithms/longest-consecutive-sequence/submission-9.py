class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        maxsofar=0
        currseq={}
        nums = sorted(nums)
        for i in nums:
            if i-1 not in currseq.keys():
                currseq[i]=1
            else:
                currseq[i] = currseq[i-1]+1
            maxsofar = max(maxsofar, currseq[i])
        return maxsofar