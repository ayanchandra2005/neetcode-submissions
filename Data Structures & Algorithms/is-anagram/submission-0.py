class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_count = {}
        t_count = {}

        for char in s: 
            if char not in s_count: 
                s_count[char] = 1 
            elif char in s_count: 
                s_count[char] += 1

        for char in t: 
            if char not in t_count: 
                t_count[char] = 1 
            elif char in t_count: 
                t_count[char] += 1

        if s_count == t_count: 
            return True
        return False