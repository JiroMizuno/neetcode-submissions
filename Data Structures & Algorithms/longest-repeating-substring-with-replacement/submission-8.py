class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        charType = set(s)
        res = 0
        n = len(s)

        if len(s) == 0: return 0
        elif len(s) == 1: return 1

        for c in charType:
            # think of the max window more elastically
            left = count = 0
            for right in range(len(s)):
                if s[right] == c:
                    count+=1
                # incorporate both counts and window together
                # in counting the non-valids so you
                # can shift the window
                while right-left+1-count > k:
                    if s[left] == c:
                        count-=1
                    left+=1
                
                res = max(res, right-left+1)
        
        return res

        