
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        # empty edge case
        if n < 1:
            return 0
        best = 1
        curr = set()
        j = 0
        # just use 2 pointers lol
        for i in range(n):
            chara = s[i]
            # if theres a duplicate, keep removing till theres none
            while s[i] in curr:
                curr.remove(s[j])
                j += 1
            curr.add(chara)
            best = max(best, 1+i-j)
        
        return best
        