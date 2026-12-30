class Solution:
    # 2 strings are anagrams of each other
    # exact same character, order is different
    def isAnagram(self, s: str, t: str) -> bool:
        val1 = {}
        val2 = {}

        for letter in s:
            if letter in val1:
                val1[letter] += 1
            else:
                val1[letter] = 1
        
        for letter in t:
            if letter in val2:
                val2[letter] += 1
            else:
                val2[letter] = 1

        return val1 == val2