class Solution:
    def solve(self, board):
        if not board:
            return

        rows = len(board)
        cols = len(board[0])

        def dfs(r, c):
            if r < 0 or r >= rows or c < 0 or c >= cols:
                return

            if board[r][c] != 'O':
                return

            board[r][c] = '#'

            dfs(r + 1, c)  # Down
            dfs(r - 1, c)  # Up
            dfs(r, c + 1)  # Right
            dfs(r, c - 1)  # Left

        # Step 1: Check first and last columns
        for i in range(rows):
            dfs(i, 0)
            dfs(i, cols - 1)

        # Step 2: Check first and last rows
        for j in range(cols):
            dfs(0, j)
            dfs(rows - 1, j)

        # Step 3: Convert remaining O to X
        # Convert # back to O
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == 'O':
                    board[i][j] = 'X'
                elif board[i][j] == '#':
                    board[i][j] = 'O'
