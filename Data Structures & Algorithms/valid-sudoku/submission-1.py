class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        rows = [set() for _ in range(len(board))]

        cols = [set() for _ in range(len(board[0]))]

        box = [set() for _ in range(len(board))]

        for i in range(len(board)):
            for j in range(len(board[i])):

                value = board[i][j]

                if value=='.':
                    continue 

                if value in rows[i]:
                    return False 

                rows[i].add(value)

                if value in cols[j]:
                    return False 

                cols[j].add(value)

                b = (i//3)* 3 + (j//3)

                if value in box[b]:
                    return False 

                box[b].add(value)

        return True