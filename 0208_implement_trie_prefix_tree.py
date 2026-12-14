class Trie:

    def __init__(self):
        self.root = {}

    def insert(self, word):
        current = self.root

        for char in word:
            if char not in current:
                current[char] = {}

            current = current[char]

        current["*"] = True

    def search(self, word):
        current = self.root

        for char in word:
            if char not in current:
                return False

            current = current[char]

        return "*" in current

    def startsWith(self, prefix):
        current = self.root

        for char in prefix:
            if char not in current:
                return False

            current = current[char]

        return True
