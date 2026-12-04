from collections import defaultdict

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        res = []
        twosum = defaultdict(list)
        n = len(nums)
        
        for i in range(1,n):
            # only admit the last element if it can complete a two sum combo
            if i > 1 and -nums[i] in twosum.keys():
                key = -nums[i]
                for k in twosum[key]:
                    wow = k.copy()
                    wow.append(-key)
                    wow = sorted(wow)
                    # make sure there are no duplicates
                    if wow not in res:
                        res.append(wow)
            # nested loop to get all potential two sum cominations
            for j in range(i):
                if j > 0 and nums[j]==nums[j-1]:
                    continue
                t = nums[i] + nums[j]
                twosum[t].append([nums[j],nums[i]])

        return res