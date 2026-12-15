from collections import defaultdict

class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        combo = defaultdict(list)
        res = set()
        freq = defaultdict(int)

        # all possible combinations
        for i in range(n):
            freq[nums[i]] += 1
            if i-1 > 0 and nums[i] == nums[i-1]:
                continue
            seen = set()
            for j in range(i+1, n):
                # add a possible combination if it hasn't been seen yet
                if nums[j] not in seen:
                    seen.add(nums[j])
                    combo[nums[i]+nums[j]].append(tuple([nums[i], nums[j]]))
        # test the final targets and also see if they have enoug left
        third = set()
        for k in nums:
            if k in third:
                continue
            third.add(k)
            if -k in combo.keys():
                for m in combo[-k]:
                    copy = freq.copy()
                    copy[m[0]]-= 1
                    copy[m[1]]-= 1
                    if copy[k] > 0:
                        res.add(tuple(sorted([m[0], m[1], k])))

        return list(res)
        