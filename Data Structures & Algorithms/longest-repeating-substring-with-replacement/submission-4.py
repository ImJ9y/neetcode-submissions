class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        longest = 0
        L = 0
        maxf = 0
        char_map = {}

        for R in range(len(s)):
            char_map[s[R]] = char_map.get(s[R], 0) + 1
            maxf = max(maxf, char_map[s[R]])

            if R - L + 1 - maxf <= k:
                longest = max(longest, R - L + 1)
            else:
                char_map[s[L]] -= 1
                L += 1
        
        return longest
            

