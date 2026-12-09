class Solution:
    def buildTree(self, inorder, postorder):
        index_map = {value: i for i, value in enumerate(inorder)}
        self.post_index = len(postorder) - 1

        def build(left, right):
            if left > right:
                return None

            root_value = postorder[self.post_index]
            self.post_index -= 1

            root = TreeNode(root_value)

            mid = index_map[root_value]

            root.right = build(mid + 1, right)
            root.left = build(left, mid - 1)

            return root

        return build(0, len(inorder) - 1)
