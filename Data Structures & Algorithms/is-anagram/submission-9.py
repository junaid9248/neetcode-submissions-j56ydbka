class Solution:
    def isAnagram(self, s: str, t: str) -> bool:


        
        hash_s = {letter: s.count(letter) for letter in s}
        hash_t = {letter: t.count(letter) for letter in t}

        if (hash_s == hash_t):
            return True
        else:
            return False

