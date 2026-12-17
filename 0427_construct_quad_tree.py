class Solution:
    def construct(self, grid):
        def build(r, c, size):
            first = grid[r][c]
            same = True

            for i in range(r, r + size):
                for j in range(c, c + size):
                    if grid[i][j] != first:
                        same = False
                        break
                if not same:
                    break

            if same:
                return Node(first == 1, True)

            half = size // 2

            node = Node(False, False)

            node.topLeft = build(r, c, half)
            node.topRight = build(r, c + half, half)
            node.bottomLeft = build(r + half, c, half)
            node.bottomRight = build(r + half, c + half, half)

            return node

        return build(0, 0, len(grid))
