class Solution:
    def isAnagram(self, s: str, t: str) -> bool:    
        if len(s) != len(t):
            return False
        
        s_count = {}
        t_count = {}
        
        for i in range(len(s)):
            s_count[s[i]] = 1 + s_count.get(s[i], 0)
            t_count[t[i]] = 1 + t_count.get(t[i], 0)
        
        return s_count == t_count

    # LeetCode 242 - Valid Anagram
# Idea: if the lengths differ, they can't be anagrams.
# Otherwise, count how many times each letter appears in s and in t (using two dicts), then check that the two counts are equal.
# Time: O(n) - one pass over both strings
# Space: O(1) - at most 26 letters in each dict (O(k) for k unique characters in general)