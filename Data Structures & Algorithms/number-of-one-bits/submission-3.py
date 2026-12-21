class Solution:
    def hammingWeight(self, n: int) -> int:
        # def helper(n):
        #     count = 0
        #     if n & 1 == 1:
        #         count += 1

        #     return count
        
        # res = 0
        # n = bin(n)
        # for i in n[2:]:
        #     res += helper(int(i))
        
        # return res
        res = 0

        for i in range(32):
            if (1 << i) & n:
                res += 1
        return res