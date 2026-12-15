import string

class Solution:
    def isPalindrome(self, s: str) -> bool:
        transTab = str.maketrans("","", string.whitespace+string.punctuation)
        s = str.lower(s.translate(transTab))
        n = len(s)
        mid = n//2
        for i in range(mid):
            if s[i] != s[n-1-i]: return False
        return True