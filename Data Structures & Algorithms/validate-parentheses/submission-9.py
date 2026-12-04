class Solution:
    def isValid(self, s: str) -> bool:
        res = []
        close_parenthese = {")":"(", "}":"{", "]":"["}

        for c in s:
            if c in close_parenthese:
                if res and res[-1] == close_parenthese[c]:
                    res.pop()
                    continue
                else:
                    return False
            else:
                res.append(c)
        
        return not res



