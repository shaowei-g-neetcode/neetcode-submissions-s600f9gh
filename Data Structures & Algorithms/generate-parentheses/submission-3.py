class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        path = []

        def dfs(l, r):
            if l == r and l == n:
                res.append(''.join(path))
            if r < l:
                path.append(')')
                dfs(l, r + 1)
                path.pop()
            if l < n:
                path.append('(')
                dfs(l + 1, r)
                path.pop()
        dfs(0, 0)

        return res

