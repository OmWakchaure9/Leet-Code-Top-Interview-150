class BSTIterator:

    def __init__(self, root):
        self.stack = []
        self.pushAllLeft(root)

    def pushAllLeft(self, node):
        while node:
            self.stack.append(node)
            node = node.left

    def next(self):
        node = self.stack.pop()

        if node.right:
            self.pushAllLeft(node.right)

        return node.val

    def hasNext(self):
        return len(self.stack) > 0
