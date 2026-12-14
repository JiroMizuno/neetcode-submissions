class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        pre = [1] * n
        suf = [1] * n
        res = [1] * n

        for i in range(1, n):
            pre[i] = pre[i-1] * nums[i-1]
            suf[n-i-1] = suf[n-i] * nums[n-i]
            
        for j in range(n):
            res[j] = pre[j] * suf[j]
        
        return res