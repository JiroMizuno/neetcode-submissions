from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        wow = defaultdict(int)
        for i in nums:
            wow[i] += 1
        
        sortwow = sorted(wow.keys(), key=lambda x:wow[x], reverse=True)
        return sortwow[:k]
        