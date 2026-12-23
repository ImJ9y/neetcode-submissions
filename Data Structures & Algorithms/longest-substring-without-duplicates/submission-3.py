class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        sub_set = set()
        L = 0

        for R in range(len(s)):
            while L < len(s) and s[R] in sub_set:
                sub_set.remove(s[L])
                L += 1
            
            sub_set.add(s[R])
            longest = max(longest, R - L + 1)

        return longest