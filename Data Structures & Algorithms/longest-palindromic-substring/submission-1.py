class Solution:
    def longestPalindrome(self, s: str) -> str:
        longest = 0
        res = ""

        for i in range(len(s)):
            L = R = i
            while L >= 0 and R < len(s) and s[L] == s[R]:
                if longest <= R - L + 1:
                    res = s[L:R+1]
                    longest = R - L + 1
                L -= 1
                R += 1
            
            L = i
            R = i + 1

            while L >= 0 and R < len(s) and s[L] == s[R]:
                if longest <= R - L + 1:
                    res = s[L:R+1]
                    longest = R - L + 1
                L -= 1
                R += 1
        
        return res
            
            