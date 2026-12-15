class Solution:
    def findWords(self, board, words):
        root = {}

        # Build Trie
        for word in words:
            current = root

            for char in word:
                if char not in current:
                    current[char] = {}

                current = current[char]

            current['*'] = word

        rows = len(board)
        cols = len(board[0])
        result = []

        def dfs(r, c, node):
            char = board[r][c]

            if char not in node:
                return

            current = node[char]

            # Word found
            if '*' in current:
                result.append(current['*'])
                del current['*']

            # Mark cell as visited
            board[r][c] = '#'

            # Explore four directions
            for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < rows and 0 <= nc < cols:
                    if board[nr][nc] != '#':
                        dfs(nr, nc, current)

            # Backtracking: restore original character
            board[r][c] = char

            # Remove empty Trie branches (optimization)
            if not current:
                del node[char]

        # Start DFS from every cell
        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)

        return result
