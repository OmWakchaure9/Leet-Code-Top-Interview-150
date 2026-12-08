class Solution:
    def buildTree(self, preorder, inorder):
        index_map = {value: i for i, value in enumerate(inorder)}
        self.pre_index = 0

        def build(left, right):
            if left > right:
                return None

            root_value = preorder[self.pre_index]
            self.pre_index += 1

            root = TreeNode(root_value)

            mid = index_map[root_value]

            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)

            return root

        return build(0, len(inorder) - 1)