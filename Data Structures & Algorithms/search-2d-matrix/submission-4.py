class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        l, r = 0, m * n - 1

        while l <= r:
            mid = l + ( r- l )//2
            row, col = divmod(mid, n)
            val = matrix[row][col]

            if val == target:
                return True
            elif val > target:
                r = mid - 1
            else:
                l = mid + 1


        return False
