class Solution:
    def canConstruct(self, ransomNote, magazine):

        char_count = {}

        # Count characters in magazine
        for char in magazine:
            char_count[char] = char_count.get(char, 0) + 1

        # Check ransomNote characters
        for char in ransomNote:
            if char not in char_count or char_count[char] == 0:
                return False

            char_count[char] -= 1

        return True
