class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        res = 0
        stack = []

        # use sentry i=len(heights) + 1 , height = 0
        for i in range(len(heights) + 1):
            curH = 0 if i == len(heights) else heights[i]

            while stack and curH < heights[stack[-1]]:
                h = heights[stack.pop()]
                left = stack[-1] if stack else -1 # -1 for empty stack
                width = i - left - 1 # (left, i)
                res = max(res, width * h)
            stack.append(i)
        return res




