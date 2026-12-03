class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        wow = {}
        for i in range(len(nums)):
            if target - nums[i] in wow.keys():
                return [wow[target-nums[i]], i]
            else:
                wow[nums[i]] = i
        
        