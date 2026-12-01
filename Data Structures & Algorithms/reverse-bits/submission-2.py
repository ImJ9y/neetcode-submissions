class Solution:
    def reverseBits(self, n: int) -> int:

        reserved_bit = 0
        # reserved_bit <<= 1
        # reserved_bit |= 1
        # reserved_bit <<= 1
        # print(bin(reserved_bit))
        for _ in range(32):
            reserved_bit <<= 1
            bit = n & 1
            reserved_bit |= bit
            n >>= 1

        return reserved_bit