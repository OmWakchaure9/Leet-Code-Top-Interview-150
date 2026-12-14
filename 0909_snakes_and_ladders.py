from collections import deque

class Solution:
    def snakesAndLadders(self, board):
        n = len(board)
        target = n * n

        def getPosition(square):
            row = (square - 1) // n
            col = (square - 1) % n

            r = n - 1 - row

            if row % 2 == 0:
                c = col
            else:
                c = n - 1 - col

            return r, c

        queue = deque([(1, 0)])
        visited = {1}

        while queue:
            square, moves = queue.popleft()

            if square == target:
                return moves

            for dice in range(1, 7):
                next_square = square + dice

                if next_square > target:
                    break

                r, c = getPosition(next_square)

                if board[r][c] != -1:
                    next_square = board[r][c]

                if next_square not in visited:
                    visited.add(next_square)
                    queue.append((next_square, moves + 1))

        return -1
