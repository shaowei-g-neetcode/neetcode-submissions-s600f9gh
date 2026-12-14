class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # monotonic decreacing stack
        res = [0] * len(temperatures)
        stack = []

        for i , temp in enumerate(temperatures):
            while stack and temp > temperatures[stack[-1]]:
                preTempIdx = stack.pop()
                res[preTempIdx] = i - preTempIdx
            stack.append(i)
        
        return res
