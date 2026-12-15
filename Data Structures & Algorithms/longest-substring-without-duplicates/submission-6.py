class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)
        if n == 0: return 0
        i = 0
        j = 1
        res = 1
        seen = set()
        seen.add(s[0])
        while j < n:
            if s[j] not in seen:
                seen.add(s[j])
                res = max(res, len(seen))
                j += 1
            else:
                seen.remove(s[i])
                i += 1
        
        return res

        