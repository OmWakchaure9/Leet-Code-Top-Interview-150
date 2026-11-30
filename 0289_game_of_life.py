class Solution:
    def gameOfLife(self, board):
        m = len(board)
        n = len(board[0])

        for i in range(m):
            for j in range(n):

                live_neighbors = 0

                # Check all 8 neighbors
                for x in range(max(0, i - 1), min(m, i + 2)):
                    for y in range(max(0, j - 1), min(n, j + 2)):

                        if x == i and y == j:
                            continue

                        if board[x][y] in (1, 2):
                            live_neighbors += 1

                # Live cell dies
                if board[i][j] == 1:
                    if live_neighbors < 2 or live_neighbors > 3:
                        board[i][j] = 2

                # Dead cell becomes live
                elif board[i][j] == 0:
                    if live_neighbors == 3:
                        board[i][j] = 3

        # Convert temporary states into final states
        for i in range(m):
            for j in range(n):

                if board[i][j] == 2:
                    board[i][j] = 0

                elif board[i][j] == 3:
                    board[i][j] = 1
