from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        """
        loop through each row, have a seen set and make sure each row has no duplicates
        loop through each col, same thing
        
        have a hashmap that notes all nums in each 3x3 sub box to ensure theres no duplicate

        pseudo:
        grid = defaultdict

        for r in board:
            row_seen = set
            col_seen = set
            for c in r:
                if board[r][c] in row_seen then return false otherwise add to row_seen
                if board[c][r] same thing

                grid box = (r // 3 + 1, c // 3 + 1)
                
                if board[r][c] in grid[grid box] then return false
                grid[grid box].add(board[r][c]) 

        return true
        """

        subboxes = defaultdict(set)

        for r in range(len(board)):
            row_seen = set()
            col_seen = set()

            for c in range(len(board[r])):
                if board[r][c] in row_seen: 
                    return False

                if board[c][r] in col_seen:
                    return False

                curr_box = (r // 3 + 1, c // 3 + 1)

                if board[r][c] in subboxes[curr_box]:
                    return False

                if board[r][c] != ".":
                    row_seen.add(board[r][c])
                    subboxes[curr_box].add(board[r][c])

                if board[c][r] != ".":
                    col_seen.add(board[c][r])

        return True