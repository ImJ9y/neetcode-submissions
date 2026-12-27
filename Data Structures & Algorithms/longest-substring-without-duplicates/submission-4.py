class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        L = 0
        longest = 0
        char_set = set()

        for R in range(len(s)):
            while L < len(s) and s[R] in char_set:
                char_set.remove(s[L])
                L += 1
            
            char_set.add(s[R])
            longest = max(longest, R - L + 1)
        
        return longest
