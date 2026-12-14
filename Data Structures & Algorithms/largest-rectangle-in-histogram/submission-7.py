class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # monotonic increacing stack
        stack = []
        res = 0

        # when r == len(heights) add 0 sentry to pop all in stack
        for r in range(len(heights) + 1):
            curH = heights[r] if r != len(heights) else 0
            while stack and heights[stack[-1]] > curH:
                height = heights[stack.pop()]
                l = stack[-1] if stack else -1
                width = r - l - 1
                res = max(res, height * width)
            stack.append(r)

        return res

