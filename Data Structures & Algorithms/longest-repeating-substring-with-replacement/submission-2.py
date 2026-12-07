class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        n = len(s)
        res = 0
        if n < 1:
            return 0
        # for each letter count how
        # figure out what the most optimal 
        # sliding window
        charSet = set(s)
        for c in charSet:
            count = l = 0
            for i in range(n):
                # add each valid char to count
                if s[i] == c:
                    count += 1
                
                # while there are too many non-valid, reduce them
                # and shift the window
                while(i - l + 1) - count > k:
                    if s[l] == c:
                        count -= 1
                    l += 1
                res = max(res, i-l+1)
        
        return res