class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0
        # there will only be 32 iterations, since size of num = 32 bits
        while n:
            res += n & 1 # bitwise AND
            n = n >> 1
        return res