class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # dp[i]: true s[j:i] is dict word and dp[j] = True
        wordSet = set(wordDict)
        n = len(s)
        dp = [False] * (n + 1)
        dp[0] = True # empty string

        for i in range(1, n + 1):
            for j in range(i):
                if s[j:i] in wordSet and dp[j]:
                    dp[i] = True
                    break
        return dp[n]


