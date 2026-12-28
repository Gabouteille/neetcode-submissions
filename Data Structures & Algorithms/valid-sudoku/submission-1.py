class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        indices = [([],[]) for _ in range(9)]
        for i in range(9):
            for j in range(9):
                val = board[i][j]
                if val !=".":
                    indices[int(val)-1][0].append(i)
                    indices[int(val)-1][1].append(j)
        for tuples in indices:
            if (len(tuples[0]) != len(set(tuples[0])) or     len(tuples[1]) != len(set(tuples[1]))):
                return False
        for tuples in indices:
            square_idx = [x//3*3 + y//3 for x, y in zip(tuples[0],tuples[1])]
            if len(square_idx) != len(set(square_idx)):
                return False
        return True
