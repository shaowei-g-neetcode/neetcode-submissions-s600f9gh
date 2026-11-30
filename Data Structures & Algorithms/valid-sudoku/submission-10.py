class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row = defaultdict(set)
        col = defaultdict(set)
        square = defaultdict(set)
        length = len(board)

        for r in range(length):
            for c in range(length):
                val = board[r][c]
                if val == '.':
                    continue
                if val in row[r] or val in col[c] or val in square[(r//3, c//3)]:
                    return False
                row[r].add(val)
                col[c].add(val)
                square[(r//3, c//3)].add(val)
        
        return True
                