class Solution:
    def longestPalindrome(self, s: str) -> str:
        maxLen = 0
        start = 0


        def expand(l, r):
            nonlocal maxLen, start
            
            while l >=0 and r < len(s) and s[l] == s[r]:
                length = r - l + 1
                if length > maxLen:
                    maxLen = max(maxLen, length)
                    start = l
                l -= 1
                r += 1
        
        for i in range(len(s)):
            expand(i, i)
            expand(i, i + 1)
        
        return s[start:start+maxLen]

