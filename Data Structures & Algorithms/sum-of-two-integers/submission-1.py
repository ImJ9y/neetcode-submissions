class Solution:
    def getSum(self, a: int, b: int) -> int:
        res = 0
        carry = 0

        for i in range(32):
            bit_a = a & 1
            bit_b = b & 1

            sum_bit = bit_a ^ bit_b ^ carry
            carry = (bit_a & bit_b) | (carry & (bit_a ^ bit_b))

            res |= (sum_bit << i)

            a >>= 1
            b >>= 1
        
        if res & (1 << 31):
            res -= (1 << 32)

        return res